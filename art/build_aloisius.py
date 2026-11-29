#!/usr/bin/env python3
"""Aloisius (QSL card with wings) as GF180 layout art -> art/aloisius_art.gds (cell aloisius_art).

usage: build_aloisius.py [--height-um H]      H = height of the whole art (default: half the height of slot 16, read from the harness wrapper GDS)

The layers follow the layering of the picture itself (semantic.py), back to front, each tincture a solid, contiguous area:

  Metal1  the rearmost things: the bear (proper), the wings (solid shapes with feather slots), the shadowed undersides of the scroll
  Metal2  Aloisius' skin; the face is one solid plate under all its features
  Metal3  gules: his red porter's cap, the pack on the bear, the tongues
  Metal4  or: the label band on the cap, the beer, the lettering on the pack
  Metal5  sable, the line work on top of everything: all outlines, hair, moustache, and every black lettering
          ("Luhja, sag i!", ALOISIUS, HB, the motto, DM 6 ET)
  argent  (white: shirt, foam, scroll) is no metal at all, enclosed by its outline.

Aloisius himself is not traced from the bitmap but redrawn in ligne claire (aloisius_vector.py); prepare_card.py composes him into the card.
What lies on something else leaves that solid underneath: the cap runs through under the label band, the band under ALOISIUS, the pack under its lettering, the mug under HB.
Cell frame: lower-left corner of the art's box = (0, 0).  Placement in slot 16: merge_slot16.py (floorplan.json).
"""
import argparse, json, os, sys
import numpy as np, cv2
from PIL import Image
import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gf180_rules as R, artlib as A, segment_card as S, semantic as SEM

LAYER_OF = {"brown": "Metal1", "blue": "Metal1", "grey": "Metal1", "skin": "Metal2", "orange": "Metal3", "red": "Metal3", "yellow": "Metal4", "sable": "Metal5"}
TINCTURE = {"brown": "bear proper", "blue": "wings", "grey": "scroll undersides", "skin": "carnation", "orange": "gules (cap)", "red": "gules (pack, tongue)",
            "yellow": "or", "sable": "sable"}
# Morphology kernels (n, chamfer) in cells of 0.05 um; a kernel's flat is n - 2c cells.  "open" sets the width floor (flat >= minimum width), "close" the
# spacing (flat >= minimum space).  Metal5 is the top metal: 0.44 um wide, 0.46 um apart; 0.6 um apart only next to metal wider than 10 um ("close_wide").
KERNEL = {L: {"open": (9, 1), "close": (9, 1)} for L in ("Poly2", "Metal1", "Metal2", "Metal3", "Metal4")}
KERNEL["Metal5"] = {"open": (11, 1), "close": (13, 1), "close_wide": (15, 1)}
SLOT_WRAPPER = os.environ.get("SLOT16_WRAPPER", "/home/user/tatzelbrumm/gf180mcu_ocd_chipalooza/gds/slot16_wrapper.gds")
CELL = "aloisius_art"


def slot_height_um():
    ly = db.Layout(); ly.read(SLOT_WRAPPER)
    top = ly.top_cells()[0]
    return top.bbox().height() * ly.dbu


def grid_masks(height_um):
    """Semantic masks of the composed card resampled to the 0.05 um grid at the scale that makes the art height_um tall.
    Returns ({tincture: bool grid mask}, um per source pixel, W, H, box px)."""
    rgb = np.array(Image.open(os.path.join(HERE, "source/card_winged.png")).convert("RGB"))
    layers = dict(np.load(os.path.join(HERE, "source/card_layers.npz")))
    sem = SEM.build(rgb, layers)
    names = [k for k in sem if not k.startswith("_")]
    anym = np.zeros(rgb.shape[:2], bool)
    for k in names:
        anym |= sem[k]
    ys, xs = np.where(anym)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1
    um_px = height_um / (y1 - y0)
    f = um_px / A.G
    W = int(np.ceil((x1 - x0) * f)); H = int(np.ceil((y1 - y0) * f))
    out = {k: cv2.resize(sem[k][y0:y1, x0:x1].astype(np.float32), (W, H), interpolation=cv2.INTER_AREA) >= 0.5 for k in names}
    return out, um_px, W, H, (x0, y0, x1, y1)


def build_layer(mask, L, rules):
    """Raster mask -> DRC-conform Region of layer L.  Returns (region, repair log, relief cuts, kernels used, wider than 10 um?)."""
    pad = 60
    kern = dict(KERNEL[L])
    Ko = A.kernel(*kern["open"]); flat_o = (kern["open"][0] - 2 * kern["open"][1]) * A.G
    assert flat_o >= rules["w"] + 0.01 - 1e-9, (L, flat_o)
    for attempt in range(2):
        n, ch = kern["close"]
        flat = (n - 2 * ch) * A.G
        s_um = max(rules["s"], rules.get("s_wide", 0)) if attempt else rules["s"]
        m = A.conform_lines(np.pad(mask, pad), Ko, A.kernel(n, ch), int(np.ceil((s_um + 0.01) / A.G - 1e-9)),
                            int(1.5 * rules.get("area", 0.2) / A.G ** 2))[pad:-pad, pad:-pad]
        reg = A.mask_to_region(m)
        wide = not A.wide_metal(reg, 10.0).is_empty()           # metal wider than 10 um in both directions: the "space to wide metal" rule applies
        if not wide or attempt:
            break
        if max(rules["s"], rules.get("s_wide", 0)) <= rules["s"] and flat >= rules["s"] + 0.01 - 1e-9:
            break
        kern["close"] = kern.get("close_wide", kern["close"])   # once more with the wide-metal spacing
    s_um = max(rules["s"], rules.get("s_wide", 0)) if wide else rules["s"]
    assert (kern["close"][0] - 2 * kern["close"][1]) * A.G >= s_um + 0.01 - 1e-9, (L, kern, s_um)
    reg, log = A.repair(reg, rules["w"], s_um)
    assert log[-1] == 0, (L, log)
    cuts = 0
    if L != "Poly2":                                            # MSLOT.1: no metal wider than 30 um without slots
        reg, cuts = A.relief_cuts(reg)
        reg, log2 = A.repair(reg, rules["w"], s_um)
        assert log2[-1] == 0 and A.wide_metal(reg).is_empty(), (L, log2)
        log = log + log2
    return reg, log, cuts, kern, wide


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--height-um", type=float, default=None)
    ap.add_argument("--out", default=HERE)
    a = ap.parse_args()
    height_um = a.height_um or slot_height_um() / 2
    masks, um_px, W, H, box = grid_masks(height_um)
    art_w, art_h = W * A.G, H * A.G
    rules = R.layer_rules(); ln = R.layer_numbers()
    ly = db.Layout(); ly.dbu = A.DBU
    cell = ly.create_cell(CELL)
    stats = {"height_um_requested": height_um, "um_per_px": um_px, "art_size_um": [art_w, art_h], "box_px": [int(v) for v in box], "layers": {}, "tinctures": {}}
    per_layer = {}
    for c, L in LAYER_OF.items():
        per_layer[L] = per_layer.get(L, np.zeros((H, W), bool)) | masks[c]
        stats["tinctures"][c] = {"layer": L, "what": TINCTURE[c], "area_um2_source": float(masks[c].sum() * A.G ** 2)}
    for L in R.ART_LAYERS:
        if L not in per_layer:
            continue
        reg, log, cuts, kern, wide = build_layer(per_layer[L], L, rules[L])
        cell.shapes(ly.layer(*ln[R.NAME_OF[L]])).insert(reg)
        raster = A.mask_to_region(per_layer[L])
        loops = sum(p.holes() for p in reg.each())
        stats["layers"][L] = {"gds": list(ln[R.NAME_OF[L]]), "tinctures": [c for c, LL in LAYER_OF.items() if LL == L], "polygons": reg.count(),
                              "vertices": sum(p.num_points() for p in reg.each()), "area_um2": reg.area() * 1e-6, "relief_cuts": cuts,
                              "kernel_cells": {k: list(v) for k, v in kern.items() if k != "close_wide"}, "wider_than_10um": bool(wide), "closed_loops": int(loops),
                              "repair_marker_counts": log, "iou_with_source_mask": (reg & raster).area() / max(1, (reg | raster).area())}
    # No dummy fill in the art box (ART_NOTES.md): PMNDMY keeps Poly2 and metal fill out; the art's own regular active pattern keeps the dummy COMP out
    # (an NDMY marker of this size would have to be split, with a 20 um gap across the picture).
    mk = R.marker_layers()
    cell.shapes(ly.layer(*mk["PMNDMY"])).insert(db.Box(0, 0, int(round(art_w / A.DBU)), int(round(art_h / A.DBU))))
    stats["markers"] = {"PMNDMY": [0, 0, art_w, art_h], "active_background": A.active_background(cell, ly, art_w, art_h)}
    opt = db.SaveLayoutOptions(); opt.format = "GDS2"; opt.gds2_max_vertex_count = 4000
    ly.write(os.path.join(a.out, "aloisius_art.gds"), opt)
    for L, v in stats["layers"].items():
        assert v["iou_with_source_mask"] > 0.85, f"{L}: the layer does not sit on its source mask (IoU {v['iou_with_source_mask']:.3f}): registration or processing error"
    json.dump(stats, open(os.path.join(a.out, "aloisius_stats.json"), "w"), indent=1)
    print(json.dumps({k: stats[k] for k in ("um_per_px", "art_size_um")}))
    for L, v in stats["layers"].items():
        print(f"{L:7s} {v['tinctures']} polys {v['polygons']} verts {v['vertices']} area {v['area_um2']:.0f} cuts {v['relief_cuts']} loops {v['closed_loops']} kernel {v['kernel_cells']} wide {v['wider_than_10um']} IoU {v['iou_with_source_mask']:.3f}")


if __name__ == "__main__":
    main()
