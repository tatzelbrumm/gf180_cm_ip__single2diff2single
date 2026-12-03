# strip_probe.py <chip gds> <slot_16.gds>: the frame's Metal3 strips at the slot's west edge and the slot Metal3 / Via2
# that touches them or lies within 0.28 um (h-harness)
import sys, klayout.db as k
ch = k.Layout(); ch.read(sys.argv[1]); top = ch.top_cell(); dbu = ch.dbu
sl = k.Layout(); sl.read(sys.argv[2]); st = sl.cell("slot_16")
fr = ch.cell("chipalooza_frame"); it = top.begin_instances_rec(); it.targets = [fr.cell_index()]; tf = it.trans() * it.inst_trans()
SX, SY = 375.76, 1755.65
strips = [b for b in (s.bbox().transformed(tf).to_dtype(dbu) for s in fr.shapes(ch.find_layer(42, 0)).each())
          if 375 < b.left < 377 and b.right < 381 and SY < b.bottom < SY + 412.71]
m3 = k.Region(st.begin_shapes_rec(sl.find_layer(42, 0))); m3.merge()
v2 = k.Region(st.begin_shapes_rec(sl.find_layer(38, 0))); v2.merge()
for b in strips:
    sb = k.DBox(b.left - SX, b.bottom - SY, b.right - SX, b.top - SY)
    r = k.Region(sb.to_itype(sl.dbu)); rg = k.Region(sb.enlarged(0.28, 0.28).to_itype(sl.dbu))
    print(f"frame strip chip {b} = slot {sb}: slot Metal3 touching {m3.interacting(r).count()}, Metal3 within 0.28 um "
          f"{m3.interacting(rg).count()}, Via2 within 0.28 um {v2.interacting(rg).count()}")
print("strips found:", len(strips))
