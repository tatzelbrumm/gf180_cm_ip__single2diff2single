#!/usr/bin/env python3
"""The text "WIR SIND PAPST" as separate GF180 layout art on Metal5 (the 1.1 um thick top metal): art/papst_text.gds (cell papst_text).

usage: build_papst.py [--cap-um 36] [--text "WIR SIND PAPST"] [--layer Metal5]
Vector font (DejaVu Sans Bold) rasterised on the 0.05 um grid, then the same width / space processing as the Aloisius art, 0 / 90 degree staircase outline.
Cell frame: lower-left corner of the text box = (0, 0).  Placement: merge_slot16.py.
"""
import argparse, json, os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gf180_rules as R, artlib as A
import build_aloisius as B

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CAP = 0.729          # cap height of DejaVu Sans Bold in em
CELL = "papst_text"
NDMY_TILE_MAX = 14500.0       # um2 (DE.3 allows 15000 um2 per NDMY shape)
NDMY_GAP = 20.05              # um (DE.4: NDMY shapes closer than 20 um count as one)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap-um", type=float, default=36.0)
    ap.add_argument("--text", default="WIR SIND PAPST")
    ap.add_argument("--layer", default="Metal5")
    ap.add_argument("--out", default=HERE)
    a = ap.parse_args()
    em = a.cap_um / CAP / A.G                              # font size in cells
    f = ImageFont.truetype(FONT, int(round(em)))
    pad = 40
    wpx = int(f.getlength(a.text)) + 2 * pad; hpx = int(em * 1.3) + 2 * pad
    im = Image.new("L", (wpx, hpx), 0)
    ImageDraw.Draw(im).text((pad, pad), a.text, font=f, fill=255)
    m = np.array(im) > 127
    ys, xs = np.where(m); m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    H, W = m.shape
    rules = R.layer_rules()[a.layer]
    # One spacing for both steps: the larger of the plain and the wide-metal value (0.6 um on Metal5), with the closing kernel that reaches it.
    # (With 0.46 um in the morphology and 0.6 um in the repair, the repair filled every acute inside corner pass by pass: the counter of A closed.)
    s_um = max(rules["s"], rules.get("s_wide", 0))
    kern = B.KERNEL[a.layer]
    kc = kern["close"] if (kern["close"][0] - 2 * kern["close"][1]) * A.G >= s_um + 0.01 - 1e-9 else kern["close_wide"]
    assert (kc[0] - 2 * kc[1]) * A.G >= s_um + 0.01 - 1e-9, (kc, s_um)
    counters = cv2.connectedComponents((~np.pad(m, 1)).astype(np.uint8), connectivity=4)[0] - 2       # enclosed white areas of the lettering
    K = A.kernel(*kern["open"])
    m = A.conform_lines(np.pad(m, 60), K, A.kernel(*kc), int(np.ceil((s_um + 0.01) / A.G - 1e-9)),
                        int(1.5 * rules.get("area", 0.2) / A.G ** 2))[60:-60, 60:-60]
    reg = A.mask_to_region(m)
    reg, log = A.repair(reg, rules["w"], s_um)
    assert log[-1] == 0, log
    reg, cuts = A.relief_cuts(reg)
    reg, log2 = A.repair(reg, rules["w"], s_um)
    assert log2[-1] == 0 and A.wide_metal(reg).is_empty()
    holes = sum(q.holes() for q in reg.each())
    assert holes == counters, f"the lettering has {counters} counters (the insides of A, D, P, R ...), the layout has {holes}: a counter was filled or split"
    w_um, h_um = W * A.G, H * A.G
    ln = R.layer_numbers(); ly = db.Layout(); ly.dbu = A.DBU; cell = ly.create_cell(CELL)
    cell.shapes(ly.layer(*ln[R.NAME_OF[a.layer]])).insert(reg)
    # Dummy-fill exclusion with markers only: PMNDMY over the text box (Poly2 and metal fill) and NDMY tiles (dummy COMP).  No active background here,
    # unlike the Aloisius piece: circuits are meant to go under the text later.  NDMY is limited (DE.3: 15000 um2 per shape; DE.4: 20 um between
    # shapes), so the box has two tiles with a gap at a word space; a few dummy COMP squares land in that gap.
    mk = R.marker_layers()
    cell.shapes(ly.layer(*mk["PMNDMY"])).insert(db.Box(0, 0, int(round(w_um / A.DBU)), int(round(h_um / A.DBU))))
    col_ink = m.sum(0)
    gap_cols = int(NDMY_GAP / A.G)
    if w_um * h_um > NDMY_TILE_MAX:
        lo, hi = int(0.35 * W), int(0.65 * W)
        sm = np.convolve(col_ink, np.ones(gap_cols) / gap_cols, "same")
        gx = (lo + int(np.argmin(sm[lo:hi]))) * A.G
        g0 = min(max(gx - NDMY_GAP / 2, 0), w_um - NDMY_GAP); g1 = g0 + NDMY_GAP
        tiles = [(0.0, 0.0, g0, h_um), (g1, 0.0, w_um, h_um)]
        assert all((t[2] - t[0]) * (t[3] - t[1]) <= NDMY_TILE_MAX for t in tiles), tiles
    else:
        tiles = [(0.0, 0.0, w_um, h_um)]
    for t in tiles:
        cell.shapes(ly.layer(*mk["NDMY"])).insert(db.Box(*[int(round(v / A.DBU)) for v in t]))
    opt = db.SaveLayoutOptions(); opt.format = "GDS2"; opt.gds2_max_vertex_count = 4000
    ly.write(os.path.join(a.out, "papst_text.gds"), opt)
    st = {"text": a.text, "layer": a.layer, "gds": list(ln[R.NAME_OF[a.layer]]), "cap_height_um": a.cap_um, "size_um": [w_um, h_um], "polygons": reg.count(),
          "vertices": sum(p.num_points() for p in reg.each()), "area_um2": reg.area() * 1e-6, "relief_cuts": cuts, "repair_marker_counts": log + log2,
          "markers": {"PMNDMY": [0, 0, w_um, h_um], "NDMY_tiles": [list(t) for t in tiles]}}
    json.dump(st, open(os.path.join(a.out, "papst_stats.json"), "w"), indent=1)
    print(json.dumps({k: st[k] for k in ("size_um", "polygons", "vertices", "area_um2", "relief_cuts")}))
    Image.fromarray((m * 255).astype(np.uint8)).save(os.path.join(a.out, "papst_preview.png"))


if __name__ == "__main__":
    main()
