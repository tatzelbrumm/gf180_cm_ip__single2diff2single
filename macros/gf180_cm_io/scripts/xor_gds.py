# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Flat XOR of two GDS top cells, every layer (shapes; texts compared as sets). Exit 0 if identical.
usage: python3 -I xor_gds.py <a.gds> <b.gds> <top cell> [<top cell in b, default the same>]"""
import sys
import klayout.db as kdb
a, b, top = sys.argv[1:4]
top_b = sys.argv[4] if len(sys.argv) > 4 else top
la, lb = kdb.Layout(), kdb.Layout()
la.read(a); lb.read(b)
ca, cb = la.cell(top), lb.cell(top_b)
keys = {(i.layer, i.datatype) for i in la.layer_infos()} | {(i.layer, i.datatype) for i in lb.layer_infos()}
bad = 0
for l, d in sorted(keys):
    ra = kdb.Region(ca.begin_shapes_rec(la.layer(l, d)))
    rb = kdb.Region(cb.begin_shapes_rec(lb.layer(l, d)))
    x = ra ^ rb
    if not x.is_empty():
        bad += 1
        print(f"{l}/{d}: XOR {x.count()} shapes, area {x.area() * la.dbu ** 2:.3f} um2")
def texts(c, ly):
    out = set()
    for li in ly.layer_indexes():
        it = c.begin_shapes_rec(li)
        while not it.at_end():
            if it.shape().is_text():
                t = it.shape().text.transformed(it.trans())
                info = ly.get_info(li)
                out.add((info.layer, info.datatype, t.string, t.trans.disp.x, t.trans.disp.y))
            it.next()
    return out
tA, tB = texts(ca, la), texts(cb, lb)
print(f"layers compared {len(keys)}; layers with XOR differences {bad}; texts only in A {len(tA - tB)}, only in B {len(tB - tA)}")
for t in sorted(tA ^ tB)[:10]:
    print("  text diff", t)
print("IDENTICAL" if bad == 0 and tA == tB else "DIFFERENT")
sys.exit(0 if bad == 0 and tA == tB else 1)
