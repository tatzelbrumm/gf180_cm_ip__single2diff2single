#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""First cell of the KLayout flow: a pfet_06v0 pair with split sources and a ppolyf_u_1k resistor between them.

This is the shape of the shared unit cell (IHP unit_r2; common rules "Migrate, do not reinvent"): PMOS pair
M1 (G1, D1, S1) and M2 (G2, D2, S2), sources split, resistor RS between S1 and S2, well B. Provisional sizes:
W 20 um total per device in 2 fingers, L 1 um, RS = 150 kOhm in 4 segments of W 1 um x L 37.5 um.

Layout: one row, common centroid  DUM | A | DUM | B B | DUM | A | DUM  (dummies on B, off), inside an n-well
with an n+ tap ring; the resistor string below it in the substrate; a p+ substrate ring around everything;
Dualgate over all of it (6 V devices; the resistor then extracts as ppolyf_u_1k_6p0). Metal1 and Metal2 only.
Pins (labels on 34/10 and 36/10): G1 G2 on the left (Metal2), D1 D2 on the right (Metal2), S1 S2 on their straps,
B on the n+ ring, SUB on the p+ ring (Metal1).

    python3 scripts/primitives/cells/pmos_pair_res.py --out macros/g1_pmos_pair_res            # generate
    python3 scripts/primitives/cells/pmos_pair_res.py --out <dir> --check                       # and check
    python3 scripts/primitives/cells/pmos_pair_res.py --out <dir> --defect short --name <cell>  # wrong layout

--defect short: a Metal2 bridge between the D1 and D2 straps (LVS must fail). --defect gate: one finger of M1
gets its gate from the G2 strap (LVS must fail; DRC stays clean).
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from gf180prim import tech, route, mos, res, guard, checks  # noqa: E402
from gf180prim.geom import Box, Builder  # noqa: E402
from gf180prim.netlist import Netlist  # noqa: E402

R = tech.R


def build(name="g1_pmos_pair_res", w=20.0, l=1.0, nf=2, rseg=4, rlen=37.5, rw=1.0, rspace=1.0, defect=None):
    b = Builder(name)
    wf = tech.snap(w / nf)
    fingers = mos.abba_pair(nf=nf, bulk="B")
    if defect == "gate":   # the last finger of device M1 is wired to G2
        idx = max(i for i, f in enumerate(fingers) if f.device == "M1")
        fingers[idx] = mos.Finger("M1", "G2", fingers[idx].left, fingers[idx].right)

    # --- PMOS row and its straps -----------------------------------------------------------------
    row = mos.mos_row(b, "p", fingers, w=wf, l=l, x0=0.0, y0=0.0)
    bottom_order = ["B", "D1", "D2", "S1", "S2"]
    straps = mos.route_columns(b, row, nets=bottom_order, side="bottom")
    gstraps = mos.route_gates(b, row, nets=["B", "G1", "G2"])
    pmos_inner = Box.around(row.extent, *[s[1] for s in straps.values()], *[s[1] for s in gstraps.values()])

    # --- n-well with n+ tap ring (bulk B) ----------------------------------------------------------
    nring = guard.ring(b, pmos_inner, kind="ntap", width=0.60, space=0.80)
    # B straps (top and bottom) to the west side of the ring: extend on Metal2, via down to the ring's Metal1
    west = nring["sides"]["w"]
    vh = R["via_w"] / 2 + R["m_enc_via"]
    for st in (straps["B"], gstraps["B"]):
        y = st[0]
        route.strap(b, "m2", west.cx, y, st[1].x1, y, w=st[1].h)
        route.via_stack(b, Box(west.cx - vh, y - vh, west.cx + vh, y + vh), "m1", "m2")

    # --- resistor string below, in the substrate ---------------------------------------------------
    gap = 2.0                                               # n-well edge to RESISTOR layer (margin)
    rtop = nring["well"].y1 - gap - R["hres_res_enc"]
    nseg_h = rseg * rw + (rseg - 1) * rspace
    rx0 = tech.snap(row.comp.cx - rlen / 2)
    ry0 = tech.snap(rtop - nseg_h)
    segs, end_a, end_b = res.string(b, rx0, ry0, rseg, rlen, rw, space=rspace, hv=True)

    # S1 strap to end_a (first segment), S2 strap to end_b (last segment): Metal2 riser down, via onto the
    # head's Metal1. With an even segment count both ends are on the left: then the S1 riser runs 1.2 um further
    # out and a Metal1 tab joins it to its head, so the two risers never meet.
    same_side = abs(end_a.cx - end_b.cx) < 2.0
    for net, head in (("S1", end_a), ("S2", end_b)):
        y, sb = straps[net]
        x = head.cx
        if net == "S1" and same_side:
            out = -1.2 if head.cx < row.comp.cx else 1.2
            x = tech.snap(head.cx + out)
            b.box("m1", Box(min(x - vh, head.x1), head.cy - vh, max(x + vh, head.x2), head.cy + vh))
        route.strap(b, "m2", x, y, sb.cx, y, w=sb.h)       # extend the strap sideways to the riser's x
        route.strap(b, "m2", x, y, x, head.cy, w=0.44)
        route.via_stack(b, Box(x - vh, head.cy - vh, x + vh, head.cy + vh), "m1", "m2")

    # --- p+ substrate ring around all ------------------------------------------------------------
    # the ring must clear everything drawn so far, including the S1 riser tab beside the resistor heads
    # (first run: the tab landed on the ring's Metal1 and LVS reported S1 shorted to SUB)
    inner_all = Box.around(nring["extent"], *[s.outline for s in segs], b.bbox(["m1", "m2"]))
    pring = guard.ring(b, inner_all, kind="ptap", width=0.60, space=0.80)
    outer = pring["outer"]

    # --- pins ------------------------------------------------------------------------------------
    pin_x_left = outer.x1 - 0.5
    pin_x_right = outer.x2 + 0.5
    for net in ("G1", "G2"):
        y, sb = gstraps[net]
        bx = route.strap(b, "m2", pin_x_left, y, sb.x1, y, w=sb.h)
        b.label("m2_label", pin_x_left + 0.3, y, net)
    for net in ("D1", "D2"):
        y, sb = straps[net]
        route.strap(b, "m2", sb.x2, y, pin_x_right, y, w=sb.h)
        b.label("m2_label", pin_x_right - 0.3, y, net)
    for net in ("S1", "S2"):
        y, sb = straps[net]
        b.label("m2_label", sb.cx, y, net)
    nb = nring["sides"]["n"]
    b.label("m1_label", nb.cx, nb.cy, "B")
    pb = pring["sides"]["s"]
    b.label("m1_label", pb.cx, pb.cy, "SUB")

    if defect == "short":   # Metal2 bridge between the D1 and D2 straps, at the right end
        y1, s1 = straps["D1"]
        y2, s2 = straps["D2"]
        x = pin_x_right - 1.0
        route.strap(b, "m2", x, y1, x, y2, w=0.44)

    # --- well, dualgate, boundary ----------------------------------------------------------------
    dg = outer.grow(R["dg_enc_comp"] + 0.06)
    b.box("dualgate", dg)
    b.merge_layer("dualgate")
    b.merge_layer("nwell")
    b.box("pr_bndry", Box(pin_x_left, dg.y1, pin_x_right, dg.y2))

    # --- reference netlist (the intended circuit, also for the defect variants) -------------------
    n = Netlist(name, ["G1", "G2", "D1", "D2", "S1", "S2", "B", "SUB"])
    n.mos("1", "D1", "G1", "S1", "B", "pfet_06v0", w=wf * nf, l=l, nf=nf)
    n.mos("2", "D2", "G2", "S2", "B", "pfet_06v0", w=wf * nf, l=l, nf=nf)
    # dummies: off devices on B; DUM1/DUM4 between B and S1, DUM2/DUM3 between D1 and D2
    for k, f in enumerate([f for f in fingers if f.dummy]):
        n.mos(f"D{k + 1}", f.left, "B", f.right, "B", "pfet_06v0", w=wf, l=l, nf=1)
    nets = ["S1"] + [f"RS_{i}" for i in range(1, rseg)] + ["S2"]
    for i in range(rseg):
        n.res(f"S{i + 1}", nets[i], nets[i + 1], "SUB", "ppolyf_u_1k_6p0", w=rw, l=rlen)
    info = {"outline": Box(pin_x_left, dg.y1, pin_x_right, dg.y2), "rs_ohm": res.resistance(rlen, rw, rseg),
            "wf": wf, "fingers": [(f.device, f.gate, f.left, f.right) for f in fingers]}
    return b, n, info


def main(argv=None):
    ap = argparse.ArgumentParser(description="pfet_06v0 pair + ppolyf_u_1k resistor, with guard rings")
    ap.add_argument("--out", required=True, help="macro folder (template layout): layout/, netlist/schematic/")
    ap.add_argument("--name", default="g1_pmos_pair_res")
    ap.add_argument("--w", type=float, default=20.0, help="total W per device, um")
    ap.add_argument("--l", type=float, default=1.0)
    ap.add_argument("--nf", type=int, default=2)
    ap.add_argument("--rseg", type=int, default=4)
    ap.add_argument("--rlen", type=float, default=37.5)
    ap.add_argument("--rw", type=float, default=1.0)
    ap.add_argument("--defect", choices=["short", "gate"])
    ap.add_argument("--check", action="store_true", help="run checks.run_all afterwards")
    ap.add_argument("--only", help="checks to run, comma list (default all)")
    a = ap.parse_args(argv)
    b, n, info = build(a.name, a.w, a.l, a.nf, a.rseg, a.rlen, a.rw, defect=a.defect)
    lay = os.path.join(a.out, "layout")
    nsch = os.path.join(a.out, "netlist", "schematic")
    os.makedirs(lay, exist_ok=True)
    os.makedirs(nsch, exist_ok=True)
    gds = b.write(os.path.join(lay, f"{a.name}.gds"))
    cdl = os.path.join(nsch, f"{a.name}_klayout.cdl")
    spice = os.path.join(nsch, f"{a.name}_magic.spice")
    n.write(cdl, spice)
    o = info["outline"]
    print(f"wrote {gds}: outline {o.w:.2f} x {o.h:.2f} um, RS {info['rs_ohm'] / 1e3:.1f} kOhm, finger W {info['wf']} um")
    print(f"wrote {cdl}, {spice}")
    if a.check:
        r = checks.run_all(gds, a.name, cdl=cdl, spice=spice, workdir=os.path.join(a.out, "verification"),
                           only=a.only.split(",") if a.only else None)
        print(r["summary"])
        return 0 if r["pass"] else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
