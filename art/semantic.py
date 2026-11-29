"""Semantic reconstruction of the card: objects and their depth order instead of loose colour pixels.

A cartoon (and a coat of arms) is built in layers: flat colour areas, objects in front of other objects, black line work on top.  This module turns the colour
classes of segment_card.py into that structure:

 1. regions   connected areas of one tincture (colour), cleaned of fringes; "argent" objects = paper-white areas that are enclosed by line work (shirt, foam, scroll,
              eyes), found by closing the gaps of the line work first; text counters are not objects.
 2. growth    every region grows up to GROW px into the black line that bounds it (nearest region wins), so region borders run inside the lines.
 3. contours  a closed band of constant width along the outer border of every object region: contiguous by construction, wherever the source line is broken,
              thin or missing.  Final sable = source black + contours.  The figure (aloisius_vector.py) brings its own outlines and gets none here.
 4. underlay  an object that sits entirely on one other tincture (label band on the cap, lettering on the pack) leaves that tincture solid underneath, and
              every area runs through under whatever is drawn inside it: the face under eyes, nose, moustache and mouth, the mug under its emblem.
 5. trap      every area reaches a little under the sable band that bounds it, so no bare gap can show between an area and its outline.

Result: one boolean mask per tincture at card resolution (areas may overlap: they are on different layers) plus the sable mask.
"""
import numpy as np, cv2
import segment_card as S

GROW = 6          # px a region may grow into the black line (about 0.56 um at chip scale)
HALF = 4          # half width of the contour band in px (band 8 px = about 0.75 um)
CLOSE_R = 5       # px: gaps of the line work up to twice this are closed when looking for enclosed white objects
MIN_REGION = 150  # px, smaller colour specks are dropped
MIN_CONTOUR = 300 # px, smaller regions get no contour of their own
MIN_WHITE = 400   # px, smaller white enclosures are not objects
TRAP = 2          # px an area reaches beyond its border under the sable band
FILLS = ["brown", "blue", "grey", "skin", "orange", "red", "yellow"]
# depth in the picture, back to front (= metal level, see build_aloisius.LAYER_OF): bear, wings and the scroll's shadowed undersides at the back, the figure's skin,
# the red porter's cap and the red pack, then everything gold; the black line work is in front of all of them
DEPTH = {"brown": 1, "blue": 1, "grey": 1, "skin": 2, "orange": 3, "red": 3, "yellow": 4}
MIN_BROWN = 2000  # px: brown is the bear; smaller brown patches are dark shading strokes of the drawing and count as line work
MIN_THICK = 3     # px: a colour region whose widest place is thinner than 2 x this is an anti-aliasing fringe, not an object


def _disk(r):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def build(rgb, layers, cls=None):
    cls = S.classify(rgb, layers) if cls is None else cls
    H, W = cls.shape
    ci = {n: i for i, n in enumerate(S.CLASSES)}
    ink = cls == ci["black"]
    L = S._lab(rgb)[..., 0]
    paper = cls == 0
    # Lettering that prepare_card.py set itself (cap label, HB, the motto) is known exactly: there the line work is the designed stroke, not what the colour
    # classes make of its anti-aliased edge (which fattens a 7 px stroke to 10 px and closes the gaps between the letters on the chip).
    exact = np.zeros((H, W), bool)
    for key in ("small_lettering", "motto"):
        if key in layers:
            exact |= layers[key] > (127 if layers[key].dtype != bool else 0)
    if exact.any():
        ink = (ink & ~(cv2.dilate(exact.astype(np.uint8), _disk(5)) > 0)) | exact
    # the redrawn figure: its line work is known exactly as well, and it has its own outlines (no generated contours inside its zone)
    fig_zone = np.zeros((H, W), bool)
    if "figure_ink" in layers:
        fig_zone = cv2.dilate((layers["figure_alpha"] > 0).astype(np.uint8), _disk(2)) > 0
        ink = (ink & ~fig_zone) | layers["figure_ink"]
    weak = paper & (L < 78)                                   # shadows and faint line fragments: only used as barrier

    # ---- 1. regions
    label = np.zeros((H, W), np.int32); info = {}             # id -> (class name, area)
    nid = 1
    for c in FILLS:
        m = (cls == ci[c]).astype(np.uint8)
        if c != "blue":                                       # the wings are thin strokes; everything else loses fringes thinner than 3 px
            m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
        dt = cv2.distanceTransform(m, cv2.DIST_L2, 5)
        for i in range(1, n):
            comp = lab == i
            if c == "blue":
                if st[i, 4] >= 40:
                    label[comp] = nid; info[nid] = (c, int(st[i, 4])); nid += 1
                continue
            if st[i, 4] < MIN_REGION or dt[comp].max() < MIN_THICK:
                continue                                      # speck or fringe: neither object nor line
            if c == "brown" and st[i, 4] < MIN_BROWN:
                ink = ink | comp                              # dark shading stroke
                continue
            label[comp] = nid; info[nid] = (c, int(st[i, 4])); nid += 1
    colour_any = label > 0
    barrier = (ink | (cls > 1) | weak).astype(np.uint8)
    closed = cv2.morphologyEx(barrier, cv2.MORPH_CLOSE, _disk(CLOSE_R))
    n, lab, st, _ = cv2.connectedComponentsWithStats((closed == 0).astype(np.uint8), connectivity=4)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    tz = layers.get("text_zone")
    BG = nid; nid += 1; info[BG] = ("background", 0)
    for i in range(1, n):
        comp = lab == i
        if i in border:
            label[comp & ~colour_any] = BG
            continue
        if st[i, 4] < MIN_WHITE:
            continue
        if tz is not None and (comp & tz).sum() >= 0.8 * st[i, 4]:
            continue                                          # a counter of a letter
        label[comp & ~colour_any] = nid; info[nid] = ("argent", int(st[i, 4])); nid += 1

    # ---- 2. growth into the unassigned pixels (line work, closing remainder): nearest region within GROW px
    un = (label == 0).astype(np.uint8)
    dist, near = cv2.distanceTransformWithLabels(un, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    zy, zx = np.where(un == 0)
    lut = np.zeros(near.max() + 1, np.int32); lut[near[zy, zx]] = label[zy, zx]
    grown = label.copy()
    sel = (un == 1) & (dist <= GROW)
    grown[sel] = lut[near[sel]]

    # ---- 4. underlay: X sits on Y
    cls_of = np.zeros(nid, np.int32)                          # 0 none, k = index in FILLS + 1, -1 argent, -2 background
    for k, (c, _) in info.items():
        cls_of[k] = FILLS.index(c) + 1 if c in FILLS else (-1 if c == "argent" else -2)
    gcls = cls_of[grown]                                      # class map of the grown regions
    bi = FILLS.index("blue") + 1
    under = {c: np.zeros((H, W), bool) for c in FILLS}
    sits_on = {}
    ring_k = _disk(GROW + HALF + 4)
    for k, (c, area) in info.items():
        if c not in FILLS or area < MIN_REGION:
            continue
        x = (grown == k).astype(np.uint8)
        ys, xs = np.where(x); y0, y1, x0, x1 = max(ys.min() - 20, 0), ys.max() + 21, max(xs.min() - 20, 0), xs.max() + 21
        sub = x[y0:y1, x0:x1]
        ring = (cv2.dilate(sub, ring_k) > 0) & (sub == 0)
        rc = gcls[y0:y1, x0:x1][ring]
        rc = rc[rc != 0]                                      # ignore line work
        rc = rc[rc != FILLS.index(c) + 1]
        if len(rc) == 0:
            continue
        vals, cnt = np.unique(rc, return_counts=True)
        top = vals[cnt.argmax()]
        if top > 0 and cnt.max() >= 0.75 * len(rc) and DEPTH[FILLS[top - 1]] < DEPTH[c]:      # only a tincture further back can lie underneath
            y = FILLS[top - 1]
            sits_on[k] = y
            under[y][y0:y1, x0:x1] |= cv2.dilate(sub, _disk(GROW + 2)) > 0

    for c in FILLS:                                           # plates of the redrawn figure: the face under eyes, hair and cap
        if "plate_" + c in layers:
            under[c] |= layers["plate_" + c]

    # ---- 3. contours
    # A contour goes around an object, not around what sits on it: the pack's outline is the outline of the whole plate, with its lettering (and the plate
    # showing through the letters' counters) inside.  So contours are taken from each tincture's solid area including its underlay, piece by piece.
    contour = np.zeros((H, W), bool)
    dk = _disk(HALF)

    def fill_holes(mask):
        inv = (~mask).astype(np.uint8); ffm = np.zeros((H + 2, W + 2), np.uint8)
        cv2.floodFill(inv, ffm, (0, 0), 2)
        return mask | (inv == 1)

    def band_of(mask, min_area):
        """Band along the outer border of every piece of the mask (its holes belong to what is drawn inside it and have their own lines)."""
        n_c, lab_c, st_c, _ = cv2.connectedComponentsWithStats(fill_holes(mask).astype(np.uint8), connectivity=8)
        for i in range(1, n_c):
            if st_c[i, 4] < min_area:
                continue
            x_, y_, w_, h_ = st_c[i, 0], st_c[i, 1], st_c[i, 2], st_c[i, 3]
            y0, y1, x0, x1 = max(y_ - 8, 0), y_ + h_ + 8, max(x_ - 8, 0), x_ + w_ + 8
            sub = (lab_c[y0:y1, x0:x1] == i).astype(np.uint8)
            if (fig_zone[y0:y1, x0:x1] & (sub > 0)).sum() > 0.5 * st_c[i, 4]:
                continue                                      # part of the figure: outlined there
            contour[y0:y1, x0:x1] |= (cv2.dilate(sub, dk) > 0) & (cv2.erode(sub, dk, borderValue=0) == 0)
    on_red = np.zeros((H, W), bool)                           # gold that lies on something (the lettering on the pack, the label band on the cap): no outline of
    for k, y in sits_on.items():                              # its own, as in the source; the lettering on it needs the clearance
        if info[k][0] == "yellow":
            on_red |= grown == k
    for c in FILLS:
        if c == "blue":
            continue                                          # the wings have no black outline
        m = ((gcls == FILLS.index(c) + 1) | under[c])
        if c == "yellow":
            m = m & ~on_red
        band_of(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, _disk(2)) > 0, MIN_CONTOUR)
    for k, (c, area) in info.items():
        if c == "argent":
            band_of(grown == k, MIN_WHITE)
    sable = ink | contour

    # ---- 5. areas with underlay and trap
    out = {"sable": sable}
    for c in FILLS:
        ci_ = FILLS.index(c) + 1
        f = (gcls == ci_) | under[c]
        if c == "blue" and "figure_ink" in layers:
            f = layers["wings_alpha"] > 0                     # the wings as drawn: solid shapes with their feather slots
        elif c != "blue":
            # the area runs through under what is drawn inside it: holes are filled (eyes, nose, moustache and mouth on the face, the emblem on the mug, the
            # counters of lettering).  A hole that shows something lying further back stays a hole.
            fu = f.astype(np.uint8)
            ffm = np.zeros((H + 2, W + 2), np.uint8); inv = (1 - fu).copy()
            cv2.floodFill(inv, ffm, (0, 0), 2)
            n_h, lab_h, st_h, _ = cv2.connectedComponentsWithStats((inv == 1).astype(np.uint8), connectivity=4)
            for i in range(1, n_h):
                x_, y_, w_, h_ = st_h[i, 0], st_h[i, 1], st_h[i, 2], st_h[i, 3]
                comp = lab_h[y_:y_ + h_, x_:x_ + w_] == i
                g = gcls[y_:y_ + h_, x_:x_ + w_][comp]
                behind = [j + 1 for j, n_ in enumerate(FILLS) if n_ != c and DEPTH[n_] <= DEPTH[c]]
                if np.isin(g, behind).mean() < 0.05:
                    f[y_:y_ + h_, x_:x_ + w_] |= comp
        f = f | ((cv2.dilate(f.astype(np.uint8), _disk(TRAP)) > 0) & sable)
        out[c] = f
    out["_grown"] = grown; out["_info"] = info; out["_sits_on"] = sits_on; out["_contour"] = contour
    return out


if __name__ == "__main__":
    import os, sys
    from PIL import Image
    d = os.path.dirname(os.path.abspath(__file__)) + "/source"
    rgb = np.array(Image.open(d + "/card_winged.png").convert("RGB")); layers = dict(np.load(d + "/card_layers.npz"))
    m = build(rgb, layers)
    info = m["_info"]
    kinds = {}
    for k, (c, a) in info.items():
        kinds.setdefault(c, []).append(a)
    for c, v in kinds.items():
        print(f"{c:10s} regions {len(v):3d}  largest {max(v)}")
    print("sits on:", {f"{info[k][0]}#{k}({info[k][1]}px)": v for k, v in m["_sits_on"].items()})
    # picture: painter's order
    order = ["brown", "blue", "grey", "skin", "orange", "red", "yellow"]
    vis = np.full(rgb.shape, 255, np.uint8)
    pal = dict(S.PALETTE); pal["grey"] = (165, 165, 165)
    for c in order:
        vis[m[c]] = pal[c]
    vis[m["sable"]] = (0, 0, 0)
    Image.fromarray(vis).save(d + "/card_semantic.png")
    arg = np.isin(m["_grown"], [k for k, (c, _) in info.items() if c == "argent"])
    dbg = np.full(rgb.shape, 255, np.uint8); dbg[arg] = (190, 230, 255); dbg[m["_contour"]] = (220, 0, 0)
    Image.fromarray(dbg).save(d + "/card_argent_contours.png")
