#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Fit check of the input pad's primitives against the free device zone of the gutted pad (session l2-input-pad).

Reads the outline (bounding box) of every primitive GDS the input pad needs, as built on `migration`, and the free
rectangles of `macros/gf180_cm_io/docs/free_zone_asig_in.json` (default pad) and
`macros/gf180_cm_io/docs/variants/cdm_right/free_zone_asig_in.json` (resistor-and-diode block moved right).
Prints, per primitive, its size and which free rectangles can hold it alone (either orientation), and the sums.
Run from the repository root:  python3 macros/gf180mcu_IOPadSingle2Diff/scripts/layout/fit_check.py
"""
import json
import klayout.db as db

P = "macros/l1_pmos_primitives/layout/"
N = "macros/nmos_primitives/layout/gds/"
R = "macros/passives/layout/gds/"

# (primitive, gds, devices of the input pad it holds, block)
PRIMS = [
    ("pmos_unit_array6", P + "pmos_unit_array6.gds", "6 units: Ma Mb Ta Tb (A1 A2 F1 F2 M1 M2), channel holds deg_r6", "core"),
    ("deg_r6", R + "deg_r6.gds", "6 x 150 kOhm unit resistors (inside the array6 channel: not added)", "core-in-channel"),
    ("nsink_s2d_pad", N + "nsink_s2d_pad.gds", "SX SY SXC SYC BN (17 fingers 6/6)", "core"),
    ("ncasc_s2d_pad", N + "ncasc_s2d_pad.gds", "CX CY CXC CYC", "core"),
    ("pmos_s2d_loads", P + "pmos_s2d_loads.gds", "LP LN D", "core"),
    ("pmos_s2d_load_cascodes", P + "pmos_s2d_load_cascodes.gds", "LPC LNC DC", "core"),
    ("capl_pair", R + "capl_pair.gds", "CLP CLN (10 x 10)", "core"),
    ("pmos_s2d_pd_switches", P + "pmos_s2d_pd_switches.gds", "TPP TNP", "core"),
    ("nsw_s2d_pad", N + "nsw_s2d_pad.gds", "TGN TDN TPN TNN BNC", "core+tree"),
    ("nmirror_tree_s2d_pad", N + "nmirror_tree_s2d_pad.gds", "NI NBP NBPC", "tree"),
    ("pmos_s2d_bias_tails", P + "pmos_s2d_bias_tails.gds", "BP PBN PBNC", "tree"),
    ("rtie_pair", R + "rtie_pair.gds", "RN RP (clamp gate ties)", "pad"),
]
NOT_DRAWN = [("BPC", "pfet_06v0 2/6", 60.0), ("s2d_en: IN 2/1, IP 1/50 (pfet), KP 1/50", "3 devices", 250.0)]


def outline(path):
    ly = db.Layout()
    ly.read(path)
    top = ly.top_cells()[0]
    b = top.dbbox()
    return b.width(), b.height()


def fits(w, h, rects):
    out = []
    for i, (x0, y0, x1, y1) in enumerate(rects):
        rw, rh = x1 - x0, y1 - y0
        if (w <= rw and h <= rh) or (h <= rw and w <= rh):
            out.append(i)
    return out


def main():
    zones = {}
    for name, f in (("default", "macros/gf180_cm_io/docs/free_zone_asig_in.json"),
                    ("cdm_right", "macros/gf180_cm_io/docs/variants/cdm_right/free_zone_asig_in.json")):
        zones[name] = json.load(open(f))["free_rects"]["device (COMP/Poly2)"]
    for name, rects in zones.items():
        print(f"free device zone, {name}:")
        tot = 0.0
        for i, (x0, y0, x1, y1) in enumerate(rects):
            a = (x1 - x0) * (y1 - y0)
            tot += a
            print(f"  R{i}: x {x0:6.2f}-{x1:6.2f} y {y0:6.2f}-{y1:6.2f}  {x1-x0:6.2f} x {y1-y0:6.2f} = {a:7.0f} um2")
        print(f"  total {tot:7.0f} um2")
    print()
    print(f"{'primitive':24s} {'w x h um':>16s} {'area':>7s}  {'fits alone in (default)':>24s} {'(cdm_right)':>12s}  holds")
    sums = {}
    for prim, path, holds, block in PRIMS:
        w, h = outline(path)
        a = w * h
        fd = fits(w, h, zones["default"])
        fc = fits(w, h, zones["cdm_right"])
        print(f"{prim:24s} {w:7.2f} x {h:6.2f} {a:7.0f}  {','.join('R%d' % i for i in fd) or 'none':>24s} "
              f"{','.join('R%d' % i for i in fc) or 'none':>12s}  {holds}")
        sums[block] = sums.get(block, 0.0) + a
    for what, dev, a in NOT_DRAWN:
        print(f"{'(not drawn) ' + what:60s} estimate {a:5.0f} um2  {dev}")
        sums["not drawn"] = sums.get("not drawn", 0.0) + a
    print()
    for k, v in sums.items():
        print(f"sum {k:16s} {v:7.0f} um2")
    need = sum(v for k, v in sums.items() if k != "core-in-channel")
    print(f"sum of outlines (deg_r6 counted inside the array6 channel): {need:7.0f} um2")
    for name, rects in zones.items():
        free = sum((x1 - x0) * (y1 - y0) for x0, y0, x1, y1 in rects)
        print(f"  against {name:9s} free {free:6.0f} um2: short by {need - free:6.0f} um2 ({100 * (need - free) / free:.0f} % of free)")


if __name__ == "__main__":
    main()
