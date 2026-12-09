# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""PMOS matching primitives of the gf180mcuD migration (session l1-pmos-arrays), on pmos_draw.py.

Primitive `unit_array`: the PMOS devices of N units `unit_r2` (input pad N = 6, output pad N = 4), i.e. per unit
the input pair Ma (gate gp, drain y, source = bulk = sa) and Mb (gn, x, sb), each in an n-well of its own ("tub"),
and the split tails Ta (drain sa) and Tb (drain sb), gate vbp, source = bulk = vdd. Room is left between the two
halves for the degeneration resistor array of session l1-passives (150 kOhm between sa and sb per unit).

Floorplan (one column per unit, x = column; all columns drawn identically, only the net assignment differs):

    top edge      g, d pins of the upper tubs (Metal2)
    tub row       N tubs: pfet W_pair/L_pair, nf_pair fingers, own n-well = source, n+ ring = source
    tail row      N tails in one n-well (vdd), horizontal gates (continuous poly bars = vbp), dummies at both ends
    -- channel -- r_gap free height for the resistors; s pins of every column on both channel edges (Metal2)
    tail row      mirror image
    tub row       mirror image
    bottom edge   g, d pins of the lower tubs

Common centroid: unit u sits in one column, its device a (Ma, Ta) in one half and b (Mb, Tb) in the other, so that
a and b of a unit share x (no a/b mismatch from an x gradient). Units are taken in pairs (2i, 2i+1) that occupy
mirror columns with opposite a/b halves, so a y gradient cancels in each pair's sum and every pair's centroid is
the array centre. Default column order (N = 6): u4 u2 u0 u1 u3 u5, with u0 flip 0, u1 flip 1, u2 flip 0, ...

Usage:
  python3 -I scripts/primitives/pmos_arrays.py unit_array --units 6 --outdir <dir> [--l_tail 4] [--r_gap 44]
Writes <dir>/<cell>.gds, <dir>/<cell>.cdl (KLayout LVS reference, M elements), <dir>/<cell>.spice (netgen, X
elements) and <dir>/<cell>.json (outline, pin positions, parameters).
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pmos_draw import Geo, R, fingers, kdb, new_layout, positions, snap, tap_ring  # noqa: E402


def default_order(n):
    """Columns from left to right as (unit, flip). Pairs (2i, 2i+1) on mirror columns, pair 0 innermost."""
    assert n % 2 == 0, "unit_array needs an even number of units"
    half = n // 2
    left = [(2 * i, 0) for i in reversed(range(half))]          # pair i: unit 2i left of centre, flip 0
    right = [(2 * i + 1, 1) for i in range(half)]                 # unit 2i+1 mirrored, flip 1
    return left + right


def unit_array(n_units=6, w_pair=20.0, l_pair=1.0, nf_pair=2, w_tail=20.0, l_tail=4.0, nf_tail=4, w_dum=1.0,
               r_gap=46.5, sub_ring=True, order=None, names=None, cell_name=None, tail_ring_rows=1,
               tail_ring_rows_lr=None):
    """tail_ring_rows: contact rows of the tail wells' n+ rings (owner, 2026-12-03: a second row where LU.7 stays
    below 3 %; pmos_unit_array4_g53's tail wells were at 2.9 %). The tub rings keep one row. Default 1 (unchanged).
    tail_ring_rows_lr: contact rows on the tail rings' left / right sides only (P8b, owner 8 Dec: the second row where
    it costs no length along the array); default = tail_ring_rows."""
    order = order or default_order(n_units)
    names = names or [f"u{i}" for i in range(n_units)]
    assert nf_pair == 2, "tub device: 2 fingers (S D S) supported"
    wf_p = w_pair / nf_pair
    wf_t = w_tail / nf_tail
    cell_name = cell_name or f"pmos_unit_array{n_units}"
    ly = new_layout()
    top = ly.create_cell(cell_name)
    half = ly.create_cell(cell_name + "_half")
    g = Geo(ly, half)

    # ---- tub geometry (local: COMP lower left at 0, 0)
    lx = 2 * R["sd_end"] + nf_pair * l_pair + (nf_pair - 1) * R["sd_mid"]
    rg, rw = R["ring_gap"], R["ring_w"]
    rw_t = R["ring_w"] + (tail_ring_rows - 1) * R["co_pitch"]   # tail ring width (one or two contact rows)
    trl = tail_ring_rows if tail_ring_rows_lr is None else tail_ring_rows_lr
    rw_tl = R["ring_w"] + (trl - 1) * R["co_pitch"]            # its left / right sides
    tub_ring_in = (-rg, -R["endcap"] - R["poly_comp"], lx + rg, wf_p + 0.70 + R["poly_comp"])
    ne = R["nw_enc_n"]
    tub_well = (tub_ring_in[0] - rw - ne, tub_ring_in[1] - rw - ne, tub_ring_in[2] + rw + ne, tub_ring_in[3] + rw + ne)
    pitch = snap((tub_well[2] - tub_well[0]) + R["nw_sp"])
    x_s = snap(lx / 2 + rg + rw / 2)                       # s line, relative to the column centre
    m = snap((pitch - 0.38 - wf_t) / 2)                    # tail COMP to s line, each side
    if m < 0.60:
        raise ValueError(f"tail finger {wf_t} um too wide for column pitch {pitch} um; raise nf_tail")

    # ---- tail row: y = 0 at the bottom of its n-well (channel edge)
    lu_t = 2 * R["sd_end"] + nf_tail * l_tail + (nf_tail - 1) * R["sd_mid"]
    t_ring_y1 = ne + rw_t                                  # ring inner bottom
    t_comp_y = t_ring_y1 + rg
    t_ring_y2 = t_comp_y + lu_t + rg                       # ring inner top
    t_well_top = t_ring_y2 + rw_t + ne
    xc = [pitch * k + pitch / 2 for k in range(n_units)]
    tail_x = [snap(c + x_s - pitch + 0.19 + m) for c in xc]
    gap_t = snap(pitch - wf_t)
    xdl = snap(tail_x[0] - gap_t - w_dum)                   # left dummy COMP left edge
    xdr = snap(tail_x[-1] + wf_t + gap_t)                   # right dummy COMP left edge
    xdr2 = snap(xdr + w_dum)
    bar_x1, bar_x2 = snap(xdl - 0.59), snap(xdr2 + 0.59)
    t_ring_x1, t_ring_x2 = snap(bar_x1 - 0.40), snap(bar_x2 + 0.40)

    tails = []
    for k in range(n_units):
        tails.append(fingers(g, tail_x[k], t_comp_y, wf_t, l_tail, nf_tail, "p", "h", implant=False))
    dl = fingers(g, xdl, t_comp_y, w_dum, l_tail, nf_tail, "p", "h", implant=False)
    dr = fingers(g, xdr, t_comp_y, w_dum, l_tail, nf_tail, "p", "h", implant=False)
    t0 = tails[0]
    # gate bars (vbp) across the row, heads with contacts at both ends
    for (ga, gb) in t0["gates"]:
        g.box("poly", bar_x1, ga, bar_x2, gb)
        for (hx1, hx2) in ((xdl - 0.61, xdl - 0.21), (xdr2 + 0.21, xdr2 + 0.61)):
            g.box("m1", hx1, ga + 0.22, hx2, gb - 0.22)
            cx = snap((hx1 + hx2) / 2 - R["co"] / 2)
            for yy in positions(ga + 0.22, gb - 0.22, R["co"], R["co_pitch"], 0.06):
                g.box("contact", cx, yy, cx + R["co"], yy + R["co"])
            g.vias(hx1, ga + 0.22, hx2, gb - 0.22, enc=0.07, enc_y=0.06, max_x=1, max_y=None)
    # vbp lines over the heads, vdd lines over the ring sides (Metal2, from the channel edge to the ring top)
    vbp_x = (snap(xdl - 0.41), snap(xdr2 + 0.41))
    vdd_x = (snap(t_ring_x1 - rw_tl / 2), snap(t_ring_x2 + rw_tl / 2))
    for x in vbp_x + vdd_x:
        g.box("m2", x - 0.19, 0, x + 0.19, t_well_top)
    # S strips: buses across the row (Metal1) to the ring sides; outer ones also bridged to the ring top / bottom
    for i, (c, kind) in enumerate(zip(t0["sd_c"], t0["kind"])):
        if kind == "s":
            g.box("m1", t_ring_x1, c - 0.19, t_ring_x2, c + 0.19)
            if i == 0:
                g.box("m1", t_ring_x1, t_ring_y1, t_ring_x2, c)
            if i == nf_tail:
                g.box("m1", t_ring_x1, c, t_ring_x2, t_ring_y2)
    # D strips of the real tails: extension to the s line, Via1 there
    for k, tl in enumerate(tails):
        xs = snap(xc[k] + x_s)
        for c, kind in zip(tl["sd_c"], tl["kind"]):
            if kind == "d":
                g.box("m1", tail_x[k] + wf_t - 0.1, c - 0.19, xs + 0.19, c + 0.19)
                g.via_at(xs, c, m1=False, m2=False)
    # D strips of the dummies: Metal2 jumper to the S strip above (all dummy terminals on vdd)
    for d, x1 in ((dl, xdl), (dr, xdr)):
        xm = snap(x1 + w_dum / 2)
        for i, (c, kind) in enumerate(zip(d["sd_c"], d["kind"])):
            if kind == "d":
                cs = d["sd_c"][i + 1] if i + 1 < len(d["sd_c"]) else d["sd_c"][i - 1]
                g.via_at(xm, c, m1=False, m2=False)
                g.via_at(xm, cs, m1=False, m2=False)
                g.box("m2", xm - 0.19, min(c, cs) - 0.19, xm + 0.19, max(c, cs) + 0.19)
    # implant, ring, well, ring to vdd lines
    g.box("pplus", t_ring_x1 + 0.20, t_ring_y1 + 0.20, t_ring_x2 - 0.20, t_ring_y2 - 0.20)
    tap_ring(g, t_ring_x1, t_ring_y1, t_ring_x2, t_ring_y2, "p", rows=tail_ring_rows, rows_lr=trl)
    for x in vdd_x:
        g.vias(x - 0.18, t_ring_y1, x + 0.18, t_ring_y2, enc=0.05, enc_y=0.0, max_x=1, max_y=None)

    # ---- tub row
    tub_y0 = snap(t_well_top + R["nw_sp"] - tub_well[1])   # COMP bottom of the tubs
    half_top = snap(tub_y0 + tub_well[3])
    tubs = []
    for k in range(n_units):
        x0 = snap(xc[k] - lx / 2)
        f = fingers(g, x0, tub_y0, wf_p, l_pair, nf_pair, "p", "v", implant=False)
        ga, gb = f["gates"][0][0], f["gates"][-1][1]
        ys1, ys2 = tub_y0 + wf_p + 0.30, tub_y0 + wf_p + 0.70
        for (a, b) in f["gates"]:
            g.box("poly", a, tub_y0 + wf_p, b, ys2)
        g.box("poly", ga, ys1, gb, ys2)
        xs_c = positions(ga, gb, R["co"], R["co_pitch"], R["co_enc"])
        for xx in xs_c:
            g.box("contact", xx, ys1 + 0.09, xx + R["co"], ys1 + 0.09 + R["co"])
        g.box("m1", xs_c[0] - 0.06, ys1, xs_c[-1] + R["co"] + 0.06, ys2)
        rin = (x0 + tub_ring_in[0], tub_y0 + tub_ring_in[1], x0 + tub_ring_in[2], tub_y0 + tub_ring_in[3])
        # sources to the ring sides (source = bulk)
        g.box("m1", rin[0], tub_y0, f["sd_c"][0] + 0.19, tub_y0 + wf_p)
        g.box("m1", f["sd_c"][-1] - 0.19, tub_y0, rin[2], tub_y0 + wf_p)
        g.box("pplus", rin[0] + 0.20, rin[1] + 0.20, rin[2] - 0.20, rin[3] - 0.20)
        tap_ring(g, *rin, "p")
        # drain: via at the top of the drain strip, Metal2 up to the half's top edge
        xd = f["sd_c"][1]
        yv = tub_y0 + wf_p - 0.06 - 0.13
        g.via_at(xd, yv, m1=False, m2=False)
        g.box("m2", xd - 0.19, yv - 0.19, xd + 0.19, half_top)
        # gate: via on the strap, Metal2 up
        xg = snap((f["gates"][0][0] + f["gates"][0][1]) / 2)
        yg = (ys1 + ys2) / 2
        g.via_at(xg, yg, m1=False, m2=False)
        g.box("m2", xg - 0.19, yg - 0.19, xg + 0.19, half_top)
        # s: via on the ring corner, Metal2 down to the channel edge (y = 0) through the tail row gap
        xs = snap(xc[k] + x_s)
        ysv = rin[1] - rw / 2
        g.via_at(xs, ysv, m1=False, m2=False)
        g.box("m2", xs - 0.19, 0, xs + 0.19, ysv + 0.19)
        tubs.append(dict(f=f, xd=xd, xg=xg, xs=xs))

    # ---- top cell: two halves, the lower one mirrored; Metal2 lines across the channel; substrate ring
    gt = Geo(ly, top)
    yh = r_gap / 2
    top.insert(kdb.DCellInstArray(half.cell_index(), kdb.DTrans(0, yh)))
    top.insert(kdb.DCellInstArray(half.cell_index(), kdb.DTrans(kdb.DTrans.M0, 0, -yh)))
    for x in vbp_x + vdd_x:
        gt.box("m2", x - 0.19, -yh, x + 0.19, yh)
    ytop = yh + half_top
    xmin = min(vdd_x[0] - 0.19, t_ring_x1 - rw_tl - ne, tub_well[0] + xc[0] - lx / 2)
    xmax = max(vdd_x[1] + 0.19, t_ring_x2 + rw_tl + ne, tub_well[2] + xc[-1] - lx / 2)
    edge = 1.0                                              # well edge to substrate ring
    sub = None
    if sub_ring:
        sub = tap_ring(gt, xmin - edge, -ytop - edge, xmax + edge, ytop + edge, "n", well=False)
        bx = (sub[0], sub[1], sub[2], sub[3])
    else:
        bx = (xmin, -ytop, xmax, ytop)
    # pin stubs: the g / d lines to the outer edge
    for k in range(n_units):
        for xx in (tubs[k]["xd"], tubs[k]["xg"]):
            gt.box("m2", xx - 0.19, ytop - 0.1, xx + 0.19, bx[3])
            gt.box("m2", xx - 0.19, bx[1], xx + 0.19, -ytop + 0.1)
    # dual gate over everything
    gt.box("dualgate", bx[0] - 0.5, bx[1] - 0.5, bx[2] + 0.5, bx[3] + 0.5)

    # ---- nets, labels, reference netlists
    pins = []

    def pin(lay, name, x, y):
        gt.label(lay + "_label", name, x, y)
        pins.append(dict(name=name, layer=lay, x=round(x, 3), y=round(y, 3)))

    devs = []
    for k, (u, flip) in enumerate(order):
        nm = names[u]
        a = dict(g=f"{nm}_gp", d=f"{nm}_y", s=f"{nm}_sa", dev="Ma", tail="Ta")
        b = dict(g=f"{nm}_gn", d=f"{nm}_x", s=f"{nm}_sb", dev="Mb", tail="Tb")
        up, dn = (a, b) if flip == 0 else (b, a)
        t = tubs[k]
        for side, nets, ysig in (("top", up, 1), ("bot", dn, -1)):
            pin("m2", nets["g"], t["xg"], ysig * (bx[3] - 0.2))
            pin("m2", nets["d"], t["xd"], ysig * (bx[3] - 0.2))
            pin("m2", nets["s"], t["xs"], ysig * (yh + 0.2))
            devs.append((f"{nets['dev']}_{nm}", nets["d"], nets["g"], nets["s"], nets["s"], w_pair, l_pair, nf_pair))
            devs.append((f"{nets['tail']}_{nm}", nets["s"], "vbp", "vdd", "vdd", w_tail, l_tail, nf_tail))
    for i, x in enumerate(vdd_x):
        pin("m2", "vdd", x, 0)
    for i, x in enumerate(vbp_x):
        pin("m2", "vbp", x, 0)
    if sub_ring:
        pin("m1", "vss", (sub[0] + sub[2]) / 2, sub[1] + R["ring_w"] / 2)
    for i in range(4):
        devs.append((f"TD{i}", "vdd", "vbp", "vdd", "vdd", w_dum * nf_tail, l_tail, nf_tail))

    port_names = []
    for p in pins:
        if p["name"] not in port_names:
            port_names.append(p["name"])
    bbox = top.dbbox()
    info = dict(cell=cell_name, n_units=n_units, order=order, names=names,
                params=dict(w_pair=w_pair, l_pair=l_pair, nf_pair=nf_pair, w_tail=w_tail, l_tail=l_tail,
                            nf_tail=nf_tail, w_dum=w_dum, r_gap=r_gap, sub_ring=sub_ring,
                            **({"tail_ring_rows": tail_ring_rows} if tail_ring_rows != 1 else {}),
                            **({"tail_ring_rows_lr": trl} if trl != tail_ring_rows else {})),
                pitch=pitch, bbox=[round(bbox.left, 3), round(bbox.bottom, 3), round(bbox.right, 3), round(bbox.top, 3)],
                size=[round(bbox.width(), 3), round(bbox.height(), 3)],
                channel=[round(min(vbp_x) + 0.19 + 0.28, 3), -yh, round(max(vbp_x) - 0.19 - 0.28, 3), yh],
                pins=pins, devices=devs,
                detail=[round(bbox.left, 3), round(yh - 1.0, 3), round(xc[0] + 2.0 * pitch, 3), round(bbox.top, 3)])
    return ly, top, info, port_names


def stack_order(n):
    """Columns of unit_stack: [(unit, device) of the upper half, (unit, device) of the lower half] per column.
    Pair i = units (2i, 2i+1) on the mirror columns (h-1-i, h+i), pair 0 innermost; unit 2i has a and b in the upper
    half, unit 2i+1 in the lower half with a and b swapped (cross-coupled quad, centroid at the array centre)."""
    assert n % 2 == 0
    h = n // 2
    cols = [None] * n
    for i in range(h):
        c1, c2 = h - 1 - i, h + i
        u, v = 2 * i, 2 * i + 1
        cols[c1] = [(u, "a"), (v, "b")]
        cols[c2] = [(u, "b"), (v, "a")]
    return cols


def _tub(ly, name, w_pair, l_pair, nf_pair):
    """One input tub (pfet, own n-well, n+ ring = source), column centre at x = 0, COMP bottom at y = 0; Metal2
    lines from the gate strap, the drain and the source (over the ring's right side) up to y_pin = well top + 0.6.
    Returns the cell and the x of the g, d, s lines and the y of the source via."""
    c = ly.create_cell(name)
    g = Geo(ly, c)
    wf = w_pair / nf_pair
    lx = 2 * R["sd_end"] + nf_pair * l_pair + (nf_pair - 1) * R["sd_mid"]
    rg, rw = R["ring_gap"], R["ring_w"]
    x0 = snap(-lx / 2)
    f = fingers(g, x0, 0.0, wf, l_pair, nf_pair, "p", "v", implant=False)
    ga, gb = f["gates"][0][0], f["gates"][-1][1]
    ys1, ys2 = wf + 0.30, wf + 0.70
    for (a, b) in f["gates"]:
        g.box("poly", a, wf, b, ys2)
    g.box("poly", ga, ys1, gb, ys2)
    xs_c = positions(ga, gb, R["co"], R["co_pitch"], R["co_enc"])
    for xx in xs_c:
        g.box("contact", xx, ys1 + 0.09, xx + R["co"], ys1 + 0.09 + R["co"])
    g.box("m1", xs_c[0] - 0.06, ys1, xs_c[-1] + R["co"] + 0.06, ys2)
    rin = (x0 - rg, -R["endcap"] - R["poly_comp"], x0 + lx + rg, wf + 0.70 + R["poly_comp"])
    g.box("m1", rin[0], 0.0, f["sd_c"][0] + 0.19, wf)
    g.box("m1", f["sd_c"][-1] - 0.19, 0.0, rin[2], wf)
    g.box("pplus", rin[0] + 0.20, rin[1] + 0.20, rin[2] - 0.20, rin[3] - 0.20)
    tap_ring(g, *rin, "p")
    y_pin = snap(rin[3] + rw + R["nw_enc_n"] + 0.60)
    xd = f["sd_c"][1]
    yv = wf - 0.19
    g.via_at(xd, yv, m1=False, m2=False)
    g.box("m2", xd - 0.19, yv - 0.19, xd + 0.19, y_pin)
    xg = snap((f["gates"][0][0] + f["gates"][0][1]) / 2)
    yg = (ys1 + ys2) / 2
    g.via_at(xg, yg, m1=False, m2=False)
    g.box("m2", xg - 0.19, yg - 0.19, xg + 0.19, y_pin)
    xs = snap(rin[2] + rw / 2)
    ysv = rin[1] - rw / 2
    g.via_at(xs, ysv, m1=False, m2=False)
    g.box("m2", xs - 0.19, ysv - 0.19, xs + 0.19, y_pin)
    ne = R["nw_enc_n"]
    well = (rin[0] - rw - ne, rin[1] - rw - ne, rin[2] + rw + ne, rin[3] + rw + ne)
    return c, dict(xg=xg, xd=xd, xs=xs, ysv=ysv, well=well, lx=lx)


def unit_stack(n_units=4, w_pair=20.0, l_pair=1.0, nf_pair=2, w_tail=20.0, l_tail=4.0, nf_tail=4, w_dum=1.0,
               order=None, names=None, cell_name=None):
    """Compact variant of unit_array (no resistor channel inside): per column an upper tub, a tail stack of
    2 x nf_tail horizontal fingers in one n-well for the whole row (lower tail = fingers 1..nf_tail, upper tail = the
    rest, sharing the middle source strip), and a mirrored lower tub. Every tub's gate, drain and source pins are
    on its outer edge (upper tubs: top edge; lower tubs: bottom edge); vdd and vbp lines at both row ends reach both
    edges. A unit's a and b devices are in the same half on mirror columns (stack_order), so its sa and sb pins are
    on the same edge, as the one-sided resistor arrays of l1-passives need them.
    """
    order = order or stack_order(n_units)
    names = names or [f"u{i}" for i in range(n_units)]
    cell_name = cell_name or f"pmos_unit_stack{n_units}"
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    wf_t = w_tail / nf_tail
    nf = 2 * nf_tail
    lx = 2 * R["sd_end"] + nf_pair * l_pair + (nf_pair - 1) * R["sd_mid"]
    rg, rw, ne = R["ring_gap"], R["ring_w"], R["nw_enc_n"]
    tub_well_w = lx + 2 * (rg + rw + ne)
    pitch = snap(tub_well_w + R["nw_sp"])
    x_s = snap(lx / 2 + rg + rw / 2)
    m = snap((pitch - 0.38 - wf_t) / 2)
    if m < 0.60:
        raise ValueError(f"tail finger {wf_t} um too wide for column pitch {pitch} um")
    # tail stack: y = 0 at the bottom of its n-well
    lu = 2 * R["sd_end"] + nf * l_tail + (nf - 1) * R["sd_mid"]
    ry1 = ne + rw
    cy = ry1 + rg
    ry2 = cy + lu + rg
    well_top = ry2 + rw + ne
    xc = [pitch * k + pitch / 2 for k in range(n_units)]
    tail_x = [snap(c + x_s - pitch + 0.19 + m) for c in xc]
    gap_t = snap(pitch - wf_t)
    xdl = snap(tail_x[0] - gap_t - w_dum)
    xdr = snap(tail_x[-1] + wf_t + gap_t)
    xdr2 = snap(xdr + w_dum)
    bar1, bar2 = snap(xdl - 0.59), snap(xdr2 + 0.59)
    rx1, rx2 = snap(bar1 - 0.40), snap(bar2 + 0.40)
    tails = [fingers(g, tail_x[k], cy, wf_t, l_tail, nf, "p", "h", implant=False) for k in range(n_units)]
    dl = fingers(g, xdl, cy, w_dum, l_tail, nf, "p", "h", implant=False)
    dr = fingers(g, xdr, cy, w_dum, l_tail, nf, "p", "h", implant=False)
    t0 = tails[0]
    for (ga, gb) in t0["gates"]:
        g.box("poly", bar1, ga, bar2, gb)
        for (h1, h2) in ((xdl - 0.61, xdl - 0.21), (xdr2 + 0.21, xdr2 + 0.61)):
            g.box("m1", h1, ga + 0.22, h2, gb - 0.22)
            cx = snap((h1 + h2) / 2 - R["co"] / 2)
            for yy in positions(ga + 0.22, gb - 0.22, R["co"], R["co_pitch"], 0.06):
                g.box("contact", cx, yy, cx + R["co"], yy + R["co"])
            g.vias(h1, ga + 0.22, h2, gb - 0.22, enc=0.07, enc_y=0.06, max_x=1, max_y=None)
    for i, (c, kind) in enumerate(zip(t0["sd_c"], t0["kind"])):
        if kind == "s":
            g.box("m1", rx1, c - 0.19, rx2, c + 0.19)
            if i == 0:
                g.box("m1", rx1, ry1, rx2, c)
            if i == nf:
                g.box("m1", rx1, c, rx2, ry2)
    g.box("pplus", rx1 + 0.20, ry1 + 0.20, rx2 - 0.20, ry2 - 0.20)
    tap_ring(g, rx1, ry1, rx2, ry2, "p")
    vbp_x = (snap(xdl - 0.41), snap(xdr2 + 0.41))
    vdd_x = (snap(rx1 - rw / 2), snap(rx2 + rw / 2))
    for x in vdd_x:
        g.vias(x - 0.18, ry1, x + 0.18, ry2, enc=0.05, enc_y=0.0, max_x=1, max_y=None)
    for d, x1 in ((dl, xdl), (dr, xdr)):
        xm = snap(x1 + w_dum / 2)
        for i, (c, kind) in enumerate(zip(d["sd_c"], d["kind"])):
            if kind == "d":
                cs = d["sd_c"][i + 1]
                g.via_at(xm, c, m1=False, m2=False)
                g.via_at(xm, cs, m1=False, m2=False)
                g.box("m2", xm - 0.19, min(c, cs) - 0.19, xm + 0.19, max(c, cs) + 0.19)
    # tubs: upper (normal) and lower (mirrored), Metal2 lines to the outer edges
    tub_cell, tb = _tub(ly, cell_name + "_tub", w_pair, l_pair, nf_pair)
    y0_up = snap(well_top + R["nw_sp"] - tb["well"][1])          # COMP bottom of the upper tubs
    y_edge_up = snap(y0_up + tb["well"][3] + 0.60)
    y0_dn = snap(-R["nw_sp"] + tb["well"][1])                     # mirrored: COMP bottom maps to y0_dn
    y_edge_dn = snap(y0_dn - tb["well"][3] - 0.60)
    pins, devs = [], []

    def pin(lay, name, x, y):
        g.label(lay + "_label", name, x, y)
        pins.append(dict(name=name, layer=lay, x=round(x, 3), y=round(y, 3)))

    half_lo = list(range(1, nf_tail * 2, 2))                    # D strip indices of the stack
    d_lo = [i for i in half_lo if i < nf_tail]                   # lower tail
    d_hi = [i for i in half_lo if i > nf_tail]                   # upper tail
    for k in range(n_units):
        top.insert(kdb.DCellInstArray(tub_cell.cell_index(), kdb.DTrans(xc[k], y0_up)))
        top.insert(kdb.DCellInstArray(tub_cell.cell_index(), kdb.DTrans(kdb.DTrans.M0, xc[k], y0_dn)))
        xs = snap(xc[k] + x_s)
        tl = tails[k]
        sd = tl["sd_c"]
        for idxs, sgn in ((d_hi, 1), (d_lo, -1)):
            for i in idxs:
                c = sd[i]
                g.box("m1", tail_x[k] + wf_t - 0.1, c - 0.19, xs + 0.19, c + 0.19)
                g.via_at(xs, c, m1=False, m2=False)
        # s lines in the tail gap: upper from the highest upper-tail drain to the upper tub's source via, lower alike
        ys_up = y0_up + tb["ysv"]
        ys_dn = y0_dn - tb["ysv"]
        g.box("m2", xs - 0.19, sd[d_hi[0]] - 0.19, xs + 0.19, ys_up + 0.19)
        g.box("m2", xs - 0.19, ys_dn - 0.19, xs + 0.19, sd[d_lo[-1]] + 0.19)
        (uu, du), (ul, dl_) = order[k]
        for (u, dev), yy, sgn in (((uu, du), y_edge_up, 1), ((ul, dl_), y_edge_dn, -1)):
            nm = names[u]
            gn, dn, sn = (f"{nm}_gp", f"{nm}_y", f"{nm}_sa") if dev == "a" else (f"{nm}_gn", f"{nm}_x", f"{nm}_sb")
            pin("m2", gn, xc[k] + tb["xg"], yy - sgn * 0.2)
            pin("m2", dn, xc[k] + tb["xd"], yy - sgn * 0.2)
            pin("m2", sn, xs, yy - sgn * 0.2)
            devs.append((f"M{dev}_{nm}", dn, gn, sn, sn, w_pair, l_pair, nf_pair))
            devs.append((f"T{dev}_{nm}", sn, "vbp", "vdd", "vdd", w_tail, l_tail, nf_tail))
    for x in vbp_x + vdd_x:
        g.box("m2", x - 0.19, y_edge_dn, x + 0.19, y_edge_up)
    pin("m2", "vdd", vdd_x[0], y_edge_up - 0.2)
    pin("m2", "vbp", vbp_x[0], y_edge_up - 0.2)
    for i in range(2):
        devs.append((f"TD{i}", "vdd", "vbp", "vdd", "vdd", w_dum * nf, l_tail, nf))
    bb0 = top.dbbox()
    g.box("dualgate", bb0.left - 0.5, y_edge_dn, bb0.right + 0.5, y_edge_up)
    ports = list(dict.fromkeys(p["name"] for p in pins))
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="unit_stack", n_units=n_units, order=order, names=names,
                params=dict(w_pair=w_pair, l_pair=l_pair, nf_pair=nf_pair, w_tail=w_tail, l_tail=l_tail,
                            nf_tail=nf_tail, w_dum=w_dum),
                pitch=pitch, bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(well_top - 3.0, 3), round(xc[0] + 2.0 * pitch, 3), round(bb.top, 3)])
    return ly, top, info, ports


def write_netlists(info, ports, path_base):
    cell = info["cell"]
    with open(path_base + ".cdl", "w") as f:       # KLayout LVS reference: M elements, W total, nf
        f.write(f"* {cell}: reference netlist written by scripts/primitives/pmos_arrays.py\n")
        f.write(f".subckt {cell} {' '.join(ports)}\n")
        for (n, d, gg, s, b, w, l, nf) in info["devices"]:
            f.write(f"M{n} {d} {gg} {s} {b} pfet_06v0 W={w:g}u L={l:g}u nf={nf}\n")
        f.write(".ends\n")
    with open(path_base + ".spice", "w") as f:     # netgen reference: X elements, as xschem writes them
        f.write(f"* {cell}: reference netlist written by scripts/primitives/pmos_arrays.py\n")
        f.write(f".subckt {cell} {' '.join(ports)}\n")
        for (n, d, gg, s, b, w, l, nf) in info["devices"]:
            f.write(f"X{n} {d} {gg} {s} {b} pfet_06v0 W={w:g}u L={l:g}u nf={nf}\n")
        f.write(".ends\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("primitive", choices=["unit_array"])
    ap.add_argument("--units", type=int, default=6)
    ap.add_argument("--w_pair", type=float, default=20.0)
    ap.add_argument("--l_pair", type=float, default=1.0)
    ap.add_argument("--w_tail", type=float, default=20.0)
    ap.add_argument("--l_tail", type=float, default=4.0)
    ap.add_argument("--nf_tail", type=int, default=4)
    ap.add_argument("--r_gap", type=float, default=46.5)
    ap.add_argument("--no_sub_ring", action="store_true")
    ap.add_argument("--cell", default=None)
    ap.add_argument("--outdir", default=".")
    a = ap.parse_args(argv)
    ly, top, info, ports = unit_array(n_units=a.units, w_pair=a.w_pair, l_pair=a.l_pair, w_tail=a.w_tail,
                                      l_tail=a.l_tail, nf_tail=a.nf_tail, r_gap=a.r_gap,
                                      sub_ring=not a.no_sub_ring, cell_name=a.cell)
    os.makedirs(a.outdir, exist_ok=True)
    base = os.path.join(a.outdir, info["cell"])
    ly.write(base + ".gds")
    write_netlists(info, ports, base)
    with open(base + ".json", "w") as f:
        json.dump(info, f, indent=1)
    print(f"{info['cell']}: {info['size'][0]} x {info['size'][1]} um, pitch {info['pitch']} um -> {base}.gds")


if __name__ == "__main__":
    main()
