"""check_chip.py <chip gds> <package dir> <label>  (session h-harness)

In a harness chip GDS (pre-fill or final): the cell slot_16 against <package dir>/final/gds/slot_16.gds (flat XOR,
every layer), where it is placed, the two custom pads against <package dir>/pads/<pad>/<pad>.gds.gz, and the fill
shapes (datatype 4) inside the two art boxes of slot_16 (for the art present in the package's slot_16 only)."""
import sys, klayout.db as db
chip, pkg, tag = sys.argv[1:4]
L = db.Layout(); L.read(chip)
top = L.top_cell()
print(tag, "top", top.name, "cells", L.cells())

def flat(l, c):
    m = {}
    for li in l.layer_indexes():
        i = l.get_info(li); r = db.Region(c.begin_shapes_rec(li))
        if not r.is_empty(): m[(i.layer, i.datatype)] = r
    return m

def xor(la, ca, lb, cb):
    a, b = flat(la, ca), flat(lb, cb); d = {}
    for k in set(a) | set(b):
        x = a.get(k, db.Region()) ^ b.get(k, db.Region())
        if not x.is_empty(): d[k] = round(x.area() * la.dbu ** 2, 3)
    return d

def find(name):
    c = L.cell(name)
    if c: return c
    cs = [c for c in L.each_cell() if c.name.endswith(name)]
    return cs[0] if len(cs) == 1 else None

# slot_16
P = db.Layout(); P.read(pkg + "/final/gds/slot_16.gds")
s = find("slot_16")
print(tag, "slot_16 cell", s.name if s else None, "XOR vs package:", xor(L, s, P, P.cell("slot_16")) or 0)
# where placed
paths = []
def walk(cell, t, depth):
    for inst in cell.each_inst():
        tt = t * inst.dcplx_trans
        if inst.cell.name == s.name: paths.append(tt)
        elif depth < 4: walk(inst.cell, tt, depth + 1)
walk(top, db.DCplxTrans(), 0)
print(tag, "slot_16 placements", [str(p) for p in paths])
import os
for pad in sorted(d for d in os.listdir(pkg + "/pads") if os.path.isdir(f"{pkg}/pads/{d}")):
    Q = db.Layout(); Q.read(f"{pkg}/pads/{pad}/{pad}.gds.gz")
    c = find(pad)
    print(tag, pad, "cell", c.name if c else None, "XOR vs package:", xor(L, c, Q, Q.cell(pad)) if c else "MISSING")
# fill inside the art boxes, in chip coordinates; art absent from the package's slot_16 has no box (owner,
# 2026-12-03: the art may be left out and added back at the end)
# The art boxes are taken from the package's own slot_16 (where its art instances are placed). Until 13 Dec they were
# hard-coded at the positions of the art slot 0033b25, so for a slot with the art elsewhere (a3e981e) the count
# measured ordinary fill over circuitry instead of the art.
art_boxes = {}
for i in P.cell("slot_16").each_inst():
    if i.cell.name in ("papst_text", "aloisius_art"):
        bb = i.dcplx_trans * i.cell.dbbox()
        art_boxes[i.cell.name] = (bb.left, bb.bottom, bb.right, bb.top)
for p in paths:
    for name in ("papst_text", "aloisius_art"):
        if name not in art_boxes:
            print(tag, name, "absent from the package's slot_16: fill in its box not checked")
            continue
        b = art_boxes[name]
        print(tag, name, "box in slot_16:", b)
        box = db.Region(db.DBox(*b).transformed(p).to_itype(L.dbu))
        cnt = {}
        for li in L.layer_indexes():
            i = L.get_info(li)
            if i.datatype != 4: continue       # dummy / fill layers: <layer>/4
            r = db.Region(top.begin_shapes_rec_overlapping(li, db.DBox(*b).transformed(p))) & box
            if not r.is_empty(): cnt[f"{i.layer}/{i.datatype}"] = (r.count(), round(r.area() * L.dbu ** 2, 2))
        print(tag, "fill (datatype 4) inside", name, "box:", cnt or 0)
