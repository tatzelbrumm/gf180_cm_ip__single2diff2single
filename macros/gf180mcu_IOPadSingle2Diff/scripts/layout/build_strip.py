#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""s2d_slot as the 75 um-wide STRIP of the re-joined input pad (task R, session l2-input-pad; floorplan
docs/migration/l2-input-pad/REJOIN_FLOORPLAN.md section 8). Cell name and ports of the sheet s2d_slot are kept.

The strip lies at slot x = 0 in the input band, slot y 257.35 .. 332.35. It abuts the pad cell's core edge at x = 0,
so pad and strip form one 75 um-wide rectangle. Strip-local um: x from the abutment, y = slot y - 257.35.
- Strip y = slot y - 257.355 (the pad cell's edge; l2-slot's frame, 8 Dec 17:25).
- West pins (x = 0): at the pad's core-edge pins, y = 75.0 - pad x.
- East pins (x = L, agreed with l2-slot 8 Dec 17:25): outp 58.0, outn 54.0, vcm 46.0, vref 42.0, iref 30.0,
  en_3v3 22.0, en_3v3_b 18.0. vref crosses the strip (nothing of the slot may), so it is a feed-through net of the
  strip: a layout-forced port of s2d_slot (BACKANNOTATION.md).
- vdd / vss: rails along the north / south edge, Metal1 + Metal2 + Metal3 with Via1 / Via2, entered at the east end
  through landings 8 um high (vdd y 67 .. 75, vss y 0 .. 8) with Metal2 and Metal3 at the edge, where l2-slot's
  landings abut. They are the vdd_5v0 path inside the strip (target: at least 6x less resistance than the delivered
  s2d_slot, TODO item 1). The vss rail carries a P+ substrate tap (under dualgate) for the ringless nsw / nen.
- Two rows (floorplan section 8): PMOS under the vdd rail, NMOS over the vss rail. s2d_m12 lies rotated along the
  north row: outp gate at its west end.
Routing: l2-slot's glue-mode block router (as build_slot.py, same pinned revision), Metal1 / Metal2. The strip owns
every layer in its footprint (l2-slot); constraints at x = 0: the harness Metal3 strip (x 0.24 .. 4.24, strip y
15.34 .. 59.66; Metal3 / Via2 >= 0.30 um from it) and Metal1 at x >= 0.255.

Cells: the confirmed l1 cells on migration (163a80d9): ncasc_s2d_pad narrow end dummies, nsw / nen ringless,
nmirror_tree_s2d_pad west side open (abutted to the sink's east ring), capl_pair P1, pmos_s2d_bias_tails P5.

usage: build_strip.py [out.gds.gz] [--length L] [--place-only]
"""
import os
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_slot as S  # noqa: E402
import l2lib as L  # noqa: E402
from gf180prim.geom import Box  # noqa: E402

BAND = 75.0
LENGTH = 195.0
RAIL = 2.6                      # rail height (Metal1 + Metal2 + Metal3); 2.6 keeps the router's grid row
                                # y 3.15 free beside the vss rail (its only access row below the cells)
LAND_W, LAND_H = 3.5, 8.0       # east-end landings (l2-slot: vdd y 67 .. 75, vss y 0 .. 8)
PAD_X = {"outn": 20.0, "outp": 25.0, "vref": 30.0, "vbp": 36.97, "vcm": 39.8, "x": 45.0, "y": 50.0}
WEST = {n: round(75.0 - x, 3) for n, x in PAD_X.items()}
EAST = {"outp": 58.0, "outn": 54.0, "vcm": 46.0, "vref": 42.0, "iref": 30.0, "en_3v3": 22.0, "en_3v3_b": 18.0}


def rot90_cell(src, out, name):
    """`src`'s top cell rotated by 90 degrees counter-clockwise, flattened, labels kept, outline (0/0) at the origin."""
    ly = kdb.Layout()
    ly.read(src)
    top = ly.top_cells()[0]
    top.flatten(-1, True)
    bb = kdb.Region(top.shapes(ly.layer(0, 0))).bbox()
    if bb.empty():
        bb = top.bbox()
    tr = kdb.Trans(kdb.Trans.R90)
    shift = kdb.Trans(kdb.Vector(bb.top, -bb.left))
    nl = kdb.Layout()
    nl.dbu = ly.dbu
    nc = nl.create_cell(name)
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        nli = nl.layer(info)
        for s in top.shapes(li).each():
            nc.shapes(nli).insert(s, shift * tr)
    nl.write(out)
    return out


def rail_cell(path, net, length, height, land_y1, land_y2, tap=False, y0=0.0):
    """A supply rail: Metal1 + Metal2 + Metal3 (Via1 / Via2) over 0..length x 0..height, and at the east end a landing
    LAND_W wide over land_y1 .. land_y2 (cell frame) with the same metals; label on Metal2 at the landing. tap: a P+
    substrate tap (COMP, Pplus, contacts) under the rail west of the landing, dualgate over it. y0: the rail's metal starts
    there (the vss rail: 0.3, so that its centre line lies 2 grid steps below the router's free row y 3.15, the reach of
    the router's pin jogs). Outline = 0..length x 0..height."""
    from gf180prim import route
    from gf180prim.tech import R as TR
    b = L.Builder(f"s2dpin_{net}")
    rail, land = Box(0, y0, length, height), Box(length - LAND_W, land_y1, length, land_y2)
    for m in ("m1", "m2", "m3"):
        b.box(m, rail)
    # via arrays: the rail west of the landing (0.5 um apart, so the two arrays keep the via spacing) and the landing
    for bx in (Box(0, y0, length - LAND_W - 0.5, height), land):
        L.via(b, bx, "m1", "m2")
        L.via(b, bx, "m2", "m3")
    if tap:
        cb = Box(0.4, y0 + 0.6, length - LAND_W - 0.6, height - 0.6)
        b.box("comp", cb)
        b.box("pplus", cb.grow(TR["imp_enc_comp"]))
        route.contacts(b, cb)
        b.box("dualgate", Box(0, 0, length - LAND_W - 0.2, height))
    L.label(b, "m2", length - LAND_W / 2, (land_y1 + land_y2) / 2, net)
    b.cell.shapes(b.layout.layer(0, 0)).insert(kdb.DBox(0, 0, length, height))
    b.write(path)
    return path


def relabel_cell(src, path, name, net, new, y_min):
    """A copy of a primitive with the labels `net` above y_min (cell frame) renamed `new`: a second bus of the same net
    that the cell does not join inside (the ringless nen_s2d_pad: vss buses at y 1.65 and 10.45), so that the router
    connects each bus on its own."""
    ly = kdb.Layout()
    ly.read(src)
    top = ly.top_cells()[0]
    top.name = name
    n = 0
    for li in ly.layer_indexes():
        sh = top.shapes(li)
        for s in list(sh.each(kdb.Shapes.STexts)):
            tx = s.text
            if tx.string == net and tx.y * ly.dbu > y_min:
                sh.replace(s, kdb.Text(new, tx.trans))
                n += 1
    assert n, (src, net)
    ly.write(path)
    return path


def epin_cell(path, net):
    """A Metal2 pin at the east edge: PIN_L long, PIN_W high, label at its east end."""
    b = L.Builder(f"s2dpin_e_{net}")
    L.m_box(b, "m2", 0, 0, S.PIN_L, S.PIN_W)
    L.label(b, "m2", S.PIN_L - 0.2, S.PIN_W / 2, net)
    b.cell.shapes(b.layout.layer(0, 0)).insert(kdb.DBox(0, 0, S.PIN_L, S.PIN_W))
    b.write(path)
    return path


# ---- placement (x, y = lower left of the outline; x before the shift DX) -------------------------------------------
Y_S, Y_N = 4.0, 42.2           # first row y of the south (NMOS) and north (PMOS) rows
DX = 3.0                              # west routing column between the pins (x 0 .. 1.2) and the first cells
SNK_W = 62.18
LD_X = 142.2
# 4.0 um channels between the south-row cells (TR|EN, EN|SW, SW|TL): their W/E pins share them;
# LC / PD 2.92 um east of M12 (the column for vbpc, lp and vdd into the north row)
PLACE = [
    ("SNK", "nsink_s2d_pad", 1.0, Y_S, None, dict(x="x", y="y", xc="xc", yc="yc", vbn="vbn", vss="vss")),
    ("TR", "nmirror_tree_s2d_pad", 1.0 + SNK_W, Y_S, None, dict(ni="ni", vbp="vbp", vbpc="vbpc", vss="vss")),
    ("EN", "s2d_nen", 97.03, Y_S, None, dict(en_b="en_b", en_3v3="en_3v3", kpm="_kpm", vss="vss", vss_b="vss")),
    ("CAS", "s2d_cas", 97.03, 18.2, None, dict(xc="xc", vcmfb="vcmfb", x="x", voutp="outp", voutn="outn",
                                               y="y", yc="yc", vdd="vdd", vss="vss", vbnc="vbnc")),
    ("SW", "nsw_s2d_pad", 129.98, Y_S, None, dict(iref="iref", ni="ni", voutp="outp", vcm="vcm", voutn="outn",
                                                 vbnc="vbnc", en_3v3="en_3v3", en_3v3_b="en_b", vss="vss")),
    ("CL", "capl_pair", 131.5, 16.7, None, dict(voutp="outp", voutn="outn", vss="vss")),
    ("TL", "pmos_s2d_bias_tails", 160.71, Y_S, None, dict(vbn="vbn", vbnc="vbnc", vbp="vbp", vdd="vdd")),
    ("IP", "pmos_s2d_ip", 122.7, 34.0, None, dict(vss="vss", en_b="en_b", vdd="vdd")),
    ("M12", "s2d_m12r", 1.0, 43.2, None, dict(u0_gp="outp", u0_gn="vcm", u0_x="xc", u0_y="yc", u1_gp="outn",
                                               u1_gn="vcm", u1_x="xc", u1_y="yc", vdd="vdd", vbp="vbp", vss="vss")),
    ("LC", "pmos_s2d_load_cascodes", 124.7, Y_N, None, dict(voutp="outp", lp="lp", vcmfb="vcmfb", dd="dd",
                                                             voutn="outn", ln="ln", vbpc="vbpc", vdd="vdd")),
    ("PD", "pmos_s2d_pd_switches", 124.7, 59.2, None, dict(en_3v3="en_3v3", voutp="outp", voutn="outn",
                                                            vbpc="vbpc", vcm="vcm", vdd="vdd")),
    ("LD", "s2d_ld", LD_X, Y_N, None, dict(vcmfb="vcmfb", dd="dd", lp="lp", ln="ln", vdd="vdd")),
]


def rail_straps(ly, top, box, step=0.5, gap=0.3, reach=8.0):
    """Metal1 straps from each rail straight to the next Metal1 of the same net (the supply rings of the cells beside the
    rail), in every column (step wide) whose strap keeps `gap` from any other net's Metal1. The router joins each cell's
    supply pin by a 0.3 um wire only; the straps put the rings on the rails directly (task V: the vdd IR drop set the
    output common-mode error). Connectivity: Metal1 .. Metal3 with Via1 / Via2 (the nets the LVS checked)."""
    d = ly.dbu
    l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(ly, top, []))
    lay = {n: l2n.make_layer(ly.layer(*ld), n) for n, ld in
           (("m1", (34, 0)), ("v1", (35, 0)), ("m2", (36, 0)), ("v2", (38, 0)), ("m3", (42, 0)))}
    for n in lay.values():
        l2n.connect(n)
    for a_, b_ in (("m1", "v1"), ("v1", "m2"), ("m2", "v2"), ("v2", "m3")):
        l2n.connect(lay[a_], lay[b_])
    l2n.extract_netlist()
    m1 = kdb.Region(top.begin_shapes_rec(ly.layer(34, 0))).merged()
    out = {}
    for net, px, py, y_rail, up in (("vdd", box[0] - LAND_W / 2, BAND - RAIL / 2, BAND - RAIL, False),
                                    ("vss", box[0] - LAND_W / 2, (0.3 + RAIL) / 2, RAIL, True)):
        n = l2n.probe_net(lay["m2"], kdb.DPoint(px, py))
        own = l2n.shapes_of_net(n, lay["m1"], True).merged()
        other = (m1 - own).sized(int(round(gap / d)))
        straps = kdb.Region()
        x = 1.0
        while x + step <= box[0] - LAND_W - 0.5:
            if up:      # vss: from the rail's top edge up to the first own Metal1 above it
                col = kdb.Region(kdb.DBox(x, y_rail + 0.01, x + step, y_rail + reach).to_itype(d))
                hit = own & col
                if not hit.is_empty():
                    y_hit = hit.bbox().bottom * d
                    s = kdb.Region(kdb.DBox(x, y_rail - 0.3, x + step, y_hit + 0.3).to_itype(d))
                    if (s & other).is_empty():
                        straps += s
            else:       # vdd: from the rail's bottom edge down to the first own Metal1 below it
                col = kdb.Region(kdb.DBox(x, y_rail - reach, x + step, y_rail - 0.01).to_itype(d))
                hit = own & col
                if not hit.is_empty():
                    y_hit = hit.bbox().top * d
                    s = kdb.Region(kdb.DBox(x, y_hit - 0.3, x + step, y_rail + 0.3).to_itype(d))
                    if (s & other).is_empty():
                        straps += s
            x += step
        straps.merge()
        # keep straps at least 1 um wide (narrow leftovers are not worth a notch); no sizing, so the edges stay
        # rectilinear
        straps = kdb.Region([p for p in straps.each() if p.bbox().width() * d >= 1.0 - 1e-6])
        top.shapes(ly.layer(34, 0)).insert(straps)
        out[net] = (straps.count(), round(straps.area() * d * d, 1))
    return out


def finish(raw, out, r, box):
    ly = kdb.Layout()
    ly.read(raw)
    top = ly.cell("s2d_slot")
    for c in ly.each_cell():
        if c.cell_index() == top.cell_index() or c.name.startswith("s2dpin_"):
            continue
        for li in ly.layer_indexes():
            sh = c.shapes(li)
            for s in list(sh.each(kdb.Shapes.STexts)):
                sh.erase(s)
    top.flatten(-1, True)
    fills = S.fill_notches(ly, top)
    # DV.2: Dualgate gaps below the space rule between neighbouring cells (PD | LD 0.12 um) are merged; every device
    # of the strip is a 6 V device under Dualgate
    dgl = ly.layer(55, 0)
    dg = kdb.Region(top.shapes(dgl)).merged()
    dgf = dg.sized(300).sized(-300) - dg
    top.shapes(dgl).insert(dgf)
    fills["55/0"] = dgf.count()
    straps = rail_straps(ly, top, box)
    fills.update(S.fill_notches(ly, top))
    lb = ly.layer(0, 0)
    top.shapes(lb).clear()
    top.shapes(lb).insert(kdb.DBox(0, 0, *box))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    ly.write(out)
    m3 = kdb.Region(top.shapes(ly.layer(42, 0))).merged()
    print(f"wrote {out}; failed {r['failed']}; notch fills {fills}; rail straps (count, um2) {straps}; "
          f"Metal3 shapes {m3.count()}; box {box}; "
          f"west {WEST}; east {EAST}")


def main():
    args = sys.argv[1:]
    place_only = "--place-only" in args
    length = LENGTH
    if "--length" in args:
        k = args.index("--length")
        length = float(args[k + 1])
        del args[k:k + 2]
    args = [a for a in args if not a.startswith("--")]
    out = args[0] if args else os.path.join(S.MAC, "layout/klayout/s2d_slot_strip.gds.gz")
    box = (length, BAND)
    C = S.CACHE
    os.makedirs(C, exist_ok=True)
    gds = dict(S.GDS)
    gds["s2d_m12"] = S.m12_cell(os.path.join(C, "s2d_m12.gds"))
    gds["s2d_m12r"] = rot90_cell(gds["s2d_m12"], os.path.join(C, "s2d_m12r.gds"), "s2d_m12r")
    gds["s2d_cas"] = S.cas_cell(os.path.join(C, "s2d_cas.gds"))
    gds["s2d_nen"] = relabel_cell(os.path.join(S.N, "nen_s2d_pad.gds"), os.path.join(C, "s2d_nen.gds"), "s2d_nen",
                                  "vss", "vss_b", 5.0)
    gds["s2d_ld"] = S.ext_cell(os.path.join(C, "s2d_ld_strip.gds"), os.path.join(S.P, "pmos_s2d_loads.gds"),
                               "pmos_s2d_loads", "s2d_ld", [("lp", "N", 1.5), ("dd", "N", 1.5)])   # dd: to the north channel
    place = [(i, c, x + DX, y, o, n) for i, c, x, y, o, n in PLACE]
    for net, y in WEST.items():
        gds[f"s2dpin_{net}"] = S.pin_cell(os.path.join(C, f"s2dpin_{net}.gds"), net, "W")
        place.append((f"PW_{net}", f"s2dpin_{net}", 0.0, y - S.PIN_W / 2, None, {net: net}))
    for net, y in EAST.items():
        gds[f"s2dpin_e_{net}"] = epin_cell(os.path.join(C, f"s2dpin_e_{net}.gds"), net)
        place.append((f"PE_{net}", f"s2dpin_e_{net}", length - S.PIN_L, y - S.PIN_W / 2, None,
                      {net: ("_" + net if net == "en_3v3_b" else net)}))
    rl = length - 1.0                                     # rails from x 1.0 (clear of the pad cell) to the east edge
    for net, y, ly1, ly2, tap, y0 in (("vss", 0.0, 0.0, LAND_H, True, 0.3),
                                      ("vdd", BAND - RAIL, RAIL - LAND_H, RAIL, False, 0.0)):
        gds[f"s2dpin_{net}"] = rail_cell(os.path.join(C, f"s2dpin_rail_{net}.gds"), net, rl, RAIL, ly1, ly2, tap, y0)
        place.append((f"PR_{net}", f"s2dpin_{net}", 1.0, y, None, {net: net}))
    B = S.load_router()
    B.I.clear()
    for inst, cell, x, y, orient, nets in place:
        B.place(inst, cell, x, y, nets, orient)
    B.BOX_W, B.BOX_H, B.CELL = box[0], box[1], "s2d_slot"
    B.PORTS, B.GROUND, B.SHIELD, B.GLUE = {}, "vss", None, True
    B.GLUE_COST = {0: (3.0, 3.0), 1: (1.0, 1.6), 2: (50.0, 50.0)}
    B.KEEPOUT = [(2, 0.0, 0.0, box[0], box[1]),                                   # no Metal3 from the router
                 (1, 0.0, RAIL, 0.6, BAND - RAIL),                               # west edge: pins only
                 (0, 0.0, 0.0, 0.6, BAND)]                                       # Metal1 clear of the pad's rail
    B.PORT_EDGE = "bottom"
    B.M2_PIN_JOG = True
    B.prim_gds = lambda c: gds[c]
    raw = os.path.join(C, "s2d_slot_strip_routed.gds")
    first = []
    r = None
    for attempt in range(10):
        r = B.build(raw, os.path.join(C, "s2d_slot_strip_route.json"), first)
        print(f"attempt {attempt}: failed {r['failed']}", flush=True)
        bad = [f.split(":")[0] for f in r["failed"]]
        if not bad or place_only:
            break
        first = list(dict.fromkeys(bad + first))
    finish(raw, out, r, box)
    return 1 if r["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
