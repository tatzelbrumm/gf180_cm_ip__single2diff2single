#!/usr/bin/env python3
"""Compose the QSL front card with a winged Aloisius (raster, white background).

Inputs (art/source/): QSL.svg (Inkscape card; embeds the wing-less Aloisius PNG, the "Luhja, sag i!" lettering PNG, bear and banner as paths,
text objects) and aloisius_with_wings_luhja.jpg (Aloisius with wings, cloud and caption).
Steps: render the SVG (everything except the embedded Aloisius and the two straight motto texts; only the embedded Aloisius; only the scroll), register the JPG onto the embedded figure by
template matching (scale and offset), cut the wings out of the JPG (blue pixels inside two wing boxes), draw wings under the original figure, then the
rest of the card on top.  The cloud and the caption of the JPG are not used.
usage: prepare_card.py [out_dir]      writes card_winged.png, card_layers.npz (rest alpha, figure alpha) to out_dir
"""
import re, sys, os, numpy as np, cv2, cairosvg
import xml.etree.ElementTree as ET
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(HERE, "source/QSL.svg"); JPG = os.path.join(HERE, "source/aloisius_with_wings_luhja.jpg")
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
H = 2400                      # rendered card height in pixels
ALO_ID = "image46515"         # embedded wing-less Aloisius
# wing boxes in JPG pixels (x0, y0, x1, y1): left wing, right wing
WING_BOXES = [(0, 60, 82, 142), (186, 22, 266, 128)]
for k, v in [("", "http://www.w3.org/2000/svg"), ("xlink", "http://www.w3.org/1999/xlink"), ("inkscape", "http://www.inkscape.org/namespaces/inkscape"),
             ("sodipodi", "http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd"), ("dc", "http://purl.org/dc/elements/1.1/"),
             ("cc", "http://creativecommons.org/ns#"), ("rdf", "http://www.w3.org/1999/02/22-rdf-syntax-ns#")]:
    ET.register_namespace(k, v)


MOTTO_IDS = ("text44310", "text44310-4")          # the two straight "O TEMPORA!" / "O MORES!" text objects of the SVG
BANNER_IDS = ("path44274", "path44276", "path44278")   # scroll (outline, fill, grey curls)
MOTTO = "O TEMPORA!   O MORES!"
# The "ALOISIUS" label on the cap is a tiny blurry raster in the JPG: a pale-yellow band that hugs the arched black brim, letters tilting slightly along the arch.
# It is rebuilt sharp: the band's lower edge is measured in the JPG (x 80-160, y 18-44; 2nd-degree fit), the band is the strip of LABEL_T card pixels above that edge,
# and the letters are set one by one along the strip's centre line, each rotated to the local tangent (as the motto on the scroll).
LABEL_TEXT = "ALOISIUS"
LABEL_JPG_X = (91, 154)          # horizontal extent of the band in JPG pixels; the cap spans x 88-195, so the band stays inside it (original label 87-150)
LABEL_T = 60                     # band thickness in card pixels (original about 43; thicker: the letters need 0.9 um of clearance to the black brim)
LABEL_H = 34                     # letter height in card pixels (3.2 um on the chip)
LABEL_YELLOW = (248, 214, 25)
# Small lettering (cap label, "HB" on the mug) is drawn with a single-stroke alphabet made for the chip: every stroke STROKE px wide (0.66 um; the line-work layer
# needs 0.44 um), every gap and counter at least 8 px (0.75 um; the layer needs 0.46 um), so the letters cannot merge or vanish.  The source lettering is hand-drawn
# single-stroke capitals too.  Glyphs: polylines in a box (width, height 1), y up.
STROKE = 7
GAP = 10
GLYPHS = {
    "A": (20, [[(0, 0), (10, 1), (20, 0)], [(4, .32), (16, .32)]]),
    "L": (13, [[(0, 1), (0, 0), (13, 0)]]),
    "O": (16, [[(8 + 8 * np.cos(t), .5 + .5 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 41)]]),
    "I": (0, [[(0, 0), (0, 1)]]),
    "S": (15, [[(15, .9), (11, 1), (4, 1), (0, .88), (0, .62), (4, .5), (11, .5), (15, .38), (15, .12), (11, 0), (4, 0), (0, .1)]]),
    "U": (15, [[(0, 1), (0, .15), (4, 0), (11, 0), (15, .15), (15, 1)]]),
    "H": (15, [[(0, 0), (0, 1)], [(15, 0), (15, 1)], [(0, .5), (15, .5)]]),
    "B": (15, [[(0, 0), (0, 1)], [(0, 1), (10, 1), (15, .88), (15, .62), (10, .5), (0, .5)], [(0, .5), (10, .5), (15, .38), (15, .12), (10, 0), (0, 0)]]),
}
# "HB" on the beer mug (the Hofbraeu monogram, a blur in the source): centre and letter height in card pixels; the old blur inside EMBLEM is painted over
HB_CENTRE = (835, 888); HB_H = 38; HB_WIDE = 1.25; EMBLEM = (835, 888, 50, 56)       # ellipse cx, cy, rx, ry; HB_WIDE widens the two letters (counters 0.9 um)
MOTTO_TRACK = 6                  # extra px between the letters of the motto (the line-work layer closes gaps under 0.6 um)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"   # descendant of the card's Bitstream Vera Serif Bold


def render(hide=None, only=None):
    """Render the SVG; hide = set of ids to hide, only = render just these ids (others hidden)."""
    import io
    t = ET.parse(SVG); r = t.getroot()
    parent = {c: p for p in r.iter() for c in p}
    for e in list(r.iter()):
        n = e.tag.split("}")[-1]
        if n in ("path", "text", "image"):
            i = e.get("id")
            if (only is not None and i not in only) or (hide is not None and i in hide):
                parent[e].remove(e)       # removed, not display:none (the renderer ignores display on <image>)
    tmp = os.path.join(OUT, "_tmp_card.svg"); t.write(tmp, encoding="utf-8", xml_declaration=True)
    png = cairosvg.svg2png(url=tmp, output_height=H); os.remove(tmp)
    return np.array(Image.open(io.BytesIO(png)).convert("RGBA"))


def motto_layer(banner):
    """Letters of the motto placed one by one along the centre line of the scroll, each rotated to the local tangent."""
    from PIL import ImageDraw, ImageFont
    al = banner[..., 3:4] / 255.0
    rgb = (255 * (1 - al) + banner[..., :3] * al).astype(np.uint8)
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    free = (gray > 200).astype(np.uint8) * 255                # white interior; outline and grey curls are darker
    # seed: middle of the scroll = column of the scroll's horizontal centre, row found from the lowest white run of that column
    cx = rgb.shape[1] // 2
    col = np.where(free[:, cx] > 0)[0]
    runs = np.split(col, np.where(np.diff(col) > 1)[0] + 1)
    runs = [r_ for r_ in runs if r_[0] > 0 and r_[-1] < free.shape[0] - 1]       # bounded by the outline, not the page background
    run = max(runs, key=len)
    seed = (cx, int(run.mean()))
    ff = np.zeros((free.shape[0] + 2, free.shape[1] + 2), np.uint8); mask = free.copy()
    cv2.floodFill(mask, ff, seed, 128)
    inter = mask == 128
    print('scroll seed', seed, 'interior bbox', *[int(v) for v in (np.where(inter)[1].min(), np.where(inter)[1].max(), np.where(inter)[0].min(), np.where(inter)[0].max())])
    ys, xs_ = np.where(inter)
    X = np.arange(xs_.min() + 8, xs_.max() - 8)
    top = np.array([np.where(inter[:, x])[0].min() for x in X]); bot = np.array([np.where(inter[:, x])[0].max() for x in X])
    coef = np.polyfit(X, (top + bot) / 2, 6)
    x0, x1 = X[0] + 58, X[-1] - 58
    xs = np.linspace(x0, x1, 4000); ys = np.polyval(coef, xs)
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))]); Ltot = s[-1]
    def slen(em):
        f = ImageFont.truetype(FONT, em); return sum(f.getlength(c) for c in MOTTO) + MOTTO_TRACK * (len(MOTTO) - 1)
    em = 140
    while slen(em) > 0.97 * Ltot:
        em -= 1
    f = ImageFont.truetype(FONT, em); capb = f.getbbox("H"); capmid = (capb[1] + capb[3]) / 2
    layer = Image.new("L", (banner.shape[1], banner.shape[0]), 0)
    pos = (Ltot - slen(em)) / 2
    for ch in MOTTO:
        adv = f.getlength(ch)
        if ch != " ":
            i = min(max(np.searchsorted(s, pos + adv / 2), 1), len(s) - 1)
            px, py = xs[i], ys[i]
            j0, j1 = max(i - 20, 0), min(i + 20, len(xs) - 1)
            th = np.degrees(np.arctan2(ys[j1] - ys[j0], xs[j1] - xs[j0]))
            T = int(em * 2.2); tile = Image.new("L", (T, T), 0)
            ImageDraw.Draw(tile).text((T / 2 - adv / 2, T / 2 - capmid), ch, font=f, fill=255)
            tile = tile.rotate(-th, resample=Image.BICUBIC, center=(T / 2, T / 2))
            layer.paste(255, (int(px - T / 2), int(py - T / 2)), tile)
        pos += adv + MOTTO_TRACK
    print(f"motto: em {em}px, cap height {capb[3]-capb[1]}px along {Ltot:.0f}px of scroll centre line")
    return np.array(layer)


def glyph_tile(ch, h, wide=1.0):
    """Single-stroke glyph as an L-mode tile, the glyph centred in it; returns (tile, advance width in px without the gap)."""
    w, lines = GLYPHS[ch]
    w = w * wide; lines = [[(x * wide, y) for x, y in pl] for pl in lines]
    T = int(max(w, h) * 2.2) + 4 * STROKE
    tile = np.zeros((T, T), np.uint8)
    ox, oy = T / 2 - w / 2, T / 2 + h / 2
    for pl in lines:
        pts = np.array([[ox + x, oy - y * h] for x, y in pl], np.float32)
        cv2.polylines(tile, [np.round(pts * 16).astype(np.int32)], False, 255, STROKE, cv2.LINE_AA, shift=4)
    return Image.fromarray(tile), w + STROKE


def set_text(layer, text, h, cx_fn, pos0, wide=1.0):
    """Place single-stroke letters on `layer` (PIL L image).  cx_fn(s) -> (x, y, angle_deg) of the baseline-centre path at arc length s; pos0 = start."""
    pos = pos0
    for ch in text:
        tile, adv = glyph_tile(ch, h, wide)
        x, y, th = cx_fn(pos + adv / 2)
        tile = tile.rotate(-th, resample=Image.BICUBIC, center=(tile.width / 2, tile.height / 2))
        layer.paste(255, (int(round(x - tile.width / 2)), int(round(y - tile.height / 2))), tile)
        pos += adv + GAP
    return pos - GAP


def text_len(text, wide=1.0):
    return sum(GLYPHS[c][0] * wide + STROKE for c in text) + GAP * (len(text) - 1)


def label_on_cap(out, jpg, M):
    """Draw the arched yellow band on the cap and LABEL_TEXT on it (out = card as float array); returns (card, lettering mask)."""
    from PIL import ImageDraw
    # lower edge of the band = top edge of the black brim: first dark run (4 pixels) per JPG column, 2nd-degree fit
    dark = jpg.astype(int).sum(2) < 210
    pts = []
    for x in range(LABEL_JPG_X[0] + 4, LABEL_JPG_X[1] - 6):
        col = dark[24:46, x]
        for y in range(len(col) - 4):
            if col[y:y + 4].all():
                pts.append((x, 24 + y)); break
    pts = np.array(pts)
    coef = np.polyfit(pts[:, 0], pts[:, 1], 2)
    sc = M[0, 0]
    Xc = np.linspace(LABEL_JPG_X[0], LABEL_JPG_X[1], 600)
    Yc = np.polyval(coef, Xc)
    px = sc * Xc + M[0, 2]; py = sc * Yc + M[1, 2]     # lower edge in card pixels
    before = out.clip(0, 255).astype(np.uint8)
    img = Image.fromarray(before); dr = ImageDraw.Draw(img)
    poly = [(float(a_), float(b_ - LABEL_T)) for a_, b_ in zip(px, py)] + [(float(a_), float(b_)) for a_, b_ in zip(px[::-1], py[::-1])]
    dr.polygon(poly, fill=LABEL_YELLOW)
    pm = Image.new("L", img.size, 0); ImageDraw.Draw(pm).polygon(poly, fill=255)
    paper = (before.min(2) > 235) & (np.array(pm) > 0)
    print(f"label band pixels on paper (outside the cap): {int(paper.sum())}")
    assert paper.sum() < 20, "the yellow band extends beyond the cap"
    cy = py - LABEL_T / 2                              # centre line
    s_ = np.concatenate([[0], np.cumsum(np.hypot(np.diff(px), np.diff(cy)))]); Ltot = s_[-1]
    total = text_len(LABEL_TEXT)
    assert total <= Ltot - 2 * 4, (total, Ltot)       # the lettering stays on the band

    def path(sv):
        i = min(max(np.searchsorted(s_, sv), 1), len(s_) - 2)
        j0, j1 = max(i - 8, 0), min(i + 8, len(px) - 1)
        return px[i], cy[i], np.degrees(np.arctan2(cy[j1] - cy[j0], px[j1] - px[j0]))
    layer = Image.new("L", img.size, 0)
    set_text(layer, LABEL_TEXT, LABEL_H, path, (Ltot - total) / 2)
    img.paste((5, 5, 5), (0, 0), layer)
    print(f"label: arched band {LABEL_T}px thick, single-stroke letters {LABEL_H}px high, {total}px along {Ltot:.0f}px")
    return np.array(img).astype(np.float32), np.array(layer)


def hb_on_mug(out):
    """Replace the blurred emblem on the mug by a crisp one: "HB" between two arcs; returns (card, lettering mask)."""
    from PIL import ImageDraw
    img = Image.fromarray(out.clip(0, 255).astype(np.uint8)); dr = ImageDraw.Draw(img)
    cx, cy, rx, ry = EMBLEM
    zone = np.array(img)[cy - ry:cy + ry, cx - rx:cx + rx].astype(int)
    assert ((zone[..., 0] > 200) & (zone[..., 2] < 120)).mean() > 0.6, "the emblem zone is not on the yellow mug"
    dr.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=LABEL_YELLOW)
    layer = Image.new("L", img.size, 0)
    total = text_len("HB", HB_WIDE); x0 = HB_CENTRE[0] - total / 2
    set_text(layer, "HB", HB_H, lambda sv: (x0 + sv, HB_CENTRE[1], 0.0), 0.0, HB_WIDE)
    arr = np.array(layer)
    top, bot = HB_CENTRE[1] - HB_H / 2 - STROKE / 2, HB_CENTRE[1] + HB_H / 2 + STROKE / 2
    for sgn, y_end in ((-1, top - 10 - STROKE / 2 - 3), (1, bot + 10 + STROKE / 2 + 3)):      # arcs 10 px clear of the letters, bulging away from them
        xs = np.linspace(-36, 36, 60); ys = y_end + sgn * 9 * (1 - (xs / 36) ** 2)
        pts = np.stack([HB_CENTRE[0] + xs, ys], 1).astype(np.float32)
        cv2.polylines(arr, [np.round(pts * 16).astype(np.int32)], False, 255, STROKE, cv2.LINE_AA, shift=4)
    img.paste((5, 5, 5), (0, 0), Image.fromarray(arr))
    print(f"mug: HB {HB_H}px high, {total}px wide, two arcs")
    return np.array(img).astype(np.float32), arr


def main():
    rest = render(hide={ALO_ID, *MOTTO_IDS})   # everything but the embedded Aloisius and the two straight motto texts
    alo = render(only={ALO_ID})                # only the embedded Aloisius
    banner = render(only=set(BANNER_IDS))
    motto = motto_layer(banner)
    grey = (np.abs(banner[..., :3].astype(int) - 179).max(2) < 14) & (banner[..., 3] > 200)     # the grey undersides of the scroll
    jpg = np.array(Image.open(JPG).convert("RGB"))
    # register the JPG head / torso (no wings, above the cloud) onto the embedded figure
    A = Image.fromarray(alo); bg = Image.new("RGBA", A.size, (255, 255, 255, 255)); bg.alpha_composite(A)
    a = cv2.cvtColor(np.array(bg.convert("RGB")), cv2.COLOR_RGB2GRAY)
    b = cv2.cvtColor(jpg, cv2.COLOR_RGB2GRAY)
    tx0, ty0, tx1, ty1 = 60, 0, 210, 250
    tmpl = b[ty0:ty1, tx0:tx1]
    best = None
    for s in np.linspace(2.5, 5.0, 251):
        t = cv2.resize(tmpl, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
        if t.shape[0] >= a.shape[0] or t.shape[1] >= a.shape[1]:
            continue
        res = cv2.matchTemplate(a, t, cv2.TM_CCOEFF_NORMED); _, mx, _, loc = cv2.minMaxLoc(res)
        if best is None or mx > best[0]:
            best = (mx, s, loc)
    score, s, (lx, ly) = best
    print(f"registration: scale {s:.3f}, correlation {score:.4f}")
    assert score > 0.9, "registration failed"
    M = np.array([[s, 0, lx - tx0 * s], [0, s, ly - ty0 * s]], np.float32)
    W, Hh = rest.shape[1], rest.shape[0]
    jw = cv2.warpAffine(jpg, M, (W, Hh), flags=cv2.INTER_CUBIC, borderValue=(255, 255, 255))
    # wing mask: blue pixels inside the wing boxes (in JPG coordinates, warped)
    r_, g_, b_ = [jpg[..., i].astype(int) for i in range(3)]
    blue = (b_ - r_ > 18) & (b_ > 150)
    zone = np.zeros(blue.shape, bool)
    for x0, y0, x1, y1 in WING_BOXES:
        zone[y0:y1, x0:x1] = True
    wm = (blue & zone).astype(np.uint8) * 255
    wm = cv2.morphologyEx(wm, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    wm = cv2.warpAffine(wm, M, (W, Hh), flags=cv2.INTER_LINEAR, borderValue=0)
    wm = cv2.GaussianBlur(wm, (0, 0), 1.2)
    wings = np.dstack([jw, wm])
    out = np.full((Hh, W, 3), 255, np.float32)
    def over(layer):
        al = layer[..., 3:4].astype(np.float32) / 255.0
        out[:] = out * (1 - al) + layer[..., :3].astype(np.float32) * al
    over(wings); over(alo); over(rest)
    out[:] = out * (1 - motto[..., None] / 255.0)       # motto letters in black on the scroll
    card, lab_mask = label_on_cap(out, jpg, M); out[:] = card
    card, hb_mask = hb_on_mug(out); out[:] = card
    # zones of lettering: white enclosures inside them are counters of letters, not objects (semantic.py)
    tz = (render(only={"text46731", "image46660"})[..., 3] > 40) | (motto > 40)
    text_zone = cv2.dilate(tz.astype(np.uint8), np.ones((21, 21), np.uint8)) > 0
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, "card_winged.png"))
    np.savez_compressed(os.path.join(OUT, "card_layers.npz"), rest_alpha=rest[..., 3], figure_alpha=alo[..., 3], wings_alpha=wm, motto=motto, grey=grey, text_zone=text_zone, small_lettering=(lab_mask > 127) | (hb_mask > 127),
                        scale=s, corr=score)
    print("wrote", os.path.join(OUT, "card_winged.png"), out.shape)


main()
