# pin_net_probe.py <chip gds> <pad cell>: grow each core pin's net (Metal2 / Via2 / Metal3, 6 rounds, in x 340..420,
# y 1790..2140) from the pad's 36/10 pin labels, and list pins whose nets share metal (h-harness)
import sys, klayout.db as k
ly = k.Layout(); ly.read(sys.argv[1]); top = ly.top_cell(); dbu = ly.dbu
c = ly.cell(sys.argv[2]); it = top.begin_instances_rec(); it.targets = [c.cell_index()]; tp = it.trans() * it.inst_trans()
win = k.Region(k.DBox(340, 1790, 420, 2140).to_itype(dbu))
def chip(ld):
    r = k.Region(top.begin_shapes_rec_touching(ly.find_layer(*ld), win.bbox())); r.merge(); return r & win
m2, v2, m3 = chip((36, 0)), chip((38, 0)), chip((42, 0))
nets = {}
for s in c.shapes(ly.find_layer(36, 10)).each():
    if not s.is_text() or s.text.y < 349 / dbu: continue
    p = k.Region(k.Box(s.text.x - 5, s.text.y - 5, s.text.x + 5, s.text.y + 5).transformed(tp))
    n2, n3 = m2.interacting(p), k.Region()
    for _ in range(6):
        vv = v2.interacting(n2); n3 = m3.interacting(vv) + m3.interacting(n3); n3.merge()
        vv = v2.interacting(n3); n2 = m2.interacting(vv) + n2; n2.merge()
    nets[s.text_string] = (n2, n3)
    print(f"{sys.argv[2]} {s.text_string:9s} m2 {n2.count():3d} polys {n2.area()*dbu*dbu:8.2f} um2; m3 {n3.count():3d} polys {n3.area()*dbu*dbu:8.2f} um2")
names = list(nets)
sh = [(a, b) for i, a in enumerate(names) for b in names[i+1:] if not (nets[a][0] & nets[b][0]).is_empty() or not (nets[a][1] & nets[b][1]).is_empty()]
print(f"{sys.argv[2]}: pins whose nets share metal:", sh or "none")
