#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""XOR one cell of GDS A against one cell of GDS B (flattened), per layer. Prints differences."""
import sys, klayout.db as db
fa, ca, fb, cb = sys.argv[1:5]
la = db.Layout(); la.read(fa); lb = db.Layout(); lb.read(fb)
A = la.cell(ca); B = lb.cell(cb)
if A is None or B is None:
    print("missing cell", ca if A is None else "", cb if B is None else ""); sys.exit(2)
layers = set()
for li in la.layer_indexes(): layers.add((la.get_info(li).layer, la.get_info(li).datatype))
for li in lb.layer_indexes(): layers.add((lb.get_info(li).layer, lb.get_info(li).datatype))
ndiff = 0; nl = 0
for (l, d) in sorted(layers):
    ia = la.find_layer(l, d); ib = lb.find_layer(l, d)
    ra = db.Region(A.begin_shapes_rec(ia)) if ia is not None else db.Region()
    rb = db.Region(B.begin_shapes_rec(ib)) if ib is not None else db.Region()
    if ra.is_empty() and rb.is_empty(): continue
    nl += 1
    x = (ra ^ rb)
    if not x.is_empty():
        ndiff += 1
        print(f"layer {l}/{d}: XOR area {x.area()*la.dbu*la.dbu:.4f} um2, {x.count()} polygons")
bb = A.bbox(); print(f"{ca}: bbox {bb.width()*la.dbu:.3f} x {bb.height()*la.dbu:.3f} um, layers compared {nl}, layers differing {ndiff}")
# text labels
def texts(lay, cell):
    s = set()
    for li in lay.layer_indexes():
        it = cell.begin_shapes_rec(li)
        while not it.at_end():
            sh = it.shape()
            if sh.is_text():
                t = sh.text.transformed(it.trans())
                s.add((lay.get_info(li).layer, lay.get_info(li).datatype, t.string, t.x, t.y))
            it.next()
    return s
ta, tb = texts(la, A), texts(lb, B)
print(f"texts: A {len(ta)}, B {len(tb)}, only A {len(ta-tb)}, only B {len(tb-ta)}")
sys.exit(1 if ndiff else 0)
