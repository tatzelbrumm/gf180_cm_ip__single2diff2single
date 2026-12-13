#!/usr/bin/env python3
"""KLayout screenshots of an art GDS (headless, klayout.lay): the picture KLayout itself draws, layers in stacking order with solid fills.
usage: klayout_screenshot.py file.gds out.png [x0 y0 x1 y1 (um)] [--width W]"""
import sys
import klayout.db as db, klayout.lay as lay
COL = {(22, 0): 0xe6ebef, (34, 0): 0x0898c8, (36, 0): 0x6888b8, (42, 0): 0x184868, (46, 0): 0xf0e8a0, (81, 0): 0x101010, (30, 0): 0x7a3db8}   # RGB: Metal1 sky blue, Metal2 steel, Metal3 navy, Metal4 cream, Metal5 black
NAME = {(22, 0): "COMP 22/0 (active background)", (34, 0): "Metal1 34/0", (36, 0): "Metal2 36/0", (42, 0): "Metal3 42/0", (46, 0): "Metal4 46/0", (81, 0): "Metal5 81/0", (30, 0): "Poly2 30/0",
        (111, 5): "NDMY 111/5", (152, 5): "PMNDMY 152/5"}
args = [a for a in sys.argv[1:] if not a.startswith("--")]
width = int(sys.argv[sys.argv.index("--width") + 1]) if "--width" in sys.argv else 1600
if "--width" in sys.argv:
    args = [a for a in args if a != str(width)]
gds, out = args[0], args[1]
lv = lay.LayoutView()
lv.load_layout(gds, True)
lv.max_hier()
lv.set_config("background-color", "#ffffff"); lv.set_config("grid-visible", "false"); lv.set_config("text-visible", "false")
it = lv.begin_layers()
while not it.at_end():
    lp = it.current()
    key = (lp.source_layer, lp.source_datatype)
    if key in COL:
        lp.fill_color = lp.frame_color = COL[key]; lp.dither_pattern = 0; lp.visible = True; lp.transparent = False
    elif key in ((111, 5), (152, 5)):
        lp.fill_color = lp.frame_color = 0x30a030 if key[0] == 111 else 0x3060c0; lp.dither_pattern = 1; lp.visible = "--markers" in sys.argv
    else:
        lp.visible = "--all" in sys.argv
    lp.name = NAME.get(key, lp.name)
    lv.set_layer_properties(it, lp)
    it.next()
if len(args) >= 6:
    x0, y0, x1, y1 = [float(v) for v in args[2:6]]
    box = db.DBox(x0, y0, x1, y1)
else:
    lv.zoom_fit(); box = lv.box()
lv.zoom_box(box)
h = int(round(width * box.height() / box.width()))
lv.save_image(out, width, h)
print("wrote", out, width, h)
