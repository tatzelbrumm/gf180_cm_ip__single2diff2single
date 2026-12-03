# view_checks.py <view gds> <roundtrip gds> <cell>: flattened XOR of Magic's round trip, 36/10 shapes and labels
import sys, klayout.db as k
def load(f):
    ly = k.Layout(); ly.read(f); return ly
a, b, cell = load(sys.argv[1]), load(sys.argv[2]), sys.argv[3]
ca, cb = a.cell(cell), b.cell(cell)
d = {}
keys = {(a.get_info(i).layer, a.get_info(i).datatype) for i in a.layer_indexes()} | {(b.get_info(i).layer, b.get_info(i).datatype) for i in b.layer_indexes()}
for ld in keys:
    ia, ib = a.find_layer(*ld), b.find_layer(*ld)
    ra = k.Region(ca.begin_shapes_rec(ia)) if ia is not None else k.Region()
    rb = k.Region(cb.begin_shapes_rec(ib)) if ib is not None else k.Region()
    x = ra ^ rb
    if not x.is_empty(): d[ld] = round(x.area() * a.dbu ** 2, 4)
print(cell, "round-trip XOR (flattened, all layers):", d or 0)
li = a.find_layer(36, 10)
boxes = sum(1 for c in a.each_cell() for s in c.shapes(li).each() if not s.is_text()) if li is not None else 0
print(cell, "36/10 non-text shapes in the view GDS (all cells):", boxes)
