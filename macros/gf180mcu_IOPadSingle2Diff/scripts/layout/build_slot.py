#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""s2d_slot: the slot part of the split input pad (sheet s2d_slot of g2-input-pad, 98cbd21c), session l2-input-pad.

Box 112 x 133 um (variant compact, the default: coordinator 06:02 "compaction now", confirmed by l2-slot 06:55;
the first box was 150 x 140, variant 150x140), R0, lower left at slot_16 (4.2, 225.4) (l2-slot's message of
2026-12-03 05:04 and docs/migration/l2-slot/SLOT_PLAN.md); its west edge faces the input pad's core edge across
l2-slot's 4.2 um lane.
Block-local um; slot y = 225.4 + local y; the pad's core-edge pin at pad x lands at local y = 106.955 - pad x.

Placement here, routing by l2-slot's glue-mode block router (scripts/l2_slot/s16_core.py + router.py, read at the
pinned commit L2SLOT_REV into .cache/, not edited): Metal1 / Metal2 on a 0.70 um grid, the cells' metal as exact
obstacles, Metal2 pins reached by L-shaped Metal2 jogs, Metal1 pins (rings) by Via1 + Metal2 jogs. Metal3 is kept out
of the whole box for the router.

  - m12: pmos_unit_array2_g50 (M1 M2) with deg_r2_ab in its channel and the source jogs (build_pad_wide.Wide.jogs),
    pre-assembled into one cell; the resistor's body tie (vss, Metal1 inside the array's channel) leaves the array by
    a Via1 / Via2 stack and a Metal3 strap to a Metal2 pad 1.0 um west of the array. This strap is the block's only
    Metal3 (where: x -1.0 .. 3.3 of the array, at the resistor's mid-height; why: the tie sits in the channel, walled
    in on Metal1 / Metal2 by the array).
  - s2d_cas: ncasc_s2d_pad (buses at 0.66 um pitch, too dense for the router's 0.40 um access jogs) with every other
    bus extended 2.0 um out of the cell: the even ones (from the bottom) on the west side, the odd ones on the east
    side, so that the router meets pins at 1.32 um pitch.
  - s2d_ld: pmos_s2d_loads with its lp stub 1.5 um longer at the north edge (its pins dd / lp / ln are 0.70 um apart,
    0.12 um off the router's grid: the middle one had no access).
  - pins: small Metal2 pin cells at the box edges (l2-slot's spec). West: outn outp vbp vcm x y at exactly the y of
    the pad's pins, 0.38 um high, from x 0, labelled at the edge; Metal2 / Via1 / Via2 kept out of x 0..0.6 elsewhere
    on that edge (vref's pad pin at y 76.955 is l2-slot's). South: iref en_3v3 en_3v3_b on x = 0.35 + 0.7 k in
    10..60; vdd vss 2 um wide (compact: x 74.55 / 81.55, west of the 2-unit array; 150x140: x 120.05 / 135.05).
    Metal3 is free over the whole box except the strap of s2d_m12.
After routing, the primitives are flattened into the top cell, their labels removed; the pin cells' labels stay.

usage: build_slot.py [out.gds.gz] [--place-only] [--variant compact (default, 112 x 133, confirmed by l2-slot 2026-12-03) | 150x140]
"""
import importlib
import json
import os
import subprocess
import sys
import types

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import l2lib as L  # noqa: E402
import build_pad_wide  # noqa: E402
from l2route import Inst, Router, read_pins  # noqa: E402

ROOT = L.ROOT
MAC = os.path.join(ROOT, "macros/gf180mcu_IOPadSingle2Diff")
CACHE = os.path.join(HERE, ".cache")
L2SLOT_REV = "eea9710f"        # scripts/l2_slot/{s16_core,router,prims}.py as on migration (l2-slot's router)
N = os.path.join(ROOT, "macros/nmos_primitives/layout/gds")
P = os.path.join(ROOT, "macros/l1_pmos_primitives/layout")
PS = os.path.join(ROOT, "macros/passives/layout/gds")
OWN = os.path.join(MAC, "layout/klayout/prims")
GDS = {
    "nsink_s2d_pad": f"{N}/nsink_s2d_pad.gds", "ncasc_s2d_pad": f"{N}/ncasc_s2d_pad.gds",
    "nmirror_tree_s2d_pad": f"{N}/nmirror_tree_s2d_pad.gds", "nsw_s2d_pad": f"{N}/nsw_s2d_pad.gds",
    "nen_s2d_pad": f"{N}/nen_s2d_pad.gds", "pmos_s2d_loads": f"{P}/pmos_s2d_loads.gds",
    "pmos_s2d_load_cascodes": f"{P}/pmos_s2d_load_cascodes.gds", "pmos_s2d_bias_tails": f"{P}/pmos_s2d_bias_tails.gds",
    "pmos_s2d_pd_switches": f"{P}/pmos_s2d_pd_switches.gds", "pmos_s2d_ip": f"{OWN}/pmos_s2d_ip.gds",
    "capl_pair": f"{PS}/capl_pair.gds",
}
BOX = (150.0, 140.0)
PAD_X = {"outn": 20.0, "outp": 25.0, "vbp": 36.97, "vcm": 39.8, "x": 45.0, "y": 50.0}   # pad-part pins (pad x)
WEST = {n: round(106.955 - x, 3) for n, x in PAD_X.items()}                            # local y on the west edge
VREF_Y = round(106.955 - 30.0, 3)                                                       # l2-slot's, kept clear
SOUTH = {"iref": (round(0.35 + 0.7 * 21, 3), 0.38), "en_3v3": (round(0.35 + 0.7 * 36, 3), 0.38),
         "en_3v3_b": (round(0.35 + 0.7 * 72, 3), 0.38), "vdd": (120.05, 2.0), "vss": (135.05, 2.0)}   # x centre, width
PIN_L, PIN_W = 1.2, 0.38


# ---- pre-assembled cells ------------------------------------------------------------------------------------------
def m12_cell(path):
    """pmos_unit_array2_g50 + deg_r2_ab + source jogs + the resistor's vss tie; labels: the array's external pins and
    vss. Outline: the array's box grown 1.6 um west (the vss pad)."""
    b = L.Builder("s2d_m12")
    r = Router(b)
    arr = Inst(b, "arr2", os.path.join(OWN, "pmos_unit_array2_g50.gds"), 1.6, 0.0)
    a2 = json.load(open(os.path.join(OWN, "pmos_unit_array2_g50.json")))
    rj = json.load(open(os.path.join(OWN, "passives/layout/gds/deg_r2_ab.json")))
    ch = a2["channel"]
    rw, rh = rj["size_um"]
    res = Inst(b, "res2", os.path.join(OWN, "passives/layout/gds/deg_r2_ab.gds"),
               arr.x + ch[0] + (ch[2] - ch[0] - rw) / 2, arr.y + ch[1] + (ch[3] - ch[1] - rh) / 2, isosub=True)
    host = types.SimpleNamespace(r=r)
    build_pad_wide.Wide.jogs(host, arr, a2, res, rj, ["u0", "u1"])
    vx, vy = res.x + rj["pins"]["vss"][1], res.y + rj["pins"]["vss"][2]
    xp = 0.6                                    # Metal2 pad of the tie, 1.0 um west of the array's outline
    r.via("vss", vx, vy, "m1", "m3")
    r.wire("m3", "vss", xp, vy, vx, vy)
    r.via("vss", xp, vy, "m2", "m3")
    errs = r.check()
    assert not errs, errs
    for p in a2["pins"]:
        if p["name"].endswith(("_sa", "_sb")):
            continue
        L.label(b, "m2", arr.x + p["x"], arr.y + p["y"], p["name"])
    L.label(b, "m2", xp, vy, "vss")
    for inst in list(b.cell.each_inst()):
        inst.flatten()
    b.layout.cleanup()
    for c in list(b.layout.top_cells()):
        if c.cell_index() != b.cell.cell_index():
            b.layout.prune_cell(c.cell_index(), -1)
    lb = b.layout.layer(0, 0)
    b.cell.shapes(lb).clear()
    b.cell.shapes(lb).insert(kdb.DBox(0, 0, arr.x1, arr.y1))
    b.write(path)
    return path


def pin_cell(path, net, side, w=PIN_W):
    """A Metal2 pin, outline = the pin, label at the box edge: side W (PIN_L long in x, w high) or S (w wide,
    PIN_L long in y)."""
    b = L.Builder(f"s2dpin_{net}")
    wx, wy = (PIN_L, w) if side == "W" else (w, PIN_L)
    L.m_box(b, "m2", 0, 0, wx, wy)
    L.label(b, "m2", 0.2 if side == "W" else wx / 2, wy / 2 if side == "W" else 0.2, net)
    b.cell.shapes(b.layout.layer(0, 0)).insert(kdb.DBox(0, 0, wx, wy))
    b.write(path)
    return path


def ext_cell(path, src, cname, name, exts):
    """A primitive with some Metal2 pin stubs lengthened: exts = [(net, edge N/S/E/W, length)]; the pin's label moves to
    the new end; the outline grows on that edge by the length (so the stub stays inside)."""
    pins, (w, h), _ = read_pins(src)
    b = L.Builder(name)
    c = L.load_cell(b, src, cname, strip_labels=True)
    grow = {"N": 0.0, "S": 0.0, "E": 0.0, "W": 0.0}
    for net, edge, ln in exts:
        grow[edge] = max(grow[edge], ln)
    ox, oy = grow["W"], grow["S"]
    L.place(b, c, ox, oy)
    ly = kdb.Layout()
    ly.read(src)
    m2 = kdb.Region(ly.top_cells()[0].begin_shapes_rec(ly.layer(36, 0))).merged()
    moved = set()
    for net, edge, ln in exts:
        for lay, px, py in pins[net]:
            hit = [q for q in m2.each() if q.inside(kdb.Point(int(round(px / ly.dbu)), int(round(py / ly.dbu))))]
            bb = hit[0].bbox().to_dtype(ly.dbu)
            l, bo, r, t = bb.left + ox, bb.bottom + oy, bb.right + ox, bb.top + oy
            if edge == "N":
                L.m_box(b, "m2", l, t - 0.3, r, oy + h + ln)
                L.label(b, "m2", (l + r) / 2, oy + h + ln - 0.3, net)
            elif edge == "S":
                L.m_box(b, "m2", l, oy - ln, r, bo + 0.3)
                L.label(b, "m2", (l + r) / 2, oy - ln + 0.3, net)
            moved.add((net, px, py))
    for net, v in pins.items():
        for lay, px, py in v:
            if (net, px, py) not in moved:
                L.label(b, "m2" if lay == 36 else "m1", px + ox, py + oy, net)
    for inst in list(b.cell.each_inst()):
        inst.flatten()
    b.layout.cleanup()
    for cc in list(b.layout.top_cells()):
        if cc.cell_index() != b.cell.cell_index():
            b.layout.prune_cell(cc.cell_index(), -1)
    lb = b.layout.layer(0, 0)
    b.cell.shapes(lb).clear()
    b.cell.shapes(lb).insert(kdb.DBox(0, 0, w + grow["W"] + grow["E"], h + grow["S"] + grow["N"]))
    b.write(path)
    return path


def cas_cell(path, ext=2.0):
    """ncasc_s2d_pad with every other bus extended `ext` um out of the cell (even buses west, odd buses east); labels
    on the extensions only; outline grown by `ext` on both sides."""
    src = os.path.join(N, "ncasc_s2d_pad.gds")
    pins, (w, h), _ = read_pins(src)
    buses = sorted({(py, n) for n, v in pins.items() for ly, px, py in v if ly == 36 and px < 1.0})
    b = L.Builder("s2d_cas")
    c = L.load_cell(b, src, "ncasc_s2d_pad")
    L.place(b, c, ext, 0.0)
    for k, (yb, n) in enumerate(buses):
        if k % 2 == 0:
            L.m_box(b, "m2", 0.0, yb - 0.19, ext + 0.5, yb + 0.19)
            L.label(b, "m2", 0.3, yb, n)
        else:
            L.m_box(b, "m2", ext + w - 0.5, yb - 0.19, 2 * ext + w, yb + 0.19)
            L.label(b, "m2", 2 * ext + w - 0.3, yb, n)
    for inst in list(b.cell.each_inst()):
        inst.flatten()
    b.layout.cleanup()
    for cc in list(b.layout.top_cells()):
        if cc.cell_index() != b.cell.cell_index():
            b.layout.prune_cell(cc.cell_index(), -1)
    lb = b.layout.layer(0, 0)
    b.cell.shapes(lb).clear()
    b.cell.shapes(lb).insert(kdb.DBox(0, 0, w + 2 * ext, h))
    b.write(path)
    return path


# ---- placement (x, y = lower left of the outline), cell pin -> block net ------------------------------------------
OUTN = {"voutp": "outp", "voutn": "outn"}
PLACE = [
    ("SNK", "nsink_s2d_pad", 5.0, 22.0, None, dict(x="x", y="y", xc="xc", yc="yc", vbn="vbn", vss="vss")),
    ("CAS", "s2d_cas", 5.0, 62.0, None, dict(xc="xc", vcmfb="vcmfb", x="x", voutp="outp", voutn="outn",
                                              y="y", yc="yc", vdd="vdd", vss="vss", vbnc="vbnc")),
    ("CL", "capl_pair", 6.0, 84.0, None, dict(voutp="outp", voutn="outn", vss="vss")),
    ("TR", "nmirror_tree_s2d_pad", 5.0, 104.0, None, dict(ni="ni", vbp="vbp", vbpc="vbpc", vss="vss")),
    ("IP", "pmos_s2d_ip", 6.0, 131.0, None, dict(vss="vss", en_b="en_b", vdd="vdd")),
    ("SW", "nsw_s2d_pad", 8.0, 3.0, None, dict(iref="iref", ni="ni", voutp="outp", vcm="vcm", voutn="outn",
                                               vbnc="vbnc", en_3v3="en_3v3", en_3v3_b="en_b", vss="vss")),
    ("EN", "nen_s2d_pad", 40.0, 3.0, None, dict(en_b="en_b", en_3v3="en_3v3", kpm="_kpm", vss="vss")),
    ("M12", "s2d_m12", 74.0, 14.0, None, dict(u0_gp="outp", u0_gn="vcm", u0_x="xc", u0_y="yc", u1_gp="outn",
                                               u1_gn="vcm", u1_x="xc", u1_y="yc", vdd="vdd", vbp="vbp", vss="vss")),
    ("LD", "s2d_ld", 102.0, 112.0, None, dict(vcmfb="vcmfb", dd="dd", lp="lp", ln="ln", vdd="vdd")),
    ("LC", "pmos_s2d_load_cascodes", 104.0, 90.0, None, dict(voutp="outp", lp="lp", vcmfb="vcmfb", dd="dd",
                                                               voutn="outn", ln="ln", vbpc="vbpc", vdd="vdd")),
    ("PD", "pmos_s2d_pd_switches", 126.0, 92.0, None, dict(en_3v3="en_3v3", voutp="outp", voutn="outn",
                                                            vbpc="vbpc", vcm="vcm", vdd="vdd")),
    ("TL", "pmos_s2d_bias_tails", 104.0, 58.0, None, dict(vbn="vbn", vbnc="vbnc", vbp="vbp", vdd="vdd")),
]

# compact variant (coordinator, 2026-12-03 06:02: compaction now): the 2-unit array upright at the east side, the
# outputs' cells (cascodes, load capacitors, load cascodes, pd switches) at its mid-height next to the pad pins,
# the sink below them, the enable / switch cells along the south edge, loads / tree / IP at the top.
BOX_C = (112.0, 133.0)
SOUTH_C = {"iref": (round(0.35 + 0.7 * 21, 3), 0.38), "en_3v3": (round(0.35 + 0.7 * 36, 3), 0.38),
           "en_3v3_b": (round(0.35 + 0.7 * 72, 3), 0.38), "vdd": (round(0.35 + 0.7 * 106, 3), 2.0),
           "vss": (round(0.35 + 0.7 * 116, 3), 2.0)}
PLACE_C = [
    ("SW", "nsw_s2d_pad", 3.0, 3.0, None, dict(iref="iref", ni="ni", voutp="outp", vcm="vcm", voutn="outn",
                                               vbnc="vbnc", en_3v3="en_3v3", en_3v3_b="en_b", vss="vss")),
    ("EN", "nen_s2d_pad", 34.0, 3.0, None, dict(en_b="en_b", en_3v3="en_3v3", kpm="_kpm", vss="vss")),
    ("SNK", "nsink_s2d_pad", 4.0, 20.5, None, dict(x="x", y="y", xc="xc", yc="yc", vbn="vbn", vss="vss")),
    ("CAS", "s2d_cas", 4.0, 59.5, None, dict(xc="xc", vcmfb="vcmfb", x="x", voutp="outp", voutn="outn",
                                              y="y", yc="yc", vdd="vdd", vss="vss", vbnc="vbnc")),
    ("TL", "pmos_s2d_bias_tails", 47.0, 57.0, None, dict(vbn="vbn", vbnc="vbnc", vbp="vbp", vdd="vdd")),
    ("CL", "capl_pair", 4.0, 78.5, None, dict(voutp="outp", voutn="outn", vss="vss")),
    ("LC", "pmos_s2d_load_cascodes", 33.0, 82.5, None, dict(voutp="outp", lp="lp", vcmfb="vcmfb", dd="dd",
                                                              voutn="outn", ln="ln", vbpc="vbpc", vdd="vdd")),
    ("PD", "pmos_s2d_pd_switches", 52.0, 85.0, None, dict(en_3v3="en_3v3", voutp="outp", voutn="outn",
                                                           vbpc="vbpc", vcm="vcm", vdd="vdd")),
    ("LD", "s2d_ld", 4.0, 99.5, None, dict(vcmfb="vcmfb", dd="dd", lp="lp", ln="ln", vdd="vdd")),
    ("TR", "nmirror_tree_s2d_pad", 51.5, 100.5, None, dict(ni="ni", vbp="vbp", vbpc="vbpc", vss="vss")),
    ("IP", "pmos_s2d_ip", 4.0, 126.0, None, dict(vss="vss", en_b="en_b", vdd="vdd")),
    ("M12", "s2d_m12", 85.5, 6.0, None, dict(u0_gp="outp", u0_gn="vcm", u0_x="xc", u0_y="yc", u1_gp="outn",
                                              u1_gn="vcm", u1_x="xc", u1_y="yc", vdd="vdd", vbp="vbp", vss="vss")),
]
VARIANTS = {"150x140": (BOX, PLACE, SOUTH), "compact": (BOX_C, PLACE_C, SOUTH_C)}



def load_router():
    """l2-slot's s16_core / router / prims at L2SLOT_REV, imported from .cache/l2slot_<rev>/ (not edited)."""
    d = os.path.join(CACHE, f"l2slot_{L2SLOT_REV}")
    os.makedirs(d, exist_ok=True)
    for f in ("s16_core.py", "router.py", "prims.py"):
        dst = os.path.join(d, f)
        if not os.path.exists(dst):
            txt = subprocess.run(["git", "show", f"{L2SLOT_REV}:scripts/l2_slot/{f}"], cwd=ROOT, capture_output=True,
                                 text=True, check=True).stdout
            open(dst, "w").write(txt)
    sys.path.insert(0, d)
    B = importlib.import_module("s16_core")
    return B


def main():
    global BOX
    args = sys.argv[1:]
    place_only = "--place-only" in args
    variant = "compact"
    if "--variant" in args:
        k = args.index("--variant")
        variant = args[k + 1]
        del args[k:k + 2]
    BOX, place0, south = VARIANTS[variant]
    args = [a for a in args if not a.startswith("--")]
    out = args[0] if args else os.path.join(MAC, "layout/klayout/s2d_slot.gds.gz")
    os.makedirs(CACHE, exist_ok=True)
    gds = dict(GDS)
    gds["s2d_m12"] = m12_cell(os.path.join(CACHE, "s2d_m12.gds"))
    gds["s2d_cas"] = cas_cell(os.path.join(CACHE, "s2d_cas.gds"))
    gds["s2d_ld"] = ext_cell(os.path.join(CACHE, "s2d_ld.gds"), os.path.join(P, "pmos_s2d_loads.gds"),
                             "pmos_s2d_loads", "s2d_ld", [("lp", "N", 1.5)])
    place = list(place0)
    for net, y in WEST.items():
        gds[f"s2dpin_{net}"] = pin_cell(os.path.join(CACHE, f"s2dpin_{net}.gds"), net, "W")
        place.append((f"PW_{net}", f"s2dpin_{net}", 0.0, y - PIN_W / 2, None, {net: net}))
    for net, (x, w) in south.items():
        gds[f"s2dpin_{net}"] = pin_cell(os.path.join(CACHE, f"s2dpin_{net}.gds"), net, "S", w)
        place.append((f"PS_{net}", f"s2dpin_{net}", x - w / 2, 0.0, None,
                      {net: ("_" + net if net == "en_3v3_b" else net)}))
    B = load_router()
    B.I.clear()
    for inst, cell, x, y, orient, nets in place:
        B.place(inst, cell, x, y, nets, orient)
    B.BOX_W, B.BOX_H, B.CELL = BOX[0], BOX[1], "s2d_slot"
    B.PORTS, B.GROUND, B.SHIELD, B.GLUE = {}, "vss", None, True
    B.GLUE_COST = {0: (3.0, 3.0), 1: (1.0, 1.6), 2: (50.0, 50.0)}
    B.KEEPOUT = [(2, 0.0, 0.0, BOX[0], BOX[1]),                          # no Metal3 from the router
                 (1, 0.0, 0.0, 0.6, BOX[1]), (0, 0.0, VREF_Y - 0.45, 0.6, VREF_Y + 0.45)]   # west strip (l2-slot)
    B.PORT_EDGE = "bottom"
    B.M2_PIN_JOG = True
    B.prim_gds = lambda c: gds[c]
    raw = os.path.join(CACHE, f"s2d_slot_routed_{variant}.gds")
    first = []
    for attempt in range(10):
        r = B.build(raw, os.path.join(CACHE, f"s2d_slot_route_{variant}.json"), first)
        print(f"attempt {attempt}: failed {r['failed']}", flush=True)
        bad = [f.split(":")[0] for f in r["failed"]]
        if not bad or place_only:
            break
        first = list(dict.fromkeys(bad + first))
    finish(raw, out, r, south)
    return 1 if r["failed"] else 0


def fill_notches(ly, top, layers=((34, 0), (36, 0), (42, 0)), half=0.135):
    """Notches inside one metal polygon (a router pad or wire beside a cell's pin stub of the same net, e.g. 0.13 um
    wide): closing by `half` per side (gaps below 2 * half = 0.27 um), and a filled piece is kept only if it touches
    exactly one polygon, so that two polygons (two nets) are never joined. Returns {layer: pieces filled}."""
    out = {}
    h = int(round(half / ly.dbu))
    for l, d in layers:
        li = ly.layer(l, d)
        reg = kdb.Region(top.shapes(li)).merged()
        added = (reg.sized(h).sized(-h) - reg).merged()
        n = 0
        for piece in added.each():
            pr = kdb.Region(piece)
            if reg.interacting(pr).count() == 1:
                top.shapes(li).insert(piece)
                n += 1
        out[f"{l}/{d}"] = n
    return out


def finish(raw, out, r, south=None):
    """Flatten into the top cell: primitives' labels removed, pin cells' labels kept; one 0/0 box."""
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
    fills = fill_notches(ly, top)
    lb = ly.layer(0, 0)
    top.shapes(lb).clear()
    top.shapes(lb).insert(kdb.DBox(0, 0, *BOX))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    ly.write(out)
    m3 = kdb.Region(top.shapes(ly.layer(42, 0))).merged()
    print(f"wrote {out}; failed {r['failed']}; notch fills {fills}; Metal3 shapes {m3.count()}; west pins {WEST}; vref clear at y {VREF_Y}; "
          f"south pins {south or SOUTH}; box {BOX}")


if __name__ == "__main__":
    sys.exit(main())
