# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Helpers of the input pad integration (session l2-input-pad): load primitive GDS cells into one layout, strip
their labels, place them, draw metal / vias / labels in um.

Uses the drawing core of the primitive library (`scripts/primitives/gf180prim`: tech values, Box, Builder,
cut arrays), so every value here traces to the PDK deck as that library documents it.
"""
import os
import sys

import klayout.db as kdb

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "scripts/primitives"))

from gf180prim import tech  # noqa: E402
from gf180prim.geom import Box, Builder  # noqa: E402
from gf180prim import route  # noqa: E402

TEXT_LAYERS = [(34, 10), (36, 10), (42, 10), (46, 10), (81, 10), (30, 10), (22, 10)]


def load_cell(b, gds, name=None, strip_labels=True, rename=None):
    """Copy the top cell `name` (default: the only top cell) of `gds` with its hierarchy into the layout of
    Builder `b`. Text labels are removed from every copied cell unless strip_labels is False.
    Returns the new kdb.Cell."""
    src = kdb.Layout()
    src.read(gds)
    top = src.cell(name) if name else src.top_cells()[0]
    new = b.layout.create_cell(rename or top.name)
    new.copy_tree(top)
    if strip_labels:
        cells = [new.cell_index()] + list(new.called_cells())
        for ci in cells:
            c = b.layout.cell(ci)
            for li in b.layout.layer_indexes():
                sh = c.shapes(li)
                for s in list(sh.each(kdb.Shapes.STexts)):
                    sh.erase(s)
    return new


def place(b, cell, dx, dy, rot=0, mirror=False):
    """Instance of `cell` in Builder b's cell, transformation as KLayout's DCplxTrans (rotation, then mirror
    about x before rotation if mirror, then shift)."""
    t = kdb.DCplxTrans(1.0, rot, mirror, dx, dy)
    b.cell.insert(kdb.DCellInstArray(cell.cell_index(), t))
    return t


def bbox_of(cell):
    bb = cell.dbbox()
    return Box(bb.left, bb.bottom, bb.right, bb.top)


def m_box(b, metal, x1, y1, x2, y2):
    return b.box(metal, Box(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)))


def via(b, box, lower, upper):
    """Vias between adjacent metals filling `box` (both metals drawn over the box)."""
    b.box(lower, box)
    b.box(upper, box)
    return route.vias(b, box, lower, upper)


def label(b, metal, x, y, text):
    b.label(metal + "_label", x, y, text)
