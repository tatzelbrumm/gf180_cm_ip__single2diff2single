"""Classify the nets of a pad's base cell by which sub-cells they touch (kept = ESD devices, gut = logic)."""
import sys, json, klayout.db as kdb
gds, top, base, out = sys.argv[1:5]
KEEP = ("comp018green_out_paddrv", "comp018green_esd_cdm")
ly = kdb.Layout(); ly.read(gds); u = ly.dbu
l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(ly, ly.cell(top), []))
def L(l, d, n): return l2n.make_polygon_layer(ly.layer(l, d), n)
comp, poly, cont = L(22,0,"comp"), L(30,0,"poly"), L(33,0,"cont")
m1, v1, m2, v2, m3, v3, m4, v4, m5 = L(34,0,"m1"), L(35,0,"v1"), L(36,0,"m2"), L(38,0,"v2"), L(42,0,"m3"), L(40,0,"v3"), L(46,0,"m4"), L(41,0,"v4"), L(81,0,"m5")
resmk, sab = L(110,5,"resmk"), L(49,0,"sab")
t2, t5 = l2n.make_text_layer(ly.layer(36,10), "t2"), l2n.make_text_layer(ly.layer(81,10), "t5")
sd = comp - poly; l2n.register(sd, "sd")
pc = poly - resmk; l2n.register(pc, "pc")
cond = [sd, pc, cont, m1, v1, m2, v2, m3, v3, m4, v4, m5]
for c in cond: l2n.connect(c)
for a, b in [(sd,cont),(pc,cont),(cont,m1),(m1,v1),(v1,m2),(m2,v2),(v2,m3),(m3,v3),(v3,m4),(m4,v4),(v4,m5),(m2,t2),(m5,t5)]: l2n.connect(a, b)
l2n.extract_netlist()
nl = l2n.netlist()
tc, bc = nl.circuit_by_name(top), nl.circuit_by_name(base)
# names from the top level
pinname = {}
for sc in tc.each_subcircuit():
    if sc.circuit_ref().name != base: continue
    for p in bc.each_pin():
        tn = sc.net_for_pin(p.id()); bn = bc.net_for_pin(p.id())
        if tn is not None and bn is not None: pinname[bn.cluster_id] = tn.name or ""
def klass(n): return "keep" if n.startswith(KEEP) else "gut"
rows = []
for net in bc.each_net():
    kids = {}
    for pr in net.each_subcircuit_pin():
        n = pr.subcircuit().circuit_ref().name; kids[n] = kids.get(n, 0) + 1
    own = {}; bb = kdb.Box()
    for c in cond:
        r = l2n.shapes_of_net(net, c, False)
        if r.count(): own[l2n.layer_name(c)] = r.count(); bb += r.bbox()
    ks = {klass(k) for k in kids}
    cl = "both" if ks == {"keep","gut"} else ("keep" if ks == {"keep"} else ("gut" if ks == {"gut"} else "none"))
    rows.append(dict(cls=cl, name=pinname.get(net.cluster_id, ""), is_pin=net.pin_count() > 0, kids=kids, own=own,
                     bbox=[round(x*u,2) for x in (bb.left,bb.bottom,bb.right,bb.top)] if not bb.empty() else None, id=net.cluster_id))
json.dump(rows, open(out, "w"), indent=0)
from collections import Counter
print(top, "base nets:", len(rows), dict(Counter(r["cls"] for r in rows)), "own shapes by class:",
      {c: sum(sum(r["own"].values()) for r in rows if r["cls"] == c) for c in ("keep","gut","both","none")})
for r in sorted(rows, key=lambda r: (r["cls"], r["name"])):
    if r["cls"] in ("both",) or r["name"]:
        k = ", ".join(f"{a.replace('comp018green_','')}x{b}" for a, b in sorted(r["kids"].items()))
        print(f"  {r['cls']:4s} {r['name'] or '-':6s} own {sum(r['own'].values()):5d} bbox {r['bbox']}  touches: {k}"[:330])
