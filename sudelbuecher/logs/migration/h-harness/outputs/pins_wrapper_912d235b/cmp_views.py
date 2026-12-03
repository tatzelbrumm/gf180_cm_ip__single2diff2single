# cmp_views.py <dir1> <dir2>: harness view folders compared by content: GDS flattened XOR (all layers) + labels per top
# cell; lef/mag/spice/verilog text with timestamp / absolute-path lines masked; *.log ignored
import os, re, sys, klayout.db as k
a, b = sys.argv[1:3]
def gds(f):
    l = k.Layout(); l.read(f); return l
def flat(l, c):
    m = {}
    for li in l.layer_indexes():
        i = l.get_info(li); r = k.Region(c.begin_shapes_rec(li))
        if not r.is_empty(): m[(i.layer, i.datatype)] = r
    return m
def texts(l, c):
    out = set()
    for li in l.layer_indexes():
        it = c.begin_shapes_rec(li)
        while not it.at_end():
            s = it.shape()
            if s.is_text():
                p = it.trans() * s.text.trans.disp
                out.add((s.text_string, l.get_info(li).layer, l.get_info(li).datatype, p.x, p.y))
            it.next()
    return out
def mask(t):
    t = re.sub(r"(?m)^timestamp .*$", "timestamp X", t)
    t = re.sub(r"/[^\s\"']*/(gf180_cm_io|gds)/", "<DIR>/", t)
    t = re.sub(r"(?m)^string GDS_FILE .*$", "string GDS_FILE X", t)
    return t
diffs = 0
for d in sorted(os.listdir(a)):
    for f in sorted(os.listdir(os.path.join(a, d))):
        if f.endswith(".log"): continue
        fa, fb = os.path.join(a, d, f), os.path.join(b, d, f)
        if not os.path.exists(fb): print("only in", a, d, f); diffs += 1; continue
        if f.endswith(".gds"):
            la, lb = gds(fa), gds(fb)
            for ca in la.top_cells():
                cb = lb.cell(ca.name)
                if cb is None: print(d, f, "top", ca.name, "missing"); diffs += 1; continue
                A, B = flat(la, ca), flat(lb, cb)
                x = {ld: round((A.get(ld, k.Region()) ^ B.get(ld, k.Region())).area() * la.dbu ** 2, 4) for ld in set(A) | set(B)}
                x = {ld: v for ld, v in x.items() if v}
                ta, tb = texts(la, ca), texts(lb, cb)
                ok = not x and ta == tb
                diffs += not ok
                print(f"{d}/{f} {ca.name}: XOR {x or 0}, labels {'same' if ta == tb else 'DIFFER: only 1 ' + str(sorted(ta - tb)[:4]) + ' only 2 ' + str(sorted(tb - ta)[:4])}")
        else:
            ta, tb = mask(open(fa).read()), mask(open(fb).read())
            if ta != tb:
                diffs += 1
                la_, lb_ = ta.splitlines(), tb.splitlines()
                n = [i for i in range(min(len(la_), len(lb_))) if la_[i] != lb_[i]]
                print(f"{d}/{f}: text differs ({len(n)} lines, first {n[:1]}: {la_[n[0]][:80] if n else ''} | {lb_[n[0]][:80] if n else ''})")
    for f in sorted(os.listdir(os.path.join(b, d))):
        if not f.endswith(".log") and not os.path.exists(os.path.join(a, d, f)): print("only in", b, d, f); diffs += 1
print("DIFFERENCES", diffs)
