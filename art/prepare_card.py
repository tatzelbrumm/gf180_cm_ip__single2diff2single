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
LABEL_T = 54                     # band thickness in card pixels (original about 43; thicker for readability)
LABEL_CAP = 0.58                 # cap height as a fraction of the band thickness
LABEL_CONDENSE = 0.84            # horizontal squeeze of the letters (the band is short)
LABEL_TRACK = 5                  # extra space between letters (card pixels): gaps must stay wider than the chip's minimum space
LABEL_STROKE = 1                 # extra stroke (card pixels each side) so that the stems survive the chip's width rules (stems about 0.9 um)
LABEL_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LABEL_YELLOW = (248, 214, 25)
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
        f = ImageFont.truetype(FONT, em); return sum(f.getlength(c) for c in MOTTO)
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
        pos += adv
    print(f"motto: em {em}px, cap height {capb[3]-capb[1]}px along {Ltot:.0f}px of scroll centre line")
    return np.array(layer)


def label_on_cap(out, jpg, M):
    """Draw the curved yellow band and the letters of LABEL_TEXT on the cap (out = card as float array)."""
    from PIL import ImageDraw, ImageFont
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
    em = int(LABEL_T * LABEL_CAP / 0.729)
    f = ImageFont.truetype(LABEL_FONT, em)
    # at least 10 % of the band length stays yellow at each end: the width rules remove narrower margins and the last letter would be filled in
    while LABEL_CONDENSE * sum(f.getlength(c) for c in LABEL_TEXT) + LABEL_TRACK * (len(LABEL_TEXT) - 1) > 0.80 * Ltot:
        em -= 1; f = ImageFont.truetype(LABEL_FONT, em)
    capb = f.getbbox("H"); capmid = (capb[1] + capb[3]) / 2
    total = LABEL_CONDENSE * sum(f.getlength(c) for c in LABEL_TEXT) + LABEL_TRACK * (len(LABEL_TEXT) - 1); pos = (Ltot - total) / 2
    layer = Image.new("L", img.size, 0)
    for ch in LABEL_TEXT:
        adv = f.getlength(ch)
        i = min(max(np.searchsorted(s_, pos + adv * LABEL_CONDENSE / 2), 1), len(s_) - 2)
        j0, j1 = max(i - 8, 0), min(i + 8, len(px) - 1)
        th = np.degrees(np.arctan2(cy[j1] - cy[j0], px[j1] - px[j0]))
        T = int(em * 2.2); tile = Image.new("L", (T, T), 0)
        ImageDraw.Draw(tile).text((T / 2 - adv / 2, T / 2 - capmid), ch, font=f, fill=255, stroke_width=LABEL_STROKE, stroke_fill=255)
        sq = tile.resize((max(int(T * LABEL_CONDENSE), 1), T), Image.BICUBIC)
        tile = Image.new("L", (T, T), 0); tile.paste(sq, ((T - sq.width) // 2, 0))
        tile = tile.rotate(-th, resample=Image.BICUBIC, center=(T / 2, T / 2))
        layer.paste(255, (int(px[i] - T / 2), int(cy[i] - T / 2)), tile)
        pos += adv * LABEL_CONDENSE + LABEL_TRACK
    img.paste((5, 5, 5), (0, 0), layer)
    print(f"label: arched band, thickness {LABEL_T}px, cap height {capb[3]-capb[1]}px, text {total:.0f}px along {Ltot:.0f}px")
    return np.array(img).astype(np.float32)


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
    out[:] = label_on_cap(out, jpg, M)
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, "card_winged.png"))
    np.savez_compressed(os.path.join(OUT, "card_layers.npz"), rest_alpha=rest[..., 3], figure_alpha=alo[..., 3], wings_alpha=wm, motto=motto, grey=grey,
                        scale=s, corr=score)
    print("wrote", os.path.join(OUT, "card_winged.png"), out.shape)


main()
