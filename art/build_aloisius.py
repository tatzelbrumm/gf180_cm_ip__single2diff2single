#!/usr/bin/env python3
"""Aloisius (QSL card with wings) as GF180 layout art: colour classes -> Poly2 / Metal1..Metal5 polygons -> art/aloisius_art.gds (cell aloisius_art).

usage: build_aloisius.py [--height-um H]      H = height of the whole art (default: half the height of slot 16, read from the harness wrapper GDS)

Cell frame: lower-left corner of the art's ink box = (0, 0).  Placement in slot 16 is done by merge_slot16.py (floorplan.json).
Layers carried by the colours (LAYER_OF, chosen from the contact analysis of segment_card.py: colours that touch (within 0.7 um) never share a layer):
"""
import argparse, json, os, sys
import numpy as np, cv2
from PIL import Image
import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gf180_rules as R, artlib as A, segment_card as S

LAYER_OF = {"black": "Metal1", "brown": "Metal2", "grey": "Metal2", "yellow": "Metal3", "blue": "Metal3", "orange": "Metal4", "skin": "Metal5", "red": "Metal5"}
KERNEL = {"Poly2": (8, 1), "Metal1": (9, 1), "Metal2": (9, 1), "Metal3": (9, 1), "Metal4": (9, 1), "Metal5": (15, 1)}   # (n, chamfer) cells of 0.05 um; Metal5 = top metal, 0.44 / 0.46 / 0.6 um
SLOT_WRAPPER = os.environ.get("SLOT16_WRAPPER", "/home/user/tatzelbrumm/gf180mcu_ocd_chipalooza/gds/slot16_wrapper.gds")
CELL = "aloisius_art"
NDMY_TILE_MAX = 14500.0       # um2 (DE.3 allows 15000 um2 per NDMY shape)
NDMY_GAP = 20.05              # um (DE.4: NDMY shapes closer than 20 um are merged)


def slot_height_um():
    ly = db.Layout(); ly.read(SLOT_WRAPPER)
    top = ly.top_cells()[0]
    return top.bbox().height() * ly.dbu


def ndmy_tiles(w, h, gap_y):
    """NDMY boxes (um, cell frame) covering the art box w x h with at most NDMY_TILE_MAX each; one gap of NDMY_GAP um centred at gap_y."""
    if w * h <= NDMY_TILE_MAX:
        return [(0.0, 0.0, w, h)]
    g0 = min(max(gap_y - NDMY_GAP / 2, 0.0), h - NDMY_GAP); g1 = g0 + NDMY_GAP
    t = [(0.0, 0.0, w, g0), (0.0, g1, w, h)]
    assert all((b[2] - b[0]) * (b[3] - b[1]) <= NDMY_TILE_MAX for b in t), "tiles too big: gap position gives an oversize NDMY"
    return t


def grid_classes(height_um):
    """Colour classes of the composed card, resampled to the 0.05 um grid at the scale that makes the ink box height_um tall.
    Returns (source label map, grid label map (argmax of the resized one-hot masks, so classes partition the area), um per source pixel, W, H, ink box px)."""
    rgb = np.array(Image.open(os.path.join(HERE, "source/card_winged.png")).convert("RGB"))
    layers = dict(np.load(os.path.join(HERE, "source/card_layers.npz")))
    cls = S.classify(rgb, layers)
    ys, xs = np.where(cls > 0)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1
    um_px = height_um / (y1 - y0)                      # um per source pixel: ink height = height_um
    f = um_px / A.G                                    # grid cells per source pixel
    W = int(np.ceil((x1 - x0) * f)); H = int(np.ceil((y1 - y0) * f))
    onehot = np.stack([cv2.resize((cls[y0:y1, x0:x1] == i).astype(np.float32), (W, H), interpolation=cv2.INTER_AREA) for i in range(len(S.CLASSES))])
    return cls, onehot.argmax(0), um_px, W, H, (x0, y0, x1, y1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--height-um", type=float, default=None)
    ap.add_argument("--out", default=HERE)
    a = ap.parse_args()
    height_um = a.height_um or slot_height_um() / 2
    cls, grid_cls, um_px, W, H, ink = grid_classes(height_um)
    x0, y0, x1, y1 = ink
    art_w, art_h = W * A.G, H * A.G
    rules = R.layer_rules()
    ln = R.layer_numbers()
    ly = db.Layout(); ly.dbu = A.DBU
    cell = ly.create_cell(CELL)
    stats = {"height_um_requested": height_um, "um_per_px": um_px, "art_size_um": [art_w, art_h], "ink_box_px": [int(v) for v in ink], "layers": {}, "classes": {}}
    per_layer = {}
    for c, L in LAYER_OF.items():
        per_layer[L] = per_layer.get(L, np.zeros((H, W), bool)) | (grid_cls == S.CLASSES.index(c))
    pad = 60
    for L in R.ART_LAYERS:
        if L not in per_layer:
            continue
        n, ch = KERNEL[L]
        K = A.kernel(n, ch)
        flat = (n - 2 * ch) * A.G
        assert flat >= rules[L]["w"] + 0.01 and flat >= rules[L].get("s_wide", rules[L]["s"]) + 0.01, (L, flat)
        m = A.conform(np.pad(per_layer[L], pad), K, min_cells=int(1.5 * rules[L].get("area", 0.2) / A.G ** 2))[pad:-pad, pad:-pad]
        reg = A.mask_to_region(m)
        w_um = rules[L]["w"]; s_um = max(rules[L]["s"], rules[L].get("s_wide", 0))
        reg, log = A.repair(reg, w_um, s_um)
        assert log[-1] == 0, (L, log)
        cuts = 0
        if L != "Poly2":                               # MSLOT.1 applies to the metals
            reg, cuts = A.relief_cuts(reg)
            reg, log2 = A.repair(reg, w_um, s_um)
            assert log2[-1] == 0, (L, log2)
            assert A.wide_metal(reg).is_empty(), L
            log = log + log2
        cell.shapes(ly.layer(*ln[R.NAME_OF[L]])).insert(reg)
        src = np.zeros((H, W), bool)
        for c, LL in LAYER_OF.items():
            if LL == L:
                src |= grid_cls == S.CLASSES.index(c)
        raster = A.mask_to_region(src)
        iou = (reg & raster).area() / max(1, (reg | raster).area())
        stats["layers"][L] = {"gds": list(ln[R.NAME_OF[L]]), "colours": [c for c, LL in LAYER_OF.items() if LL == L], "polygons": reg.count(),
                              "vertices": sum(p.num_points() for p in reg.each()), "area_um2": reg.area() * 1e-6, "relief_cuts": cuts,
                              "repair_marker_counts": log, "iou_with_source_mask": iou}
    # dummy-fill exclusion markers (see ART_NOTES.md): PMNDMY over the art box, NDMY tiles
    row_ink = (grid_cls > 0).sum(1)
    mid = np.arange(H); band = (mid > 0.35 * H) & (mid < 0.65 * H)
    gap_row = mid[band][np.argmin(np.convolve(row_ink, np.ones(int(NDMY_GAP / A.G)) / int(NDMY_GAP / A.G), "same")[band])]
    gap_y = art_h - gap_row * A.G                      # row 0 is the top
    tiles = ndmy_tiles(art_w, art_h, gap_y)
    mk = R.marker_layers()
    cell.shapes(ly.layer(*mk["PMNDMY"])).insert(db.Box(0, 0, int(round(art_w / A.DBU)), int(round(art_h / A.DBU))))
    for t in tiles:
        cell.shapes(ly.layer(*mk["NDMY"])).insert(db.Box(*[int(round(v / A.DBU)) for v in t]))
    stats["markers"] = {"PMNDMY": [0, 0, art_w, art_h], "NDMY_tiles": [list(t) for t in tiles]}
    for c in S.CLASSES[1:]:
        stats["classes"][c] = {"area_um2_source": float((cls == S.CLASSES.index(c)).sum() * um_px ** 2), "layer": LAYER_OF[c]}
    opt = db.SaveLayoutOptions(); opt.format = "GDS2"; opt.gds2_max_vertex_count = 4000
    ly.write(os.path.join(a.out, "aloisius_art.gds"), opt)
    json.dump(stats, open(os.path.join(a.out, "aloisius_stats.json"), "w"), indent=1)
    print(json.dumps({k: stats[k] for k in ("um_per_px", "art_size_um")}))
    for L, v in stats["layers"].items():
        print(f"{L:7s} {v['colours']} polys {v['polygons']} verts {v['vertices']} area {v['area_um2']:.0f} cuts {v['relief_cuts']} IoU {v['iou_with_source_mask']:.3f}")


if __name__ == "__main__":
    main()
