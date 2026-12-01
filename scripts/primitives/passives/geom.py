# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Small drawing helpers on klayout.db for the passive primitives (lengths in um, snapped to the 5 nm grid).

Kept independent of the shared library of the session g1-klayout-flow (scripts/primitives/), which did not exist when
this was written; meant to be folded into it later.
"""
import math

try:
    import pya as kdb          # inside the KLayout application
except ImportError:
    import klayout.db as kdb   # standalone Python module

from . import layers as Ly

DBU = 0.001


def snap(x):
    """um -> um on the 5 nm grid (round half away from zero)."""
    g = Ly.GRID
    return math.floor(x / g + 0.5) * g if x >= 0 else -math.floor(-x / g + 0.5) * g


def d(x):
    """um -> dbu integer, on the grid."""
    return int(round(snap(x) / DBU))


class Cell:
    """A klayout cell with box/label helpers in um."""

    def __init__(self, layout, name):
        self.layout = layout
        self.cell = layout.create_cell(name)
        self.name = name

    def li(self, ld):
        return self.layout.layer(*ld)

    def box(self, ld, x1, y1, x2, y2):
        if x2 < x1:
            x1, x2 = x2, x1
        if y2 < y1:
            y1, y2 = y2, y1
        b = kdb.Box(d(x1), d(y1), d(x2), d(y2))
        if b.width() > 0 and b.height() > 0:
            self.cell.shapes(self.li(ld)).insert(b)
        return b

    def label(self, ld, text, x, y, size=0.3):
        t = kdb.Text(text, kdb.Trans(d(x), d(y)))
        t.size = d(size)
        self.cell.shapes(self.li(ld)).insert(t)

    def bbox_um(self, ld=None):
        b = self.cell.bbox() if ld is None else self.cell.bbox_per_layer(self.li(ld))
        return (b.left * DBU, b.bottom * DBU, b.right * DBU, b.top * DBU)


def n_cuts(length, size, space, enc):
    """Number of cuts of `size` at `space` that fit in `length` with `enc` at both ends (at least 0)."""
    n = int(math.floor((length - 2 * enc + space) / (size + space) + 1e-9))
    return max(n, 0)


def cut_row(c, ld, x1, y1, x2, y2, size, space, enc_x, enc_y=None):
    """Fill the box (x1,y1)-(x2,y2) with a centred array of square cuts. Returns the number of cuts."""
    enc_y = enc_x if enc_y is None else enc_y
    nx = n_cuts(x2 - x1, size, space, enc_x)
    ny = n_cuts(y2 - y1, size, space, enc_y)
    if nx == 0 or ny == 0:
        return 0
    if nx >= 4 and ny >= 4 and space < Ly.CO_SPACE_ARRAY and ld == Ly.CONTACT:
        return cut_row(c, ld, x1, y1, x2, y2, size, Ly.CO_SPACE_ARRAY, enc_x, enc_y)
    wx = nx * size + (nx - 1) * space
    wy = ny * size + (ny - 1) * space
    x0 = snap(x1 + (x2 - x1 - wx) / 2)
    y0 = snap(y1 + (y2 - y1 - wy) / 2)
    for i in range(nx):
        for j in range(ny):
            xa = x0 + i * (size + space)
            ya = y0 + j * (size + space)
            c.box(ld, xa, ya, xa + size, ya + size)
    return nx * ny


def via1(c, xc, yc):
    h = Ly.V1_SIZE / 2
    c.box(Ly.VIA1, xc - h, yc - h, xc + h, yc + h)


def p_ring(c, x1, y1, x2, y2, w=0.6, sides="lrbt", m1=True, pp_enc=0.2):
    """p+ substrate guard ring: COMP + PPlus + contacts (+ Metal1) whose INNER edge is the box (x1,y1)-(x2,y2).

    sides: any of l, r, b, t; a missing side is left open. Corners are drawn where both adjoining sides exist.
    Returns the outer box of the ring's COMP.
    """
    X1, Y1, X2, Y2 = x1 - w, y1 - w, x2 + w, y2 + w
    bars = []
    if "b" in sides:
        bars.append(((X1 if "l" in sides else x1), Y1, (X2 if "r" in sides else x2), y1, "h"))
    if "t" in sides:
        bars.append(((X1 if "l" in sides else x1), y2, (X2 if "r" in sides else x2), Y2, "h"))
    if "l" in sides:
        bars.append((X1, (y1 if "b" in sides else y1), x1, (y2 if "t" in sides else y2), "v"))
    if "r" in sides:
        bars.append((x2, (y1 if "b" in sides else y1), X2, (y2 if "t" in sides else y2), "v"))
    for (a, b_, e, f, o) in bars:
        c.box(Ly.COMP, a, b_, e, f)
        c.box(Ly.PPLUS, a - pp_enc, b_ - pp_enc, e + pp_enc, f + pp_enc)
        if m1:
            c.box(Ly.METAL1, a, b_, e, f)
        # contacts: horizontal bars over their full length, vertical bars between the horizontal ones
        if o == "h":
            cut_row(c, Ly.CONTACT, a, b_, e, f, Ly.CO_SIZE, Ly.CO_SPACE, Ly.CO_COMP_ENC + 0.03)
        else:
            ya = b_ + (0.3 if "b" in sides else 0.0)
            yb = f - (0.3 if "t" in sides else 0.0)
            cut_row(c, Ly.CONTACT, a, ya, e, yb, Ly.CO_SIZE, Ly.CO_SPACE, Ly.CO_COMP_ENC + 0.03)
    return (X1, Y1, X2, Y2)
