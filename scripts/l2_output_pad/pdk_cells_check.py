#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Every cell of a GDS that carries the name of a PDK I/O library cell (gf180mcu_ocd_io) must have the PDK cell's
content: when the harness merges the chip GDS, the PDK cell of the same name wins, so a same-name cell with other content
must not ship (h-harness run 7, 2026-12-02). Compared per cell (the cell's own shapes, not its children): per layer the
XOR of the shapes (geometry) and the exact list of texts (string, position); and the child instances (cell name,
transformation).

    python3 scripts/l2_output_pad/pdk_cells_check.py <gds> [<gds> ...]
"""
import sys

import klayout.db as kdb

PDK = "/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds"


def texts(ly, c, li):
    return sorted((s.text.string, s.text.x, s.text.y) for s in c.shapes(li).each() if s.is_text())


def diff_cell(la, ca, lb, cb):
    out = []
    keys = {(la.get_info(i).layer, la.get_info(i).datatype) for i in la.layer_indexes() if not ca.shapes(i).is_empty()}
    keys |= {(lb.get_info(i).layer, lb.get_info(i).datatype) for i in lb.layer_indexes() if not cb.shapes(i).is_empty()}
    for k in sorted(keys):
        ia, ib = la.find_layer(*k), lb.find_layer(*k)
        ra = kdb.Region(ca.shapes(ia)) if ia is not None else kdb.Region()
        rb = kdb.Region(cb.shapes(ib)) if ib is not None else kdb.Region()
        if not (ra ^ rb).is_empty():
            out.append(f"{k[0]}/{k[1]} geometry")
        ta = texts(la, ca, ia) if ia is not None else []
        tb = texts(lb, cb, ib) if ib is not None else []
        if ta != tb:
            out.append(f"{k[0]}/{k[1]} texts {len(ta)} vs PDK {len(tb)}")
    ia = sorted((i.cell.name, str(i.trans)) for i in ca.each_inst())
    ib = sorted((i.cell.name, str(i.trans)) for i in cb.each_inst())
    if ia != ib:
        out.append("instances")
    return out


def main():
    pdk = kdb.Layout(); pdk.read(PDK)
    names = {c.name for c in pdk.each_cell()}
    bad = 0
    for path in sys.argv[1:]:
        ly = kdb.Layout(); ly.read(path)
        same = [c for c in ly.each_cell() if c.name in names]
        print(f"{path}: {len(same)} cells named as gf180mcu_ocd_io cells")
        for c in same:
            d = diff_cell(ly, c, pdk, pdk.cell(c.name))
            print(f"   {c.name}: {'same as the PDK' if not d else 'DIFFERS: ' + ', '.join(d)}")
            bad += bool(d)
    print("PDK_CELLS", "SAME" if not bad else f"DIFFER ({bad})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
