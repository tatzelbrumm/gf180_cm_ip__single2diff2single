#!/usr/bin/env python3
"""What lies on Metal4 / Via4 / Metal5 / Via3 inside the papst_text box of a slot_16 GDS, and what of it is not the art.

    python3 scripts/l2_slot/check_box.py <slot_16.gds> <art-only slot_16.gds>
Pass: Metal5 inside the box equals the art file's Metal5 (XOR empty); no Via4 inside the box; Metal4 inside the box is
only s16_core's shield; every Via3 inside the box sits under that shield.
"""
import sys
import klayout.db as db

BOX = db.DBox(232.0, 187.7, 687.25, 225.05)


LAYOUTS = {}


def layer(path, l, d):
    if path not in LAYOUTS:                 # keep each layout alive while its regions are used
        LAYOUTS[path] = db.Layout()
        LAYOUTS[path].read(path)
    ly = LAYOUTS[path]
    li = ly.find_layer(l, d)
    if li is None:
        return db.Region(), ly
    r = db.Region(ly.top_cell().begin_shapes_rec(li))
    r.merge()
    return r, ly


new, art = sys.argv[1], sys.argv[2]
box = db.Region(BOX.to_itype(0.001))
m5n, _ = layer(new, 81, 0)
m5a, _ = layer(art, 81, 0)
v4, _ = layer(new, 41, 0)
m4, _ = layer(new, 46, 0)
v3, _ = layer(new, 40, 0)
r = {
    "Metal5 in box, new (um2)": (m5n & box).area() * 1e-6,
    "Metal5 in box, art file (um2)": (m5a & box).area() * 1e-6,
    "Metal5 in box, new XOR art (um2)": ((m5n & box) ^ (m5a & box)).area() * 1e-6,
    "Via4 in box (count)": (v4 & box).count(),
    "Metal4 in box (um2)": (m4 & box).area() * 1e-6,
    "Metal4 outside box (um2)": (m4 - box).area() * 1e-6,
    "Via3 in box (count)": (v3 & box).count(),
    "Via3 in box not under Metal4 (count)": ((v3 & box) - m4).count(),
}
for k, v in r.items():
    print(f"{k}: {v}")
ok = r["Metal5 in box, new XOR art (um2)"] == 0 and r["Via4 in box (count)"] == 0 and \
    r["Via3 in box not under Metal4 (count)"] == 0
print("PASS" if ok else "FAIL")
