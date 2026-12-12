# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Render the delivered layouts of slot 16 to PNG with KLayout (layer colours of the gf180mcuD PDK).

    python3 docs/chipalooza3_as_delivered/pix/make_layout_png.py      (from the repository root)

Inputs: the hand-off package `handoff/gf180_cm_slot16/` (the files delivered to tatzelbrumm/gf180_cm_slot16):
`final/gds/slot_16.gds` and the two pad views `pads/<pad>/<pad>.gds.gz`. Outputs: `layout/*.png` next to this file.
Needs the Python module `klayout` (0.30) and PDK_ROOT (default /foss/pdks).
"""
import os

import klayout.db as db
import klayout.lay as lay

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
PKG = os.path.join(ROOT, 'handoff', 'gf180_cm_slot16')
LYP = os.path.join(os.environ.get('PDK_ROOT', '/foss/pdks'), 'gf180mcuD', 'libs.tech', 'klayout', 'tech', 'gf180mcu.lyp')
OUT = os.path.join(HERE, 'layout')

# drawn layers shown (layer/datatype): Nwell, COMP, Poly2, Metal1, Metal2, Metal3, Metal4, Metal5; marker and
# boundary layers that cover whole cells are hidden so that the devices and the wiring stay visible
SHOW = {(21, 0), (22, 0), (30, 0), (34, 0), (36, 0), (42, 0), (46, 0), (81, 0)}

JOBS = [
    # (gds, top cell, png, width px, height px)
    (os.path.join(PKG, 'final', 'gds', 'slot_16.gds'), 'slot_16', 'slot_16.png', 2400, 800),
    (os.path.join(PKG, 'pads', 'gf180mcu_IOPadSingle2Diff', 'gf180mcu_IOPadSingle2Diff.gds.gz'),
     'gf180mcu_IOPadSingle2Diff', 'gf180mcu_IOPadSingle2Diff.png', 400, 1800),
    (os.path.join(PKG, 'pads', 'gf180mcu_IOPadDiff2Single', 'gf180mcu_IOPadDiff2Single.gds.gz'),
     'gf180mcu_IOPadDiff2Single', 'gf180mcu_IOPadDiff2Single.png', 400, 1800),
]


def render(gds, top, png, w, h):
    view = lay.LayoutView()
    view.set_config('background-color', '#ffffff')
    view.set_config('grid-visible', 'false')
    view.set_config('text-visible', 'false')
    view.load_layout(gds, True)
    view.load_layer_props(LYP)
    it = view.begin_layers()
    while not it.at_end():
        lp = it.current()
        lp.visible = (lp.source_layer, lp.source_datatype) in SHOW
        it.next()
    cv = view.cellview(0)
    cv.cell = cv.layout().cell(top)
    view.max_hier()
    view.zoom_fit()
    view.save_image(os.path.join(OUT, png), w, h)
    bb = cv.cell.dbbox()
    print(f'{png}: {top} {bb.width():.2f} x {bb.height():.2f} um')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for job in JOBS:
        render(*job)
