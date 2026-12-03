#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""PNG of a window of a GDS cell with the PDK layer colours: render_zone.py <gds> <png> x1 y1 x2 y2 [width] [layers]
layers: comma list like 34/0,36/0,35/0 to show only those (default: all)."""
import os, sys
import klayout.lay as lay
import klayout.db as db
LYP = os.path.join(os.environ.get("PDKPATH", "/foss/pdks/gf180mcuD"), "libs.tech/klayout/tech/gf180mcu.lyp")
gds, png, x1, y1, x2, y2 = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:7])
w = int(sys.argv[7]) if len(sys.argv) > 7 else 1400
v = lay.LayoutView()
v.set_config("background-color", "#ffffff"); v.set_config("grid-visible", "false")
v.load_layout(gds, True)
if os.path.exists(LYP):
    v.load_layer_props(LYP)
if len(sys.argv) > 8:
    want = {tuple(map(int, s.split("/"))) for s in sys.argv[8].split(",")}
    it = v.begin_layers()
    while not it.at_end():
        lp = it.current()
        lp.visible = (lp.source_layer, lp.source_datatype) in want
        v.set_layer_properties(it, lp)
        it.next()
v.max_hier()
v.zoom_box(db.DBox(x1, y1, x2, y2))
v.save_image(png, w, int(w * (y2 - y1) / (x2 - x1)))
print(png)
