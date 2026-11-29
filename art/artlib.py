"""Shared routines of the GF180 layout-art project (carried over from the IHP sg13cmos5l art project and adapted).

raster (G = 0.05 um cells)  ->  width floor along the strokes, spacing closing, opening  ->  0/90-degree staircase polygons on the grid
->  the deck's own Euclidean width / space check run on the Region, markers patched  ->  relief cuts for MSLOT.1 (metal wider than 30 um).
"""
import numpy as np, cv2
from skimage.morphology import skeletonize
import klayout.db as db

G = 0.05              # raster grid (um); all vertices are multiples of G (the deck's grid is 5 nm)
DBU = 0.001


def kernel(n, c):
    """n x n square with 45-degree corner chamfers of c cells: every row and column keeps a flat of n - 2c cells."""
    assert n % 2 == 1, "the kernel side must be odd: an even kernel has no centre cell, and every open / close pass then shifts the image by one cell"
    k = np.ones((n, n), np.uint8)
    for a in range(c):
        for b in range(c - a):
            k[a, b] = k[a, n - 1 - b] = k[n - 1 - a, b] = k[n - 1 - a, n - 1 - b] = 0
    return k


def widen_to_min(mask, K):
    """Every stroke at least as wide as K: stamp K on each skeleton pixel whose local half-width is smaller."""
    n = K.shape[0]
    dt = cv2.distanceTransform(mask.astype(np.uint8), cv2.DIST_L2, 5)
    sk = skeletonize(mask)
    pts = np.zeros(mask.shape, np.uint8)
    pts[sk & (dt < n / 2 - 0.5)] = 1
    return mask | (cv2.dilate(pts, K) > 0)


def conform(mask, K, min_cells):
    """Width floor along the skeleton, then alternating closing (space) and opening (width) with the same kernel until stable."""
    m = widen_to_min(mask, K)
    for _ in range(4):
        prev = m
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, K)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, K).astype(bool)
        if (m == prev).all():
            break
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, K)
    n_, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
    keep = np.zeros(m.shape, bool)
    big = np.where(st[1:, 4] >= min_cells)[0] + 1
    for i in big:
        keep |= lab == i
    return keep


def mask_to_region(mask):
    """Binary mask (row 0 = top) -> klayout Region in the cell frame (origin = lower-left, dbu 1 nm): runs of cells merged, pure staircase."""
    H, W = mask.shape
    step = int(round(G / DBU))
    boxes = []
    m = np.pad(mask.astype(np.int8), ((0, 0), (1, 1)))
    d = np.diff(m, axis=1)
    for r in range(H):
        starts = np.where(d[r] == 1)[0]; ends = np.where(d[r] == -1)[0]
        y1 = (H - r) * step
        for a, b in zip(starts, ends):
            boxes.append(db.Box(int(a) * step, y1 - step, int(b) * step, y1))
    reg = db.Region()
    for b in boxes:
        reg.insert(b)
    return reg.merged()


def repair(reg, w_um, s_um, margin_um=0.01, tries=80):
    """Patch what the raster morphology leaves: necks and tips that the deck's Euclidean width / space check flags.  Every marker is covered with a
    box (marker + 75 nm, snapped outward to the 50 nm grid) and merged; repeated until the checks are empty."""
    w = int(round((w_um + margin_um) / DBU)); sp = int(round((s_um + margin_um) / DBU))
    grid = int(round(G / DBU)); pad = 100
    log = []
    for _ in range(tries):
        bad = reg.width_check(w, False, db.Region.Euclidian)
        gap = reg.space_check(sp, False, db.Region.Euclidian)
        n = bad.count() + gap.count()
        log.append(n)
        if n == 0:
            break
        fill = db.Region()
        for ep in list(bad.each()) + list(gap.each()):
            b = ep.bbox().enlarged(pad, pad)
            fill.insert(db.Box((b.left // grid) * grid, (b.bottom // grid) * grid, -((-b.right) // grid) * grid, -((-b.top) // grid) * grid))
        reg = (reg + fill).merged()
    return reg, log


def wide_metal(reg, max_w_um=30.0):
    """The deck's MSLOT.1 test: what is left after opening with a 30 um square (metal wider than 30 um in both directions)."""
    h = int(round(max_w_um / 2 / DBU))
    return reg.sized(0, -h, 2).sized(-h, 0, 2).sized(0, h, 2).sized(h, 0, 2)


def relief_cuts(reg, cut_um=0.4, max_w_um=30.0, tries=8):
    """Cut thin gaps through metal that is wider than 30 um (MSLOT.1) until the opening test is empty.  Each residual of the test gets a vertical and
    a horizontal cut through its centre, across the metal polygon that contains it.  Returns (region, number of cuts)."""
    cut = int(round(cut_um / DBU)); grid = int(round(G / DBU)); ncut = 0
    for _ in range(tries):
        res = wide_metal(reg, max_w_um)
        if res.is_empty():
            break
        cuts = db.Region()
        for p in res.each():
            b = p.bbox(); cx = ((b.left + b.right) // 2 // grid) * grid; cy = ((b.bottom + b.top) // 2 // grid) * grid
            host = None
            for q in reg.each():
                if q.bbox().overlaps(b):
                    host = q.bbox(); break
            if host is None:
                continue
            # cut along the shorter side of the residual so that both halves become narrower than the limit
            if (b.right - b.left) >= (b.top - b.bottom):
                cuts.insert(db.Box(cx - cut // 2, host.bottom - grid, cx + cut // 2, host.top + grid))
            else:
                cuts.insert(db.Box(host.left - grid, cy - cut // 2, host.right + grid, cy + cut // 2))
            ncut += 1
        reg = (reg - cuts).merged()
    return reg, ncut
