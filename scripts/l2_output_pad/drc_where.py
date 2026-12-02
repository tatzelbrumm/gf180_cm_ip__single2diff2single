#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Print the DRC items of a KLayout lyrdb per category with their bounding boxes: drc_where.py <lyrdb> [cat ...]"""
import sys
import klayout.rdb as rdb
d = rdb.ReportDatabase(""); d.load(sys.argv[1])
want = set(sys.argv[2:])
for c in d.each_category():
    if not c.num_items() or (want and c.name() not in want):
        continue
    print(f"== {c.name()} ({c.num_items()}): {c.description[:90]}")
    for it in d.each_item_per_category(c.rdb_id()):
        for v in it.each_value():
            g = v.geometry() if hasattr(v, "geometry") else None
            s = str(v)
            try:
                bb = v.box().bbox() if v.is_box() else (v.polygon().bbox() if v.is_polygon() else (v.edge_pair().bbox() if v.is_edge_pair() else None))
            except Exception:
                bb = None
            print("   ", bb if bb is not None else s[:100])
