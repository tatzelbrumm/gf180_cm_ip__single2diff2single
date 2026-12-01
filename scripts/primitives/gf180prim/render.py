# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""PNG picture of a GDS cell with the PDK's layer colours (KLayout LayoutView, no window needed).

    python3 -m gf180prim.render <gds> <png> [--width 1600] [--layers 21/0,22/0,...]
"""
import argparse
import os
import sys

import klayout.lay as lay

LYP = os.path.join(os.environ.get("PDKPATH", "/foss/pdks/gf180mcuD"), "libs.tech/klayout/tech/gf180mcu.lyp")


def render(gds, png, width=1600, height=None):
    v = lay.LayoutView()
    v.set_config("background-color", "#ffffff")
    v.set_config("grid-visible", "false")
    v.load_layout(gds, True)
    if os.path.exists(LYP):
        v.load_layer_props(LYP)
    v.max_hier()
    v.zoom_fit()
    bb = v.active_cellview().cell.dbbox()
    height = height or max(200, int(width * bb.height() / max(bb.width(), 1e-3)))
    v.save_image(png, width, height)
    return png


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("gds")
    ap.add_argument("png")
    ap.add_argument("--width", type=int, default=1600)
    a = ap.parse_args()
    print(render(a.gds, a.png, a.width))
    sys.exit(0)
