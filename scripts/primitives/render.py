# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Render a GDS cell to PNG with the PDK layer properties (no GUI).

Usage: python3 -I scripts/primitives/render.py <gds> <png> [width_px] [--layers=22/0,30/0,...] [--box=x1,y1,x2,y2]
       [--pdk-colours]

Default style (coordinator, 2026-12-03: the PDK colours on white were too pale): black background, few layers in
distinct colours, as l1-nmos-arrays' *_legible.png: COMP green, Poly2 red, Contact white, Metal1 blue, Via1 yellow,
Metal2 pink, n-well grey outline, outline (PR_bndry) white, pin labels white. --pdk-colours: the PDK layer
properties on white, with --layers to choose the visible layers.
"""
import os
import sys

import klayout.db as kdb
import klayout.lay as klay

LYP = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), "gf180mcuD/libs.tech/klayout/tech/gf180mcu.lyp")


LEGIBLE = [  # (layer/datatype, name, colour, dither pattern: 0 solid, 1 hollow, 5 / 9 hatched); first = on top
    ("35/0", "Via1", 0xffff00, 0),
    ("33/0", "Contact", 0xffffff, 0),
    ("36/0", "Metal2", 0xff60ff, 5),
    ("34/0", "Metal1", 0x4080ff, 9),
    ("30/0", "Poly2", 0xff3030, 2),
    ("22/0", "COMP", 0x30c030, 2),
    ("21/0", "Nwell", 0x909090, 1),
    ("0/0", "PR_bndry", 0xffffff, 1),
    ("36/10", "Metal2 label", 0xffffff, 1),
    ("34/10", "Metal1 label", 0xffffff, 1),
]


def render(gds, png, width=1600, only=None, box=None, legible=True):
    view = klay.LayoutView()
    view.set_config("background-color", "#000000" if legible else "#ffffff")
    view.set_config("grid-visible", "false")
    view.set_config("text-visible", "true")
    view.set_config("default-text-size", "0.4")
    view.load_layout(gds, True)
    if legible:
        view.clear_layers()
        for (src, name, col, dith) in LEGIBLE:
            lp = klay.LayerPropertiesNode()
            lp.source = f"{src}@1"
            lp.name = name
            lp.fill_color = col
            lp.frame_color = col
            lp.dither_pattern = dith
            lp.width = 2 if name in ("Metal1", "Metal2", "Poly2", "COMP") else 1
            view.insert_layer(view.end_layers(), lp)
        only = None
    elif os.path.exists(LYP):
        view.load_layer_props(LYP)
    view.max_hier()
    if only:
        keep = {tuple(map(int, s.split("/"))) for s in only}
        it = view.begin_layers()
        while not it.at_end():
            lp = it.current()
            lp.visible = (lp.source_layer, lp.source_datatype) in keep
            it.next()
    if not box:                                   # the whole cell with a 2 % margin, image in the cell's aspect
        ly = view.cellview(0).layout()
        cb = ly.top_cell().dbbox()
        m = 0.02 * max(cb.width(), cb.height())
        box = [cb.left - m, cb.bottom - m, cb.right + m, cb.top + m]
    bb = kdb.DBox(*box)
    height = max(200, int(width * bb.height() / max(bb.width(), 1e-9)))
    view.resize(width, height)
    view.zoom_box(bb)
    view.save_image(png, width, height)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    only, box = None, None
    for a in sys.argv[1:]:
        if a.startswith("--layers="):
            only = a.split("=", 1)[1].split(",")
        if a.startswith("--box="):
            box = [float(v) for v in a.split("=", 1)[1].split(",")]
    render(args[0], args[1], int(args[2]) if len(args) > 2 else 1600, only, box, "--pdk-colours" not in sys.argv)
