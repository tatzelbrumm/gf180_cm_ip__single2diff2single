#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Write one cell of a GDS, with its whole subtree and unchanged, as the only top cell of a new GDS (session
l2-input-pad, task V). Used to extract a block placed inside the delivered slot (e.g. s2d_slot in slot_16.gds): Magic
cannot rename or delete a cell that still has a parent, so its flatten / rename steps need the cell on top.

usage: cut_cell.py <in.gds[.gz]> <cell> <out.gds>
"""
import sys

import klayout.db as db

src, cell, out = sys.argv[1:4]
ly = db.Layout()
ly.read(src)
c = ly.cell(cell)
if c is None:
    sys.exit(f"cut_cell: no cell {cell} in {src}")
opt = db.SaveLayoutOptions()
opt.format = "GDS2"
opt.select_cell(c.cell_index())
ly.write(out, opt)
chk = db.Layout()
chk.read(out)
tops = [t.name for t in chk.top_cells()]
assert tops == [cell], tops
print(f"cut_cell: {cell} from {src} -> {out} ({chk.cells()} cells)")
