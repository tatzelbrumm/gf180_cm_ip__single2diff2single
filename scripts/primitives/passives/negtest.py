# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Negative test of a generated primitive: change one device and check that both comparisons fail.

The changed device is the one nearest to the cell's centre:
  - resistors: its RES_MK (110/5) stripe marker is deleted (the stripe extracts as plain Poly2, the resistor is gone);
  - MOS capacitors: its gate is shortened by 2 um in L (c_length changes; Magic recognises the n-well varactor
    without MOS_CAP_MK, so deleting the marker is not a change both tools see);
  - PNP: its LVS_BJT (118/5) and DRC_BJT (127/5) markers are deleted (the device is gone; Magic accepts either).

  PYTHONPATH=scripts/primitives python3 -m passives.negtest <gds> <cell> <reference spice> <out dir>

Writes <out dir>/<cell>_neg.gds and the check outputs; prints a JSON line; exit 0 if both netgen and the KLayout LVS
fail (the test passes), 1 otherwise.
"""
import json
import os
import sys

import klayout.db as kdb

from . import checks

MARKERS = [(110, 5), (166, 5), (118, 5)]


def main(gds, cell, ref, out):
    os.makedirs(out, exist_ok=True)
    ly = kdb.Layout()
    ly.read(gds)
    top = ly.cell(cell)
    centre = top.bbox().center()
    removed = None
    for ld in MARKERS:
        li = ly.find_layer(*ld)
        if li is None:
            continue
        shapes = list(top.shapes(li).each())
        if not shapes:
            continue
        sh = min(shapes, key=lambda s: s.bbox().center().distance(centre))
        if ld == (166, 5):
            # capacitor: shorten its gate (Poly2 over this marker) by 1 um at both ends of L; the device's c_length
            # changes (netgen compares c_width / c_length, 1 %), so does its area for KLayout
            lp = ly.find_layer(30, 0)
            mb = sh.bbox()
            g = [q for q in top.shapes(lp).each() if q.bbox().overlaps(mb)][0]
            gb = g.bbox()
            d1 = int(round(1.0 / ly.dbu))
            top.shapes(lp).replace(g, kdb.Box(gb.left + d1, gb.bottom, gb.right - d1, gb.top))
            removed = {"change": "gate L shortened by 2 um", "gate_box_um": str(gb.to_dtype(ly.dbu))}
        else:
            removed = {"change": f"marker {ld[0]}/{ld[1]} deleted", "box_um": str(sh.bbox().to_dtype(ly.dbu))}
            top.shapes(li).erase(sh)
            if ld == (118, 5):
                # Magic takes a PNP from LVS_BJT or DRC_BJT (gf180mcuD-cifin.tech: "and BJTDEF,BJTDRC"): delete the
                # device's DRC_BJT (127/5) too
                l2 = ly.find_layer(127, 5)
                if l2 is not None:
                    q = min(top.shapes(l2).each(), key=lambda s: s.bbox().center().distance(centre))
                    top.shapes(l2).erase(q)
                    removed["change"] += " and its DRC_BJT 127/5"
        break
    neg = os.path.join(out, f"{cell}_neg.gds")
    ly.write(neg)
    wd = os.path.join(out, "chk")
    s = {}
    s.update(checks.magic_drc(neg, cell, os.makedirs(wd, exist_ok=True) or wd))
    ext = checks.magic_ext(neg, cell, wd)
    s.update(checks.netgen_lvs(ext, ref, cell, wd))
    s.update(checks.klayout_lvs(neg, cell, ref, wd))
    res = {"cell": cell, "removed": removed, "netgen": s.get("lvs_final"), "netgen_pass": s.get("lvs_pass"),
           "klayout_lvs": s.get("klayout_lvs_result"), "klayout_lvs_pass": s.get("klayout_lvs_pass")}
    res["negative_test_passed"] = bool(removed) and not res["netgen_pass"] and not res["klayout_lvs_pass"]
    with open(os.path.join(out, "negative.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res))
    return 0 if res["negative_test_passed"] else 1


if __name__ == "__main__":
    sys.exit(main(*[os.path.abspath(a) if i != 1 else a for i, a in enumerate(sys.argv[1:5])]))
