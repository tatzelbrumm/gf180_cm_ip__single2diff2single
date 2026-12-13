#!/usr/bin/env python3
"""Previews of tughra_art.gds, read back from the GDS (not from the masks it was made of):
  tughra_preview.png        seen from above: Metal1 first ... Metal4 last, each layer in its tone; bare = white
  tughra_side_by_side.png   the logo square next to it
  tughra_layers.png         the metals one by one
usage: preview_tughra.py [art_dir]"""
import os, sys
import numpy as np, cv2
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tughra_rules as R
D = sys.argv[1] if len(sys.argv) > 1 else HERE
PX = 6                                                   # preview pixels per um
COL = {"Metal1": (200, 152, 8), "Metal2": (184, 136, 104), "Metal3": (104, 72, 24), "Metal4": (216, 248, 248)}   # BGR: sky, steel, navy, cream
ly = db.Layout(); ly.read(os.path.join(D, "tughra_art.gds")); cell = ly.cell("tughra_art"); ln = R.layer_numbers()
box = db.Region(cell.begin_shapes_rec(ly.find_layer(152, 5))).bbox()
Wp, Hp = int(box.width() * ly.dbu * PX), int(box.height() * ly.dbu * PX)


def raster(L):
    li = ly.find_layer(*ln[R.NAME_OF[L]]); m = np.zeros((Hp, Wp), np.uint8)
    if li is None:
        return m
    for p in db.Region(cell.begin_shapes_rec(li)).decompose_trapezoids_to_region().each():
        cv2.fillPoly(m, [np.array([[q.x * ly.dbu * PX, Hp - q.y * ly.dbu * PX] for q in p.each_point_hull()], np.int32)], 255)
    return m


comp = np.full((Hp, Wp, 3), 255, np.uint8); panels = []
for L in COL:
    m = raster(L); img = np.full((Hp, Wp, 3), 255, np.uint8); img[m > 0] = COL[L]
    comp[m > 0] = COL[L]
    p = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    cv2.putText(p, L, (6, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
    cv2.rectangle(p, (0, 0), (p.shape[1] - 1, p.shape[0] - 1), (120, 120, 120), 1)
    panels.append(p)
cv2.imwrite(os.path.join(D, "tughra_preview.png"), comp)
cv2.imwrite(os.path.join(D, "tughra_layers.png"), np.hstack(panels))
src = cv2.imread(os.path.join(HERE, "source/psu_logo.png"))[:, 80:238]
src = cv2.resize(src, (Hp, Hp), interpolation=cv2.INTER_CUBIC)
cv2.imwrite(os.path.join(D, "tughra_side_by_side.png"), np.hstack([src, np.full((Hp, 20, 3), 255, np.uint8), comp]))
print("wrote previews", comp.shape)
