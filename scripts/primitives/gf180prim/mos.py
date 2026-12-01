# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Rows of MOS fingers on one diffusion strip, drawn directly (not with the PDK PCells).

Why direct drawing: matched arrays need a free choice of which finger belongs to which device, shared source/drain
columns, dummies and gate connections; the PDK PCell draws one device. The layers and spacings follow the PDK
PCell `pfet`/`nfet` (6 V, 'Guard Ring' variant, which is DRC clean) and the rule table in tech.py.

A row is a list of Finger(device, gate, left, right): `left`/`right` are the nets of the source/drain columns
on both sides of that gate. Neighbouring fingers share a column, so finger[i].right must equal finger[i+1].left.
Dummies are ordinary fingers whose device name starts with "DUM" (by convention: gate and both columns on the
bulk net, so they are off and LVS sees them as shorted devices that the reference netlist lists too).

Coordinates: the row starts at x0 (left COMP edge), COMP from y0 to y0 + w. Gates get a contact head on the top
(gate_side="top") or bottom; source/drain columns get Metal1 stubs over the COMP. Routing to straps is done by
route_columns() / route_gates(), which keep to Metal1 + Metal2.
"""
from dataclasses import dataclass, field

from . import tech, route
from .geom import Box

R = tech.R


@dataclass
class Finger:
    device: str      # device name in the netlist ("M1"); dummies start with "DUM"
    gate: str        # gate net
    left: str        # net of the source/drain column left of the gate
    right: str       # net right of the gate
    gate_side: str = "top"

    @property
    def dummy(self):
        return self.device.upper().startswith("DUM")


@dataclass
class Row:
    """Result of mos_row(): positions for routing, and the outlines of the layers drawn."""
    polarity: str
    w: float
    l: float
    comp: Box
    columns: list = field(default_factory=list)   # [(x_centre, net, m1_box)]
    gates: list = field(default_factory=list)     # [(x_centre, net, head_m1_box, device, side)]
    poly: list = field(default_factory=list)      # gate poly boxes
    implant: Box = None
    extent: Box = None                            # COMP + poly + implant; the guard ring goes around this

    def nets(self):
        return sorted({n for _, n, _ in self.columns} | {n for _, n, *_ in self.gates})


def check_fingers(fingers):
    for a, b in zip(fingers, fingers[1:]):
        if a.right != b.left:
            raise ValueError(f"finger {a.device} right net {a.right} != finger {b.device} left net {b.left}")


def mos_row(b, polarity, fingers, w, l, x0=0.0, y0=0.0, sd_len=None, end_len=None, head_gap=0.30, head_h=0.38,
            implant=True):
    """Draw COMP, gate poly with contact heads, contacts and Metal1 stubs for a row of fingers.

    polarity: "p" or "n" (implant pplus or nplus; the well and the dualgate are drawn by the caller, so several
    rows can share one well); w: finger width (= COMP height); l: gate length.
    sd_len: width of an inner source/drain column between two gates (default: contact + 2 x CO.7 = 0.52 um).
    end_len: COMP beyond the outer gates (default: max(DF.6_MV 0.40, CO.7 + contact + CO.4) = 0.44 um).
    head_gap: poly gate extension from COMP to the start of the contact head (>= PL.4 endcap and CO.8).
    """
    check_fingers(fingers)
    if polarity not in ("p", "n"):
        raise ValueError("polarity p or n")
    lmin = R["gate_l_min_p6"] if polarity == "p" else R["gate_l_min_n6"]
    if l < lmin - 1e-9:
        raise ValueError(f"L {l} below the 6 V minimum {lmin}")
    if w < R["comp_w"]:
        raise ValueError("W below DF.2a_MV")
    sd_len = tech.snap_up(sd_len or (2 * R["co_s_gate"] + R["co_w"]))
    end_len = tech.snap_up(end_len or max(R["sd_ext"], R["co_s_gate"] + R["co_w"] + R["co_enc_comp"]))
    w, l = tech.snap(w), tech.snap(l)
    n = len(fingers)
    comp_w = 2 * end_len + n * l + (n - 1) * sd_len
    comp = b.box("comp", Box(x0, y0, x0 + comp_w, y0 + w))
    row = Row(polarity, w, l, comp)

    # source/drain columns: x ranges between gates
    col_ranges = []
    x = x0
    for i in range(n + 1):
        cw = end_len if i in (0, n) else sd_len
        col_ranges.append((x, x + cw))
        x += cw + (l if i < n else 0)
    col_nets = [fingers[0].left] + [f.right for f in fingers]
    m1_half = R["co_w"] / 2 + R["m1_enc_co"]
    for k, ((xa, xb), net) in enumerate(zip(col_ranges, col_nets)):
        xc = tech.snap((xa + xb) / 2)
        # end columns: contact against the outer COMP edge (CO.4), which keeps CO.7 to the gate
        if k == 0:
            xc = tech.snap(xa + R["co_enc_comp"] + R["co_w"] / 2)
        elif k == n:
            xc = tech.snap(xb - R["co_enc_comp"] - R["co_w"] / 2)
        # contacts in a single column, centred on xc, spread over the finger width
        cbox = Box(xc - R["co_w"] / 2 - R["co_enc_comp"], y0, xc + R["co_w"] / 2 + R["co_enc_comp"], y0 + w)
        route.contacts(b, cbox)
        m1 = b.box("m1", Box(xc - m1_half, y0, xc + m1_half, y0 + w))
        row.columns.append((xc, net, m1))

    # gates
    ext_bottom = R["poly_endcap"]
    ys = []
    for i, f in enumerate(fingers):
        gx1 = col_ranges[i][1]
        gx2 = gx1 + l
        top = f.gate_side == "top"
        if top:
            py1, py2 = y0 - ext_bottom, y0 + w + head_gap + head_h
            head = Box(gx1, y0 + w + head_gap, gx2, py2)
        else:
            py1, py2 = y0 - head_gap - head_h, y0 + w + ext_bottom
            head = Box(gx1, py1, gx2, y0 - head_gap)
        hx = (gx1 + gx2) / 2
        if l < R["co_w"] + 2 * R["co_enc_poly"]:      # short gate: widen the head (not needed above 0.36 um)
            hw = R["co_w"] / 2 + R["co_enc_poly"]
            head = Box(hx - hw, head.y1, hx + hw, head.y2)
            b.box("poly", head)
        pb = b.box("poly", Box(gx1, py1, gx2, py2))
        row.poly.append(pb)
        route.contacts(b, Box(hx - R["co_w"] / 2 - R["co_enc_poly"], head.y1,
                              hx + R["co_w"] / 2 + R["co_enc_poly"], head.y2), enc=R["co_enc_poly"])
        hm = R["via_w"] / 2 + R["m_enc_via"]            # head pad big enough for a via1 later
        m1 = b.box("m1", Box(hx - hm, head.cy - hm, hx + hm, head.cy + hm))
        row.gates.append((tech.snap(hx), f.gate, m1, f.device, f.gate_side))
        ys += [py1, py2]

    imp = "pplus" if polarity == "p" else "nplus"
    pol_ext = Box(comp.x1, min(ys), comp.x2, max(ys))
    row.implant = Box(comp.x1 - R["imp_enc_comp"], min(comp.y1 - R["imp_enc_gate"], pol_ext.y1 - 0.1),
                      comp.x2 + R["imp_enc_comp"], max(comp.y2 + R["imp_enc_gate"], pol_ext.y2 + 0.1))
    if implant:
        b.box(imp, row.implant)
    row.extent = Box.around(comp, pol_ext, row.implant)
    return row


def _strap_ys(row, nets, side, pitch, gap):
    """y of the strap for each net, stacked away from the row on `side`."""
    if side == "bottom":
        base = min(row.extent.y1, row.comp.y1 - R["poly_endcap"]) - gap
        return {n: base - k * pitch for k, n in enumerate(nets)}
    base = row.extent.y2 + gap
    return {n: base + k * pitch for k, n in enumerate(nets)}


def route_columns(b, row, nets=None, side="bottom", strap_w=0.44, pitch=0.80, gap=0.60, x_extend=(0.0, 0.0)):
    """Connect every source/drain column to a horizontal Metal2 strap of its net.

    Metal1 stub from the column down (or up) to its strap, via1 at the strap. Straps are stacked in the order of
    `nets` (default: order of first appearance). Returns {net: (y, Box of the strap)}.
    Straps span the columns of their net, extended by x_extend=(left, right) for pins or further routing."""
    order = nets or list(dict.fromkeys(n for _, n, _ in row.columns))
    ys = _strap_ys(row, order, side, pitch, gap)
    m1w = R["co_w"] + 2 * R["m1_enc_co"]
    vh = R["via_w"] / 2 + R["m_enc_via"]
    straps = {}
    for net in order:
        xs = [x for x, n, _ in row.columns if n == net]
        if not xs:
            continue
        y = ys[net]
        for x, n, m1 in row.columns:
            if n != net:
                continue
            ystart = m1.y1 if side == "bottom" else m1.y2
            route.strap(b, "m1", x, ystart, x, y, w=m1w)
            route.via_stack(b, Box(x - vh, y - vh, x + vh, y + vh), "m1", "m2")
        sb = route.strap(b, "m2", min(xs) - x_extend[0], y, max(xs) + x_extend[1], y, w=strap_w)
        straps[net] = (y, sb)
    return straps


def route_gates(b, row, nets=None, strap_w=0.44, pitch=0.80, gap=0.30, x_extend=(0.0, 0.0)):
    """Connect gate heads to Metal2 straps on the side of their heads (via1 on the head pad, Metal1 riser)."""
    straps = {}
    for side in ("top", "bottom"):
        gates = [g for g in row.gates if g[4] == side]
        if not gates:
            continue
        order = [n for n in (nets or list(dict.fromkeys(g[1] for g in gates))) if any(g[1] == n for g in gates)]
        heads = [g[2] for g in gates]
        if side == "top":
            base = max(h.y2 for h in heads) + gap
            ys = {n: base + k * pitch for k, n in enumerate(order)}
        else:
            base = min(h.y1 for h in heads) - gap
            ys = {n: base - k * pitch for k, n in enumerate(order)}
        vh = R["via_w"] / 2 + R["m_enc_via"]
        for net in order:
            y = ys[net]
            xs = []
            for x, n, m1, dev, s in gates:
                if n != net:
                    continue
                route.strap(b, "m1", x, m1.cy, x, y, w=2 * vh)
                route.via_stack(b, Box(x - vh, y - vh, x + vh, y + vh), "m1", "m2")
                xs.append(x)
            sb = route.strap(b, "m2", min(xs) - x_extend[0], y, max(xs) + x_extend[1], y, w=strap_w)
            straps[net] = (y, sb)
    return straps


def abba_pair(a="M1", b="M2", ga="G1", gb="G2", da="D1", db="D2", sa="S1", sb="S2", bulk="B", nf=2):
    """Finger list for two devices with separate sources (split tails), common centroid A..B B..A.

    nf fingers per device (even). Each half (nf/2 fingers of A, then nf/2 of B, mirrored) shares its drain
    columns inside one device; between A and B a dummy gate (on `bulk`) separates the different nets, and one
    dummy closes each end. Example nf=2: DUM | A(S1,D1) | DUM | B(D2,S2) | B(S2,D2) | DUM | A(D1,S1) | DUM.
    """
    if nf % 2:
        raise ValueError("nf must be even for A B B A")
    half = nf // 2

    def dev_fingers(dev, g, s, d, k, start_with):
        out, cur = [], start_with
        for _ in range(k):
            nxt = d if cur == s else s
            out.append(Finger(dev, g, cur, nxt))
            cur = nxt
        return out, cur

    fa1, enda = dev_fingers(a, ga, sa, da, half, sa)
    fb1, endb = dev_fingers(b, gb, sb, db, half, db)
    fb2, endb2 = dev_fingers(b, gb, sb, db, half, endb)
    fa2, enda2 = dev_fingers(a, ga, sa, da, half, enda)
    fingers = [Finger("DUM1", bulk, bulk, sa)] + fa1 + [Finger("DUM2", bulk, enda, db)] + fb1 + fb2 \
        + [Finger("DUM3", bulk, endb2, enda)] + fa2 + [Finger("DUM4", bulk, enda2, bulk)]
    check_fingers(fingers)
    return fingers
