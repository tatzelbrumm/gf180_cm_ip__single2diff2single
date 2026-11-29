import sys, klayout.db as kdb, klayout.lay as lay
gds, cell, out, w, lyp = sys.argv[1:6]
hide = sys.argv[6].split(',') if len(sys.argv) > 6 else []
box = [float(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 else None
v = lay.LayoutView()
v.load_layout(gds, True)
v.load_layer_props(lyp)
cv = v.active_cellview(); cv.cell = cv.layout().cell(cell)
v.max_hier()
it = v.begin_layers()
while not it.at_end():
    lp = it.current()
    if f"{lp.source_layer}/{lp.source_datatype}" in hide: lp.visible = False
    it.next()
v.set_config("background-color", "#ffffff"); v.set_config("grid-visible", "false"); v.set_config("text-visible","false")
if box: v.zoom_box(kdb.DBox(*box))
else: v.zoom_fit()
b = kdb.DBox(*box) if box else v.box(); h = int(int(w) * b.height() / b.width())
v.resize(int(w), h)
if box: v.zoom_box(kdb.DBox(*box))
v.save_image(out, int(w), h); print(out, w, h, b)
