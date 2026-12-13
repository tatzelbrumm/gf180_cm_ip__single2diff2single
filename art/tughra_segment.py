#!/usr/bin/env python3
"""Segment the calligraphy picture by colour (art/source/calligraphy.png, legend row cut off) and measure the strokes.

usage: tughra_segment.py [--out art/tughra_work]
Writes <out>/classes.npz (bool masks per colour, rows top-down, picture pixels), <out>/classes.png (check picture), <out>/segment_stats.json.
Classification: Lab a/b angle against the six legend-square colours (the picture's own legend gives the prototypes), ink = chroma > 14,
then a majority filter over the label map and removal of specks (anti-aliasing and crossings make single wrong pixels).
"""
import argparse, json, os
import numpy as np, cv2
from skimage.morphology import skeletonize

HERE = os.path.dirname(os.path.abspath(__file__))
CUT_Y = 890                      # rows >= CUT_Y are the legend row (squares + labels start at y ~ 897-909) and are not drawn
LEGEND = {"red": (223, 925), "green": (412, 925), "orange": (667, 925), "purple": (872, 925), "blue": (1160, 925), "gold": (1470, 925)}   # centre of the legend squares (x, y)
NAMES = ["red", "blue", "green", "orange", "purple", "gold"]
CHROMA_MIN = 14
SPECK_PX = 12


def classify(bgr_full):
    rgb = bgr_full[:, :, ::-1]
    proto = {}
    for k, (x, y) in LEGEND.items():
        c = np.median(rgb[y - 6:y + 6, x - 6:x + 6].reshape(-1, 3), axis=0).astype(np.uint8)
        lab = cv2.cvtColor(c.reshape(1, 1, 3)[:, :, ::-1].copy(), cv2.COLOR_BGR2LAB).astype(float)[0, 0]
        proto[k] = (c.tolist(), float(np.degrees(np.arctan2(lab[2] - 128, lab[1] - 128))))
    bgr = bgr_full[:CUT_Y]
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(float)
    a, b = lab[:, :, 1] - 128, lab[:, :, 2] - 128
    ink = np.hypot(a, b) > CHROMA_MIN
    ang = np.degrees(np.arctan2(b, a))
    pang = np.array([proto[k][1] for k in NAMES])
    d = np.abs(((ang[..., None] - pang + 180) % 360) - 180)
    cls = np.argmin(d, axis=2)
    cls[~ink] = -1
    # majority filter inside the ink
    cnt = np.stack([cv2.boxFilter((cls == i).astype(np.float32), -1, (5, 5), normalize=False) for i in range(len(NAMES))], axis=2)
    maj = np.argmax(cnt, axis=2)
    ink_d = cv2.dilate(ink.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0      # the majority may extend the ink by one pixel at most; keep to ink
    cls2 = np.where(ink, maj, -1)
    masks = {}
    for i, k in enumerate(NAMES):
        m = (cls2 == i).astype(np.uint8)
        n, lab_, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
        keep = np.zeros(m.shape, bool)
        for j in range(1, n):
            if st[j, 4] >= SPECK_PX:
                keep |= lab_ == j
        masks[k] = keep
    return masks, proto


def stroke_widths(mask):
    """Stroke width (px) along the skeleton, tips excluded (within 8 px of a skeleton end point); returns percentiles."""
    m = mask.astype(np.uint8)
    dt = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    sk = skeletonize(mask)
    nb = cv2.filter2D(sk.astype(np.uint8), -1, np.ones((3, 3), np.float32), borderType=cv2.BORDER_CONSTANT) - sk
    ends = sk & (nb == 1)
    near_end = cv2.dilate(ends.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))) > 0
    w = 2 * dt[sk & ~near_end]
    if len(w) == 0:
        return {}
    return {"p5": float(np.percentile(w, 5)), "p25": float(np.percentile(w, 25)), "median": float(np.median(w)), "p95": float(np.percentile(w, 95)), "skeleton_px": int(len(w))}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=os.path.join(HERE, "tughra_work")); a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    bgr_full = cv2.imread(os.path.join(HERE, "source", "calligraphy.png"))
    masks, proto = classify(bgr_full)
    np.savez_compressed(os.path.join(a.out, "classes.npz"), **masks)
    allm = np.zeros_like(masks["red"])
    for m in masks.values():
        allm |= m
    ys, xs = np.where(allm)
    st = {"picture_px": [bgr_full.shape[1], bgr_full.shape[0]], "cut_y": CUT_Y, "ink_bbox_px": [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1],
          "prototypes_rgb_angle": proto, "colours": {}, "contact_px": {}}
    for k in NAMES:
        m = masks[k]; yy, xx = np.where(m)
        st["colours"][k] = {"area_px": int(m.sum()), "bbox_px": [int(xx.min()), int(yy.min()), int(xx.max()) + 1, int(yy.max()) + 1], "width_px": stroke_widths(m)}
    # contacts: pixels of B within r px of A
    for r in (1, 3):
        K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
        for i, p in enumerate(NAMES):
            dp = cv2.dilate(masks[p].astype(np.uint8), K) > 0
            for q in NAMES[i + 1:]:
                st["contact_px"].setdefault(f"{p}-{q}", {})[f"within_{r}px"] = int((dp & masks[q]).sum())
    json.dump(st, open(os.path.join(a.out, "segment_stats.json"), "w"), indent=1)
    cols = {"red": (44, 15, 182), "green": (19, 120, 10), "orange": (1, 108, 222), "purple": (169, 30, 104), "blue": (195, 110, 0), "gold": (5, 170, 215)}
    out = np.full(bgr_full[:CUT_Y].shape, 255, np.uint8)
    for k in NAMES:
        out[masks[k]] = cols[k]
    cv2.imwrite(os.path.join(a.out, "classes.png"), out)
    print(json.dumps(st, indent=1))


if __name__ == "__main__":
    main()
