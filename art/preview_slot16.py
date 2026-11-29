#!/usr/bin/env python3
"""Overview of slot 16: the wrapper's shapes (grey), the two art pieces (in the colours of the layers' main colours) and the reserved circuit zone.
usage: preview_slot16.py [art_dir]  -> slot16_overview.png (reads slot16_with_art.gds, floorplan.json)"""
import os, sys, json
import numpy as np, cv2
from PIL import Image, ImageDraw
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gf180_rules as R
D = sys.argv[1] if len(sys.argv) > 1 else HERE
fp = json.load(open(os.path.join(HERE, "floorplan.json")))
ly = db.Layout(); ly.read(os.path.join(D, "slot16_with_art.gds")); top = ly.cell(fp["slot_top_cell"]); ln = R.layer_numbers()
bb = top.bbox(); PX = 1.5
W, H = int(bb.width() * ly.dbu * PX) + 1, int(bb.height() * ly.dbu * PX) + 1
img = np.full((H, W, 3), 255, np.uint8)
COL = {"Metal1": (0, 0, 0), "Metal2": (85, 34, 1), "Metal3": (248, 214, 25), "Metal4": (222, 122, 70), "Metal5": (200, 160, 130)}
art_cells = {p["cell"]: ly.cell(p["cell"]).cell_index() for p in fp["pieces"]}


def raster(reg):
    m = np.zeros((H, W), np.uint8)
    for p in reg.each():
        hull = np.array([[q.x * ly.dbu * PX, H - q.y * ly.dbu * PX] for q in p.each_point_hull()], np.int32); cv2.fillPoly(m, [hull], 255)
        for k in range(p.holes()):
            hp = np.array([[q.x * ly.dbu * PX, H - q.y * ly.dbu * PX] for q in p.each_point_hole(k)], np.int32); cv2.fillPoly(m, [hp], 0)
    return m
# wrapper shapes (everything outside the art cells), grey
for li in ly.layer_indexes():
    i = ly.get_info(li)
    if (i.layer, i.datatype) == (0, 0): continue
    it = db.RecursiveShapeIterator(ly, top, li); it.unselect_cells(list(art_cells.values()))
    m = raster(db.Region(it).merged()); img[m > 0] = (170, 170, 170)
for L in ["Metal1", "Metal2", "Metal3", "Metal4", "Metal5"]:
    li = ly.find_layer(*ln[R.NAME_OF[L]]); reg = db.Region()
    for p in fp["pieces"]:
        inst = [x for x in top.each_inst() if x.cell_index == art_cells[p["cell"]]][0]
        reg += db.Region(ly.cell(p["cell"]).begin_shapes_rec(li)).transformed(inst.trans)
    m = raster(reg.merged()); img[m > 0] = COL[L]
pil = Image.fromarray(img); dr = ImageDraw.Draw(pil)
r = fp["circuit_reserve"]
box = [r["x0"] * PX, H - r["y1"] * PX, r["x1"] * PX, H - r["y0"] * PX]
dr.rectangle(box, outline=(0, 90, 200), width=3)
dr.text((box[0] + 12, box[1] + 10), "reserved for the circuit: bias current + replica bias generators, analog switches, transmission-gate logic", fill=(0, 90, 200))
dr.text((box[0] + 12, box[1] + 26), f"{r['x1']-r['x0']:.0f} x {r['y1']-r['y0']:.0f} um = {(r['x1']-r['x0'])*(r['y1']-r['y0'])/1000:.0f}k um2", fill=(0, 90, 200))
dr.rectangle([0, 0, W - 1, H - 1], outline=(0, 0, 0), width=2)
pil.save(os.path.join(D, "slot16_overview.png")); print("wrote", pil.size)
