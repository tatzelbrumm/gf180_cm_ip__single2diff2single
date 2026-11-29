"""Compact geometry dump of one cell: instances, and per layer the merged own polygons (arrays of equal boxes summarised)."""
import sys, klayout.db as kdb
from collections import defaultdict
gds, name = sys.argv[1], sys.argv[2]; flat = len(sys.argv) > 3 and sys.argv[3] == "flat"
N = {}
for l in open(sys.argv[4]) if len(sys.argv) > 4 else []:
    a = l.rstrip("\n").split("\t"); N[a[1]] = a[0]
ly = kdb.Layout(); ly.read(gds); u = ly.dbu; c = ly.cell(name)
f = lambda v: f"{v*u:.3f}".rstrip("0").rstrip(".")
print("CELL", name, "bbox", [f(v) for v in (c.bbox().left, c.bbox().bottom, c.bbox().right, c.bbox().top)])
for i in c.each_inst():
    t = i.trans; print("  INST", i.cell.name, "at", f(t.disp.x), f(t.disp.y), "rot", t.rot, "mirror" if t.is_mirror() else "", f"array {i.na}x{i.nb} {f(i.a.x)},{f(i.b.y)}" if i.is_regular_array() else "")
for li in ly.layer_indexes():
    r = kdb.Region(c.begin_shapes_rec(li)) if flat else kdb.Region(c.shapes(li))
    texts = [s.text for s in c.shapes(li).each() if s.is_text()]
    if r.is_empty() and not texts: continue
    r.merge(); info = ly.get_info(li); k = f"{info.layer}/{info.datatype}"
    boxes = [p.bbox() for p in r.each() if p.is_box()]; polys = [p for p in r.each() if not p.is_box()]
    print(f" {N.get(k,k)} ({k}): {len(boxes)} boxes, {len(polys)} polygons, bbox x {f(r.bbox().left)}..{f(r.bbox().right)} y {f(r.bbox().bottom)}..{f(r.bbox().top)}")
    bysize = defaultdict(list)
    for b in boxes: bysize[(b.width(), b.height())].append(b)
    for (w, h), bl in sorted(bysize.items(), key=lambda kv: -len(kv[1])):
        if len(bl) <= 6:
            print("    box", f(w), "x", f(h), "at", " ".join(f"({f(b.left)},{f(b.bottom)})" for b in sorted(bl, key=lambda b: (b.left, b.bottom))))
        else:
            xs = sorted({b.left for b in bl}); ys = sorted({b.bottom for b in bl})
            dx = sorted({b - a for a, b in zip(xs, xs[1:])}); dy = sorted({b - a for a, b in zip(ys, ys[1:])})
            print(f"    box {f(w)} x {f(h)}: {len(bl)} = {len(xs)} cols x {len(ys)} rows{'' if len(xs)*len(ys)==len(bl) else ' (not a full grid)'}; x from {f(xs[0])} steps {[f(d) for d in dx][:6]} cols {[f(x) for x in xs][:14]}; y from {f(ys[0])} to {f(ys[-1])} steps {[f(d) for d in dy][:6]}")
    for p in polys[:6]:
        print("    poly", " ".join(f"({f(q.x)},{f(q.y)})" for q in p.each_point_hull())[:260], f"holes {p.holes()}" if p.holes() else "")
    if len(polys) > 6: print("    ...", len(polys) - 6, "more polygons")
    for t in texts[:8]: print("    text", t.string, f(t.x), f(t.y))
