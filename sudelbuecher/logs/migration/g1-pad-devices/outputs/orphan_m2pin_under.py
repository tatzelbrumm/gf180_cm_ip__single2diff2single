import sys, klayout.db as kdb
for f in sys.argv[1:]:
    ly = kdb.Layout(); ly.read(f); t = ly.top_cells()[0]
    pin = kdb.Region([s.box for s in t.shapes(ly.find_layer(36, 10)).each() if s.is_box() and s.box.top > 340000])
    m2 = kdb.Region(t.begin_shapes_rec(ly.find_layer(36, 0))).merged()
    texts = {}
    for s in t.shapes(ly.find_layer(36, 10)).each():
        if s.is_text() and s.text.y > 340000: texts[(s.text.x, s.text.y)] = s.text.string
    out = []
    for p in pin.each():
        b = p.bbox(); cov = (m2 & kdb.Region(b)).area() / b.area()
        tx = [v for (x, y), v in texts.items() if b.contains(kdb.Point(x, y))]
        out.append(f"x {b.left/1e3:.3f}: Metal2 36/0 under {cov*100:.0f}%, text {tx or '-'}")
    print(f.split('/')[-1], t.name); print("   " + "\n   ".join(out))
