"""flat per-layer XOR old vs new for a top cell: every layer (shapes merged), texts as sets; 36/10 XOR pieces listed.
usage: xor_table.py <old.gds> <new.gds> <top>"""
import sys, klayout.db as kdb
a, b, top = sys.argv[1:4]
la, lb = kdb.Layout(), kdb.Layout(); la.read(a); lb.read(b)
ca, cb = la.cell(top), lb.cell(top)
keys = sorted({(i.layer, i.datatype) for i in la.layer_infos()} | {(i.layer, i.datatype) for i in lb.layer_infos()})
def get(ly, c, k):
    li = ly.find_layer(*k)
    if li is None: return kdb.Region(), set()
    r = kdb.Region(c.begin_shapes_rec(li)); r.merge()
    t = set(); it = c.begin_shapes_rec(li)
    while not it.at_end():
        s = it.shape()
        if s.is_text(): tt = s.text.transformed(it.trans()); t.add((tt.string, tt.x, tt.y))
        it.next()
    return r, t
diff = []
for k in keys:
    (ra, ta), (rb, tb) = get(la, ca, k), get(lb, cb, k)
    x = ra ^ rb
    if not x.is_empty() or ta != tb:
        pieces = sorted((p.bbox() for p in x.each()), key=lambda bb: (bb.left, bb.bottom))
        gone = (ra - rb).count(); new = (rb - ra).count()
        desc = f"{k[0]}/{k[1]}: {x.count()} XOR pieces ({gone} only old, {new} only new), texts old-only {len(ta-tb)} new-only {len(tb-ta)}"
        if k == (36, 10):
            desc += "; boxes " + ", ".join(f"x {bb.left/1e3:.3f}-{bb.right/1e3:.3f} y {bb.bottom/1e3:.3f}-{bb.top/1e3:.3f}" for bb in pieces)
        diff.append(desc)
print(f"{top}: layers {len(keys)}, differing {len(diff)}" + ("".join("\n    " + d for d in diff)))
