#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Second example: an nfet_06v0 pair (A B B A, split sources, dummies) in a p+ substrate ring.

Shows the NMOS side of gf180prim (mos_row "n", ptap ring) and serves as its regression test.

    python3 scripts/primitives/cells/nmos_pair.py --out <dir> [--w 20 --l 1 --nf 2] [--check]

Pins: G1 G2 (Metal2, left), D1 D2 (Metal2, right), S1 S2 (Metal2 straps), SUB (p+ ring, Metal1); the dummies'
gates and outer columns are on SUB (off).
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from gf180prim import tech, route, mos, guard, checks  # noqa: E402
from gf180prim.geom import Box, Builder  # noqa: E402
from gf180prim.netlist import Netlist  # noqa: E402

R = tech.R


def build(name="g1_nmos_pair", w=20.0, l=1.0, nf=2):
    b = Builder(name)
    wf = tech.snap(w / nf)
    fingers = mos.abba_pair(nf=nf, bulk="SUB")
    row = mos.mos_row(b, "n", fingers, w=wf, l=l)
    straps = mos.route_columns(b, row, nets=["SUB", "D1", "D2", "S1", "S2"], side="bottom")
    gstraps = mos.route_gates(b, row, nets=["SUB", "G1", "G2"])
    inner = Box.around(row.extent, *[s[1] for s in straps.values()], *[s[1] for s in gstraps.values()])
    ring = guard.ring(b, inner, kind="ptap", width=0.60, space=0.80)
    west = ring["sides"]["w"]
    vh = R["via_w"] / 2 + R["m_enc_via"]
    for st in (straps["SUB"], gstraps["SUB"]):
        y = st[0]
        route.strap(b, "m2", west.cx, y, st[1].x1, y, w=st[1].h)
        route.via_stack(b, Box(west.cx - vh, y - vh, west.cx + vh, y + vh), "m1", "m2")
    o = ring["outer"]
    xl, xr = o.x1 - 0.5, o.x2 + 0.5
    for net in ("G1", "G2"):
        y, sb = gstraps[net]
        route.strap(b, "m2", xl, y, sb.x1, y, w=sb.h)
        b.label("m2_label", xl + 0.3, y, net)
    for net in ("D1", "D2", "S1", "S2"):
        y, sb = straps[net]
        route.strap(b, "m2", sb.x2, y, xr, y, w=sb.h)
        b.label("m2_label", xr - 0.3, y, net)
    b.label("m1_label", ring["sides"]["s"].cx, ring["sides"]["s"].cy, "SUB")
    dg = o.grow(R["dg_enc_comp"] + 0.06)
    b.box("dualgate", dg)
    b.box("pr_bndry", Box(xl, dg.y1, xr, dg.y2))
    n = Netlist(name, ["G1", "G2", "D1", "D2", "S1", "S2", "SUB"])
    n.mos("1", "D1", "G1", "S1", "SUB", "nfet_06v0", w=wf * nf, l=l, nf=nf)
    n.mos("2", "D2", "G2", "S2", "SUB", "nfet_06v0", w=wf * nf, l=l, nf=nf)
    for k, f in enumerate([f for f in fingers if f.dummy]):
        n.mos(f"D{k + 1}", f.left, "SUB", f.right, "SUB", "nfet_06v0", w=wf, l=l, nf=1)
    return b, n, Box(xl, dg.y1, xr, dg.y2)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--name", default="g1_nmos_pair")
    ap.add_argument("--w", type=float, default=20.0)
    ap.add_argument("--l", type=float, default=1.0)
    ap.add_argument("--nf", type=int, default=2)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--only")
    a = ap.parse_args(argv)
    b, n, ol = build(a.name, a.w, a.l, a.nf)
    os.makedirs(os.path.join(a.out, "layout"), exist_ok=True)
    os.makedirs(os.path.join(a.out, "netlist", "schematic"), exist_ok=True)
    gds = b.write(os.path.join(a.out, "layout", f"{a.name}.gds"))
    cdl = os.path.join(a.out, "netlist", "schematic", f"{a.name}_klayout.cdl")
    spice = os.path.join(a.out, "netlist", "schematic", f"{a.name}_magic.spice")
    n.write(cdl, spice)
    print(f"wrote {gds}: outline {ol.w:.2f} x {ol.h:.2f} um")
    if a.check:
        r = checks.run_all(gds, a.name, cdl, spice, os.path.join(a.out, "verification"),
                           a.only.split(",") if a.only else None)
        print(r["summary"])
        return 0 if r["pass"] else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
