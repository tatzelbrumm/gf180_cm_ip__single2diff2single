#!/usr/bin/env python3
"""Free space of slot 16 for the tughra art: largest empty rectangles per metal layer.

usage: PDK_DRC_DIR=... tughra_freespace.py [--base GDS] [--top slot_16] [--out DIR] [--aspect 1.78]

Obstacles (all grown by margin = max(3 x min space of the layer, 5 um)):
  literal   : the shapes of that metal layer, plus (for every layer) the slot edge band, the circuit reserve and the pins / pad stubs
              (Metal3 / Metal5 shapes of the dummy slot, which are not art), plus the earlier art's fill-exclusion boxes (PMNDMY).
  all-layer : the union over every drawn layer / marker of the slot (conservative; this is what placement uses).
Rectangles come from a bitmap at RES um; a cell is blocked if it touches an obstacle, so a reported rectangle is free exactly.
"""
import argparse, json, os, sys
import numpy as np
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tughra_rules as R

RES = 0.5              # um per bitmap cell
EDGE = 20.0            # um clear of the slot edge (the earlier art uses 20 um as well; >= the 5 um margin)
BOUNDARY = (0, 0)
RESERVE = (700.0, 12.0, 1262.0, 400.0)   # circuit reserve of the earlier floorplan (floorplan_aloisius_branch.json): the only record of where the slot's circuit goes


def raster_blocked(reg, W, H, dbu):
    """Bitmap (rows = y cells from the bottom) of the cells touched by `reg` (outward rounding)."""
    nx, ny = int(np.ceil(W / RES)), int(np.ceil(H / RES))
    blk = np.zeros((ny, nx), bool)
    step = int(round(RES / dbu))
    for t in reg.merged().decompose_trapezoids_to_region().each():
        bx = t.bbox()
        x0 = max(int(np.floor(bx.left / step)), 0); x1 = min(int(np.ceil(bx.right / step)), nx)
        y0 = max(int(np.floor(bx.bottom / step)), 0); y1 = min(int(np.ceil(bx.top / step)), ny)
        if x1 > x0 and y1 > y0:
            blk[y0:y1, x0:x1] = True
    return blk


def maximal_rects(free):
    """All maximal empty rectangles of a boolean bitmap (True = free) -> list of (area, x0, y0, x1, y1) in cells (x1 / y1 exclusive).
    Row-by-row histogram stack; each rectangle reported when it is closed against its right edge."""
    ny, nx = free.shape
    h = np.zeros(nx, int); out = []
    for y in range(ny):
        h = np.where(free[y], h + 1, 0)
        st = []                                   # (start, height)
        for x in range(nx + 1):
            cur = h[x] if x < nx else 0
            s = x
            while st and st[-1][1] >= cur:
                s0, hh = st.pop()
                if hh > 0 and (hh > cur or True):
                    # rectangle [s0, x) x (y - hh + 1 .. y]; keep only if it cannot grow upward (next row lower somewhere) -> maximal in the vertical sense
                    if y == ny - 1 or not free[y + 1, s0:x].all():
                        out.append(((x - s0) * hh, s0, y - hh + 1, x, y + 1))
                s = s0
            st.append((s, cur))
    return out


def art_width(W, H, aspect, frac=0.8):
    """Width of the art box that is at most frac of W and frac of H at the given aspect (w / h)."""
    return min(frac * W, frac * H * aspect)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=os.path.join(HERE, "source/slot16_base/slot_16_with_aloisius_papst.gds"))
    ap.add_argument("--top", default="slot_16"); ap.add_argument("--out", default=HERE)
    ap.add_argument("--aspect", type=float, default=1.78)
    a = ap.parse_args()
    ly = db.Layout(); ly.read(a.base); top = ly.cell(a.top); dbu = ly.dbu
    slot = top.bbox(); W, H = slot.width() * dbu, slot.height() * dbu
    rules = R.layer_rules(); ln = R.layer_numbers()
    um = lambda v: int(round(v / dbu))
    # layer regions
    by_layer = {}
    for li in ly.layer_indexes():
        i = ly.get_info(li)
        by_layer[(i.layer, i.datatype)] = db.Region(top.begin_shapes_rec(li)).merged()
    metals = ["Metal1", "Metal2", "Metal3", "Metal4", "Metal5"]
    pdk_gds = {L: R.gds_layer(L) for L in metals}
    # not art: pins / stubs of the dummy slot = shapes of the dummy file on any layer
    dummy = db.Layout(); dummy.read(os.path.join(HERE, "source/slot16_base/slot_16_dummy.gds")); dt = dummy.cell("slot_16")
    pins = db.Region()
    for li in dummy.layer_indexes():
        i = dummy.get_info(li)
        if (i.layer, i.datatype) != BOUNDARY:
            pins += db.Region(dt.begin_shapes_rec(li))
    pins = pins.merged()
    allshapes = db.Region()
    for k, r in by_layer.items():
        if k != BOUNDARY:
            allshapes += r
    allshapes = allshapes.merged()
    pm = by_layer.get(R.marker_layers()["PMNDMY"], db.Region())
    res_box = db.Region(db.Box(um(RESERVE[0]), um(RESERVE[1]), um(RESERVE[2]), um(RESERVE[3])))
    edge_band = db.Region(db.Box(0, 0, slot.right, slot.top)) - db.Region(db.Box(um(EDGE), um(EDGE), slot.right - um(EDGE), slot.top - um(EDGE)))
    report = {"slot_um": [0, 0, round(W, 3), round(H, 3)], "res_um": RES, "edge_um": EDGE, "reserve_um": list(RESERVE), "layers": {}}
    best = None
    for mode in ("literal", "all_layer"):
        for L in metals:
            m = max(3 * rules[L]["s"], 5.0)
            if mode == "literal":
                obst = by_layer.get(pdk_gds[L], db.Region()).sized(um(m), 2) + pins.sized(um(m), 2) + pm.sized(um(m), 2)
            else:
                obst = allshapes.sized(um(m), 2)
            obst = obst + res_box + edge_band          # reserve and edge band are hard limits (edge margin is already >= m)
            blk = raster_blocked(obst, W, H, dbu)
            free = ~blk
            rects = maximal_rects(free)
            rects.sort(reverse=True)
            top5 = []
            for (ar, x0, y0, x1, y1) in rects[:60]:
                r = [x0 * RES, y0 * RES, x1 * RES, y1 * RES]
                top5.append({"rect_um": r, "w_um": r[2] - r[0], "h_um": r[3] - r[1], "area_um2": ar * RES * RES})
                if len(top5) >= 5:
                    break
            # rectangle that allows the widest art box (80 % rule) at the given aspect
            bestw = max(rects, key=lambda t: art_width((t[3] - t[1]) * RES, (t[4] - t[2]) * RES, a.aspect))
            r = [bestw[1] * RES, bestw[2] * RES, bestw[3] * RES, bestw[4] * RES]
            report["layers"].setdefault(mode, {})[L] = {"margin_um": m, "free_fraction": float(free.mean()), "largest_by_area": top5,
                                                        "best_for_art": {"rect_um": r, "w_um": r[2] - r[0], "h_um": r[3] - r[1], "art_w_um": art_width(r[2] - r[0], r[3] - r[1], a.aspect)}}
            if mode == "all_layer":
                if best is None or art_width(r[2] - r[0], r[3] - r[1], a.aspect) > art_width(best[2] - best[0], best[3] - best[1], a.aspect):
                    best = r
    report["common_best_rect_um"] = best
    json.dump(report, open(os.path.join(a.out, "free_space.json"), "w"), indent=1)
    L = ["# Free space in slot 16 (tughra_freespace.py)", "",
         f"Slot {W:.2f} x {H:.2f} um (base `{os.path.relpath(a.base, HERE)}`). Cell {RES} um; every reported rectangle is free exactly (cells touching an obstacle are blocked). Edge band {EDGE} um, circuit reserve {RESERVE}.", ""]
    for mode in ("literal", "all_layer"):
        L += [f"## {mode}", "", "| layer | margin um | largest by area: x0 y0 x1 y1 (um) | W x H | best for a 3:2-ish art box: rect | art box width at 80 % |", "|---|---|---|---|---|---|"]
        for lay, d in report["layers"][mode].items():
            t = d["largest_by_area"][0]; b = d["best_for_art"]
            L.append(f"| {lay} | {d['margin_um']:.2f} | {t['rect_um']} | {t['w_um']:.1f} x {t['h_um']:.1f} | {b['rect_um']} ({b['w_um']:.1f} x {b['h_um']:.1f}) | {b['art_w_um']:.1f} |")
        L.append("")
    open(os.path.join(a.out, "FREE_SPACE.md"), "w").write("\n".join(L))
    print("\n".join(L)); print("common best", best)


main()
