# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Matched arrays of high-Rs poly resistor stripes (ppolyf_u_1k / ppolyf_u_1k_6p0) with a channel router.

The array is a row of identical vertical stripes (Poly2 width W, body length L, pitch W + space). Each stripe is one
resistor; its bottom and top ends carry a net name. The generator connects the ends:

- at each end (bottom, top), a net whose heads sit on adjacent stripes and that is not a pin is joined by a Metal1 bar
  across the heads (the U-turn of a serpentine);
- any other net that has more than one head on that end gets a horizontal Metal2 track in the channel beyond the heads,
  reached from each head by a Metal1 stub and a Via1 (tracks packed by the left-edge algorithm);
- a pin net leaves through the channel on a Metal1 stub and crosses the guard ring on Metal2, to a pin on the cell edge;
- the substrate net (dummies) is joined by a Metal1 bar to the guard ring at the left or right end of the array.

Every stripe carries the same heads, implants and markers, whatever its net, so that all stripes see the same
surroundings. Head geometry follows the PDK PCell draw_ppolyf_u_high_Rs_res (draw_res.py:2853), rotated so that the
current flows along y. The resistor's third terminal (the field under it) is the substrate, contacted by the p+ ring.
"""
from . import layers as Ly
from .geom import Cell, cut_row, via1, p_ring, snap

STUB_W = 0.38       # Metal1 stub from a head to its track; via enclosure 0.06 on both sides
TRK_W = 0.30        # Metal2 track
TRK_P = 0.60        # Metal2 track pitch (0.30 space)
PIN_W = 0.38        # Metal2 pin stub across the ring
VP_H = Ly.V1_SIZE / 2 + Ly.V1_SPACE / 2    # via pair: two Via1 side by side along x, centres at xc -/+ 0.26
PAD_H = Ly.V1_SIZE / 2 + VP_H + Ly.V1_ENC_EOL   # half width of the Metal1 / Metal2 pad of a via pair (0.45)


def via_pair(c, x, y):
    """Two Via1 side by side along x (owner, 9 Dec: more than one via where space allows), with 0.90 x 0.30 um Metal1
    and Metal2 pads: 0.06 um enclosure at the ends (V1.3c / V1.4b), 0.02 um at the sides as on a 0.30 um track, so
    the pad keeps 0.30 um to the next track (M2.2a 0.28) and 0.25 um to the head pads (M1.2a 0.23); fits the 1.40 um
    stripe pitch (0.50 um to a neighbour's pad)."""
    for dx in (-VP_H, VP_H):
        via1(c, x + dx, y)
    h = TRK_W / 2
    c.box(Ly.METAL1, x - PAD_H, y - h, x + PAD_H, y + h)
    c.box(Ly.METAL2, x - PAD_H, y - h, x + PAD_H, y + h)


def r_seg(W, L, rsh=Ly.RSH_1K):
    """Resistance (ohm, typical, 25 C) of one stripe of width W and body length L (um), model of sm141064.ngspice."""
    weff = W - 2 * Ly.DW_1K
    leff = L - 2 * Ly.DL_1K
    return rsh * leff / weff + 2 * Ly.RT_1K * 1.0 / weff


def l_for_r(R, W, rsh=Ly.RSH_1K):
    """Body length (um, on the 0.01 um grid) for a stripe of width W with resistance R (ohm)."""
    weff = W - 2 * Ly.DW_1K
    L = (R - 2 * Ly.RT_1K / weff) * weff / rsh + 2 * Ly.DL_1K
    return round(L / 0.01) * 0.01


def build(layout, name, stripes, W, L, pins, space=Ly.HRES_S, sub="vss", hv=True,
          ring_sides="lrbt", ring_w=0.6, ring_gap_x=1.2, ring_min_gap_y=1.6, origin_ll=True, margin=0.5,
          crossings=None, strip=False, narrow=False, dummy_w=None):
    """Draw the array. stripes: list of (bottom net, top net); pins: {net: 'top' | 'bottom'}.

    origin_ll: move the cell so that the lower-left corner of its outline (PR boundary) is at (0, 0).
    margin: PR boundary beyond the ring's COMP (0.5 lets two such cells abut: PPlus 0.6 apart; 0.3 is the least).
    crossings: {net: (i, "L" | "R")}: the net's head at the TOP end of stripe i drops to the BOTTOM edge on a Metal2
    line (0.28 um) in the 0.40 um gap left or right of stripe i, not over any resistor body; pin on the bottom edge.
    narrow (with strip; 13 Dec, for the 37.25 um column of the input pad): the dummies are tied to the tap strip by
    Metal1 straight over their own stripe (no tie bars beside the row), the tap strip ends ring_gap_x beyond the
    poly, and the open sides end 0.1 um beyond the RESISTOR layer (0.5 um beyond the poly; a neighbour's COMP keeps
    its own 0.3 um to RESISTOR, HRES.6). Width = stripes + 1.0 um.
    dummy_w (13 Dec, owner: narrower dummies where they save space): the dummy stripes (sub, sub) become plain Poly2
    lines of this width, 0.70 um from their neighbour, with the stripes' length and heads but no RES_MK, contact or
    Metal1: floating, not a device (HRES.2's 1 um applies to RES_MK poly only; PL.1_MV 0.2 um; HRES.5 skips poly under
    SAB). They need no tie, so with strip the sides are drawn as with narrow.
    Returns (Cell, info) with info = {'pins': {net: (layer, x, y)}, 'outline': (x1, y1, x2, y2), 'tracks': {...},
    'devices': [(name, a, b, sub, W, L)], 'stripe_x': [...]}.
    """
    c = Cell(layout, name)
    n = len(stripes)
    pitch = snap(W + space)
    light = [bool(dummy_w) and stripes[i] == (sub, sub) for i in range(n)]       # poly-only dummies
    ws = [dummy_w if light[i] else W for i in range(n)]
    # a poly-only dummy keeps 0.7 um from the resistor poly: Magic's gf180mcuD deck wants hi-R poly 0.7 um from any
    # other poly (HRES.4 + HRES.5) and does not exempt poly under SAB as the KLayout deck does (at 0.4 um: 2 + 4 errors)
    DSP = 0.7
    xs = [0.0]
    for i in range(1, n):
        gap = DSP if (light[i - 1] or light[i]) else space
        xs.append(round(snap(xs[-1] + ws[i - 1] + gap), 3))
    xc = [round(snap(x + w / 2), 3) for x, w in zip(xs, ws)]
    if dummy_w and strip:
        narrow = True
        ring_gap_x = min(ring_gap_x, 0.3)        # tap strip 0.3 um beyond the poly, inside the narrow outline
    info = {"pins": {}, "tracks": {"top": {}, "bottom": {}}, "devices": [], "stripe_x": xs}

    # ---- stripes: poly, markers, heads
    for i, x in enumerate(xs):
        if light[i]:
            c.box(Ly.POLY2, x, -Ly.HEAD, x + ws[i], L + Ly.HEAD)
            continue
        c.box(Ly.POLY2, x, -Ly.HEAD, x + W, L + Ly.HEAD)
        c.box(Ly.RES_MK, x, 0, x + W, L)
        for (ya, yb) in ((-Ly.HEAD_M1[1], -Ly.HEAD_M1[0]), (L + Ly.HEAD_M1[0], L + Ly.HEAD_M1[1])):
            c.box(Ly.METAL1, x, ya, x + W, yb)
        for (ya, yb) in ((-Ly.HEAD_CO[1], -Ly.HEAD_CO[0]), (L + Ly.HEAD_CO[0], L + Ly.HEAD_CO[1])):
            cut_row(c, Ly.CONTACT, x, ya, x + W, yb, Ly.CO_SIZE, Ly.CO_SPACE, Ly.CO_POLY_ENC + 0.085, 0.0)
        a, b = stripes[i]
        info["devices"].append((f"R{i}", a, b, sub, W, L))
    xl, xr = xs[0], xs[-1] + ws[-1]
    # merged implants and markers over the whole row
    c.box(Ly.PPLUS, xl - Ly.HEAD_PP_EXT, -Ly.HEAD - Ly.HEAD_PP_EXT, xr + Ly.HEAD_PP_EXT, 0)
    c.box(Ly.PPLUS, xl - Ly.HEAD_PP_EXT, L, xr + Ly.HEAD_PP_EXT, L + Ly.HEAD + Ly.HEAD_PP_EXT)
    c.box(Ly.SAB, xl - Ly.HRES_SAB_W_ENC, -Ly.HRES_PP_SAB, xr + Ly.HRES_SAB_W_ENC, L + Ly.HRES_PP_SAB)
    c.box(Ly.RESISTOR, xl - Ly.HRES_RES_ENC, -Ly.HEAD - Ly.HRES_RES_ENC, xr + Ly.HRES_RES_ENC,
          L + Ly.HEAD + Ly.HRES_RES_ENC)

    # ---- routing per end. local coordinate u = distance beyond the body edge; y(u) maps it back.
    ends = {"bottom": (0, lambda u: -u), "top": (1, lambda u: L + u)}
    chan_extent = {}
    crossings = crossings or {}
    cross_lines = []
    for side, (k, Y) in ends.items():
        nets = {}
        for i, s in enumerate(stripes):
            if not light[i]:
                nets.setdefault(s[k], []).append(i)
        bars, tracked, pinned = [], [], []
        for net, idx in nets.items():
            idx.sort()
            contiguous = idx == list(range(idx[0], idx[-1] + 1))
            if side == "top" and net in crossings:
                continue
            if net == sub:
                # dummies: each contiguous run must touch the left or right end of the row; bar to the ring
                runs, run = [], [idx[0]]
                for j in idx[1:]:
                    if j == run[-1] + 1:
                        run.append(j)
                    else:
                        runs.append(run); run = [j]
                runs.append(run)
                for run in runs:
                    if run[0] == 0:
                        bars.append((net, run, "left"))
                    elif run[-1] == n - 1:
                        bars.append((net, run, "right"))
                    else:
                        raise ValueError(f"substrate stripes {run} at the {side} end are not at an end of the row")
                continue
            is_pin = pins.get(net) == side
            if len(idx) > 1 and contiguous and not is_pin:
                bars.append((net, idx, None))
            elif len(idx) > 1:
                tracked.append((net, idx))
            if is_pin:
                mid = idx[len(idx) // 2] if len(idx) > 1 else idx[0]
                pinned.append((net, mid))
            if not is_pin and len(idx) == 1:
                raise ValueError(f"net {net} has a single head at the {side} end and is not a pin there")
        # Metal1 bars across adjacent heads
        hy = (Y(Ly.HEAD_M1[0]), Y(Ly.HEAD_M1[1]))
        for net, idx, toring in bars:
            x1 = xs[idx[0]]
            x2 = xs[idx[-1]] + ws[idx[-1]]
            if toring == "left" and not narrow:
                x1 = xl - ring_gap_x
            elif toring == "right" and not narrow:
                x2 = xr + ring_gap_x
            c.box(Ly.METAL1, x1, hy[0], x2, hy[1])
        # tracks: left-edge packing
        tracked.sort(key=lambda t: t[1][0])
        rows = []           # last stripe index used per row
        assign = {}
        for net, idx in tracked:
            for r, last in enumerate(rows):
                if idx[0] > last:
                    rows[r] = idx[-1]
                    assign[net] = r
                    break
            else:
                rows.append(idx[-1])
                assign[net] = len(rows) - 1
        u0 = 1.0
        stub_top = {}
        if side == "top" and crossings:
            # crossing row at u 1.05: Metal1 jog from the head stub to the gap, Via1, Metal2 line down to the bottom.
            # Tracks start 0.7 higher (the line's end stays 0.28 from the first track, M2.2a).
            ux = u0 + 0.05       # jog 0.26 above the neighbouring head pads (M1.2a 0.23)
            u0 = ux + 0.7
            for net, (i, gs) in crossings.items():
                gx = round(snap(xs[i] + W + space / 2 if gs == "R" else xs[i] - space / 2), 3)
                stub_top[i] = max(stub_top.get(i, 0), ux + Ly.V1_SIZE / 2 + Ly.V1_ENC_EOL)
                h = Ly.V1_SIZE / 2 + Ly.V1_ENC_EOL
                c.box(Ly.METAL1, min(xc[i], gx) - h, Y(ux) - h, max(xc[i], gx) + h, Y(ux) + h)
                via1(c, gx, Y(ux))
                cross_lines.append((net, gx, Y(ux) + h))
        for net, idx in tracked:
            uc = u0 + assign[net] * TRK_P
            for i in idx:
                stub_top[i] = max(stub_top.get(i, 0), uc + Ly.V1_SIZE / 2 + Ly.V1_ENC_EOL)
                via_pair(c, xc[i], Y(uc))
            x1 = xc[idx[0]] - PAD_H
            x2 = xc[idx[-1]] + PAD_H
            c.box(Ly.METAL2, x1, Y(uc - TRK_W / 2), x2, Y(uc + TRK_W / 2))
            info["tracks"][side][net] = (round(snap(Y(uc)), 3), idx)
        # pin vias beyond the last track: 0.7 keeps the pin's Metal2 0.36 from that track (M2.2a 0.28)
        u_out = u0 + (len(rows) - 1) * TRK_P + 0.7 if rows else u0
        for net, i in pinned:
            stub_top[i] = max(stub_top.get(i, 0), u_out + Ly.V1_SIZE / 2 + Ly.V1_ENC_EOL)
            via_pair(c, xc[i], Y(u_out))
        for i, ut in stub_top.items():
            c.box(Ly.METAL1, xc[i] - STUB_W / 2, Y(Ly.HEAD_M1[0]), xc[i] + STUB_W / 2, Y(ut))
        # ring inner edge beyond the channel
        u_ring = max(ring_min_gap_y, (max(stub_top.values()) + Ly.M1_S + 0.07) if stub_top else 0)
        chan_extent[side] = (u_ring, pinned, u_out)

    # ---- guard ring (p+ substrate), inner box around the array and its channels
    rx1, rx2 = xl - ring_gap_x, xr + ring_gap_x
    ry1, ry2 = -chan_extent["bottom"][0], L + chan_extent["top"][0]
    if strip:
        # tap strip on the bottom side only; the dummies' head bars are joined to it by Metal1 at both ends of the
        # row; the block supplies any further substrate tie
        outer = p_ring(c, rx1, ry1, rx2, ry2, w=ring_w, sides="b")
        if narrow:
            # tie over the outermost dummy of each end, 0.6 um wide, from the strip to the top head
            for i in (0, n - 1):
                if stripes[i] != (sub, sub):
                    raise ValueError("narrow needs a dummy at both ends of the row")
                if not light[i]:
                    c.box(Ly.METAL1, xc[i] - 0.3, ry1 - ring_w / 2, xc[i] + 0.3, L + Ly.HEAD_M1[1])
            ex1 = xl - Ly.HRES_RES_ENC - 0.1
            ex2 = xr + Ly.HRES_RES_ENC + 0.1
        else:
            for xa in (rx1, rx2 - 0.4):
                c.box(Ly.METAL1, xa, ry1, xa + 0.4, L + Ly.HEAD_M1[1])
            # open sides: 0.3 beyond the RESISTOR layer (HRES.6 to a neighbour's COMP), at least the connectors + 0.1
            ex1 = min(xl - Ly.HRES_RES_ENC - 0.3, rx1 - 0.1)
            ex2 = max(xr + Ly.HRES_RES_ENC + 0.3, rx2 + 0.1)
        top = max(L + Ly.HEAD + Ly.HRES_RES_ENC + 0.3, L + chan_extent["top"][2] + 0.3)
        ox1, oy1, ox2, oy2 = ex1, outer[1] - 0.3, ex2, top
    else:
        outer = p_ring(c, rx1, ry1, rx2, ry2, w=ring_w, sides=ring_sides)
        marg = margin        # PPlus of the ring (0.2) + space
        ox1, oy1, ox2, oy2 = outer[0] - marg, outer[1] - marg, outer[2] + marg, outer[3] + marg
    if hv:
        c.box(Ly.DUALGATE, ox1, oy1, ox2, oy2)
    c.box(Ly.PR_BNDRY, ox1, oy1, ox2, oy2)
    # ---- pins: Metal2 from the channel's last via across the ring to the cell edge
    for side, (k, Y) in ends.items():
        u_ring, pinned, u_out = chan_extent[side]
        edge = oy2 if side == "top" else oy1
        for net, i in pinned:
            c.box(Ly.METAL2, xc[i] - PIN_W / 2, Y(u_out - Ly.V1_SIZE / 2 - Ly.V1_ENC_EOL), xc[i] + PIN_W / 2, edge)
            ylab = edge - 0.2 if side == "top" else edge + 0.2
            c.label(Ly.METAL2_LABEL, net, xc[i], ylab)
            info["pins"][net] = ("Metal2", round(xc[i], 3), round(snap(ylab), 3))
    for net, gx, ytop in cross_lines:
        c.box(Ly.METAL2, gx - Ly.M2_W / 2, oy1, gx + Ly.M2_W / 2, ytop)
        c.label(Ly.METAL2_LABEL, net, gx, oy1 + 0.2)
        info["pins"][net] = ("Metal2", round(gx, 3), round(snap(oy1 + 0.2), 3))
    # substrate pin label on the ring (left side, middle)
    if strip:
        lx, lyy = snap((rx1 + rx2) / 2), snap(ry1 - ring_w / 2)
    else:
        lx, lyy = snap(rx1 - ring_w / 2), snap((ry1 + ry2) / 2)
    c.label(Ly.METAL1_LABEL, sub, lx, lyy)
    info["pins"][sub] = ("Metal1", round(lx, 3), round(lyy, 3))
    info["outline"] = tuple(round(snap(v), 3) for v in (ox1, oy1, ox2, oy2))
    info["W"], info["L"], info["pitch"] = W, L, round(pitch, 3)
    if origin_ll:
        shift(c, info, -info["outline"][0], -info["outline"][1])
    info["device"] = "ppolyf_u_1k_6p0" if hv else "ppolyf_u_1k"
    return c, info


def shift(c, info, dx, dy):
    """Move every shape of the cell and every coordinate in info by (dx, dy) um."""
    from .geom import d
    try:
        import pya as kdb
    except ImportError:
        import klayout.db as kdb
    t = kdb.Trans(d(dx), d(dy))
    for li in c.layout.layer_indexes():
        c.cell.shapes(li).transform(t)
    r = lambda v: round(v, 3)
    info["pins"] = {k: (v[0], r(v[1] + dx), r(v[2] + dy)) for k, v in info["pins"].items()}
    x1, y1, x2, y2 = info["outline"]
    info["outline"] = (r(x1 + dx), r(y1 + dy), r(x2 + dx), r(y2 + dy))
    info["stripe_x"] = [r(x + dx) for x in info["stripe_x"]]
    info["body_y"] = (r(0 + dy), r(info["L"] + dy))
    for side in info["tracks"]:
        info["tracks"][side] = {k: (r(v[0] + dy), v[1]) for k, v in info["tracks"][side].items()}


def spice(name, info, port_order):
    """Reference netlist of the drawn array (one device per stripe)."""
    dev = info["device"]
    lines = [f".subckt {name} " + " ".join(port_order)]
    for (rn, a, b, s, W, L) in info["devices"]:
        lines.append(f"X{rn} {a} {b} {s} {dev} r_width={W:.3f}u r_length={L:.3f}u")
    lines.append(f".ends {name}")
    return "\n".join(lines) + "\n"
