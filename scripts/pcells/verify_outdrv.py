#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Checks of the output block PCell esd_outdrv.
  identity : without replicas, XOR against the PDK cell (must be empty)
  replica  : for a list of variants, by extracted connectivity: every replica drain is off the pad net; with the
             diode option both gates of the leg are on the drain's net; every other leg still has its drain on the
             pad net and its two gates on nets of their own; XOR against the PDK cell touches only Via1, Metal1
             and the Metal1 labels
Writes all variants into one GDS (top cell outdrv_variants) for DRC.
usage: verify_outdrv.py <pdk gds> <out.gds>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import klayout.db as kdb
import esd_pcells
from esd_cells import OUTDRV
from esd_klayout import regions, xor_counts
from outdrv_nets import analyse

VARIANTS = [("24T", "", "", True), ("16T", "", "", True), ("24T", "1", "2", True), ("24T", "0,3", "0,5", True),
            ("24T", "1", "2", False), ("16T", "2", "3", True), ("16T", "1", "1,4", False)]


def main():
    src = kdb.Layout(); src.read(sys.argv[1]); esd_pcells.load()
    ly = kdb.Layout(); ly.dbu = src.dbu; top = ly.create_cell("outdrv_variants"); x = 0; ok = True
    for tmpl, nr, pr, diode in VARIANTS:
        c = ly.create_cell("esd_outdrv", esd_pcells.LIBRARY, {"template": tmpl, "n_replica": nr, "p_replica": pr, "diode": diode})
        c = ly.cell(ly.convert_cell_to_static(c.cell_index()))
        c.name = f"outdrv_{tmpl}_n{nr.replace(',', '_') or 'x'}_p{pr.replace(',', '_') or 'x'}_{'diode' if diode else 'open'}"
        xr = xor_counts(regions(ly, c), regions(src, src.cell(OUTDRV[tmpl])))
        legs, groups = analyse(ly, c)
        nrep = {int(v) for v in nr.split(",") if v}; prep = {int(v) for v in pr.split(",") if v}
        idx = {"N": 0, "P": 0}; pad = None; res = []
        for l in legs:                                   # the pad net: the drain net of the legs that are not replicas
            k = idx[l["kind"]]; idx[l["kind"]] += 1; l["k"] = k
            l["rep"] = k in (nrep if l["kind"] == "N" else prep)
            if not l["rep"]:
                pad = l["drain_net"] if pad is None else pad
                res.append(l["drain_net"] == pad)
        for l in legs:
            g0, g1 = l["gate_nets"]
            if l["rep"]:
                res.append(l["drain_net"] != pad)
                res.append((g0 == l["drain_net"] and g1 == l["drain_net"]) if diode else (g0 != l["drain_net"] and g1 != l["drain_net"] and g0 != g1))
            else:
                res.append(g0 != g1 and groups[g0] == 1 and groups[g1] == 1 and g0 != pad and g1 != pad)
        layers_ok = set(xr) <= ({"35/0", "34/0", "34/10"} if (nrep or prep) else set())
        good = all(res) and layers_ok; ok &= good
        print(f"{c.name}: connectivity {'ok' if all(res) else 'WRONG'} ({len(res)} checks); XOR against the PDK cell on layers {sorted(xr) or 'none'}"
              f" {'ok' if layers_ok else 'UNEXPECTED'}; Via1 removed {xr.get('35/0', (0, 0))[0]}")
        b = c.bbox(); top.insert(kdb.CellInstArray(c.cell_index(), kdb.Trans(x - b.left, -b.bottom))); x += b.width() + 20000
    ly.write(sys.argv[2]); print("all ok" if ok else "FAILURES", "->", sys.argv[2])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
