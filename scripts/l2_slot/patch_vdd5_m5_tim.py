# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Interim hand patch (owner, 2026-12-14), until the slot generator (p3slotroute.py, session l2-slot) draws it.

Tim Edwards, harness top-level DRC: the slot's vdd_5v0 Metal5 connection merges with the frame's Metal5 into a plate
over 30 x 30 um without slots (MSLOT5.1). His request: move the bottom edge of that connection up so that all of the
wire is 20 um wide.

Applied to gf180_cm_slot16 main d5da800 final/gds/slot_16.gds (md5 7ca0de4a): Metal5 (81/0) in the top cell loses the box
x 1246..1274.25, y 251.145..332.985 um (riser and pin pad now end at y 332.985, so the pad is 20 um tall and the riser
20 um wide); the vdd_5v0 label (81/10) moves from (1273.095, 302.065) to (1273.095, 342.985). Nothing else changes.

Usage: python3 -I patch_vdd5_m5_tim.py <slot_16.gds in> <slot_16.gds out>
"""
import sys
import klayout.db as db

src, dst = sys.argv[1:3]
ly = db.Layout()
ly.read(src)
top = ly.top_cell()
m5, lab = ly.find_layer(81, 0), ly.find_layer(81, 10)
cut = db.Box(1246000, 251145, 1274250, 332985)
r = db.Region(top.shapes(m5))
before = r.area()
r -= db.Region(cut)
top.shapes(m5).clear()
top.shapes(m5).insert(r)
print("Metal5 removed (um2):", (before - r.area()) / 1e6)
n = 0
for s in list(top.shapes(lab).each()):
    if s.is_text() and s.text.string == "vdd_5v0" and s.text.trans.disp == db.Vector(1273095, 302065):
        t = s.text.dup()
        t.trans = db.Trans(db.Vector(1273095, 342985))
        s.text = t
        n += 1
assert n == 1, f"vdd_5v0 label found {n} times"
opt = db.SaveLayoutOptions()
opt.write_timestamp = False          # reproducible bytes
ly.write(dst, opt)
