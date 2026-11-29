"""Shared routines of the GF180 layout-art project (carried over from the IHP sg13cmos5l art project and reworked).

raster (G = 0.05 um cells)  ->  conform_lines: width floor along the strokes, spacing without welding neighbours  ->  0/90-degree staircase polygons on
the grid  ->  the deck's own Euclidean width / space check run on the Region, the few remaining markers patched  ->  relief cuts for MSLOT.1 (metal wider
than 30 um).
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
    """Every stroke at least as wide as K: stamp K on each skeleton pixel where K does not fit into the stroke (the erosion by K is empty there).
    Strokes that hold K already stay as they are; a too-thin stroke grows by the least that makes K fit, centred on its skeleton."""
    fits = cv2.erode(mask.astype(np.uint8), K) > 0
    sk = skeletonize(mask)
    pts = (sk & ~fits).astype(np.uint8)
    return mask | (cv2.dilate(pts, K) > 0)


def disc(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]
    return (x * x + y * y <= r * r + r).astype(np.uint8)


def conform_lines(mask, K, K_close, s_cells, min_cells, rounds=8):
    """Raster mask -> mask that keeps the width floor (kernel K) and the spacing without welding neighbours together.

    A square closing kernel reaches 1.4 times further along the diagonals than along the axes, and it has to be larger than the minimum space (its flat,
    not its side, must reach the rule).  Applied everywhere, it bridges gaps that are perfectly legal (between the slanted strokes of neighbouring letters)
    with thin slivers; those are width errors, and patching them welds the letters into blobs.  The spacing is therefore made in two exact steps:
      1. along the axes: every run of free cells between metal in one row or one column that is at most s_cells long is filled (closing with a horizontal
         and a vertical line).  This also fills the one-cell pits that rasterising a curve leaves, which the deck reports as notches;
      2. along the diagonals: only where a disc of s_cells diameter cannot enter (a gap that is too narrow in the Euclidean sense), the square closing is
         applied locally.
    What these fills add is kept where it is wide enough (kernel K); thin leftovers are dropped.  Then the width floor again, until nothing changes."""
    R = K_close.shape[0] // 2 + 1                                               # cells: how far around a narrow place the closing may add
    D = disc((s_cells + 1) // 2)
    n = s_cells + 1 + (s_cells % 2)                                             # odd line length: fills runs up to n - 1 cells
    LH = np.ones((1, n), np.uint8); LV = np.ones((n, 1), np.uint8)
    m = widen_to_min(mask, K)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, K) > 0
    for _ in range(rounds):
        prev = m
        u = m.astype(np.uint8)
        c = m | (cv2.morphologyEx(u, cv2.MORPH_CLOSE, LH) > 0) | (cv2.morphologyEx(u, cv2.MORPH_CLOSE, LV) > 0)
        u = c.astype(np.uint8)
        F = (cv2.morphologyEx(u, cv2.MORPH_CLOSE, K_close) > 0) & ~c           # what the square closing would add
        N = (cv2.morphologyEx(u, cv2.MORPH_CLOSE, D) > 0) & ~c                 # where a gap is still too narrow (diagonal)
        if N.any():
            near = cv2.dilate(N.astype(np.uint8), np.ones((2 * R + 1, 2 * R + 1), np.uint8)) > 0
            n_, lab, st, _ = cv2.connectedComponentsWithStats((F & near).astype(np.uint8), connectivity=8)
            seeds = np.unique(lab[N & (lab > 0)])
            if len(seeds):
                c = c | np.isin(lab, seeds)
        m = m | (cv2.morphologyEx(c.astype(np.uint8), cv2.MORPH_OPEN, K) > 0)
        if (m == prev).all():
            break
    n_, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=4)
    keep = np.zeros(m.shape, bool)
    for i in np.where(st[1:, 4] >= min_cells)[0] + 1:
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
    box (marker + 100 nm, snapped outward to the 50 nm grid) and merged; repeated until the checks are empty."""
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


# ---- active background: the art's own regular COMP pattern instead of an NDMY marker
COMP_LAYER = (22, 0)      # COMP (active); drawn, not dummy (22/4): the fill generator only keeps away from drawn COMP
PPLUS_LAYER = (31, 0)     # Pplus: COMP not covered by an implant is forbidden (DF.12); p+ in the p substrate = substrate taps without contacts
DOT_UM = 1.1              # side of one active square
PITCH_UM = 2.0            # pitch of the square grid: 1.1^2 / 2.0^2 = 30 % active density (the deck wants 25 % to 70 % over the chip, DCF.1b / DCF.1d)
EDGE_UM = 1.0             # the grid stays this far inside the art box; the Pplus rectangle 0.4 um inside it (0.6 um around the outer squares)


def active_background(cell, ly, w_um, h_um):
    """A regular grid of small p+ active squares over the art box w x h (um, cell frame), on COMP and Pplus.

    Why not NDMY: the deck limits an NDMY shape to 15000 um2 (DE.3) and merges NDMY shapes closer than 20 um (DE.4), so a larger art box needs two NDMY
    tiles with a 20 um gap, and in that gap the fill generator sets its 5 um dummy COMP squares: an interruption right across the picture.
    The fill generator (filler_generation/fill_comp.rb) keeps 3.5 um away from drawn COMP and treats COMP shapes closer than 20 um as one block, so
    this grid keeps every dummy COMP square out of the box, without a gap.  It also does the dummy fill's job itself: 30 % active density, evenly.
    Under the metal it is hidden; where the art is bare (white areas, the background of the box) it is an even dot pattern.
    Poly2 and metal fill are kept out by PMNDMY as before.  Returns a dict for the statistics file."""
    u = lambda v: int(round(v / DBU))
    nx = int((w_um - 2 * EDGE_UM - DOT_UM) // PITCH_UM) + 1; ny = int((h_um - 2 * EDGE_UM - DOT_UM) // PITCH_UM) + 1
    x0 = (w_um - ((nx - 1) * PITCH_UM + DOT_UM)) / 2; y0 = (h_um - ((ny - 1) * PITCH_UM + DOT_UM)) / 2
    g5 = lambda v: int(round(u(v) / 5.0)) * 5                                   # the deck's 5 nm grid
    lc = ly.layer(*COMP_LAYER); sh = cell.shapes(lc)
    for j in range(ny):
        for i in range(nx):
            x = g5(x0) + i * u(PITCH_UM); y = g5(y0) + j * u(PITCH_UM)
            sh.insert(db.Box(x, y, x + u(DOT_UM), y + u(DOT_UM)))
    cell.shapes(ly.layer(*PPLUS_LAYER)).insert(db.Box(u(0.4), u(0.4), g5(w_um - 0.4), g5(h_um - 0.4)))
    return {"layer_COMP": list(COMP_LAYER), "layer_Pplus": list(PPLUS_LAYER), "square_um": DOT_UM, "pitch_um": PITCH_UM, "columns": nx, "rows": ny,
            "squares": nx * ny, "density_inside_the_grid": round(DOT_UM ** 2 / PITCH_UM ** 2, 4), "first_square_um": [g5(x0) * DBU, g5(y0) * DBU]}
