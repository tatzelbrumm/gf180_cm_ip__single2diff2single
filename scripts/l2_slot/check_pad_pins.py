#!/usr/bin/env python3
"""The pad pins of slot_16 against the harness wrapper's (session l2-slot): for every s16_an_* pin, the label (name, layer,
position) and the Metal3 rectangle of this slot against those of h-harness's package (claude/h-harness c35f07d,
handoff/gf180_cm_slot16/final/gds/slot_16.gds, the wrapper's pin rectangles). PASS if every label is at the same place
and every slot pin rectangle lies inside the wrapper's rectangle of the same pin.

    python3 scripts/l2_slot/check_pad_pins.py <slot_16.gds> <harness slot_16.gds>
"""
import sys

import klayout.db as db


def pins(path):
    ly = db.Layout()
    ly.read(path)
    t = ly.top_cell()
    m3 = db.Region(t.shapes(ly.layer(42, 0))).merged()
    out = {}
    for sh in t.shapes(ly.layer(42, 10)).each():
        if sh.is_text() and sh.text_string.startswith("s16_an"):
            p = db.Point(sh.text.x, sh.text.y)
            # the pin itself: Metal3 in the window at the slot edge (x 0 .. 6 um, label y +- 0.33 um; neighbouring
            # pins are >= 0.66 um apart, the routes leave the pins east of x 6.24)
            win = db.Region(db.Box(0, p.y - 330, 6000, p.y + 330))
            rect = [q.bbox() for q in (m3 & win).each() if q.bbox().contains(p)]
            out[sh.text_string] = (p, rect[0] if rect else None)
    return out


a, b = pins(sys.argv[1]), pins(sys.argv[2])
ok = set(a) == set(b)
print(f"pins: slot {len(a)}, wrapper {len(b)}" + ("" if ok else f"; only slot {set(a) - set(b)}, only wrapper {set(b) - set(a)}"))
for n in sorted(set(a) & set(b)):
    (pa, ra), (pb, rb) = a[n], b[n]
    same = pa == pb
    inside = ra is not None and rb is not None and rb.contains(ra.p1) and rb.contains(ra.p2)
    ok = ok and same and inside
    print(f"{n:20s} label slot ({pa.x / 1000:.3f}, {pa.y / 1000:.3f}) wrapper ({pb.x / 1000:.3f}, {pb.y / 1000:.3f}) "
          f"{'same' if same else 'DIFFERENT'}; rect slot {ra.to_dtype(0.001) if ra else None} in wrapper "
          f"{rb.to_dtype(0.001) if rb else None}: {'yes' if inside else 'NO'}")
print("PAD PINS:", "PASS" if ok else "FAIL")
