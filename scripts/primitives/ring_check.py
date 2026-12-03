# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Guard-ring check of generated primitives (owner note "DOUBLE GUARD RING MAY BE EXCESSIVE", 2026-12-03).

Usage: python3 -I scripts/primitives/ring_check.py <cell> [<cell> ...]   (reads macros/l1_pmos_primitives/layout/)
Per cell: number of n+ tap COMP polygons (one closed ring expected), the ring's COMP width on each side, the number
of contact rows across the bottom side (1; 2 where the owner asked for a second row because LU.7 stayed below 3 %),
COMP outside the n-well (a second, substrate ring would show here) and the outline (Dualgate) size.
"""
import os
import sys

import klayout.db as db

LAY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../macros/l1_pmos_primitives/layout")


def check(cell):
    ly = db.Layout()
    ly.read(os.path.join(LAY, cell + ".gds"))
    top = ly.top_cell()

    def reg(layer, dt):
        return db.Region(top.begin_shapes_rec(ly.layer(layer, dt))).merged()

    comp, nw, np_, co, dg = reg(22, 0), reg(21, 0), reg(32, 0), reg(33, 0), reg(55, 0)
    ring = comp & np_
    bb = ring.bbox()
    um = 1000.0
    widths = []                                       # a thin cut across each side; its extent across = ring width
    for box, across in ((db.Box(bb.center().x - 10, bb.bottom, bb.center().x + 10, bb.center().y), "h"),   # bottom
                        (db.Box(bb.center().x - 10, bb.center().y, bb.center().x + 10, bb.top), "h"),      # top
                        (db.Box(bb.left, bb.center().y - 10, bb.center().x, bb.center().y + 10), "w"),     # left
                        (db.Box(bb.center().x, bb.center().y - 10, bb.right, bb.center().y + 10), "w")):   # right
        cut = (ring & db.Region(box)).merged()
        widths.append(sum(p.bbox().height() if across == "h" else p.bbox().width() for p in cut.each()) / um)
    wb = int(round(widths[0] * um))                   # bottom side only, between the left and right sides
    side = ring & db.Region(db.Box(bb.left + wb, bb.bottom, bb.right - wb, bb.bottom + wb))
    rows = len({p.bbox().bottom for p in (co & side).each()})
    outside = (comp - nw).count()
    d = dg.bbox()
    print(f"{cell}: n+ ring polygons {ring.count()}, COMP width bottom/top/left/right {widths} um, contact rows "
          f"{rows}, COMP outside the n-well {outside}, outline {d.width() / um:.2f} x {d.height() / um:.2f} um")
    return ring.count() == 1 and rows in (1, 2) and outside == 0


if __name__ == "__main__":
    ok = all([check(c) for c in sys.argv[1:]])
    print("one ring per cell (one or two contact rows as listed)" if ok else "NOT one ring per cell")
