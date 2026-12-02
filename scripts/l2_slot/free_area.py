#!/usr/bin/env python3
"""Free-area map of slot_16 (session l2-slot, coordinator 2026-12-02 14:32, change of course to standard 75 um pads).

Occupied = every shape of the slot on any layer except the PR boundary (0/0), labels (x/10) and the fill-exclusion
markers PMNDMY (152/5) and NDMY (111/5), grown by a halo; aloisius_art's box is occupied whole (COMMON_RULES: nothing
goes there). Two maps:
  outside the art box: free of any layer;
  under the art box:   free of devices and Metal1..Metal3 (Metal4 is the shield, Metal5 the art: no new use).
Free space is rasterised (0.5 um) and cut into maximal rectangles, largest first, down to MIN_AREA. For each: size,
Manhattan distance and a path length around aloisius_art (the only obstacle every metal must avoid) to the pins of
both pads on the west edge, for the standard 75 um pads (art slot 0033b25 labels) and the current wide-pad pins.

    python3 scripts/l2_slot/free_area.py <slot_16.gds> <out.md> [<map.png>]
"""
import collections
import os
import sys

import numpy as np
import klayout.db as db

G = 0.5                      # raster (um)
HALO = 1.0                   # clearance around existing shapes (um)
MIN_AREA = 400.0             # smallest rectangle reported (um2)
BOX = (232.0, 187.7, 687.25, 225.05)
ALOISIUS = (70.0, 103.2, 207.3, 310.0)
SKIP = {(0, 0), (152, 5), (111, 5)}
UNDER_BOX_LAYERS_FREE = {46, 41, 81}     # Metal4, Via4, Metal5 do not count under the box
PINS75 = {"s16_an_0": (281.975, 312.355), "s16_an_1": (116.975, 142.355)}     # y ranges, x 0 .. 6.24
PINSNOW = {"s16_an_0": (251.195, 335.505), "s16_an_1": (116.975, 142.355)}


def raster(region, W, H):
    m = np.zeros((int(round(W / G)), int(round(H / G))), bool)
    for poly in region.each():
        for tz in poly.decompose_trapezoids():
            b = tz.bbox()
            i0, i1 = int(np.floor(b.left * 0.001 / G)), int(np.ceil(b.right * 0.001 / G))
            j0, j1 = int(np.floor(b.bottom * 0.001 / G)), int(np.ceil(b.top * 0.001 / G))
            m[max(i0, 0):max(i1, 0), max(j0, 0):max(j1, 0)] = True
    return m


def largest_rect(free):
    """largest all-True axis-aligned rectangle (histogram method): (area_cells, i0, j0, i1, j1) exclusive ends"""
    nx, ny = free.shape
    h = np.zeros(ny, int)
    best = (0, 0, 0, 0, 0)
    for i in range(nx):
        h = np.where(free[i], h + 1, 0)
        st = []
        for j in range(ny + 1):
            cur = h[j] if j < ny else 0
            start = j
            while st and st[-1][1] >= cur:
                s, hh = st.pop()
                a = hh * (j - s)
                if a > best[0]:
                    best = (a, i - hh + 1, s, i + 1, j)
                start = s
            st.append((start, cur))
    return best


def rects(free, min_cells):
    free = free.copy()
    out = []
    while True:
        a, i0, j0, i1, j1 = largest_rect(free)
        if a < min_cells:
            return out
        out.append((i0 * G, j0 * G, i1 * G, j1 * G))
        free[i0:i1, j0:j1] = False


def geodesic(W, H, pins):
    """BFS (1 um grid, 8-neighbour-free Manhattan moves) from the west-edge pin strip, aloisius_art as obstacle"""
    s = 1.0
    nx, ny = int(W / s) + 1, int(H / s) + 1
    blocked = np.zeros((nx, ny), bool)
    a = ALOISIUS
    blocked[int(a[0] / s):int(np.ceil(a[2] / s)), int(a[1] / s):int(np.ceil(a[3] / s))] = True
    dist = np.full((nx, ny), np.inf)
    q = collections.deque()
    for j in range(int(pins[0] / s), int(np.ceil(pins[1] / s)) + 1):
        dist[6, j] = 0.0
        q.append((6, j))
    while q:
        i, j = q.popleft()
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            u, v = i + di, j + dj
            if 0 <= u < nx and 0 <= v < ny and not blocked[u, v] and dist[u, v] == np.inf:
                dist[u, v] = dist[i, j] + s
                q.append((u, v))
    return dist


def main():
    gds, out = sys.argv[1], sys.argv[2]
    ly = db.Layout()
    ly.read(gds)
    t = ly.top_cell()
    bb = t.dbbox()
    W, H = bb.width(), bb.height()
    occ_all, occ_box = db.Region(), db.Region()
    for li in ly.layer_indexes():
        inf = ly.get_info(li)
        if (inf.layer, inf.datatype) in SKIP or inf.datatype == 10:
            continue
        r = db.Region(t.begin_shapes_rec(li))
        occ_all += r
        if inf.layer not in UNDER_BOX_LAYERS_FREE:
            occ_box += r
    h = int(HALO * 1000)
    um = lambda v: int(round(v * 1000))   # noqa: E731
    occ_all = occ_all.merged().sized(h)
    occ_all += db.Region(db.Box(*[um(v) for v in ALOISIUS]))
    occ_box = occ_box.merged().sized(h)
    boxr = db.Region(db.Box(*[um(v) for v in BOX]))
    outline = db.Region(db.Box(0, 0, um(W), um(H)))
    free_out = outline - boxr - occ_all
    free_in = boxr - occ_box
    m_out, m_in = raster(outline - free_out, W, H), raster(outline - free_in, W, H)
    R_out = rects(~m_out, MIN_AREA / G / G)
    R_in = rects(~m_in & raster(boxr, W, H), 50.0 / G / G)
    geo = {k: geodesic(W, H, v) for k, v in PINS75.items()}

    def dist(r, pins):
        x0, y0, x1, y1 = r
        dy = max(0.0, pins[0] - y1, y0 - pins[1])
        return x0 - 6.24 + dy if x0 > 6.24 else dy

    def gd(r, k):
        x0, y0, x1, y1 = r
        d = geo[k][int(x0):int(np.ceil(x1)) + 1, int(y0):int(np.ceil(y1)) + 1]
        return float(d.min()) if d.size else float("inf")
    L = [f"# Free area of slot_16 ({os.path.basename(gds)}), {W:.2f} x {H:.2f} um", "",
         "Generated by `scripts/l2_slot/free_area.py` (raster 0.5 um, halo 1 um around every shape; aloisius_art box "
         "occupied whole). Distances: Manhattan from the rectangle to the pins of a pad (west edge, x 0 .. 6.24), and "
         "the path length around aloisius_art (the one obstacle on every metal), both for the standard 75 um pads "
         f"(pins s16_an_0 at y {PINS75['s16_an_0'][0]:.3f}..{PINS75['s16_an_0'][1]:.3f}, s16_an_1 at "
         f"{PINS75['s16_an_1'][0]:.3f}..{PINS75['s16_an_1'][1]:.3f}). Other blocks are not obstacles for the path "
         "(a route crosses them on a free metal).", "",
         f"Total free area outside the art box (any layer): {free_out.area() / 1e6:.0f} um2; in rectangles of at least "
         f"{MIN_AREA:.0f} um2 below: {sum((r[2] - r[0]) * (r[3] - r[1]) for r in R_out):.0f} um2.", "",
         "| # | x0 .. x1 (um) | y0 .. y1 (um) | w x h (um) | area (um2) | to s16_an_0: Manhattan / path (um) | "
         "to s16_an_1: Manhattan / path (um) |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for k, r in enumerate(R_out):
        x0, y0, x1, y1 = r
        L.append(f"| O{k + 1} | {x0:.1f} .. {x1:.1f} | {y0:.1f} .. {y1:.1f} | {x1 - x0:.1f} x {y1 - y0:.1f} | "
                 f"{(x1 - x0) * (y1 - y0):.0f} | {dist(r, PINS75['s16_an_0']):.0f} / {gd(r, 's16_an_0'):.0f} | "
                 f"{dist(r, PINS75['s16_an_1']):.0f} / {gd(r, 's16_an_1'):.0f} |")
    L += ["", f"Free area under the art box (no devices, no Metal1..Metal3; Metal4 / Metal5 not usable): "
          f"{free_in.area() / 1e6:.0f} um2 of {boxr.area() / 1e6:.0f} um2; rectangles of at least 50 um2:", "",
          "| # | x0 .. x1 (um) | y0 .. y1 (um) | w x h (um) | area (um2) |", "| --- | --- | --- | --- | --- |"]
    for k, r in enumerate(R_in):
        x0, y0, x1, y1 = r
        L.append(f"| U{k + 1} | {x0:.1f} .. {x1:.1f} | {y0:.1f} .. {y1:.1f} | {x1 - x0:.1f} x {y1 - y0:.1f} | "
                 f"{(x1 - x0) * (y1 - y0):.0f} |")
    open(out, "w").write("\n".join(L) + "\n")
    print("\n".join(L[:8] + [l for l in L if l.startswith("| O") or l.startswith("| U")][:40]))
    if len(sys.argv) > 3:
        import json
        json.dump(dict(out=R_out, under=R_in), open(sys.argv[3] + ".json", "w"))


if __name__ == "__main__":
    main()
