#!/usr/bin/env python3
"""Logo picture (art/source/psu_logo.png, 318 x 158 px, user's own logo) -> GF180 layout art: art/tughra_art.gds (cell tughra_art; the name is historical,
the task named it so), floating metal, no vias.

usage: PDK_DRC_DIR=... build_tughra.py [--height-um H] [--out DIR]
Steps: crop the blue square (white canvas margins are not drawn) -> four tones (k-means centres refined on the picture) -> remove the anti-aliasing halos
(steel-coloured pixels between two other tones) -> one-hot maps, blurred and upsampled onto the 0.05 um grid, argmax = smooth partition without gaps or overlaps ->
per layer: width floor (>= 1.5 x min width), spacing without welding (tughra_artlib.conform_lines), Euclidean width / space repair, MSLOT.1 relief cuts.
H defaults to 80 % of the height of the free rectangle in art/free_space.json.  Cell frame: lower-left corner of the art box = (0, 0).
"""
import argparse, json, os, sys
import numpy as np, cv2
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tughra_rules as R, tughra_artlib as A

SRC = os.path.join(HERE, "source", "psu_logo.png")
# Aloisius style (see art/aloisius-qsl ART_LAYERS.md): the layers of the chip are the layers of the picture, back to front; what lies on something leaves that
# solid underneath; white (cream) is bare.  Metal5 (0.44 / 0.46 um) stays unused: the fine details (text, hatching) are bare lines in the plates here.
PLATES = {"Metal1": ("sky", "steel", "navy", "detail"),   # the blue field: one plate under everything that is not the bare white cloth (also under the lettering)
          "Metal2": ("steel", "navy"),                    # the steel-blue shadows of the cloth: one plate under the navy
          "Metal3": ("navy",),                            # the navy shadows (face, headband)
          "Metal4": ("detail",)}                          # lettering "PSU.1998", the bar, hatching: small white charges lying on the field, one level above it
INIT_RGB = {"sky": (8, 152, 200), "steel": (104, 136, 184), "navy": (24, 72, 104), "cream": (248, 248, 216)}
KERNEL = {"Metal4": {"open": (11, 1), "close": (9, 1)},
          "Metal1": {"open": (9, 1), "close": (9, 1)},        # open flat 0.35 um (1.52 x 0.23); space 0.30 -> flat 0.35
          "Metal2": {"open": (11, 1), "close": (9, 1)},       # open flat 0.45 um (1.6 x 0.28)
          "Metal3": {"open": (11, 1), "close": (9, 1)}}
SLOT_UM = 0.6             # width of the MSLOT.1 relief slits (the spacing rule is 0.30 um)
CELL = "tughra_art"
BLUR_PX = 0.6


def segment():
    """Returns (label map (h, w) with indices into NAMES, NAMES, centres rgb, crop box)."""
    bgr = cv2.imread(SRC)
    m = (bgr[:, :, 0].astype(int) - bgr[:, :, 2].astype(int)) > 40
    ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min() + 1, xs.max(), ys.min(), ys.max() + 1        # inside the 1 px anti-aliased rim of the square
    sq = bgr[y0:y1, x0:x1]
    names = list(INIT_RGB)                                                   # sky, steel, navy, cream
    lab = cv2.cvtColor(sq, cv2.COLOR_BGR2LAB).astype(np.float32).reshape(-1, 3)
    cen = np.array([cv2.cvtColor(np.uint8([[INIT_RGB[k][::-1]]]), cv2.COLOR_BGR2LAB).astype(np.float32)[0, 0] for k in names])
    for _ in range(5):                                                       # Lloyd steps: refine the four centres on the picture
        lb = np.argmin(((lab[:, None, :] - cen[None]) ** 2).sum(2), axis=1)
        cen = np.array([lab[lb == i].mean(0) if (lb == i).any() else cen[i] for i in range(4)])
    d = ((lab[:, None, :] - cen[None]) ** 2).sum(2)
    L = np.argmin(d, axis=1).reshape(sq.shape[:2])
    labf = lab.reshape(sq.shape[0], sq.shape[1], 3)
    # anti-aliasing: pixels far from every tone are mixtures (a sky-coloured line between cream and steel, a steel line between cream and navy ...).
    # Each takes the nearest tone among the confident pixels of its 5 x 5 neighbourhood.
    dmin = np.sqrt(d.min(1)).reshape(L.shape)
    conf = dmin < 12.0
    out = L.copy()
    for y in range(L.shape[0]):
        for x in range(L.shape[1]):
            if conf[y, x]:
                continue
            ys, xs = slice(max(y - 2, 0), y + 3), slice(max(x - 2, 0), x + 3)
            cand = set(np.unique(L[ys, xs][conf[ys, xs]]).tolist())
            if cand:
                out[y, x] = min(cand, key=lambda c: ((labf[y, x] - cen[c]) ** 2).sum())
    L = out
    # cream = white.  Large cream areas (the cloth: >= 700 px or touching the picture edge) are bare plate openings.  Small white shapes inside the field
    # (the letters, the bar, hatching stripes, specks) are charges lying on the field: index 4 "detail", drawn one level above the plate (lettering rule of the Aloisius art).
    cream = (L == names.index("cream")).astype(np.uint8)
    n_, cl, cs, _ = cv2.connectedComponentsWithStats(cream, connectivity=8)
    for j in range(1, n_):
        x, y, w_, h_, ar = cs[j]
        border = x == 0 or y == 0 or x + w_ == L.shape[1] or y + h_ == L.shape[0]
        if not (border or ar >= 700):
            L[cl == j] = 4
    # tiny marks of the lettering (the full stop of "PSU.1998" is one source pixel) get 2 x 2 px = 1.6 um, otherwise the smoothing dissolves them
    n_, cl, cs, _ = cv2.connectedComponentsWithStats((L == 4).astype(np.uint8), connectivity=8)
    for j in range(1, n_):
        x, y, w_, h_, ar = cs[j]
        if ar <= 2:
            blk = L[y:y + 2, x:x + 2]
            blk[blk == 0] = 4
    names = ["sky", "steel", "navy", "cloth", "detail"]
    return L, names, [INIT_RGB[k] for k in ("sky", "steel", "navy", "cream", "cream")], (int(x0), int(y0), int(x1), int(y1)), sq


def grid_masks(height_um):
    L, names, rgb, box, sq = segment()
    h, w = L.shape
    f = height_um / (h * A.G)                       # grid cells per source pixel
    W = int(round(w * f)); H = int(round(h * f))
    maps = []
    for i in range(len(names)):
        g = cv2.GaussianBlur((L == i).astype(np.float32), (0, 0), BLUR_PX)
        maps.append(cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC))
    arg = np.argmax(np.stack(maps), axis=0)
    tone = {n: arg == i for i, n in enumerate(names)}
    plates = {}
    for lay, ts in PLATES.items():
        m = np.zeros((H, W), bool)
        for t in ts:
            m |= tone[t]
        plates[lay] = m
    return plates, height_um / h, W, H, box, L, names


def slot_columns(mask, reg, slot_cells):
    """MSLOT.1: cut vertical slits (SLOT_UM wide) in the raster through every place where a 30 x 30 um square of metal still fits."""
    res = A.wide_metal(reg)
    n_, lab, st, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), connectivity=4)
    cut = 0
    for p in res.each():
        b = p.bbox()
        cx = int(round((b.left + b.right) / 2 / (A.G / A.DBU)))
        cy = int(round((mask.shape[0]) - (b.bottom + b.top) / 2 / (A.G / A.DBU)))
        cy = min(max(cy, 0), mask.shape[0] - 1)
        j = lab[cy, min(max(cx, 0), mask.shape[1] - 1)]
        if j == 0:
            continue
        r0, r1 = st[j, 1], st[j, 1] + st[j, 3]
        mask[r0:r1, max(cx - slot_cells // 2, 0):cx + slot_cells // 2 + 1] = False
        cut += 1
    return cut


def build_layer(mask, L, rules):
    pad = 60
    kern = KERNEL[L]
    Ko = A.kernel(*kern["open"]); flat_o = (kern["open"][0] - 2 * kern["open"][1]) * A.G
    assert flat_o >= 1.5 * rules["w"] - 1e-9, (L, flat_o)
    s_um = max(rules["s"], rules.get("s_wide", 0))
    flat_c = (kern["close"][0] - 2 * kern["close"][1]) * A.G
    assert flat_c >= s_um + 0.01 - 1e-9, (L, flat_c, s_um)
    mask = mask.copy(); slots = 0; slot_cells = int(round(SLOT_UM / A.G)) | 1
    for rnd in range(10):                         # conform, test MSLOT.1, slit the raster where a 30 x 30 um square fits, again
        m = A.conform_lines(np.pad(mask, pad), Ko, A.kernel(*kern["close"]), int(np.ceil((s_um + 0.01) / A.G - 1e-9)),
                            int(1.5 * rules.get("area", 0.2) / A.G ** 2))[pad:-pad, pad:-pad]
        reg = A.mask_to_region(m)
        if A.wide_metal(reg).is_empty():
            break
        slots += slot_columns(mask, reg, slot_cells)
    reg, log = A.repair(reg, rules["w"], s_um)
    assert log[-1] == 0, (L, log)
    assert A.wide_metal(reg).is_empty(), (L, "MSLOT.1 residue after repair")
    return reg, log, slots, s_um, flat_o


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--height-um", type=float, default=None); ap.add_argument("--out", default=HERE)
    a = ap.parse_args()
    fs = json.load(open(os.path.join(HERE, "free_space.json")))
    fr = fs["common_best_rect_um"]
    height_um = a.height_um or 0.8 * (fr[3] - fr[1])
    masks, um_px, W, H, box, Lmap, names = grid_masks(height_um)
    art_w, art_h = W * A.G, H * A.G
    rules = R.layer_rules(); ln = R.layer_numbers()
    ly = db.Layout(); ly.dbu = A.DBU
    cell = ly.create_cell(CELL)
    stats = {"height_um": height_um, "um_per_px": um_px, "art_size_um": [art_w, art_h], "source_crop_px": list(box), "grid_um": A.G, "layers": {},
             "tone_pixels": {n: int((Lmap == i).sum()) for i, n in enumerate(names)}}
    np.save(os.path.join(HERE, "tughra_work", "logo_labels.npy"), Lmap)
    for L in PLATES:
        reg, log, cuts, s_um, flat_o = build_layer(masks[L], L, rules[L])
        cell.shapes(ly.layer(*ln[R.NAME_OF[L]])).insert(reg)
        raster = A.mask_to_region(masks[L])
        stats["layers"][L] = {"gds": list(ln[R.NAME_OF[L]]), "tones": list(PLATES[L]), "polygons": reg.count(),
                              "vertices": sum(p.num_points() for p in reg.each()), "area_um2": reg.area() * 1e-6, "slot_slits": cuts,
                              "closed_loops": int(sum(p.holes() for p in reg.each())), "repair_marker_counts": log,
                              "min_width_rule_um": rules[L]["w"], "width_floor_um": flat_o, "spacing_used_um": s_um,
                              "source_area_um2": raster.area() * 1e-6, "iou_with_source_mask": (reg & raster).area() / max(1, (reg | raster).area()),
                              "area_added_vs_source_um2": (reg - raster).area() * 1e-6, "area_dropped_vs_source_um2": (raster - reg).area() * 1e-6}
    mk = R.marker_layers()
    cell.shapes(ly.layer(*mk["PMNDMY"])).insert(db.Box(0, 0, int(round(art_w / A.DBU)), int(round(art_h / A.DBU))))
    # the art's own regular active background (COMP + Pplus) as in the Aloisius art: the dummy COMP fill stays out of the box without an NDMY gap
    stats["markers"] = {"PMNDMY": [0, 0, art_w, art_h], "active_background": A.active_background(cell, ly, art_w, art_h)}
    opt = db.SaveLayoutOptions(); opt.format = "GDS2"; opt.gds2_max_vertex_count = 4000
    ly.write(os.path.join(a.out, "tughra_art.gds"), opt)
    json.dump(stats, open(os.path.join(a.out, "tughra_stats.json"), "w"), indent=1)
    low = [L for L, v in stats["layers"].items() if v["iou_with_source_mask"] < 0.7]
    assert not low, f"layers not sitting on their source mask (IoU < 0.7): {low}"
    print(json.dumps({k: stats[k] for k in ("height_um", "um_per_px", "art_size_um", "tone_pixels")}))
    for L, v in stats["layers"].items():
        print(f"{L:7s} {'+'.join(v['tones']):16s} polys {v['polygons']} verts {v['vertices']} area {v['area_um2']:.0f} slits {v['slot_slits']} loops {v['closed_loops']} IoU {v['iou_with_source_mask']:.3f}")


if __name__ == "__main__":
    main()
