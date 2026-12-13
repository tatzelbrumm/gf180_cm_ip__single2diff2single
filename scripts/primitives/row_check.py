# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task R P9 (l2-slot request, 8 Dec): check a row of cells drawn to share ring sides, west to east, each one
optionally placed rotated by 180 degrees. Each cell is placed with its outline (PR_bndry) abutting the previous one,
bottoms aligned; the result is flattened and checked by KLayout DRC and LVS. Unlike pair_check.py, the nets of the
cells are kept apart (every label and every reference net gets the suffix _<index>), except the nets named with
--keep (the well / ring net, which the shared ring sides do join), so that equal net names in two cells (d0..d2 in
both cascode cells of bias_dist_pd) do not merge. The latch-up check per well is left to
scripts/l2_slot/lu_check.py --per-well on the written GDS.

usage: python3 -I scripts/primitives/row_check.py <outdir> <cell>[:R180] <cell>[:R180] ... [--keep vdd] [--lib DIR] [--ns]
  --ns   a column instead of a row: the cells stacked bottom to top, outlines abutting, left edges aligned
"""
import os
import re
import sys

import klayout.db as kdb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l1_checks  # noqa: E402

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../macros/l1_pmos_primitives")


def main(out, specs, keep=("vdd",), lib=LIB, name="row", ns=False):
    os.makedirs(out, exist_ok=True)
    ly = kdb.Layout()
    ly.dbu = 0.001
    top = ly.create_cell(name)
    xw = 0.0
    cells = []
    for i, spec in enumerate(specs):
        c, _, rot = spec.partition(":")
        cells.append(c)
        src = kdb.Layout()
        src.read(os.path.join(lib, "layout", c + ".gds"))
        st = src.top_cell()
        ob = st.dbbox_per_layer(src.layer(0, 0))
        tc = ly.create_cell(f"{c}_{i}")
        tc.copy_tree(st)
        for li in ly.layer_indexes():               # labels: keep the nets of different cells apart
            for sh in list(tc.shapes(li).each()):
                if sh.is_text() and sh.text_string not in keep:
                    sh.text_string = f"{sh.text_string}_{i}"
        dx, dy = (0.0, xw) if ns else (xw, 0.0)
        if rot == "R180":
            t = kdb.DTrans(kdb.DTrans.R180, kdb.DVector(dx + ob.right, dy + ob.top))
        else:
            assert rot == "", spec
            t = kdb.DTrans(kdb.DVector(dx - ob.left, dy - ob.bottom))
        top.insert(kdb.DCellInstArray(tc.cell_index(), t))
        xw += ob.height() if ns else ob.width()
    top.flatten(True)
    pr = ly.layer(0, 0)
    bb = kdb.Region(top.shapes(pr)).bbox()
    top.shapes(pr).clear()
    top.shapes(pr).insert(bb)
    gds = os.path.join(out, name + ".gds")
    ly.write(gds)
    devs, ports = [], []
    for i, c in enumerate(cells):
        txt = open(os.path.join(lib, "netlist", "schematic", c + ".cdl")).read()

        def ren(n):
            return n if n in keep else f"{n}_{i}"
        m = re.search(r"^\.subckt\s+\S+\s+(.*)$", txt, re.M | re.I)
        for p_ in m.group(1).split():
            if ren(p_) not in ports:
                ports.append(ren(p_))
        for ln in txt.splitlines():
            if ln[:1] in "Mm":
                t_ = ln.split()
                devs.append(" ".join([f"{t_[0]}_{i}"] + [ren(n) for n in t_[1:5]] + t_[5:]))
    cdl = os.path.join(out, name + ".cdl")
    with open(cdl, "w") as f:
        f.write(f".subckt {name} {' '.join(ports)}\n" + "\n".join(devs) + "\n.ends\n")
    n, per, _ = l1_checks.drc(gds, name, os.path.join(out, "drc"))
    ok, log = l1_checks.lvs(gds, name, cdl, os.path.join(out, "lvs"))
    print(f"{name} ({' | '.join(specs)}): {bb.width() * ly.dbu:.2f} x {bb.height() * ly.dbu:.2f} um; "
          f"DRC {n} {per if n else ''}; LVS {'match' if ok else 'MISMATCH'} ({log})", flush=True)
    return n == 0 and ok


if __name__ == "__main__":
    a = sys.argv[1:]
    opts = {}
    for k in ("--keep", "--lib", "--name"):
        if k in a:
            j = a.index(k)
            opts[k] = a[j + 1]
            del a[j:j + 2]
    keep = tuple(opts.get("--keep", "vdd").split(","))
    ns = "--ns" in a
    a = [x for x in a if x != "--ns"]
    sys.exit(0 if main(a[0], a[1:], keep, opts.get("--lib", LIB), opts.get("--name", "row"), ns) else 1)
