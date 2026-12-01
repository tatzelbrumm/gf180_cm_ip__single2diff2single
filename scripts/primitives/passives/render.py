# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""PNG picture of a cell with the PDK layer colours (KLayout Python module, no window).

  python3 -m passives.render <gds> <cell> <out.png> [width_px] [hide layers, e.g. 55/0,0/0]
"""
import os
import sys

import klayout.db as kdb
import klayout.lay as lay

LYP = f"{os.environ.get('PDK_ROOT', '/foss/pdks')}/{os.environ.get('PDK', 'gf180mcuD')}/libs.tech/klayout/tech/gf180mcu.lyp"


def render(gds, cell, out, w=1600, hide=("55/0", "0/0")):
    v = lay.LayoutView()
    v.load_layout(gds, True)
    v.load_layer_props(LYP)
    cv = v.active_cellview()
    cv.cell = cv.layout().cell(cell)
    v.max_hier()
    it = v.begin_layers()
    while not it.at_end():
        lp = it.current()
        if f"{lp.source_layer}/{lp.source_datatype}" in hide:
            lp.visible = False
        it.next()
    v.set_config("background-color", "#ffffff")
    v.set_config("grid-visible", "false")
    v.set_config("text-visible", "true")
    v.set_config("default-text-size", "0.5")
    b = cv.layout().cell(cell).dbbox()
    h = max(1, int(w * b.height() / b.width()))
    v.resize(w, h)
    v.zoom_fit()
    v.save_image(out, w, h)
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    render(a[0], a[1], a[2], int(a[3]) if len(a) > 3 else 1600,
           tuple(a[4].split(",")) if len(a) > 4 else ("55/0", "0/0"))
