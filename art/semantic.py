"""Semantic reconstruction of the card: objects and their depth order instead of loose colour pixels.

A cartoon (and a coat of arms) is built in layers: flat colour areas, objects in front of other objects, black line work on top.  This module turns the colour
classes of segment_card.py into that structure:

 1. regions   connected areas of one tincture (colour), cleaned of fringes; "argent" objects = paper-white areas that are enclosed by line work (shirt, foam, scroll,
              eyes), found by closing the gaps of the line work first; text counters are not objects.
 2. growth    every region grows up to GROW px into the black line that bounds it (nearest region wins), so region borders run inside the lines.
 3. contours  a closed band of constant width along the border of every object region: contiguous by construction, wherever the source line is broken, thin or
              missing (the cap has no drawn outline at all in the source).  Final sable = source black + contours.
 4. underlay  an object that sits entirely on one other tincture (label band on the cap, lettering on the pack) leaves that tincture solid underneath.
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
    # the wings: white feathered objects whose outline and feather lines are drawn in blue.  Silhouette = blue strokes welded (gaps up to 12 px) with the white they enclose.
    bi = FILLS.index("blue") + 1
    blue_cls = gcls == bi
    w0 = cv2.morphologyEx(blue_cls.astype(np.uint8), cv2.MORPH_CLOSE, _disk(6))
    # a wing's white inside = a white enclosure whose neighbours (line work aside) are mostly blue
    wing_inside = np.zeros((H, W), bool)
    rk = _disk(GROW + HALF + 4)
    for k, (c, area) in info.items():
        if c != "argent":
            continue
        xa = (grown == k).astype(np.uint8)
        ya, xb = np.where(xa); a0, a1, b0, b1 = max(ya.min() - 20, 0), ya.max() + 21, max(xb.min() - 20, 0), xb.max() + 21
        sub = xa[a0:a1, b0:b1]
        ring = (cv2.dilate(sub, rk) > 0) & (sub == 0)
        rc = gcls[a0:a1, b0:b1][ring]; rc = rc[(rc != 0) & (rc != -1)]
        if len(rc) and (rc == bi).sum() >= 0.5 * len(rc):
            wing_inside |= xa > 0
    wing_sil = cv2.morphologyEx(((w0 > 0) | wing_inside).astype(np.uint8), cv2.MORPH_CLOSE, _disk(4)) > 0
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

    # ---- 3. contours
    # A contour goes around an object, not around what sits on it: the pack's outline is the outline of the whole plate, with its lettering (and the plate
    # showing through the letters' counters) inside.  So contours are taken from each tincture's solid area including its underlay, piece by piece.
    contour = np.zeros((H, W), bool)
    dk = _disk(HALF)

    def band_of(mask_u8, min_area):
        n_c, lab_c, st_c, _ = cv2.connectedComponentsWithStats(mask_u8, connectivity=8)
        for i in range(1, n_c):
            if st_c[i, 4] < min_area:
                continue
            x_, y_, w_, h_ = st_c[i, 0], st_c[i, 1], st_c[i, 2], st_c[i, 3]
            y0, y1, x0, x1 = max(y_ - 8, 0), y_ + h_ + 8, max(x_ - 8, 0), x_ + w_ + 8
            sub = (lab_c[y0:y1, x0:x1] == i).astype(np.uint8)
            contour[y0:y1, x0:x1] |= (cv2.dilate(sub, dk) > 0) & (cv2.erode(sub, dk, borderValue=0) == 0)
    on_red = np.zeros((H, W), bool)                           # gold that lies on something (the lettering on the pack, the label band on the cap): no outline of
    for k, y in sits_on.items():                              # its own, as in the source; the lettering on it needs the clearance
        if info[k][0] == "yellow":
            on_red |= grown == k
    for c in FILLS:
        if c == "blue":
            continue                                          # the wings have no black outline (they are solid shapes of their own, below)
        m = ((gcls == FILLS.index(c) + 1) | under[c])
        if c == "yellow":
            m = m & ~on_red
        band_of(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, _disk(2)), MIN_CONTOUR)
    for k, (c, area) in info.items():
        if c == "argent" and not (wing_inside & (grown == k)).any():
            band_of((grown == k).astype(np.uint8), MIN_WHITE)
    sable = ink | contour

    # ---- 5. areas with underlay and trap
    out = {"sable": sable}
    for c in FILLS:
        f = (gcls == FILLS.index(c) + 1) | under[c]
        if c == "blue":
            # the wing is behind the figure: nothing of it lies on another object
            other = (gcls != 0) & (gcls != -2) & (gcls != bi) & ~wing_inside
            sil = wing_sil & ~other
            sil = cv2.morphologyEx(sil.astype(np.uint8), cv2.MORPH_OPEN, _disk(2)) > 0
            # each wing is one solid, contiguous shape (silhouette: the blue outline with everything it encloses); the feather lines drawn inside it
            # become slots in the shape.  Slots are 7 px wide (0.66 um) and stay 6 px clear of the wing's edge, so the shape remains in one piece.
            from skimage.morphology import skeletonize
            inner = cv2.erode(sil.astype(np.uint8), _disk(2 * HALF + 4)) > 0
            sk = skeletonize(blue_cls & inner)
            n_, lab_, st_, _ = cv2.connectedComponentsWithStats(sk.astype(np.uint8), connectivity=8)
            keep = np.isin(lab_, np.where(st_[:, 4] >= 18)[0][1:]) if n_ > 1 else np.zeros_like(sk)
            slots = (cv2.dilate(keep.astype(np.uint8), _disk(3)) > 0) & (cv2.erode(sil.astype(np.uint8), _disk(6)) > 0)
            f = sil & ~slots
            out["_wing_slots"] = slots
            out["_wing_sil"] = sil
        if c != "blue":
            # the background runs through under what is drawn on it: holes of the area that are line work (letters with their counters, the moustache on
            # the face, HB on the mug) are filled.  Holes that hold another object (the white of an eye, the gold lettering) stay.
            fu = f.astype(np.uint8)
            ffm = np.zeros((H + 2, W + 2), np.uint8); inv = (1 - fu).copy()
            cv2.floodFill(inv, ffm, (0, 0), 2)
            n_h, lab_h, st_h, _ = cv2.connectedComponentsWithStats((inv == 1).astype(np.uint8), connectivity=4)
            for i in range(1, n_h):
                x_, y_, w_, h_ = st_h[i, 0], st_h[i, 1], st_h[i, 2], st_h[i, 3]
                comp = lab_h[y_:y_ + h_, x_:x_ + w_] == i
                g = gcls[y_:y_ + h_, x_:x_ + w_][comp]
                other = ((g != 0) & (g != FILLS.index(c) + 1)).mean()
                if sable[y_:y_ + h_, x_:x_ + w_][comp].mean() >= 0.6 and other < 0.05:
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
