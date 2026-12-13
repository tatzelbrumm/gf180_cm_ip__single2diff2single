# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""DDA unit primitives, split (owner, 2026-12-09): the input pairs and the tail current sources of N units
`unit_r2` are two separate primitives, each as compact as possible, without the resistor channel of the old
`unit_array` / `unit_stack` (retired; the degeneration resistors are placed by the level-2 sessions).

Owner, 9 Dec: "for matching, the degraded differential input pairs must be close together and match. the stacks
combining input transistors and cascoded sources must be broken up into separate primitives"; on the unit arrays:
"the large gap makes absolutely no sense ... as close together as possible. more than just 1 via per connection
where possible"; on the unit stacks: "get rid of the long vertical metal2 lines at the sides of the macro";
in general "the pins do not have to be on top" (the l2 agents move pins freely).

Devices of unit i (s2d_units.spice / units.spice of the g2 pad sessions):
  Ma_u<i>: gate u<i>_gp, drain u<i>_y, source = bulk = u<i>_sa     W 20 L 1, 2 fingers of 10 um, own n-well
  Mb_u<i>: gate u<i>_gn, drain u<i>_x, source = bulk = u<i>_sb     W 20 L 1, 2 fingers of 10 um, own n-well
  Ta_u<i>: gate vbp, drain u<i>_sa, source = bulk = vdd             W 20 L 4, 4 fingers of 5 um
  Tb_u<i>: gate vbp, drain u<i>_sb, source = bulk = vdd             W 20 L 4, 4 fingers of 5 um

Placement pattern (both cells): units in pairs (u, v) = (2k, 2k+1); each pair is a 2 x 2 quad of positions

        u.a  v.b          (top row / upper half)
        v.a  u.b          (bottom row / lower half)

so that each unit's a and b sit on a diagonal of its quad: nearest neighbours, and their centroid is the quad
centre (a linear gradient in x or y cancels per unit, not only per pair). Pair 0 (u0, u1) is the innermost quad.
The tail cell uses the same columns, so a unit's tails lie under its input devices when the cells are stacked.

`dda_pairs`: one tub per device (2 fingers, its own n-well, n+ ring = source), the bottom row mirrored so that
every gate strap faces outwards; the rows and columns at the n-well spacing (NW.2b_MV 1.70 um). The devices share
no net, so there is no routing in the cell: each terminal gets a Metal2 landing pad with 2 to 4 vias (gate: along
the strap; drain: along the drain strip; source: on the source-to-ring Metal1), labelled with its net.

`dda_tails`: one n-well (vdd) with one column per quad position, each column two COMP stacks of nf horizontal
fingers (the lower device and the upper one). Every finger is
a poly line through all columns and both end dummies (gates connected by abutment); each line ends in a gate head
at the west side (contacts, Metal1, vias), and one vertical Metal2 line inside the guard ring joins the heads (owner,
9 Dec: "DO NOT REPLACE WITH ONLY POLY"); it carries the gate's pin, nothing runs on to a cell edge. The
source strips are Metal1 bars to the east ring side (the outer ones to the ring's bottom / top). Each device's two
drain strips carry 4 vias each to a Metal2 spine over the column centre (the drain's pin). An n+ tap strip runs between
the lower and upper stacks (the facing source strips on one Metal1 plate with it). End dummies 1 um wide,
D = S = vdd, one Metal1 plate over the island.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pmos_draw import Geo, R, fingers, kdb, new_layout, positions, snap, tap_ring  # noqa: E402

VIA, VP, VE = R["via"], R["via"] + R["via_sp"], R["via_enc"]       # 0.26, 0.52, 0.06


def quad_order(n):
    """Quads left to right as unit pairs (u, v); pair 0 innermost, then alternately left and right."""
    assert n % 2 == 0 and n >= 2
    h = n // 2
    centre = (h - 1) / 2
    slots = sorted(range(h), key=lambda s: (abs(s - centre), s))
    order = [None] * h
    for k, s in enumerate(slots):
        order[s] = (2 * k, 2 * k + 1)
    return order


def grid(n):
    """[top row, bottom row] of (unit, 'a'|'b') per column."""
    top, bot = [], []
    for (u, v) in quad_order(n):
        top += [(u, "a"), (v, "b")]
        bot += [(v, "a"), (u, "b")]
    return [top, bot]


def via_pad(g, x1, y1, x2, y2, nx=4, ny=4):
    """Via1 array (at most nx x ny, centred) inside the Metal1 region [x1, x2] x [y1, y2], and a Metal2 pad over it
    (0.06 um around the vias). Returns (via count, pad box)."""
    xs = positions(x1, x2, VIA, VP, VE)
    ys = positions(y1, y2, VIA, VP, VE)
    assert xs and ys, (x1, y1, x2, y2)

    def cut(lst, k):
        if len(lst) <= k:
            return lst
        off = (len(lst) - k) // 2
        return lst[off:off + k]
    xs, ys = cut(xs, nx), cut(ys, ny)
    for x in xs:
        for y in ys:
            g.box("via1", x, y, x + VIA, y + VIA)
    pad = (xs[0] - VE, ys[0] - VE, xs[-1] + VIA + VE, ys[-1] + VIA + VE)
    g.box("m2", *pad)
    return len(xs) * len(ys), pad


def _glob(g, x, y):
    p = g.t * kdb.DPoint(snap(x), snap(y))
    return round(p.x, 3), round(p.y, 3)


def _tub(g, wf, l, nf, gn, dn, sn, pin):
    """One input device in its own n-well, local frame: COMP centred on x = 0, from y = 0 to wf; gate strap above
    the COMP (y wf + 0.30 .. wf + 0.70). Ring = source. Landing pads: gate (vias along the strap), drain (vias along
    the drain strip's top end), source (2 x 2 vias on the source-to-ring Metal1, top end). Returns via counts."""
    rg = R["ring_gap"]
    lx = 2 * R["sd_end"] + nf * l + (nf - 1) * R["sd_mid"]
    x0 = snap(-lx / 2)
    f = fingers(g, x0, 0.0, wf, l, nf, "p", "v", implant=False)
    ga, gb = f["gates"][0][0], f["gates"][-1][1]
    ys1, ys2 = round(wf + 0.30, 3), round(wf + 0.70, 3)
    for (a, b) in f["gates"]:
        g.box("poly", a, wf, b, ys2)
    g.box("poly", ga, ys1, gb, ys2)
    xs_c = positions(ga, gb, R["co"], R["co_pitch"], R["co_enc"])
    for xx in xs_c:
        g.box("contact", xx, ys1 + 0.09, xx + R["co"], ys1 + 0.09 + R["co"])
    gm1 = (xs_c[0] - 0.06, ys1, xs_c[-1] + R["co"] + 0.06, ys2)
    g.box("m1", *gm1)
    rin = (x0 - rg, -R["endcap"] - R["poly_comp"], x0 + lx + rg, wf + 0.70 + R["poly_comp"])
    g.box("m1", rin[0], 0.0, f["sd_c"][0] + 0.19, wf)                  # sources to the ring
    if f["kind"][-1] == "s":
        g.box("m1", f["sd_c"][-1] - 0.19, 0.0, rin[2], wf)
    g.box("pplus", rin[0] + 0.20, rin[1] + 0.20, rin[2] - 0.20, rin[3] - 0.20)
    tap_ring(g, *rin, "p")
    rw = R["ring_w"]
    nv = {}
    nv["g"], pg = via_pad(g, *gm1, nx=4, ny=1)
    xd = f["sd_c"][1]
    nv["d"], pd = via_pad(g, xd - 0.19, wf - 2.0, xd + 0.19, wf, nx=1, ny=4)
    nv["s"], ps = via_pad(g, rin[0] - rw, wf - 1.0, f["sd_c"][0] + 0.19, wf, nx=2, ny=2)
    for net, p in ((gn, pg), (dn, pd), (sn, ps)):
        cx, cy = (p[0] + p[2]) / 2, (p[1] + p[3]) / 2
        g.label("m2_label", net, cx, cy)
        pin("m2", net, *_glob(g, cx, cy))
    ne = R["nw_enc_n"]
    well = (rin[0] - rw - ne, rin[1] - rw - ne, rin[2] + rw + ne, rin[3] + rw + ne)
    return nv, well


def _tub_side(g, wf, l, nf, gn, dn, sn, pin, tap_rows=2):
    """As _tub, but without a closed ring (narrow variant for the pad, 13 Dec): one n+ tap strip below the COMP
    (the side away from the gate strap; tap_rows contact rows), the outer source strips run down onto it on Metal1.
    The n-well encloses the p+ COMP by 0.60 on the other three sides. Latch-up per tub: LU.4 = the finger length,
    LU.7 from the strip's contacts (two rows: about 3.9 % of the 20 um2 gate)."""
    co, cp = R["co"], R["co_pitch"]
    lx = 2 * R["sd_end"] + nf * l + (nf - 1) * R["sd_mid"]
    x0 = snap(-lx / 2)
    f = fingers(g, x0, 0.0, wf, l, nf, "p", "v", implant=False)
    ga, gb = f["gates"][0][0], f["gates"][-1][1]
    ys1, ys2 = round(wf + 0.30, 3), round(wf + 0.70, 3)
    for (a, b) in f["gates"]:
        g.box("poly", a, wf, b, ys2)
    g.box("poly", ga, ys1, gb, ys2)
    xs_c = positions(ga, gb, co, cp, R["co_enc"])
    for xx in xs_c:
        g.box("contact", xx, ys1 + 0.09, xx + co, ys1 + 0.09 + co)
    gm1 = (xs_c[0] - 0.06, ys1, xs_c[-1] + co + 0.06, ys2)
    g.box("m1", *gm1)
    enp, enn = R["nw_enc_p"], R["nw_enc_n"]
    tw = R["ring_w"] + (tap_rows - 1) * cp
    ty2 = round(-(R["endcap"] + R["poly_comp"]), 3)                   # strip top: 0.30 from the poly end caps
    ty1 = round(ty2 - tw, 3)
    tx1, tx2 = round(x0 - enp + enn, 3), round(x0 + lx + enp - enn, 3)  # n-well encloses the strip by 0.16
    g.box("comp", tx1, ty1, tx2, ty2)
    g.box("nplus", tx1 - R["imp_enc"], ty1 - R["imp_enc"], tx2 + R["imp_enc"], ty2 + R["imp_enc"])
    offs = [(tw - co) / 2] if tap_rows == 1 else [R["co_enc"] + r * cp for r in range(tap_rows)]
    for o in offs:
        for xx in positions(tx1, tx2, co, cp, R["co_enc"]):
            g.box("contact", xx, ty1 + o, xx + co, ty1 + o + co)
    g.box("m1", tx1, ty1, tx2, ty2)
    for c in (f["sd_c"][0], f["sd_c"][-1]) if f["kind"][-1] == "s" else (f["sd_c"][0],):
        g.box("m1", c - 0.19, ty1, c + 0.19, wf)                      # outer sources down onto the strip
    g.box("pplus", x0 - R["imp_enc"] - 0.14, -0.28, x0 + lx + R["imp_enc"] + 0.14, wf + 0.28)
    nv = {}
    nv["g"], pg = via_pad(g, *gm1, nx=4, ny=1)
    xd = f["sd_c"][1]
    nv["d"], pd = via_pad(g, xd - 0.19, wf - 2.0, xd + 0.19, wf, nx=1, ny=4)
    nv["s"], ps = via_pad(g, tx1, ty1, tx2, ty2, nx=4, ny=1)
    for net, p in ((gn, pg), (dn, pd), (sn, ps)):
        cx, cy = (p[0] + p[2]) / 2, (p[1] + p[3]) / 2
        g.label("m2_label", net, cx, cy)
        pin("m2", net, *_glob(g, cx, cy))
    well = (x0 - enp, ty1 - enn, x0 + lx + enp, wf + enp)
    g.box("nwell", *well)
    return nv, well


def dda_pairs(n_units=6, w=20.0, l=1.0, nf=2, names=None, cell_name=None, tap="ring"):
    """Input pairs of n_units units, 2 rows of tubs (see the module docstring). tap "side": tubs without a closed
    ring, one tap strip each on the side facing the other row (narrow variant, _tub_side)."""
    names = names or [f"u{i}" for i in range(n_units)]
    cell_name = cell_name or f"pmos_dda_pairs{n_units}"
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    wf = w / nf
    rg, rw, ne = R["ring_gap"], R["ring_w"], R["nw_enc_n"]
    lx = 2 * R["sd_end"] + nf * l + (nf - 1) * R["sd_mid"]
    well_w = lx + 2 * (rg + rw + ne) if tap == "ring" else lx + 2 * R["nw_enc_p"]
    pitch = snap(well_w + R["nw_sp"])
    # local well extent in y: bottom -(endcap + poly_comp + rw + ne), top wf + 0.70 + poly_comp + rw + ne
    wb = R["endcap"] + R["poly_comp"] + rw + ne                         # well below the COMP (endcap side)
    if tap == "side":                                                   # below the COMP: the 2-row tap strip
        wb = R["endcap"] + R["poly_comp"] + R["ring_w"] + R["co_pitch"] + ne
    tub = _tub if tap == "ring" else _tub_side
    y_dn = 0.0                                                          # bottom row (mirrored): COMP top at y_dn
    y_up = snap(y_dn + 2 * wb + R["nw_sp"])                             # top row: COMP bottom
    pins, devs, nvia = [], [], []

    def pin(lay, name, x, y):
        pins.append(dict(name=name, layer=lay, x=x, y=y))

    rows = grid(n_units)
    for r, row in enumerate(rows):
        for c, (u, dev) in enumerate(row):
            xc = round(pitch * c, 3)
            if r == 0:
                g.t = kdb.DCplxTrans(1.0, 0.0, False, xc, y_up)
            else:
                g.t = kdb.DCplxTrans(1.0, 0.0, True, xc, y_dn)          # mirrored in y: strap at the bottom
            nm = names[u]
            gn, dn, sn = (f"{nm}_gp", f"{nm}_y", f"{nm}_sa") if dev == "a" else (f"{nm}_gn", f"{nm}_x", f"{nm}_sb")
            nv, _ = tub(g, wf, l, nf, gn, dn, sn, pin)
            nvia.append(dict(dev=f"M{dev}_{nm}", **nv))
            devs.append((f"M{dev}_{nm}", dn, gn, sn, sn, w, l, nf))
    g.t = kdb.DCplxTrans()
    ports = []
    for i in range(n_units):
        nm = names[i]
        ports += [f"{nm}_gp", f"{nm}_gn", f"{nm}_x", f"{nm}_y", f"{nm}_sa", f"{nm}_sb"]
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="dda_pairs", n_units=n_units, grid=rows, quads=quad_order(n_units),
                params=dict(w=w, l=l, nf=nf, tap=tap), pitch=pitch, vias_per_pad=nvia,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(min(bb.right, bb.left + 2 * pitch + 1.0), 3),
                        round(bb.top, 3)])
    return ly, top, info, ports


def dda_tails(n_units=6, w=20.0, l=4.0, nf=4, w_dum=1.0, gap=0.40, gate="vbp", src="vdd", ring_rows=1,
              strip_rows=1, names=None, cell_name=None, ring_we=True):
    """Tail current sources of n_units units in one n-well (see the module docstring). Each column holds two
    stacks of nf horizontal fingers (lower device, upper device); between the stacks an n+ tap strip runs through
    the array (west dummy to east ring side), and the two facing source strips reach it on one Metal1 plate
    (latch-up: LU.4 distance and the LU.7 tap-contact guideline; ring_rows / strip_rows contact rows).
    ring_we False (narrow variant for the pad, 13 Dec): no ring sides on W / E; the n-well ends 0.60 beyond the end
    dummies' COMP, the N / S ring sides and the strip run from well edge to well edge (n+ COMP 0.18 inside), the
    middle source strips reach vdd through the end dummies' plates, the gate heads stay at the west end."""
    names = names or [f"u{i}" for i in range(n_units)]
    cell_name = cell_name or f"pmos_dda_tails{n_units}"
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    wf = w / nf
    rg, ne, co, cp = R["ring_gap"], R["nw_enc_n"], R["co"], R["co_pitch"]
    rw = R["ring_w"] + (ring_rows - 1) * cp
    sw = R["ring_w"] + (strip_rows - 1) * cp
    lh = 2 * R["sd_end"] + nf * l + (nf - 1) * R["sd_mid"]           # one stack
    ncol = n_units                                                     # two devices per column
    xs = [round(k * (wf + gap), 3) for k in range(ncol)]
    xdl = round(-gap - w_dum, 3)
    xdr = round(xs[-1] + wf + gap, 3)
    xdr2 = round(xdr + w_dum, 3)
    cy_lo = 0.0
    ys1 = round(lh + rg, 3)                                           # tap strip
    ys2 = round(ys1 + sw, 3)
    cy_hi = round(ys2 + rg, 3)
    st = {}
    for key, cy in (("lo", cy_lo), ("hi", cy_hi)):
        st[key] = [fingers(g, x, cy, wf, l, nf, "p", "h", implant=False) for x in xs]
        st[key + "_d"] = [fingers(g, x, cy, w_dum, l, nf, "p", "h", implant=False) for x in (xdl, xdr)]
    lo0, hi0 = st["lo"][0], st["hi"][0]
    gates = lo0["gates"] + hi0["gates"]
    # gate: every poly line ends in a head at the west (contacts, Metal1, vias on every head); one vertical Metal2 line
    # joins the heads inside the guard ring (owner, 9 Dec: "the vertical metal2 connection within the guard ring
    # between two horizontal abutted gates is okay. DO NOT REPLACE WITH ONLY POLY.")
    hx1, hx2 = round(xdl - 0.64, 3), round(xdl - 0.24, 3)            # head Metal1, 0.24 from the dummy's plate
    bar1 = round(hx1 - 0.02, 3)
    bar2 = round(xdr2 + R["endcap"], 3)
    nvg = 0
    for (ga, gb) in gates:
        g.box("poly", bar1, ga, bar2, gb)
        g.box("m1", hx1, ga + 0.22, hx2, gb - 0.22)
        cx = snap((hx1 + hx2) / 2 - co / 2)
        for yy in positions(ga + 0.22, gb - 0.22, co, cp, 0.06):
            g.box("contact", cx, yy, cx + co, yy + co)
        nvg += g.vias(hx1, ga + 0.22, hx2, gb - 0.22, enc=0.07, enc_y=0.06, max_x=1, max_y=None)
    xg = round((hx1 + hx2) / 2, 3)
    gy0, gy1 = gates[0][0] + 0.22, gates[-1][1] - 0.22
    g.box("m2", xg - 0.19, gy0, xg + 0.19, gy1)
    rx1 = round(bar1 - rg, 3)
    rx2 = round(max(bar2 + R["poly_comp"], xdr2 + rg), 3)
    if not ring_we:
        ew, ee = round(xdl - R["nw_enc_p"], 3), round(xdr2 + R["nw_enc_p"], 3)     # the n-well's W / E edges
        rx1, rx2 = round(ew + 0.18, 3), round(ee - 0.18, 3)                       # strip / ring COMP ends
    ry1, ry2 = round(cy_lo - rg, 3), round(cy_hi + lh + rg, 3)
    # sources: Metal1 bars from the west dummy to the east ring side; outer strips to the ring's bottom / top, the
    # strips facing the tap strip onto one plate with it
    for key in ("lo", "hi"):
        f0 = st[key][0]
        for i, (c, kind) in enumerate(zip(f0["sd_c"], f0["kind"])):
            if kind == "s":
                xe_ = rx2 if ring_we else xdr2                 # without the E ring side: up to the E dummy's plate
                g.box("m1", xdl, c - 0.19, xe_, c + 0.19)
                if key == "lo" and i == 0:
                    g.box("m1", xdl, ry1, xe_, c)
                if key == "hi" and i == nf:
                    g.box("m1", xdl, c, xe_, ry2)
    y_pl1, y_pl2 = lo0["sd_c"][nf] - 0.19, hi0["sd_c"][0] + 0.19
    g.box("m1", rx1, y_pl1, rx2, y_pl2)
    # the tap strip: n+ COMP from the west ring side to the east ring side (between the gate heads of the two stacks)
    g.box("comp", rx1, ys1, rx2, ys2)
    ie_x = 0.0 if ring_we else R["imp_enc"]          # open strip ends: the implant 0.16 beyond the COMP (NP.5di)
    g.box("nplus", rx1 - ie_x, ys1 - R["imp_enc"], rx2 + ie_x, ys2 + R["imp_enc"])
    offs = [(sw - co) / 2] if strip_rows == 1 else [R["co_enc"] + r * cp for r in range(strip_rows)]
    for o in offs:
        for xx in positions(rx1 + 0.21, rx2 - 0.21, co, cp, R["co_enc"]):   # 0.35 um clear of the ring sides' contacts
            g.box("contact", xx, ys1 + o, xx + co, ys1 + o + co)
    # end dummies: D = S = src, one Metal1 plate over the island (both stacks and the strip between)
    for x1 in (xdl, xdr):
        g.box("m1", x1, cy_lo, x1 + w_dum, cy_hi + lh)
    pins, devs, nvia = [], [], []

    def pin(lay, name, x, y):
        g.label(lay + "_label", name, x, y)
        pins.append(dict(name=name, layer=lay, x=round(x, 3), y=round(y, 3)))

    rows = grid(n_units)                         # [upper half, lower half]
    d_idx = [i for i in range(1, nf, 2)]
    for k in range(ncol):
        xm = round(xs[k] + wf / 2, 3)
        for half, key in ((0, "hi"), (1, "lo")):
            f = st[key][k]
            u, dev = rows[half][k]
            nm = names[u]
            dn = f"{nm}_sa" if dev == "a" else f"{nm}_sb"
            cnt = 0
            for i in d_idx:
                c = f["sd_c"][i]
                n_, _ = via_pad(g, xs[k], c - 0.19, xs[k] + wf, c + 0.19, nx=4, ny=1)
                cnt += n_
            y1, y2 = f["sd_c"][d_idx[0]], f["sd_c"][d_idx[-1]]
            g.box("m2", xm - 0.19, y1 - 0.19, xm + 0.19, y2 + 0.19)
            pin("m2", dn, xm, (y1 + y2) / 2)
            nvia.append(dict(dev=f"T{dev}_{nm}", d=cnt))
            devs.append((f"T{dev}_{nm}", dn, gate, src, src, w, l, nf))
    for i in range(2):
        devs.append((f"TD{i}", src, gate, src, src, w_dum * 2 * nf, l, 2 * nf))
    # p+ implant over both stacks
    if ring_we:
        g.box("pplus", rx1 + 0.20, ry1 + 0.20, rx2 - 0.20, ys1 - 0.20)
        g.box("pplus", rx1 + 0.20, ys2 + 0.20, rx2 - 0.20, ry2 - 0.20)
        ring = tap_ring(g, rx1, ry1, rx2, ry2, "p", rows=ring_rows)
    else:
        px1, px2 = round(xdl - 0.30, 3), round(xdr2 + 0.30, 3)
        g.box("pplus", px1, ry1 + 0.20, px2, ys1 - 0.20)
        g.box("pplus", px1, ys2 + 0.20, px2, ry2 - 0.20)
        # N / S sides only: tap_ring with both sides open draws the bottom / top bars, their implant and the n-well
        # to the edges ew / ee, COMP and contacts 0.18 short of them
        ring = tap_ring(g, ew, ry1, ee, ry2, "p", rows=ring_rows, open_={"W": ew, "E": ee})
    pin("m2", gate, xg, (gy0 + gy1) / 2)
    pin("m1", src, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    ports = []
    for i in range(n_units):
        ports += [f"{names[i]}_sa", f"{names[i]}_sb"]
    ports += [gate, src]
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="dda_tails", n_units=n_units, grid=rows, quads=quad_order(n_units),
                params=dict(w=w, l=l, nf=nf, w_dum=w_dum, gap=gap, ring_rows=ring_rows, strip_rows=strip_rows,
                            ring_we=ring_we),
                vias_per_drain=nvia, gate_vias=nvg,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(ys1 - 8.0, 3), round(min(bb.right, bb.left + 14.0), 3),
                        round(ys2 + 8.0, 3)])
    return ly, top, info, ports
