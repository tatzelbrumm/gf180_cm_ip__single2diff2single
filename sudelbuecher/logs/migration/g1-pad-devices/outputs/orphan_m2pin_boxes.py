import sys, klayout.db as kdb
# 36/10 drawn shapes (not texts) per cell, with their position in the top cell; y window near the core edge
for f in sys.argv[1:]:
    ly = kdb.Layout(); ly.read(f)
    li = ly.find_layer(36, 10)
    for top in ly.top_cells():
        if li is None: print(f"{f.split('/')[-1]} [{top.name}]: no 36/10"); continue
        it = top.begin_shapes_rec(li); hits = {}
        while not it.at_end():
            s = it.shape()
            if not s.is_text():
                b = s.bbox().transformed(it.trans())
                if b.top > 340000:
                    hits.setdefault(ly.cell(it.cell_index()).name, []).append(f"x {b.left/1e3:.3f}-{b.right/1e3:.3f} y {b.bottom/1e3:.3f}-{b.top/1e3:.3f}")
            it.next()
        print(f"{f.split('/')[-1]} [{top.name}]: " + ("; ".join(f"{c}: {len(v)} [{', '.join(v)}]" for c, v in hits.items()) or "none above y 340"))
