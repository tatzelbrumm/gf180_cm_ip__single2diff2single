"""Find one Metal1 point per net of lvlshift_up and classify the nets by the devices they touch."""
import klayout.db as db
l = db.Layout(); l.read("/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds")
c = l.cell("lvlshift_up")
def R(n, d=0): 
    i = l.find_layer(n, d); return db.Region(c.begin_shapes_rec(i)) if i is not None else db.Region()
comp, poly, cont, m1, nw, nplus, pplus = R(22), R(30), R(33), R(34), R(21), R(32), R(31)
gate = comp & poly; sd = comp - poly
l2n = db.LayoutToNetlist(db.RecursiveShapeIterator(l, c, []))
L = {k: l2n.make_layer(l.find_layer(n, 0), k) for k, n in dict(poly=30, cont=33, m1=34, comp=22).items()}
L["sd"] = L["comp"] - L["poly"]; l2n.register(L["sd"], "sd")
for a, b in (("poly", "cont"), ("sd", "cont"), ("cont", "m1")):
    l2n.connect(L[a]); l2n.connect(L[b]); l2n.connect(L[a], L[b])
l2n.extract_netlist()
nl = l2n.netlist(); top = nl.circuit_by_name("lvlshift_up")
dbu = l.dbu
for net in top.each_net():
    r = l2n.shapes_of_net(net, L["m1"], True)
    if r.is_empty(): continue
    rp = l2n.shapes_of_net(net, L["poly"], True); rs = l2n.shapes_of_net(net, L["sd"], True)
    kinds = []
    if not (rp & gate).is_empty(): kinds.append(f"gate x{(rp & gate).count()}")
    if not (rs & pplus).is_empty(): kinds.append("p+diff" + (" in nwell" if not (rs & pplus & nw).is_empty() else ""))
    if not (rs & nplus).is_empty(): kinds.append("n+diff" + (" in nwell(tap)" if not (rs & nplus & nw).is_empty() else ""))
    b = max(r.each(), key=lambda p: p.area()).bbox()
    print(f"net {net.expanded_name():10s} m1 point ({b.center().x*dbu:.3f}, {b.center().y*dbu:.3f}) bbox {b.width()*dbu:.2f}x{b.height()*dbu:.2f}: {', '.join(kinds)}")
