#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""flatten_gds.py <in.gds> <out.gds>: flat copy of the top cell for KLayout LVS. Labels of subcells are dropped
first (only the top cell's own pin labels stay), so that standard cell pin names inside a macro do not become
ports of the flattened cell. Geometry is unchanged."""
import sys, klayout.db as db
l = db.Layout(); l.read(sys.argv[1]); top = l.top_cell()
for c in l.each_cell():
    if c.cell_index() == top.cell_index():
        continue
    for li in l.layer_indexes():
        for sh in list(c.shapes(li).each()):
            if sh.is_text():
                c.shapes(li).erase(sh)
top.flatten(-1, True)
l.write(sys.argv[2])
