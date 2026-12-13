# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task R (owner, 8 Dec), P1 / P2: check two cells drawn to abut with open facing sides (gate bars, n-well, source
buses and ring continuing across the common edge). Places <east> on <west>'s east edge at the same y, flattens, and
runs KLayout DRC and LVS against the two reference netlists merged (shared nets by name); the latch-up check per well
is left to scripts/l2_slot/lu_check.py --per-well on the written GDS.

usage: python3 -I scripts/primitives/pair_check.py <west cell> <east cell> <outdir> [--ns] [--lib DIR]
  --ns   stack instead: the second cell on the first one's north edge (P9, shared ring sides N / S)
  --lib  library folder with layout/<cell>.gds and netlist/schematic/<cell>.cdl (default macros/l1_pmos_primitives)
"""
import os
import re
import sys

import klayout.db as kdb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l1_checks  # noqa: E402

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../macros/l1_pmos_primitives")


def main(west, east, out, ns=False, lib=LIB):
    os.makedirs(out, exist_ok=True)
    name = f"{west}__{east}"
    ly = kdb.Layout()
    ly.dbu = 0.001
    top = ly.create_cell(name)
    xw = 0.0
    for c in (west, east):
        src = kdb.Layout()
        src.read(os.path.join(lib, "layout", c + ".gds"))
        st = src.top_cell()
        ob = st.dbbox_per_layer(src.layer(0, 0))                  # the outline (PR_bndry)
        tc = ly.create_cell(c)
        tc.copy_tree(st)
        top.insert(kdb.DCellInstArray(tc.cell_index(), kdb.DTrans(0.0, xw) if ns else kdb.DTrans(xw, 0.0)))
        xw += ob.height() if ns else ob.width()
    top.flatten(True)
    # one PR_bndry box over the pair (the two outlines abut)
    pr = ly.layer(0, 0)
    bb = kdb.Region(top.shapes(pr)).bbox()
    top.shapes(pr).clear()
    top.shapes(pr).insert(bb)
    gds = os.path.join(out, name + ".gds")
    ly.write(gds)
    # merged reference: devices of both, ports = union
    devs, ports = [], []
    for c in (west, east):
        txt = open(os.path.join(lib, "netlist", "schematic", c + ".cdl")).read()
        m = re.search(r"^\.subckt\s+\S+\s+(.*)$", txt, re.M | re.I)
        for p_ in m.group(1).split():
            if p_ not in ports:
                ports.append(p_)
        devs += [f"{ln.split()[0]}_{c}{' ' + ' '.join(ln.split()[1:])}" for ln in txt.splitlines() if ln[:1] in "Mm"]
    cdl = os.path.join(out, name + ".cdl")
    with open(cdl, "w") as f:
        f.write(f".subckt {name} {' '.join(ports)}\n" + "\n".join(devs) + "\n.ends\n")
    n, per, _ = l1_checks.drc(gds, name, os.path.join(out, "drc"))
    ok, log = l1_checks.lvs(gds, name, cdl, os.path.join(out, "lvs"))
    print(f"{name}: {bb.width() * ly.dbu:.2f} x {bb.height() * ly.dbu:.2f} um; DRC {n} {per if n else ''}; "
          f"LVS {'match' if ok else 'MISMATCH'} ({log})", flush=True)
    return n == 0 and ok


if __name__ == "__main__":
    a = sys.argv[1:]
    lib = a[a.index("--lib") + 1] if "--lib" in a else LIB
    sys.exit(0 if main(a[0], a[1], a[2], "--ns" in a, lib) else 1)
