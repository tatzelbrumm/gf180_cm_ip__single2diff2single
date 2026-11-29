#!/usr/bin/env python3
"""Preview of aloisius_art.gds: each layer drawn in the colour of the source class it carries (upper layers over lower ones), next to the source card.
usage: preview_aloisius.py [art_dir]  -> aloisius_preview.png, aloisius_side_by_side.png"""
import os, sys, json
import numpy as np, cv2
from PIL import Image
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gf180_rules as R, segment_card as S, build_aloisius as B, artlib as A
D = sys.argv[1] if len(sys.argv) > 1 else HERE
PX = 10    # preview pixels per um
st = json.load(open(os.path.join(D, "aloisius_stats.json")))
cls, grid_cls, um_px, W, H, ink = B.grid_classes(st["height_um_requested"])
ly = db.Layout(); ly.read(os.path.join(D, "aloisius_art.gds")); cell = ly.cell("aloisius_art"); ln = R.layer_numbers()
w_um, h_um = st["art_size_um"]; Wp, Hp = int(w_um * PX) + 1, int(h_um * PX) + 1
img = np.full((Hp, Wp, 3), 255, np.uint8)
yy, xx = np.mgrid[0:Hp, 0:Wp]
cell_r = np.clip((yy / PX / A.G).astype(int), 0, H - 1); cell_c = np.clip((xx / PX / A.G).astype(int), 0, W - 1)
lab = grid_cls[cell_r, cell_c]                       # class under each preview pixel (row 0 = top, as the grid)
for L in R.ART_LAYERS:
    li = ly.find_layer(*ln[R.NAME_OF[L]])
    if li is None: continue
    m = np.zeros((Hp, Wp), np.uint8)
    for p in db.Region(cell.begin_shapes_rec(li)).each():
        hull = np.array([[q.x * ly.dbu * PX, Hp - q.y * ly.dbu * PX] for q in p.each_point_hull()], np.int32)
        cv2.fillPoly(m, [hull], 255)
        for h in range(p.holes()):
            hp = np.array([[q.x * ly.dbu * PX, Hp - q.y * ly.dbu * PX] for q in p.each_point_hole(h)], np.int32); cv2.fillPoly(m, [hp], 0)
    cols = [c for c, LL in B.LAYER_OF.items() if LL == L]
    pal = np.array([S.PALETTE.get(c, (150, 150, 150)) for c in S.CLASSES], np.uint8)
    # pixel colour: its class if that class is on this layer, else the layer's first class
    ok = np.isin(lab, [S.CLASSES.index(c) for c in cols])
    first = np.array(S.PALETTE.get(cols[0], (150, 150, 150)), np.uint8)
    col = np.where(ok[..., None], pal[lab], first)
    img[m > 0] = col[m > 0]
Image.fromarray(img).save(os.path.join(D, "aloisius_preview.png"))
src = np.array(Image.open(os.path.join(HERE, "source/card_winged.png")).convert("RGB"))[ink[1]:ink[3], ink[0]:ink[2]]
src = cv2.resize(src, (int(src.shape[1] * Hp / src.shape[0]), Hp), interpolation=cv2.INTER_AREA)
side = np.hstack([src, np.full((Hp, 20, 3), 255, np.uint8), img])
Image.fromarray(side).save(os.path.join(D, "aloisius_side_by_side.png"))
print("wrote previews", img.shape)
