# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""PMOS matching primitives of the gf180mcuD migration (session l1-pmos-arrays), on mos_array.py.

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
from mos_array import Geo, R, fingers, kdb, new_layout, positions, snap, tap_ring  # noqa: E402


def default_order(n):
    """Columns from left to right as (unit, flip). Pairs (2i, 2i+1) on mirror columns, pair 0 innermost."""
    assert n % 2 == 0, "unit_array needs an even number of units"
    half = n // 2
    left = [(2 * i, 0) for i in reversed(range(half))]          # pair i: unit 2i left of centre, flip 0
    right = [(2 * i + 1, 1) for i in range(half)]                 # unit 2i+1 mirrored, flip 1
    return left + right


def unit_array(n_units=6, w_pair=20.0, l_pair=1.0, nf_pair=2, w_tail=20.0, l_tail=4.0, nf_tail=4, w_dum=1.0,
               r_gap=44.0, sub_ring=True, order=None, names=None, cell_name=None):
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
    t_ring_y1 = ne + rw                                    # ring inner bottom
    t_comp_y = t_ring_y1 + rg
    t_ring_y2 = t_comp_y + lu_t + rg                       # ring inner top
    t_well_top = t_ring_y2 + rw + ne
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
    vdd_x = (snap(t_ring_x1 - rw / 2), snap(t_ring_x2 + rw / 2))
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
    tap_ring(g, t_ring_x1, t_ring_y1, t_ring_x2, t_ring_y2, "p")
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
    xmin = min(vdd_x[0] - 0.19, t_ring_x1 - rw - ne, tub_well[0] + xc[0] - lx / 2)
    xmax = max(vdd_x[1] + 0.19, t_ring_x2 + rw + ne, tub_well[2] + xc[-1] - lx / 2)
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
                            nf_tail=nf_tail, w_dum=w_dum, r_gap=r_gap, sub_ring=sub_ring),
                pitch=pitch, bbox=[round(bbox.left, 3), round(bbox.bottom, 3), round(bbox.right, 3), round(bbox.top, 3)],
                size=[round(bbox.width(), 3), round(bbox.height(), 3)],
                channel=[round(min(vbp_x) + 0.19 + 0.28, 3), -yh, round(max(vbp_x) - 0.19 - 0.28, 3), yh],
                pins=pins, devices=devs,
                detail=[round(bbox.left, 3), round(yh - 1.0, 3), round(xc[0] + 2.0 * pitch, 3), round(bbox.top, 3)])
    return ly, top, info, port_names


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
    ap.add_argument("--r_gap", type=float, default=44.0)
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
