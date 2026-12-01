# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Contact and via arrays, via stacks, metal straps and pins.

Low metals by default (common rules, "Low interconnect layers"): strap() and via_stack() take any metal, but
the generators of this library only use Metal1 and Metal2 unless a caller passes an upper metal explicitly.
"""
import math

from . import tech
from .geom import Box

R = tech.R


def cut_array(b, box, layer, size, space, enc, enc_y=None, min_cuts=1):
    """Fill `box` (the region the cuts may occupy *with* their enclosure) with square cuts on `layer`.

    enc: enclosure kept inside `box` in x (and y unless enc_y is given). Cuts are centred and on grid.
    Returns the list of cut boxes. Raises if not even `min_cuts` fit.
    """
    enc_y = enc if enc_y is None else enc_y
    cuts = []
    nx = int(math.floor((box.w - 2 * enc + space) / (size + space) + 1e-9))
    ny = int(math.floor((box.h - 2 * enc_y + space) / (size + space) + 1e-9))
    if nx * ny >= 16 and layer == "contact":   # CO.2b: arrays of 4x4 or more need the larger space
        space = max(space, R["co_s_big"])
        nx = int(math.floor((box.w - 2 * enc + space) / (size + space) + 1e-9))
        ny = int(math.floor((box.h - 2 * enc_y + space) / (size + space) + 1e-9))
    if layer.startswith("via") and nx >= 3 and ny >= 3:   # Vn.2b-like rule for large via arrays
        space = max(space, R["via_s_big"])
        nx = int(math.floor((box.w - 2 * enc + space) / (size + space) + 1e-9))
        ny = int(math.floor((box.h - 2 * enc_y + space) / (size + space) + 1e-9))
    if nx < 1 or ny < 1 or nx * ny < min_cuts:
        raise ValueError(f"no room for {layer} cuts in {box} (enc {enc}/{enc_y})")
    used_x = nx * size + (nx - 1) * space
    used_y = ny * size + (ny - 1) * space
    x0 = tech.snap_down(box.x1 + (box.w - used_x) / 2)
    y0 = tech.snap_down(box.y1 + (box.h - used_y) / 2)
    x0 = max(x0, tech.snap_up(box.x1 + enc))
    y0 = max(y0, tech.snap_up(box.y1 + enc_y))
    for i in range(nx):
        for j in range(ny):
            x = x0 + i * (size + space)
            y = y0 + j * (size + space)
            cuts.append(b.box(layer, Box(x, y, x + size, y + size)))
    return cuts


def contacts(b, box, enc=None):
    """Contacts (33/0) inside `box`; `box` is the COMP or poly area available, enc defaults to CO.3/CO.4."""
    enc = R["co_enc_comp"] if enc is None else enc
    return cut_array(b, box, "contact", R["co_w"], R["co_s"], enc)


def vias(b, box, lower, upper):
    """Vias between two adjacent metals inside `box` (box = the overlap of both metals)."""
    vname = tech.VIAS[(lower, upper)]
    return cut_array(b, box, vname, R["via_w"], R["via_s"], R["m_enc_via"])


def metal_w(m):
    return R["m1_w"] if m == "m1" else (R["m2_w"] if m == "m2" else R["mx_w"])


def strap(b, metal, x1, y1, x2, y2, w=None):
    """A straight metal strap from (x1,y1) to (x2,y2), horizontal or vertical, of width w (centred on the line).

    The strap extends by w/2 beyond both end points, so two straps meeting at a point overlap fully."""
    w = metal_w(metal) if w is None else w
    if abs(y1 - y2) < 1e-9:
        bx = Box(min(x1, x2) - w / 2, y1 - w / 2, max(x1, x2) + w / 2, y1 + w / 2)
    elif abs(x1 - x2) < 1e-9:
        bx = Box(x1 - w / 2, min(y1, y2) - w / 2, x1 + w / 2, max(y1, y2) + w / 2)
    else:
        raise ValueError("strap must be horizontal or vertical")
    return b.box(metal, bx)


def via_stack(b, box, lower="m1", upper="m2"):
    """Metal pads on every metal from `lower` to `upper` over `box`, with the vias between them.

    `box` should be at least via + 2 x enclosure (0.38 um) in both directions. Default Metal1 -> Metal2;
    upper metals only when asked (common rules: low interconnect layers)."""
    i0, i1 = tech.METALS.index(lower), tech.METALS.index(upper)
    if i1 <= i0:
        raise ValueError("upper must be above lower")
    for m in tech.METALS[i0:i1 + 1]:
        b.box(m, box)
    for k in range(i0, i1):
        vias(b, box, tech.METALS[k], tech.METALS[k + 1])
    return box


def pin(b, metal, box, name, label_at=None):
    """Draw the metal of a pin and its label on the metal's label layer (what the KLayout LVS deck reads).

    Magic reads the same label (its gf180mcuD GDS input maps the *_label datatypes to port labels)."""
    b.box(metal, box)
    x, y = label_at if label_at else (box.cx, box.cy)
    b.label(metal + "_label", x, y, name)
    return box
