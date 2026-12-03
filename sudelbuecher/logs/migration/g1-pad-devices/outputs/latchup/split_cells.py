import sys, klayout.db as kdb
src, out = sys.argv[1], sys.argv[2]
ly = kdb.Layout(); ly.read(src)
for name in sys.argv[3:]:
    c = ly.cell(name)
    if c is None: print("missing", name); continue
    l2 = kdb.Layout(); l2.dbu = ly.dbu
    t = l2.create_cell(name); t.copy_tree(c)
    l2.write(f"{out}/{name}.gds")
    li = sorted({(ly.get_info(i).layer, ly.get_info(i).datatype) for i in ly.layer_indexes() if not c.bbox_per_layer(i).empty()})
    print(name, c.bbox().to_s(), "137/5" in [f"{a}/{b}" for a,b in li], "24/5" in [f"{a}/{b}" for a,b in li], li)
