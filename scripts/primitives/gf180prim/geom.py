# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Boxes in micrometres and a thin builder around klayout.db (works without the KLayout window).

All public coordinates are micrometres (floats). The builder snaps every coordinate to the 5 nm grid when it
writes a shape, so generators may compute freely; use tech.snap*() where a value must be exact before that
(for example to keep an enclosure after centring).
"""
from dataclasses import dataclass

import klayout.db as kdb

from . import tech


@dataclass(frozen=True)
class Box:
    x1: float
    y1: float
    x2: float
    y2: float

    def __post_init__(self):
        if self.x2 < self.x1 or self.y2 < self.y1:
            raise ValueError(f"inverted box {self}")

    @property
    def w(self):
        return self.x2 - self.x1

    @property
    def h(self):
        return self.y2 - self.y1

    @property
    def cx(self):
        return (self.x1 + self.x2) / 2

    @property
    def cy(self):
        return (self.y1 + self.y2) / 2

    def grow(self, dx, dy=None):
        dy = dx if dy is None else dy
        return Box(self.x1 - dx, self.y1 - dy, self.x2 + dx, self.y2 + dy)

    def moved(self, dx, dy):
        return Box(self.x1 + dx, self.y1 + dy, self.x2 + dx, self.y2 + dy)

    def union(self, other):
        return Box(min(self.x1, other.x1), min(self.y1, other.y1), max(self.x2, other.x2), max(self.y2, other.y2))

    @staticmethod
    def around(*boxes):
        b = boxes[0]
        for o in boxes[1:]:
            b = b.union(o)
        return b

    def snapped(self):
        return Box(tech.snap(self.x1), tech.snap(self.y1), tech.snap(self.x2), tech.snap(self.y2))

    def snapped_out(self):
        """Snap outwards (the box only grows): use for enclosing layers."""
        return Box(tech.snap_down(self.x1), tech.snap_down(self.y1), tech.snap_up(self.x2), tech.snap_up(self.y2))


class Builder:
    """One GDS cell under construction.

    b = Builder("my_cell"); b.box("m1", Box(...)); b.label("m1", x, y, "VDD"); b.write("my_cell.gds")
    """

    def __init__(self, name, layout=None):
        self.layout = layout or kdb.Layout()
        self.layout.dbu = tech.DBU
        self.cell = self.layout.create_cell(name)
        self.name = name
        self._li = {}

    def li(self, layer):
        """Layer index for a layer name of tech.L, or a (layer, datatype) tuple."""
        key = layer if isinstance(layer, tuple) else tech.L[layer]
        if key not in self._li:
            self._li[key] = self.layout.layer(key[0], key[1])
        return self._li[key]

    @staticmethod
    def _i(x):
        v = int(round(tech.snap(x) / tech.DBU))
        return v

    def box(self, layer, b):
        if b.w <= 0 or b.h <= 0:
            raise ValueError(f"empty box on {layer}: {b}")
        self.cell.shapes(self.li(layer)).insert(kdb.Box(self._i(b.x1), self._i(b.y1), self._i(b.x2), self._i(b.y2)))
        return b

    def polygon(self, layer, pts):
        self.cell.shapes(self.li(layer)).insert(kdb.Polygon([kdb.Point(self._i(x), self._i(y)) for x, y in pts]))

    def label(self, layer, x, y, text, size=0.2):
        """Text label; for LVS put it on a *_label layer (34/10, 36/10, ...) inside the metal it names."""
        t = kdb.Text(text, kdb.Trans(self._i(x), self._i(y)))
        t.size = self._i(size)
        self.cell.shapes(self.li(layer)).insert(t)

    def region(self, layer):
        return kdb.Region(self.cell.begin_shapes_rec(self.li(layer)))

    def bbox(self, layers=None):
        if layers is None:
            bb = self.cell.dbbox()
        else:
            bb = kdb.DBox()
            for ly in layers:
                bb += self.region(ly).bbox().to_dtype(tech.DBU)
        return Box(bb.left, bb.bottom, bb.right, bb.top)

    def merge_layer(self, layer):
        """Replace the shapes of one layer by their merged union (implants, wells, dualgate)."""
        li = self.li(layer)
        r = kdb.Region(self.cell.shapes(li))
        r.merge()
        self.cell.shapes(li).clear()
        self.cell.shapes(li).insert(r)

    def insert(self, other, dx=0.0, dy=0.0, rot=0, mirror=False):
        """Place another Builder's cell as an instance (rot in degrees, multiples of 90)."""
        t = kdb.DCplxTrans(1.0, rot, mirror, dx, dy)
        self.cell.insert(kdb.DCellInstArray(other.cell.cell_index(), t))

    def write(self, path):
        self.layout.write(path)
        return path
