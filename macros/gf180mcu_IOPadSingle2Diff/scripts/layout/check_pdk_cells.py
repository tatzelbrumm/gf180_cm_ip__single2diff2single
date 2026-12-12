#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Cell-name check against the PDK pad library (coordinator, 2026-12-03): every cell of a layout whose name also
exists in gf180mcu_ocd_io.gds must have the same content there, flattened, on every layer (XOR empty), or the chip
GDS that merges both would silently take one of the two. Session l2-input-pad.

Per common cell: both copies flattened (the cell with its whole subtree), per layer (layer/datatype) the XOR of the
merged shapes; texts are compared as (layer, string, position) sets. Cells only in the layout are listed (they must
have names of their own, e.g. *_cdmr, or be the layout's own cells).

usage: check_pdk_cells.py <layout.gds[.gz]> [pdk_lib.gds]
       (default library $PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds)
last line: "PDK CELLS: SAME (<n> common cells)" or "PDK CELLS: DIFFER (<list>)"
"""
import os
import sys

import klayout.db as kdb

LIB = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), "gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds")


def flat(ly, cell):
    """{(layer, datatype): merged Region} and the set of texts of `cell` with its subtree, in database units of 1 nm."""
    regs, texts = {}, set()
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        r = kdb.Region(cell.begin_shapes_rec(li))
        if not r.is_empty():
            regs[(info.layer, info.datatype)] = r.merged()
        it = cell.begin_shapes_rec(li)
        while not it.at_end():
            s = it.shape()
            if s.is_text():
                p = it.trans() * s.text.trans.disp
                texts.add((info.layer, info.datatype, s.text_string, p.x, p.y))
            it.next()
    return regs, texts


def main():
    gds = sys.argv[1]
    lib = sys.argv[2] if len(sys.argv) > 2 else LIB
    a, b = kdb.Layout(), kdb.Layout()
    a.read(gds)
    b.read(lib)
    assert abs(a.dbu - b.dbu) < 1e-12, (a.dbu, b.dbu)
    names_b = {c.name for c in b.each_cell()}
    common = sorted(c.name for c in a.each_cell() if c.name in names_b)
    own = sorted(c.name for c in a.each_cell() if c.name not in names_b)
    bad = []
    for n in common:
        ra, ta = flat(a, a.cell(n))
        rb, tb = flat(b, b.cell(n))
        diff = []
        for key in sorted(set(ra) | set(rb)):
            x = ra.get(key, kdb.Region()) ^ rb.get(key, kdb.Region())
            if not x.is_empty():
                diff.append(f"{key[0]}/{key[1]}: {x.count()} XOR polygons, area {x.area() * a.dbu ** 2:.3f} um2")
        if ta != tb:
            diff.append(f"texts: {len(ta - tb)} only in the layout, {len(tb - ta)} only in the library")
        print(f"{n}: {'same' if not diff else 'DIFFERS'}" + "".join(f"\n    {d}" for d in diff))
        if diff:
            bad.append(n)
    print(f"cells of the layout not in the library ({len(own)}): {', '.join(own)}")
    print(f"PDK CELLS: SAME ({len(common)} common cells)" if not bad else f"PDK CELLS: DIFFER ({', '.join(bad)})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
