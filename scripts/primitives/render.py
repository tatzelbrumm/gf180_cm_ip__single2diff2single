# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Render a GDS cell to PNG with the PDK layer properties (no GUI).

Usage: python3 -I scripts/primitives/render.py <gds> <png> [width_px] [--layers=22/0,30/0,...] [--box=x1,y1,x2,y2]
"""
import os
import sys

import klayout.db as kdb
import klayout.lay as klay

LYP = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), "gf180mcuD/libs.tech/klayout/tech/gf180mcu.lyp")


def render(gds, png, width=1600, only=None, box=None):
    view = klay.LayoutView()
    view.set_config("background-color", "#ffffff")
    view.set_config("grid-visible", "false")
    view.set_config("text-visible", "true")
    view.set_config("default-text-size", "0.4")
    view.load_layout(gds, True)
    if os.path.exists(LYP):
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
    render(args[0], args[1], int(args[2]) if len(args) > 2 else 1600, only, box)
