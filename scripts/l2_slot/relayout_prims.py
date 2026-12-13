#!/usr/bin/env python3
"""Re-layout of the primitives assigned to l2-slot (owner's remarks, migration docs/launch/PRIMITIVE_RELAYOUT_TASK.md
@ 46ba5808, 2026-12-03). Outputs in macros/l2_slot_primitives/: layout/<cell>.gds|.json, netlist/<cell>.cdl|.spice,
verification/<cell>/ (KLayout DRC, KLayout LVS, negative LVS test, Magic DRC + netgen), render/<cell>.png and
<cell>_zoom.png. The PMOS drawing code is l1-pmos-arrays' at 3225e7f6 (scripts/primitives: gate_stack, finalize,
fingers, tap_ring), unpacked by `fetch` into scripts/l2_slot/.cache/src_pmos_abut; the checks are its l1_checks.py.

    python3 scripts/l2_slot/relayout_prims.py fetch
    python3 scripts/l2_slot/relayout_prims.py l2s_su_oa [...]
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, ".cache")
SRC = os.path.join(CACHE, "src_pmos_abut", "scripts", "primitives")
PMOS_ABUT = "3225e7f6"
OUT = os.path.join(ROOT, "macros", "l2_slot_primitives")
LAYERS = ["21/0", "22/0", "30/0", "31/0", "32/0", "33/0", "34/0", "35/0", "36/0", "34/10", "36/10", "0/0"]


def fetch():
    import io
    import tarfile
    tgt = os.path.join(CACHE, "src_pmos_abut")
    shutil.rmtree(tgt, ignore_errors=True)
    os.makedirs(tgt)
    tar = subprocess.run(["git", "-C", ROOT, "archive", PMOS_ABUT, "scripts/primitives"], capture_output=True,
                         check=True).stdout
    tarfile.open(fileobj=io.BytesIO(tar)).extractall(tgt, filter="data")


def libs():
    if SRC not in sys.path:
        sys.path.insert(0, SRC)
    import pmos_slot
    import pmos_build
    import pmos_arrays
    import l1_checks
    import render
    return pmos_slot, pmos_build, pmos_arrays, l1_checks, render


# render palette (owner: layers legible): (layer, colour, dither pattern index, frame only)
PALETTE = [((21, 0), "#4060ff", 1, True), ((0, 0), "#808080", 1, True), ((22, 0), "#00a000", 5, False),
           ((30, 0), "#ff6060", 0, False), ((34, 0), "#2050ff", 9, False), ((36, 0), "#c000c0", 13, False),
           ((35, 0), "#202020", 0, False), ((33, 0), "#000000", 0, False), ((34, 10), "#0000a0", 0, False),
           ((36, 10), "#800080", 0, False), ((63, 63), "#000000", 0, False),
           ((42, 0), "#e07000", 3, False), ((38, 0), "#303030", 0, False), ((42, 10), "#a04000", 0, False)]


def draw(gds, png, box=None, width=1800, top_labels_only=False):
    """PNG of a cell with PALETTE (no implants, no Dualgate); box = zoom window in um. The image is cropped to the
    cell's bounding box (+3 %) or to the zoom window, its longer side `width` pixels, and carries the cell size (outline
    on 0/0, else the bounding box) or the zoom window in a band above it (coordinator 2026-12-03). Text labels are drawn
    by PIL in a sans font with a white outline, in their layer's colour (KLayout's own fonts are a fixed bitmap or an
    outlined gothic, neither legible at this scale)."""
    import klayout.db as kdb
    import klayout.lay as klay
    from PIL import Image, ImageDraw, ImageFont
    v = klay.LayoutView()
    v.set_config("background-color", "#ffffff")
    v.set_config("grid-visible", "false")
    v.set_config("text-visible", "false")
    v.load_layout(gds, True)
    ly = v.active_cellview().layout()
    top = ly.top_cell()
    full = top.dbbox()
    if box:
        tb = kdb.DBox(*box)
        label = f"{top.name}, zoom window {tb.width():.2f} x {tb.height():.2f} um"
    else:
        m = 0.03 * max(full.width(), full.height())
        tb = full.enlarged(kdb.DVector(m, m))
        li = ly.find_layer(0, 0)
        ob = top.dbbox_per_layer(li) if li is not None else full
        ob = ob if not ob.empty() else full
        label = f"{top.name}  {ob.width():.2f} x {ob.height():.2f} um"
    if tb.width() >= tb.height():
        wpx, hpx = width, max(160, round(width * tb.height() / tb.width()))
    else:
        wpx, hpx = max(160, round(width * tb.width() / tb.height())), width
    v.max_hier()
    v.clear_layers()
    colours = {}
    for (ln, dt), col, dith, frame in PALETTE:
        lp = klay.LayerProperties()
        lp.source = f"{ln}/{dt}@1"
        c = int(col[1:], 16)
        lp.fill_color, lp.frame_color = c, c
        lp.dither_pattern = 1 if frame else dith
        lp.width = 2 if frame else 1
        lp.transparent = True
        v.insert_layer(v.end_layers(), lp)
        colours[(ln, dt)] = col
    v.save_image_with_options(png, wpx, hpx, 0, 0, 0, tb, False)
    lay_im = Image.open(png).convert("RGB")
    font = ImageFont.load_default(size=max(24, min(36, round(min(wpx, hpx) * 0.06))))
    band = font.getbbox(label)[3] + 16                 # label band above the drawing: never covers the layout
    im = Image.new("RGB", (lay_im.width, lay_im.height + band), "white")
    im.paste(lay_im, (0, band))
    d = ImageDraw.Draw(im)
    d.text((10, 8), label, fill="black", font=font)
    d.line([0, band - 1, im.width, band - 1], fill="#c0c0c0")
    tfont = ImageFont.load_default(size=max(14, min(30, round(max(wpx, hpx) * 0.014))))
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        col = colours.get((info.layer, info.datatype), "#000000")
        it = top.begin_shapes_rec(li)
        if top_labels_only:
            it.max_depth = 0
        while not it.at_end():
            sh = it.shape()
            if sh.is_text():
                t = it.dtrans() * sh.dtext
                x, y = t.trans.disp.x, t.trans.disp.y
                if tb.left <= x <= tb.right and tb.bottom <= y <= tb.top:
                    px = (x - tb.left) / tb.width() * wpx
                    py = band + (tb.top - y) / tb.height() * hpx
                    w = d.textbbox((0, 0), t.string, font=tfont)[2]
                    px = min(max(2, px + 4), im.width - w - 4)
                    d.text((px, py - 4), t.string, fill=col, font=tfont, anchor="ls", stroke_width=3,
                           stroke_fill="white")
            it.next()
    im.save(png)


def check_and_render(cell, neg_pair, zoom=None):
    _, _, _, l1_checks, render = libs()
    gds = os.path.join(OUT, "layout", cell + ".gds")
    cdl = os.path.join(OUT, "netlist", cell + ".cdl")
    sp = os.path.join(OUT, "netlist", cell + ".spice")
    vd = os.path.join(OUT, "verification", cell)
    shutil.rmtree(vd, ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, cell, os.path.join(vd, "drc"))
    ok, log = l1_checks.lvs(gds, cell, cdl, os.path.join(vd, "lvs"))
    neg_ok, nlog = l1_checks.lvs_negative(gds, cell, cdl, os.path.join(vd, "lvs_negative"), *neg_pair)
    wrong = os.path.join(vd, "lvs_negative", cell + ".gds")
    if os.path.exists(wrong):
        os.remove(wrong)
    mn, mok, mrpt, mout = l1_checks.magic_netgen(gds, cell, sp, os.path.join(vd, "magic"))
    img = os.path.join(OUT, "render")
    os.makedirs(img, exist_ok=True)
    draw(gds, os.path.join(img, cell + ".png"))
    if zoom:
        draw(gds, os.path.join(img, cell + "_zoom.png"), zoom)
    rel = lambda p: os.path.relpath(p, ROOT)  # noqa: E731
    res = dict(cell=cell, drc=n, drc_per=per, drc_report=rel(rep), lvs=ok, lvs_log=rel(log), neg=neg_ok,
               neg_pair=list(neg_pair), neg_log=rel(nlog), magic_drc=mn, netgen=mok, magic_report=rel(mrpt),
               netgen_report=rel(mout))
    with open(os.path.join(vd, "RESULTS.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(f"{cell}: KLayout DRC {n} {per or ''}; LVS {'match' if ok else 'MISMATCH'}; negative "
          f"{'fails as expected' if neg_ok else 'DID NOT FAIL'}; Magic DRC {mn}; netgen {'match' if mok else 'MISMATCH'}",
          flush=True)
    return res


def write_cell(ly, top, info, ports):
    _, pmos_build, pmos_arrays, _, _ = libs()
    pmos_build.finalize(ly, top, info)
    cell = info["cell"]
    for d in ("layout", "netlist"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    ly.write(os.path.join(OUT, "layout", cell + ".gds"))
    pmos_arrays.write_netlists(info, ports, os.path.join(OUT, "netlist", cell))
    with open(os.path.join(OUT, "layout", cell + ".json"), "w") as f:
        json.dump(info, f, indent=1)
    return info


def l2s_su_oa():
    """OA core start-up MS1A, MS1B (pfet_06v0 W 0.5 L 50, vdd - ms1 - ks, gate en_b): side by side along their width
    under one 50 um poly gate (gates connected by abutment), MS1B with source and drain swapped so both ms1 ends are
    on one side (joined outside the ring). Was l2s_su_oa = switch_row, two 50 um gates end to end."""
    pmos_slot = libs()[0]
    ly, top, info, ports = pmos_slot.gate_stack([("MS1A", 0.5, "vdd", "ms1"), ("MS1B", 0.5, "ks", "ms1")], nf=1,
                                                l=50.0, gate="en_b", cell_name="l2s_su_oa")
    info = write_cell(ly, top, info, ports)
    w, h = info["size"]
    return check_and_render("l2s_su_oa", ("ks", "ms1"), zoom=[0.0, 0.0, 9.0, h])


def draw_lib():
    libs()
    import pmos_draw
    return pmos_draw


def finalize_n(ly, top, pins, margin=0.45, pin_in=0.14):
    """NMOS cells without a closed ring: outline = bounding box of all shapes + margin (>= Dualgate's 0.4 over poly),
    PR boundary and Dualgate = outline, origin at its lower left; Metal2 pin lines that end within 0.5 um of the
    bounding box are carried to `pin_in` inside the outline. pins: [(name, layer, x, y, edge)]"""
    import klayout.db as kdb
    bb = top.dbbox()
    ob = kdb.DBox(round(bb.left - margin, 3), round(bb.bottom - margin, 3), round(bb.right + margin, 3),
                  round(bb.top + margin, 3))
    m2 = ly.layer(36, 0)
    for (_, lay, x, y, edge) in pins:
        if lay != "m2":
            continue
        if edge == "W":
            top.shapes(m2).insert(kdb.DBox(ob.left + pin_in, y - 0.19, bb.left + 0.38, y + 0.19))
        elif edge == "E":
            top.shapes(m2).insert(kdb.DBox(bb.right - 0.38, y - 0.19, ob.right - pin_in, y + 0.19))
        elif edge == "N":
            top.shapes(m2).insert(kdb.DBox(x - 0.19, bb.top - 0.38, x + 0.19, ob.top - pin_in))
        elif edge == "S":
            top.shapes(m2).insert(kdb.DBox(x - 0.19, ob.bottom + pin_in, x + 0.19, bb.bottom + 0.38))
    top.shapes(ly.layer(55, 0)).insert(ob)
    top.shapes(ly.layer(0, 0)).insert(ob)
    top.transform(kdb.DTrans(-ob.left, -ob.bottom))
    return [round(ob.width(), 3), round(ob.height(), 3)], [(n, l, round(x - ob.left, 3), round(y - ob.bottom, 3), e)
                                                          for (n, l, x, y, e) in pins]


def write_n(ly, top, cell, ports, devices, pins, size, extra=None):
    """devices: [(name, d, g, s, b, model, W, L, nf)]"""
    for d in ("layout", "netlist"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    ly.write(os.path.join(OUT, "layout", cell + ".gds"))
    for ext, card in (("cdl", "M"), ("spice", "X")):
        with open(os.path.join(OUT, "netlist", f"{cell}.{ext}"), "w") as f:
            f.write(f"* {cell}: reference netlist written by scripts/l2_slot/relayout_prims.py\n")
            f.write(f".subckt {cell} {' '.join(ports)}\n")
            for (n, d, g, s, b, m, w, l, nf) in devices:
                f.write(f"{card}{n} {d} {g} {s} {b} {m} W={w:g}u L={l:g}u nf={nf}\n")
            f.write(".ends\n")
    info = dict(cell=cell, size=size, pins=[dict(name=n, layer=l, x=x, y=y, edge=e) for (n, l, x, y, e) in pins],
                devices=devices, **(extra or {}))
    with open(os.path.join(OUT, "layout", cell + ".json"), "w") as f:
        json.dump(info, f, indent=1)
    return info


def tap_bar(g, x1, y1, x2, pol="n", rows=1):
    """substrate tap strip (for NMOS: p+ in the substrate) along x, COMP ring_w high from y1 (plus one contact pitch
    per further contact row: the owner's "second contact row" for LU.7, 2026-12-03), contacts, Metal1"""
    D = draw_lib()
    R = D.R
    w = round(R["ring_w"] + (rows - 1) * R["co_pitch"], 3)
    g.box("comp", x1, y1, x2, y1 + w)
    g.box("m1", x1, y1, x2, y1 + w)
    for r in range(rows):
        yc = y1 + R["ring_w"] / 2 + r * R["co_pitch"]
        for xx in D.positions(x1, x2, R["co"], R["co_pitch"], R["co_enc"]):
            g.box("contact", xx, yc - R["co"] / 2, xx + R["co"], yc + R["co"] / 2)
    ie = R["imp_enc"]
    g.box("pplus" if pol == "n" else "nplus", x1 - ie, y1 - ie, x2 + ie, y1 + w + ie)
    return (x1, y1, x2, y1 + w)


def nsw_rb_slot():
    """Replica-bias switches TGN (iref - ni, gate en), TDN (ni - vss), SPDC (vcm - vss), SPDR (vref - vss), all
    nfet_06v0 W 1 L 1, gates of TDN / SPDC / SPDR on en_b. Owner: no guard structures, abut gates and sources where
    possible. One diffusion  iref | TGN | ni | TDN | vss | SPDC | vcm  (TGN / TDN share ni, TDN / SPDC share the vss
    source); SPDR below SPDC on the same poly finger (gate abutted), its vss joined to the row's vss in Metal1; the
    en_b fingers joined by a poly head above the row, en's head below TGN. No closed ring: one p+ substrate tap strip
    under the devices (vss), for the bulk; at stretto the block shares it with its neighbours."""
    D = draw_lib()
    R = D.R
    ly = D.new_layout()
    top = ly.create_cell("nsw_rb_slot")
    g = D.Geo(ly, top)
    W, L = 1.0, 1.0
    yA, gap = 0.0, 0.60
    yB = round(yA - gap - W, 3)
    fA = D.fingers(g, 0.0, yA, W, L, 3, "n", "v", implant=True)
    xg2 = fA["gates"][2]
    fB = D.fingers(g, round(xg2[0] - R["sd_end"], 3), yB, W, L, 1, "n", "v", implant=True)
    # SPDC's finger continues down through the gap into SPDR (one poly gate); one n+ implant over the gap (NP.2)
    g.box("poly", xg2[0], yB + W, xg2[1], yA)
    x0B = round(xg2[0] - R["sd_end"], 3)
    g.box("nplus", x0B - R["imp_enc"], yB + W, x0B + fB["lu"] + R["imp_enc"], yA)
    # en_b head above the row over TDN and SPDC; en head below TGN
    ph1, ph2 = round(yA + W + R["poly_comp"], 3), round(yA + W + R["poly_comp"] + 0.40, 3)
    g1, g2 = fA["gates"][1], fA["gates"][2]
    for (a, b) in (g1, g2):
        g.box("poly", a, yA + W, b, ph2)
    g.box("poly", g1[0], ph1, g2[1], ph2)
    xb = round((g1[1] + g2[0]) / 2, 3)        # over the vss column between the two fingers
    g.box("contact", xb - 0.11, (ph1 + ph2) / 2 - 0.11, xb + 0.11, (ph1 + ph2) / 2 + 0.11)
    g.box("m1", xb - 0.19, ph1 - 0.04, xb + 0.19, ph2 + 0.04)
    g0 = fA["gates"][0]
    pl1, pl2 = round(yA - R["poly_comp"] - 0.40, 3), round(yA - R["poly_comp"], 3)
    g.box("poly", g0[0], pl1, g0[1], yA)
    xa = round((g0[0] + g0[1]) / 2, 3)
    g.box("contact", xa - 0.11, (pl1 + pl2) / 2 - 0.11, xa + 0.11, (pl1 + pl2) / 2 + 0.11)
    g.box("m1", xa - 0.19, pl1 - 0.04, xa + 0.19, pl2 + 0.04)
    cA, cB = fA["sd_c"], fB["sd_c"]
    # vss: row A column 2 and row B column 0 (same x) joined across the gap; tap strip below row B
    g.box("m1", cA[2] - 0.19, yB + W, cA[2] + 0.19, yA)
    ytap = round(yB - R["endcap"] - R["poly_comp"] - R["ring_w"], 3)
    xl, xr = round(-0.20, 3), round(fA["lu"] + 0.20, 3)
    tap_bar(g, xl, ytap, xr, "n")
    g.box("m1", cB[0] - 0.19, ytap, cB[0] + 0.19, yB)
    pins = []
    # Metal2 pins: iref, en to the west; vcm, vref to the east; ni, en_b to the north
    for (net, x, y, edge) in (("iref", cA[0], yA + W / 2, "W"), ("en", xa, (pl1 + pl2) / 2, "W"),
                              ("vcm", cA[3], yA + W / 2, "E"), ("vref", cB[1], yB + W / 2, "E"),
                              ("ni", cA[1], yA + W / 2, "N"), ("en_b", xb, (ph1 + ph2) / 2, "N")):
        g.via_at(x, y, m1=False, m2=False)
        g.box("m2", x - 0.19, y - 0.19, x + 0.19, y + 0.19)
        pins.append((net, "m2", x, y, edge))
    # M2 from each via to its edge, drawn by finalize_n from the bbox edge; bridge via -> bbox edge here
    bbx = top.dbbox()
    for (net, _, x, y, edge) in pins:
        if edge == "W":
            g.box("m2", bbx.left, y - 0.19, x + 0.19, y + 0.19)
        elif edge == "E":
            g.box("m2", x - 0.19, y - 0.19, bbx.right, y + 0.19)
        elif edge == "N":
            g.box("m2", x - 0.19, y - 0.19, x + 0.19, bbx.top)
    for (net, _, x, y, edge) in pins:
        g.label("m2_label", net, x, y)
    g.label("m1_label", "vss", (xl + xr) / 2, ytap + R["ring_w"] / 2)
    pins.append(("vss", "m1", (xl + xr) / 2, ytap + R["ring_w"] / 2, "-"))
    size, pins = finalize_n(ly, top, pins)
    N = "nfet_06v0"
    devs = [("TGN", "iref", "en", "ni", "vss", N, 1, 1, 1), ("TDN", "ni", "en_b", "vss", "vss", N, 1, 1, 1),
            ("SPDC", "vcm", "en_b", "vss", "vss", N, 1, 1, 1), ("SPDR", "vref", "en_b", "vss", "vss", N, 1, 1, 1)]
    write_n(ly, top, "nsw_rb_slot", ["iref", "ni", "vcm", "vref", "en", "en_b", "vss"], devs, pins, size,
            dict(before=[11.16, 10.23]))
    # negative test: en <-> en_b (vcm <-> vref would be the same circuit: SPDC and SPDR are interchangeable)
    return check_and_render("nsw_rb_slot", ("en", "en_b"), zoom=[0.0, 0.0, size[0], size[1]])


def simple_mos(cell, pol, w, l, d, gnet, snet, bulk, nf=1, name="M0", tap_rows=1):
    """One transistor ("simple transistor", owner 2026-12-03): fingers with S/D contacts and Metal1, a poly head with
    one contact above, the bulk tap as one strip below (p+ in the substrate for NMOS; n+ in the n-well for PMOS, the
    well over device and strip), no closed ring. Pins on Metal2: source W, drain E, gate N; bulk on the strip's
    Metal1. Returns (layout, cell, pins, device)."""
    D = draw_lib()
    R = D.R
    ly = D.new_layout()
    top = ly.create_cell(cell)
    g = D.Geo(ly, top)
    f = D.fingers(g, 0.0, 0.0, w, l, nf, pol, "v", implant=True)
    ga, gb = f["gates"][0][0], f["gates"][-1][1]
    ph1, ph2 = round(w + R["poly_comp"], 3), round(w + R["poly_comp"] + 0.40, 3)
    for (a, b) in f["gates"]:
        g.box("poly", a, w, b, ph2)
    g.box("poly", ga, ph1, gb, ph2)
    xg = round((ga + gb) / 2, 3)
    g.box("contact", xg - 0.11, (ph1 + ph2) / 2 - 0.11, xg + 0.11, (ph1 + ph2) / 2 + 0.11)
    g.box("m1", xg - 0.19, ph1 - 0.04, xg + 0.19, ph2 + 0.04)
    ytap = round(-R["endcap"] - R["poly_comp"] - R["ring_w"] - (tap_rows - 1) * R["co_pitch"], 3)
    tw = round(R["ring_w"] + (tap_rows - 1) * R["co_pitch"], 3)
    xl, xr = round(-0.20, 3), round(f["lu"] + 0.20, 3)
    tap_bar(g, xl, ytap, xr, "n" if pol == "n" else "p", rows=tap_rows)
    if pol == "p":
        ep, en = R["nw_enc_p"], R["nw_enc_n"]
        g.box("nwell", min(-ep, xl - en), ytap - en, max(f["lu"] + ep, xr + en), w + ep)
    sc = [c for c, k in zip(f["sd_c"], f["kind"]) if k == "s"]
    dc = [c for c, k in zip(f["sd_c"], f["kind"]) if k == "d"]
    pins = []
    # one Metal2 bar per net at mid-width; with more than one finger a net's bar spans the other net's column, so the
    # source bar runs 0.4 um below and the drain bar 0.4 um above the middle (single-finger cells keep y = w / 2)
    multi = any(len(cols) > 1 for net, cols in ((snet, sc), (d, dc)) if net != bulk)   # bulk-net columns go down
    if multi and w < 1.2:
        raise ValueError(f"{cell}: finger width {w} too narrow for separate source / drain bars")
    for (net, cols, edge) in ((snet, sc, "W"), (d, dc, "E")):
        if net == bulk:                     # a source on the bulk net goes down to the tap strip
            for c in cols:
                g.box("m1", c - 0.19, ytap, c + 0.19, 0.0)
            continue
        y = round(w / 2 + ((-0.4 if edge == "W" else 0.4) if multi else 0.0), 3)
        for c in cols:
            g.via_at(c, y, m1=False, m2=False)
        g.box("m2", min(cols) - 0.19, y - 0.19, max(cols) + 0.19, y + 0.19)
        pins.append((net, "m2", cols[0] if edge == "W" else cols[-1], y, edge))
    g.via_at(xg, (ph1 + ph2) / 2, m1=False, m2=False)
    pins.append((gnet, "m2", xg, round((ph1 + ph2) / 2, 3), "N"))
    bbx = top.dbbox()
    for (net, _, x, y, edge) in pins:
        if edge == "W":
            g.box("m2", bbx.left, y - 0.19, x + 0.19, y + 0.19)
        elif edge == "E":
            g.box("m2", x - 0.19, y - 0.19, bbx.right, y + 0.19)
        else:
            g.box("m2", x - 0.19, y - 0.19, x + 0.19, bbx.top)
        g.label("m2_label", net, x, y)
    g.label("m1_label", bulk, (xl + xr) / 2, ytap + tw / 2)
    pins.append((bulk, "m1", (xl + xr) / 2, ytap + tw / 2, "-"))
    model = "nfet_06v0" if pol == "n" else "pfet_06v0"
    return ly, top, pins, (name, d, gnet, snet, bulk, model, w * nf, l, nf)


def build_simple(cell, pol, w, l, d, gnet, snet, bulk, ports, neg, before, nf=1, name="M0", tap_rows=1):
    ly, top, pins, dev = simple_mos(cell, pol, w, l, d, gnet, snet, bulk, nf, name, tap_rows)
    size, pins = finalize_n(ly, top, pins, margin=0.85 if pol == "p" else 0.45)
    write_n(ly, top, cell, ports, [dev], pins, size, dict(before=before, kind="simple transistor"))
    return check_and_render(cell, neg, zoom=None)


def l2s_tgp():
    """replica-bias TGP (pfet_06v0 W 1 L 1, iref - ni, gate en_b), as a simple transistor (owner: route as simple
    transistor); was a switch_row cell with a closed n+ ring"""
    return build_simple("l2s_tgp", "p", 1.0, 1.0, "ni", "en_b", "iref", "vdd", ["en_b", "ni", "iref", "vdd"],
                        ("en_b", "ni"), [6.22, 5.94], name="TGP")


def l2s_tsn():
    """distribution TSN (nfet_06v0 W 1 L 1, vpc_bg - vpcl, gate selbg), as a simple transistor; was a strips cell with
    a closed p+ ring"""
    return build_simple("l2s_tsn", "n", 1.0, 1.0, "vpc_bg", "selbg", "vpcl", "vss", ["vpc_bg", "vpcl", "selbg", "vss"],
                        ("selbg", "vpcl"), [5.64, 7.53], name="TSN")


def bg_nsmall_slot():
    """Bandgap core small NMOS: MS2 (ks - vss, gate g, W 10 L 1), SKS (ks - vss, gate en_b, W 1 L 1), MS3 (vpg - vss,
    gate ks, W 0.5 L 2). Owner: completely rearranged by stretto. One diffusion, stepped in height,
        vss | MS2 | ks | SKS | vss | MS3 | vpg
    (MS2 / SKS share drain ks and SKS / MS3 the vss source); each step leaves 0.30 um between the next gate's field
    poly and the taller diffusion (PL.5a_MV). Gate heads: MS2 and SKS above, MS3 (gate ks) above and tied to the ks
    column in Metal1. No closed ring: one p+ tap strip below (vss)."""
    D = draw_lib()
    R = D.R
    ly = D.new_layout()
    top = ly.create_cell("bg_nsmall_slot")
    g = D.Geo(ly, top)
    se, sm, cg, pc = R["sd_end"], R["sd_mid"], R["co_gate"], R["poly_comp"]
    # x positions
    x_ms2 = se                      # MS2 gate
    x_ks = x_ms2 + 1.0              # ks: tall part sd_mid, short part 0.60
    x_sks = x_ks + sm + 0.60
    x_vs = x_sks + 1.0              # vss: tall part sd_mid (W 1), short part 0.30 (W 0.5)
    x_ms3 = x_vs + sm + pc
    x_vpg = x_ms3 + 2.0
    x_end = x_vpg + se
    comp = [(0, 0, x_ms2, 10), (x_ms2, 0, x_ks, 10), (x_ks, 0, x_ks + sm, 10), (x_ks + sm, 0, x_sks, 1),
            (x_sks, 0, x_vs, 1), (x_vs, 0, x_vs + sm, 1), (x_vs + sm, 0, x_ms3, 0.5), (x_ms3, 0, x_vpg, 0.5),
            (x_vpg, 0, x_end, 0.5)]
    for b in comp:
        g.box("comp", *[round(v, 3) for v in b])
    ec = R["endcap"]
    heads = {}
    for name, (xa, w, l) in {"MS2": (x_ms2, 10.0, 1.0), "SKS": (x_sks, 1.0, 1.0), "MS3": (x_ms3, 0.5, 2.0)}.items():
        h1, h2 = round(w + pc, 3), round(w + pc + 0.40, 3)
        g.box("poly", xa, -ec, xa + l, h2)
        xc = round(xa + l / 2, 3)
        g.box("contact", xc - 0.11, (h1 + h2) / 2 - 0.11, xc + 0.11, (h1 + h2) / 2 + 0.11)
        g.box("m1", xc - 0.19, h1 - 0.04, xc + 0.19, h2 + 0.04)
        heads[name] = (xc, round((h1 + h2) / 2, 3))
    # S/D contact columns and Metal1
    cols = {"vss_l": (round(x_ms2 - cg - 0.11, 3), 10.0), "ks": (round(x_ks + sm / 2, 3), 10.0),
            "vss_r": (round(x_vs + sm / 2, 3), 1.0), "vpg": (round(x_vpg + cg + 0.11, 3), 0.5)}
    for key, (c, h) in cols.items():
        for yy in D.positions(0, h, R["co"], R["co_pitch"], R["co_enc"]):
            g.box("contact", c - 0.11, yy, c + 0.11, yy + R["co"])
        g.box("m1", c - 0.19, 0, c + 0.19, h)
    ie, ig = R["imp_enc"], R["imp_gate"]
    g.box("nplus", -ie, -ig, x_end + ie, 10 + ig)
    ytap = round(-ec - pc - R["ring_w"], 3)
    xl, xr = -0.20, round(x_end + 0.20, 3)
    tap_bar(g, xl, ytap, xr, "n")
    for key in ("vss_l", "vss_r"):
        c = cols[key][0]
        g.box("m1", c - 0.19, ytap, c + 0.19, 0)
    # MS3 gate (ks) to the ks column: Metal1 above the SKS head
    cks = cols["ks"][0]
    x3, y3 = heads["MS3"]
    ylk = round(heads["SKS"][1] + 0.24 + 0.23 + 0.19, 3)
    g.box("m1", cks - 0.19, ylk - 0.19, x3 + 0.19, ylk + 0.19)
    g.box("m1", x3 - 0.19, y3, x3 + 0.19, ylk + 0.19)
    pins = [("ks", "m2", cks, 5.0, "W"), ("vpg", "m2", cols["vpg"][0], 0.25, "E"),
            ("g", "m2", heads["MS2"][0], heads["MS2"][1], "N"), ("en_b", "m2", heads["SKS"][0], heads["SKS"][1], "N")]
    for (net, _, x, y, edge) in pins:
        g.via_at(x, y, m1=False, m2=False)
        g.box("m2", x - 0.19, y - 0.19, x + 0.19, y + 0.19)
    bbx = top.dbbox()
    for (net, _, x, y, edge) in pins:
        if edge == "W":
            g.box("m2", bbx.left, y - 0.19, x + 0.19, y + 0.19)
        elif edge == "E":
            g.box("m2", x - 0.19, y - 0.19, bbx.right, y + 0.19)
        else:
            g.box("m2", x - 0.19, y - 0.19, x + 0.19, bbx.top)
        g.label("m2_label", net, x, y)
    g.label("m1_label", "vss", (xl + xr) / 2, ytap + R["ring_w"] / 2)
    pins.append(("vss", "m1", (xl + xr) / 2, ytap + R["ring_w"] / 2, "-"))
    size, pins = finalize_n(ly, top, pins)
    N = "nfet_06v0"
    devs = [("MS2", "ks", "g", "vss", "vss", N, 10, 1, 1), ("SKS", "ks", "en_b", "vss", "vss", N, 1, 1, 1),
            ("MS3", "vpg", "ks", "vss", "vss", N, 0.5, 2, 1)]
    write_n(ly, top, "bg_nsmall_slot", ["ks", "vpg", "g", "en_b", "vss"], devs, pins, size, dict(before=[12.26, 18.33]))
    return check_and_render("bg_nsmall_slot", ("g", "en_b"), zoom=[0.3, 0.0, size[0] - 0.3, 3.6])


# generic simple transistors for the cells broken up at stretto level (owner: oa_nsmall_slot "break up into simple
# transistors", pmos_slot_switches "break up at stretto level"); pins d (E), s (W), g (N), bulk on the tap strip
GENERIC = {"l2s_n_w10l1": ("n", 10.0, 1.0), "l2s_n_w1l1": ("n", 1.0, 1.0), "l2s_n_w0p5l2": ("n", 0.5, 2.0),
           "l2s_p_w4l1": ("p", 4.0, 1.0), "l2s_p_w1l1": ("p", 1.0, 1.0),
           "l2s_p_w2l1": ("p", 2.0, 1.0),   # P2C (oa_core_pd), broken out of pmos_oa_cascodes by l1-pmos-arrays
           "l2s_n_w1l15": ("n", 1.0, 15.0),   # BNC (bias_tree_rb), taken out of nfold_rb_slot by l1-nmos-arrays
           "l2s_p_w8l1nf2": ("p", 8.0, 1.0, 2),    # P8C (oa_core_pd), out of pmos_oa_cascodes (decision 2; 717ddc1a)
           "l2s_p_w12l1nf2": ("p", 12.0, 1.0, 2, "tap2"),  # PBCV (bias_dist_pd, gate vpc_bg; coordinator 01:48);
           # second tap contact row: LU.7 2.8 % < 3 % in bias_dist_pd (owner: "Second contact row", 02:21)
           "l2s_n_w2l6nf2": ("n", 2.0, 6.0, 2, "s=bulk"),  # SF (vref_s2d_rb, source on vss; coordinator 02:09)
           # s16_bias_rx (g2-slot 899dbfd8, slot pass 13 Dec): MN1 / MN2 (NMOS mirror), MP1 / MP2 (PMOS mirror)
           "l2s_n_w6l6": ("n", 6.0, 6.0), "l2s_p_w20l4nf2": ("p", 20.0, 4.0, 2)}
# Entries: (polarity, total W as on the sheet, L[, nf[, flags]]); each finger is W / nf wide; "s=bulk": the
# source is the bulk net (ports d g <bulk>), its fingers go down to the tap strip; "tap2": two tap contact rows.
# break-up groups: (polarity, [(sheet device, generic cell)], what they replace). The owner (2026-12-03):
# pmos_slot_switches is broken up; its seven devices sit on three sheets, so they are grouped by destination
# (bias_dist_pd output switches, bias_dist_pd select), and SVPG (oa_core_pd, beside l2s_su_oa) and SPG (bg_core_pd /
# s16_bg, beside the bandgap start-up) are single simple transistors (l2s_p_w1l1) with no group. Final arrangement
# with the neighbours at the stretto stage.
GROUPS = {
    "oa_nsmall_slot": ("n", [("MC10", "l2s_n_w10l1"), ("MS2", "l2s_n_w10l1"), ("SKS", "l2s_n_w1l1"),
                             ("MS3", "l2s_n_w0p5l2")], "oa_nsmall_slot 14.58 x 19.23"),
    "ps_out_switches": ("p", [("PS0", "l2s_p_w4l1"), ("PS1", "l2s_p_w4l1"), ("PS2", "l2s_p_w4l1")],
                        "3 of the 7 devices of pmos_slot_switches 24.70 x 9.32 (bias_dist_pd, gate en5_b)"),
    "ps_select_switches": ("p", [("TSP", "l2s_p_w1l1"), ("SPU", "l2s_p_w1l1")],
                           "2 of the 7 devices of pmos_slot_switches 24.70 x 9.32 (bias_dist_pd, vpcl select)"),
}


def generic(cell):
    pol, w, l, *rest = GENERIC[cell]
    nf = rest[0] if rest else 1
    bulk = "vss" if pol == "n" else "vdd"
    sb = "s=bulk" in rest[1:]
    snet = bulk if sb else "s"
    ports = ["d", "g", bulk] if sb else ["d", "g", "s", bulk]
    return build_simple(cell, pol, round(w / nf, 3), l, "d", "g", snet, bulk, ports, ("g", "d"), None, nf=nf,
                        name="M0", tap_rows=2 if "tap2" in rest[1:] else 1)


def generic_name(pol, w, l, nf=1):
    f = lambda v: (f"{v:g}").replace(".", "p")  # noqa: E731
    return f"l2s_{pol}_w{f(w)}l{f(l)}" + (f"nf{int(nf)}" if nf > 1 else "")


def ensure_generic(pol, w, l, nf=1):
    """the generic simple transistor of these sizes (total W, L, nf); built and checked if it does not exist yet"""
    cell = generic_name(pol, w, l, nf)
    if cell not in GENERIC:
        GENERIC[cell] = (pol, w, l, nf) if nf > 1 else (pol, w, l)
        CELLS[cell] = lambda c=cell: generic(c)
    if not os.path.exists(os.path.join(OUT, "layout", cell + ".gds")):
        r = generic(cell)
        print(f"{cell}: {r}", flush=True)
    return cell


def group_preview(group):
    """Preview of a broken-up cell's devices as simple transistors side by side, abutting outlines, bottom-aligned;
    their tap strips joined into one (and, for PMOS, one n-well), as the block would share them at stretto. Device
    names as text on 63/63 (no pins). Not a primitive (rule 3: the block places the devices): checked by KLayout DRC
    only, the devices themselves by their generic cells' checks."""
    import klayout.db as kdb
    pol, items, before = GROUPS[group]
    D = draw_lib()
    R = D.R
    ly = kdb.Layout()
    ly.dbu = 0.001
    top = ly.create_cell(group + "_preview")
    cells, x = {}, 0.0
    boxes = []
    for (dev, gc) in items:
        if gc not in cells:
            src = kdb.Layout()
            src.read(os.path.join(OUT, "layout", gc + ".gds"))
            c = ly.create_cell(gc)
            c.copy_tree(src.top_cell())
            cells[gc] = c
        c = cells[gc]
        bb = c.dbbox()
        top.insert(kdb.DCellInstArray(c.cell_index(), kdb.DTrans(x - bb.left, -bb.bottom)))
        boxes.append((dev, x, bb.width(), bb.height()))
        x += bb.width()
    g = D.Geo(ly, top)
    m = 0.45 if pol == "n" else 0.85
    yt = m + (R["imp_enc"] if pol == "n" else R["nw_enc_n"])   # the cells' tap strip: bbox bottom is its implant / well edge
    x1, x2 = m + 0.2, x - m - 0.2
    g.box("comp", x1, yt, x2, yt + R["ring_w"])
    g.box("m1", x1, yt, x2, yt + R["ring_w"])
    ie = R["imp_enc"]
    g.box("pplus" if pol == "n" else "nplus", x1 - ie, yt - ie, x2 + ie, yt + R["ring_w"] + ie)
    tl = ly.layer(63, 63)
    for (dev, x0, w, h) in boxes:
        top.shapes(tl).insert(kdb.DText(dev, kdb.DTrans(x0 + w / 2, h + 0.4)))
    top.flatten(True)
    if pol == "p":         # one n-well over the row: the cells' wells and the gaps between them
        nwr = kdb.Region(top.shapes(ly.layer(21, 0)))
        bb = nwr.bbox()
        lo = min(p.bbox().top for p in nwr.each())
        top.shapes(ly.layer(21, 0)).insert(kdb.Box(bb.left, bb.bottom, bb.right, lo))
    gds = os.path.join(OUT, "layout", group + "_preview.gds")
    ly.write(gds)
    _, _, _, l1_checks, _ = libs()
    vd = os.path.join(OUT, "verification", group + "_preview")
    shutil.rmtree(vd, ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, group + "_preview", os.path.join(vd, "drc"))
    img = os.path.join(OUT, "render")
    draw(gds, os.path.join(img, group + "_preview.png"))
    span = min(x, 14.0)
    draw(gds, os.path.join(img, group + "_preview_zoom.png"), [0.0, 0.0, span, max(b[3] for b in boxes) + 1.0])
    w_all, h_all = round(x, 2), round(max(b[3] for b in boxes), 2)
    res = dict(cell=group + "_preview", drc=n, drc_per=per, drc_report=os.path.relpath(rep, ROOT), size=[w_all, h_all],
               before=before, devices=items)
    os.makedirs(vd, exist_ok=True)
    with open(os.path.join(vd, "RESULTS.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(f"{group}_preview: KLayout DRC {n} {per or ''}; {w_all} x {h_all} um (replaces {before})", flush=True)
    return res


CAPB_CB = [(12, 12), (8, 18), (6, 24)]     # gate W (y) x L (x), all 144 um2: the PDK model is C = W * L * f(V)


def capb_cb_variant(w, l):
    """capb_cb (vcm_rb XCB, cap_nmos_06v0_b, well on vss) regenerated with the passives generator (moscap.py) at
    gate W x L; same gate area, so the same capacitance by the PDK model (sm141064.spice, cap_nmos_06v0_b:
    c = l * w * (...)), only the sheet's W / L would change. Checked by the passives checks (KLayout DRC + LVS, Magic
    DRC, netgen); written as capb_cb_w<W>l<L> next to the other l2-slot cells, the passives cell is not touched."""
    name = f"capb_cb_w{w}l{l}"
    env = dict(os.environ, PYTHONPATH=os.path.join(ROOT, "scripts", "primitives"), USER=os.environ.get("USER", "root"))
    subprocess.run([sys.executable, "-m", "passives.moscap", "--kind", "nb", "--w", str(w), "--l", str(l),
                    "--caps", "vcm:vss", "--out", OUT, "--name", name], cwd=ROOT, env=env, check=True,
                   stdout=subprocess.DEVNULL)
    gds = os.path.join(OUT, "layout", "gds", name + ".gds")
    vd = os.path.join(OUT, "verification", name)
    shutil.rmtree(vd, ignore_errors=True)
    subprocess.run([sys.executable, "-m", "passives.checks", gds, name,
                    os.path.join(OUT, "netlist", "source", name + ".spice"), vd], cwd=ROOT, env=env, check=True,
                   stdout=subprocess.DEVNULL)
    s = json.load(open(os.path.join(vd, "summary.json")))
    if (w, l) != CAPB_CB[0]:     # negative: this layout against the unchanged 12 x 12 netlist must fail on W / L
        import tempfile
        w0, l0 = CAPB_CB[0]
        ref = f"capb_cb_w{w0}l{l0}"
        with tempfile.TemporaryDirectory() as td:
            rsp = os.path.join(td, "ref.spice")
            with open(os.path.join(OUT, "netlist", "source", ref + ".spice")) as f:
                open(rsp, "w").write(f.read().replace(ref, name))
            subprocess.run([sys.executable, "-m", "passives.checks", gds, name, rsp, os.path.join(td, "out")],
                           cwd=ROOT, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            ns = json.load(open(os.path.join(td, "out", "summary.json")))
        neg = dict(test=f"layout {name} against the unchanged {w0} x {l0} reference ({ref}.spice, renamed)",
                   expect="fail", klayout_lvs=ns.get("klayout_lvs_result"), klayout_lvs_pass=ns.get("klayout_lvs_pass"),
                   netgen=ns["lvs_final"], netgen_property_errors=ns.get("lvs_property_errors"),
                   netgen_pass=ns["lvs_pass"],
                   verdict="fails as expected" if not ns.get("klayout_lvs_pass") and not ns["lvs_pass"]
                   else "DID NOT FAIL")
        with open(os.path.join(vd, "negative.json"), "w") as f:
            json.dump(neg, f, indent=1)
        print(f"{name}: negative (against {ref}) {neg['verdict']}", flush=True)
    info = json.load(open(os.path.join(OUT, "layout", "gds", name + ".json")))
    img = os.path.join(OUT, "render")
    draw(gds, os.path.join(img, name + ".png"))
    sx, sy = info["size_um"]
    draw(gds, os.path.join(img, name + "_zoom.png"), [0.0, sy - 6.0, 6.0, sy])   # gate head, vcm pin, ring corner
    die = {"PL.8", "M1.4", "M2.4", "M3.4", "M4.4", "M5.4", "MT.3", "DCF.1a", "DCF.1b", "DCF.1d", "CO.12"}
    real = {k: v for k, v in s.get("klayout_drc_rules", {}).items() if k not in die}
    print(f"{name}: KLayout DRC {real or 0} (density rules of a lone cell only) ; KLayout LVS "
          f"{s.get('klayout_lvs_result')} ; Magic DRC {s['magic_drc_total']} ; netgen {s['lvs_final']} ; "
          f"{sx} x {sy} um = {info['area_um2']} um2", flush=True)
    return s


CELLS = {"l2s_su_oa": l2s_su_oa, "nsw_rb_slot": nsw_rb_slot, "l2s_tgp": l2s_tgp, "l2s_tsn": l2s_tsn,
         "bg_nsmall_slot": bg_nsmall_slot}
CELLS.update({f"capb_cb_w{w}l{l}": (lambda w=w, l=l: capb_cb_variant(w, l)) for w, l in CAPB_CB})
CELLS.update({c: (lambda c=c: generic(c)) for c in GENERIC})
CELLS.update({g + "_preview": (lambda g=g: group_preview(g)) for g in GROUPS})

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "fetch":
        fetch()
        sys.exit(0)
    for name in args or list(CELLS):
        r = CELLS[name]()
