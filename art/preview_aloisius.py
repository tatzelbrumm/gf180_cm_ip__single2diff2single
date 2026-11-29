#!/usr/bin/env python3
"""Previews of aloisius_art.gds, read from the GDS (not from the masks it was made of):
  aloisius_preview.png        seen from above: Metal1 first, Metal5 last, each area in its tincture
  aloisius_side_by_side.png   the composed card next to it
  aloisius_layers.png         the five metal layers one by one (what is physically on each)
usage: preview_aloisius.py [art_dir]"""
import os, sys, json
import numpy as np, cv2
from PIL import Image
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gf180_rules as R, segment_card as S, build_aloisius as B, artlib as A
D = sys.argv[1] if len(sys.argv) > 1 else HERE
PX = 10    # preview pixels per um
PAL = dict(S.PALETTE); PAL["grey"] = (165, 165, 165); PAL["sable"] = (0, 0, 0)
st = json.load(open(os.path.join(D, "aloisius_stats.json")))
masks, um_px, W, H, box = B.grid_masks(st["height_um_requested"])
ly = db.Layout(); ly.read(os.path.join(D, "aloisius_art.gds")); cell = ly.cell("aloisius_art"); ln = R.layer_numbers()
w_um, h_um = st["art_size_um"]; Wp, Hp = int(w_um * PX) + 1, int(h_um * PX) + 1
yy, xx = np.mgrid[0:Hp, 0:Wp]
cr = np.clip((yy / PX / A.G).astype(int), 0, H - 1); cc = np.clip((xx / PX / A.G).astype(int), 0, W - 1)


def raster(L):
    """Layer L of the GDS as a pixel mask.  Polygons are split into trapezoids first: filling hulls and clearing holes would wipe out polygons that lie
    inside the hole of another one (letters inside an outline)."""
    li = ly.find_layer(*ln[R.NAME_OF[L]]); m = np.zeros((Hp, Wp), np.uint8)
    if li is None:
        return m
    for p in db.Region(cell.begin_shapes_rec(li)).decompose_trapezoids_to_region().each():
        cv2.fillPoly(m, [np.array([[q.x * ly.dbu * PX, Hp - q.y * ly.dbu * PX] for q in p.each_point_hull()], np.int32)], 255)
    return m


def colour(L, m):
    """Colour image of one layer: every pixel in the tincture whose mask is nearest (a layer can carry several tinctures, far apart from each other)."""
    cols = [c for c, LL in B.LAYER_OF.items() if LL == L]
    out = np.full((Hp, Wp, 3), 255, np.uint8)
    if len(cols) == 1:
        out[m > 0] = PAL[cols[0]]; return out
    d = np.stack([cv2.distanceTransform((~masks[c]).astype(np.uint8), cv2.DIST_L2, 3)[cr, cc] for c in cols])
    pick = d.argmin(0)
    pal = np.array([PAL[c] for c in cols], np.uint8)
    out[m > 0] = pal[pick][m > 0]
    return out


comp = np.full((Hp, Wp, 3), 255, np.uint8); panels = []
for L in ["Metal1", "Metal2", "Metal3", "Metal4", "Metal5"]:
    m = raster(L); img = colour(L, m)
    comp[m > 0] = img[m > 0]
    p = cv2.resize(img, None, fx=0.45, fy=0.45, interpolation=cv2.INTER_AREA)
    cv2.putText(p, L, (8, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
    cv2.rectangle(p, (0, 0), (p.shape[1] - 1, p.shape[0] - 1), (120, 120, 120), 1)
    panels.append(p)
Image.fromarray(comp).save(os.path.join(D, "aloisius_preview.png"))
Image.fromarray(np.hstack(panels)).save(os.path.join(D, "aloisius_layers.png"))
src = np.array(Image.open(os.path.join(HERE, "source/card_winged.png")).convert("RGB"))[box[1]:box[3], box[0]:box[2]]
src = cv2.resize(src, (int(src.shape[1] * Hp / src.shape[0]), Hp), interpolation=cv2.INTER_AREA)
Image.fromarray(np.hstack([src, np.full((Hp, 20, 3), 255, np.uint8), comp])).save(os.path.join(D, "aloisius_side_by_side.png"))
print("wrote previews", comp.shape)
