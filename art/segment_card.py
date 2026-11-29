"""Split the composed card (prepare_card.py) into colour classes: a label map, 0 = paper (white, not drawn).

Classes: black, brown, red, yellow, orange, skin, blue (wings only), grey (the undersides of the scroll only).  Nearest palette colour in Lab,
then a 5x5 mode filter (anti-aliasing fringes between two colours become one of them), then specks smaller than MIN_SPECK pixels are dropped.
"""
import numpy as np, cv2

CLASSES = ["paper", "black", "brown", "red", "yellow", "orange", "skin", "blue", "grey"]
PALETTE = {"paper": (255, 255, 255), "black": (5, 5, 5), "brown": (85, 34, 1), "red": (220, 0, 0), "yellow": (248, 214, 25),
           "orange": (222, 122, 70), "skin": (232, 216, 190), "blue": (125, 170, 215)}
MIN_SPECK = 22          # pixels at 0.086 um / pixel = 0.16 um2 (the Metal minimum area is 0.1444 um2)


# neutral greys of drop shadows and anti-aliasing fringes: drawn as paper
SHADOWS = [(190, 182, 178), (152, 145, 141), (112, 107, 104)]


def _lab(a):
    """Lab with L in 0..100 (float conversion; the 8-bit conversion scales L by 2.55 and skews nearest-colour decisions)."""
    return cv2.cvtColor(np.asarray(a, np.float32) / 255.0, cv2.COLOR_RGB2LAB)


def classify(rgb, layers):
    names = list(PALETTE) + ["shadow"] * len(SHADOWS)
    cols = list(PALETTE.values()) + SHADOWS
    lab = _lab(rgb)
    pal = _lab(np.array([cols], np.float32))[0]
    d = np.stack([np.linalg.norm(lab - p, axis=2) for p in pal])
    # blue only inside the wings (dilated); elsewhere blue-ish speckles must pick another class
    wing = cv2.dilate((layers["wings_alpha"] > 40).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
    d[names.index("blue")][~wing] = 1e9
    idx = d.argmin(0)
    cls = np.array([0 if n == "shadow" else CLASSES.index(n) for n in names], np.int8)[idx]
    cls[layers["grey"]] = CLASSES.index("grey")
    # mode filter
    k = np.ones((5, 5), np.float32)
    votes = np.stack([cv2.filter2D((cls == i).astype(np.float32), -1, k) for i in range(len(CLASSES))])
    cls = votes.argmax(0).astype(np.int8)
    cls[layers["grey"]] = CLASSES.index("grey")
    # drop specks per class
    for i in range(1, len(CLASSES)):
        n_, lab_, st, _ = cv2.connectedComponentsWithStats((cls == i).astype(np.uint8), connectivity=8)
        small = np.where(st[1:, 4] < MIN_SPECK)[0] + 1
        for j in small:
            cls[lab_ == j] = 0
    return cls


def contacts(cls, px):
    """Pairs of classes whose pixels come within px pixels of each other: {(a, b): touching pixels of a}."""
    out = {}
    k = np.ones((2 * px + 1, 2 * px + 1), np.uint8)
    for a in range(1, len(CLASSES)):
        da = cv2.dilate((cls == a).astype(np.uint8), k) > 0
        for b in range(a + 1, len(CLASSES)):
            n = int((da & (cls == b)).sum())
            if n:
                out[(CLASSES[a], CLASSES[b])] = n
    return out


if __name__ == "__main__":
    import sys, os
    from PIL import Image
    d = os.path.dirname(os.path.abspath(__file__)) + "/source"
    rgb = np.array(Image.open(d + "/card_winged.png").convert("RGB")); layers = dict(np.load(d + "/card_layers.npz"))
    cls = classify(rgb, layers)
    um = 206.355 / rgb.shape[0]
    print("um per pixel", round(um, 5))
    for i, n in enumerate(CLASSES):
        print(f"{n:7s} {int((cls == i).sum()):8d} px  {int((cls == i).sum()) * um * um:8.0f} um2")
    c = contacts(cls, 8)                      # about 0.7 um
    for k, v in sorted(c.items(), key=lambda t: -t[1]):
        print(k, v)
    vis = np.zeros(rgb.shape, np.uint8) + 255
    for i, n in enumerate(CLASSES):
        if n != "paper":
            vis[cls == i] = PALETTE.get(n, (179, 179, 179))
    Image.fromarray(vis).save(d + "/card_classes.png")
