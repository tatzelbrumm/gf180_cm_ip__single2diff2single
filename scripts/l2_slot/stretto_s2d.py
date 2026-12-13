#!/usr/bin/env python3
"""Stretto of s2d_slot, the slot part of the input pad (owner, 13 Dec, via the coordinator: input pad floor redesign
approved, claude/g2-input-pad 3510adf9 = migration 54a0d32e; "Re-lay s2d_slot and pad_ref_rb (with separate bypass
capacitors) together"). Style of oa_core_pd / bg_core_pd / pad_ref_rb: small transistors as ringless gate lines, one
ring per well type where latch-up allows, shared ring sides and wells, no free columns.

Owner, 13 Dec (via the coordinator): "the PAD CELL holds all 6 DDA input pairs (M1 / M2 / A1 / A2 / F1 / F2)". The
strip has no DDA unit any more: M1 / M2 (their tails, pairs and degeneration resistors) moved into the pad cell
(stretto_pad.py), so xc and yc cross the pad / strip edge, and vcm and vref only pass through the strip.

Interface (task R, kept): a strip 75 um high in the input band at slot x 0, abutting the pad cell
gf180mcu_IOPadSingle2Diff (pad75, stretto_pad.py); its west edge carries the pad cell's core-edge pins (Metal2) at
strip y = 75.005 - pad x (WEST); vcm and vref are feed-throughs (no device in the strip). The length is free; every
slot-side pin is on the east edge (positions for the slot pass).

Sheets (macros/gf180mcu_IOPadSingle2Diff/netlist/source): s2d_slot.spice with s2d_pd.spice (s2d_en, s2d_bias_tree,
s2d_bias_diodes); its M1 / M2 (unit_r2) are drawn in the pad cell. Cells, pinned by commit:

    s2s_sink    SX 10, SY 10, SXC 6, SYC 6 fingers 6 / 6 um and BN 2 fingers 6.075 / 6 um (the 1.25 % ratio) on a
                4 x 9 grid of vbn gate lines (cc_grid of l1-nmos-arrays eb731a63, BN and the two full dummies in one
                column whose dummies are 6.075 um too, so that every line stays aligned), closed ring
    s2s_casc    CX / CY, CXC / CYC, BNK: 30 / 3 um as 2 x 15 um each, three vbnc lines (* X Y Y X *, * XC YC YC XC *,
                * K K *), closed ring on the sink's north side (its own south bar: with the sink's bar shared, the
                substrate's LU.7 was 2.93 %)
    s2s_tree    nmirror_tree_s2d_pad (r2): NI, NBP (2 legs of 2 x 1.5 um), NBPC (2 x 1.2 um), ring S off
    s2s_nen     nen_s2d_pad: KP1 / KP2 (1 / 25 um, kpm bridged), turned, no ring
    s2s_nsw     TDN, TPN, TNN on en_b (1 / 1 um); TGN, IN on en_3v3 (2 / 1 um): two lines, no ring
    s2s_bnc     BNC (vbnc diode, 1 / 6 um), no ring, turned
    s2s_psw     TPP, TNP on en_3v3 (1 / 1 um); BPC (vbpc diode, 2 / 6 um): two lines, no ring, made PMOS
    s2s_ip      IP (gate vss, 1 / 50 um), one line, no ring, made PMOS (upright)
    s2s_loads   pmos_s2d_loads (2fb8efe9): LP, LN, D
    s2s_lcas    pmos_s2d_load_cascodes (2fb8efe9): LPC, LNC, DC
    s2s_btail   pmos_s2d_bias_tails (2fb8efe9): PBN, PBNC, BP
    s2s_capl    capl_pair (ecd95c71): CLP, CLN
    s2s_pin     a Metal2 pin cell at each pad pin
    s2s_ptap    a substrate tap strip (vss), 2 x 44 um

    python3 scripts/l2_slot/stretto_s2d.py [<dir>/s2s_place.gds]
"""
import json
import os
import subprocess
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3prims as P  # noqa: E402
import stretto_oa as SO  # noqa: E402
import stretto_bg as SB  # noqa: E402

ROOT = P.ROOT
PASSIVES = "ecd95c71"
PMOS = SO.GEN["p"]
SRC = {
    "s2s_loads": (PMOS, "macros/l1_pmos_primitives/layout/pmos_s2d_loads.gds", "pmos_s2d_loads", "vcmfb dd lp ln vdd"),
    "s2s_lcas": (PMOS, "macros/l1_pmos_primitives/layout/pmos_s2d_load_cascodes.gds", "pmos_s2d_load_cascodes",
                 "voutp lp vcmfb dd voutn ln vbpc vdd"),
    "s2s_btail": (PMOS, "macros/l1_pmos_primitives/layout/pmos_s2d_bias_tails.gds", "pmos_s2d_bias_tails",
                  "vbn vbnc vbp vdd"),
    "s2s_capl": (PASSIVES, "macros/passives/layout/gds/capl_pair.gds", "capl_pair", "voutp voutn vss"),
}
GEN = ("s2s_sink", "s2s_casc", "s2s_tree", "s2s_nen", "s2s_nsw", "s2s_bnc", "s2s_psw", "s2s_ip")
CELLS = GEN + tuple(SRC)
LOOSE = ("s2s_nen", "s2s_nsw", "s2s_bnc", "s2s_psw", "s2s_ip")
PMOS_GEN = ("s2s_psw", "s2s_ip")


def copy_cell(name):
    commit, path, orig, ports = SRC[name]
    data = subprocess.run(["git", "-C", ROOT, "show", f"{commit}:{path}"], capture_output=True, check=True).stdout
    os.makedirs(P.CACHE, exist_ok=True)
    tmp = P.path(name) + ".src"
    with open(tmp, "wb") as f:
        f.write(data)
    ly = db.Layout()
    ly.read(tmp)
    os.remove(tmp)
    ly.top_cell().name = name
    ly.write(P.path(name))
    with open(P.path(name, "net"), "w") as f:
        f.write(f"* {name}: {orig} at {commit} ({path}), renamed\n.subckt {name} {ports}\n.ends\n")


SINK_FIXED = {(1, 4): "B", (2, 4): "B", (0, 4): "*", (3, 4): "*"}
SINK_BCOL = 4
SINK_END = 1.115   # the sink's end dummies, 0.115 um wider than l1's 1 um: the sink as wide as the cascode array above
                   # it (68.56 um), so that their shared ring side lines up (with 1 um a 0.155 um sliver: DF.1a / M1.1)


def specs():
    NA, LA = SO._nmos()
    I, D = SO._isl, NA._dum
    out = {}
    names = dict(X="SX", Y="SY", P="SXC", Q="SYC", B="BN")
    drains = dict(X="x", Y="y", P="xc", Q="yc", B="bnx")
    grid = NA.cc_grid(dict(X=10, Y=10, P=6, Q=6, B=2), 4, 9, weights=dict(X=10, Y=10, P=2, Q=2, B=1),
                      pairs=[("X", "Y", 40.0), ("P", "Q", 4.0)], yscale=1.5, fixed=SINK_FIXED, iters=20000)
    lines = []
    for q in grid:
        isl = []
        for j, d in enumerate(q):
            w = 6.075 if j == SINK_BCOL else 6.0
            isl.append(D(w) if d == "*" else I(names[d], w, "vss", drains[d]))
        lines.append(dict(gate="vbn", l=6.0, islands=[D(SINK_END)] + isl + [D(SINK_END)]))
    s = NA._line_spec("s2s_sink", lines, 6.0, 6.0, opts=dict(NA.REWORK_OPTS),
                      meta=dict(pattern=["".join(q) for q in grid]), **NA.CKW)
    s.line_opts["tap_rows"] = 2
    out["s2s_sink"] = s
    X, Y = I("CX", 15.0, "x", "outp"), I("CY", 15.0, "y", "outn")
    XC, YC = I("CXC", 15.0, "xc", "vcmfb"), I("CYC", 15.0, "yc", "vdd")
    K = I("BNK", 15.0, "bnx", "vbn")
    rows = [[X, Y, dict(Y), dict(X)], [XC, YC, dict(YC), dict(XC)], [K, dict(K)]]
    out["s2s_casc"] = NA._line_spec("s2s_casc", [dict(gate="vbnc", l=3.0, islands=[D(NA.END_DUM)] + [dict(i) for i in r]
                                                      + [D(NA.END_DUM)]) for r in rows], 15.0, 3.0,
                                    opts=dict(NA.COMPACT), ring=dict(N=True, S=True, E=True, W=True), **NA.CKW)
    s = NA.PRIMITIVES["nmirror_tree_s2d_pad"](ring=dict(N=True, S=False, E=True, W=True))
    s.name = "s2s_tree"
    out["s2s_tree"] = s
    s = NA.PRIMITIVES["nen_s2d_pad"]() if "nen_s2d_pad" in NA.PRIMITIVES else NA.nen_s2d_pad_line()
    s.name = "s2s_nen"
    out["s2s_nen"] = s
    out["s2s_nsw"] = SO._spec(NA, LA, "s2s_nsw", [
        dict(gate="en_b", l=1.0, islands=[I("TDN", 1.0, "vss", "ni"), I("TPN", 1.0, "outp", "vcm"),
                                          I("TNN", 1.0, "outn", "vcm")]),
        dict(gate="en_3v3", l=1.0, islands=[I("TGN", 2.0, "ni", "iref"), I("IN", 2.0, "vss", "en_b")])],
        2.0, 1.0, dict(SO.OFF))
    out["s2s_bnc"] = SO._spec(NA, LA, "s2s_bnc", [dict(gate="vbnc", l=6.0, islands=[I("BNC", 1.0, "vss", "vbnc")])],
                              1.0, 6.0, dict(SO.OFF), opts=dict(rotate=90))
    out["s2s_psw"] = SO._spec(NA, LA, "s2s_psw", [
        dict(gate="en_3v3", l=1.0, islands=[I("TPP", 1.0, "vcm", "outp"), I("TNP", 1.0, "vcm", "outn")]),
        dict(gate="vbpc", l=6.0, islands=[I("BPC", 2.0, "vdd", "vbpc")])], 2.0, 1.0, dict(SO.OFF), ring_net="vdd")
    # IP's n-well no longer joins the DDA tails' well: its own n-tap bar on the east side (LU.4)
    out["s2s_ip"] = SO._spec(NA, LA, "s2s_ip", [dict(gate="vss", l=50.0, islands=[I("IP", 1.0, "vdd", "en_b")])],
                             1.0, 50.0, dict(SO.OFF, E=True), ring_net="vdd")
    return out


PIN_W, PIN_H = 1.00, 0.38
TAP_W, TAP_H = 2.00, 44.0     # s2s_ptap: substrate tap strip (outline)


def ptap_cell():
    """s2s_ptap: a p+ substrate tap strip (vss) with a 3 x 87 contact array (0.22 um, 0.28 um apart). The removed
    deg_r2 carried a tap strip; without it the substrate's LU.7 ratio (tap contacts / NMOS gate area) fell to 2.7 %"""
    ly = db.Layout()
    ly.dbu = 0.001
    top = ly.create_cell("s2s_ptap")
    u = lambda v: int(round(v * 1000))  # noqa: E731
    comp = (0.30, 0.30, TAP_W - 0.30, TAP_H - 0.30)
    top.shapes(ly.layer(22, 0)).insert(db.Box(*[u(v) for v in comp]))
    top.shapes(ly.layer(34, 0)).insert(db.Box(*[u(v) for v in comp]))
    top.shapes(ly.layer(31, 0)).insert(db.Box(u(comp[0] - 0.23), u(comp[1] - 0.23), u(comp[2] + 0.23),
                                              u(comp[3] + 0.23)))
    top.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, u(TAP_W), u(TAP_H)))
    pitch, c = 0.50, 0.22
    nx = int((comp[2] - comp[0] - 0.14 + 0.28) / pitch + 1e-9)
    ny = int((comp[3] - comp[1] - 0.14 + 0.28) / pitch + 1e-9)
    x0 = (comp[0] + comp[2]) / 2 - (nx * pitch - 0.28) / 2
    y0 = (comp[1] + comp[3]) / 2 - (ny * pitch - 0.28) / 2
    for i in range(nx):
        for j in range(ny):
            x, y = x0 + i * pitch, y0 + j * pitch
            top.shapes(ly.layer(33, 0)).insert(db.Box(u(x), u(y), u(x + c), u(y + c)))
    top.shapes(ly.layer(34, 10)).insert(db.Text("vss", db.Trans(u(TAP_W / 2), u(TAP_H / 2))))
    os.makedirs(P.CACHE, exist_ok=True)
    ly.write(P.path("s2s_ptap"))
    with open(P.path("s2s_ptap", "net"), "w") as f:
        f.write("* s2s_ptap: substrate tap strip, scripts/l2_slot/stretto_s2d.py\n.subckt s2s_ptap vss\n.ends\n")
    return nx * ny


def land_cell():
    """s2s_land: a supply landing on the east edge (Metal2 and Metal3, 1.00 x 7.40 um, joined by a Via2 array; label
    p): the slot's via stack abuts it (task R interface)"""
    ly = db.Layout()
    ly.dbu = 0.001
    top = ly.create_cell("s2s_land")
    h = SUPPLY_E["vdd"][1] - SUPPLY_E["vdd"][0]
    b = db.DBox(0, 0, LAND_W, h).to_itype(ly.dbu)
    for L in ((36, 0), (42, 0), (0, 0)):
        top.shapes(ly.layer(*L)).insert(b)
    y = 0.20
    while y + 0.26 <= h - 0.20 + 1e-9:          # Via2 0.26 at 0.28 space, 0.37 / 0.20 enclosure
        top.shapes(ly.layer(38, 0)).insert(db.DBox(0.37, y, 0.63, y + 0.26).to_itype(ly.dbu))
        y += 0.54
    top.shapes(ly.layer(36, 10)).insert(db.Text("p", db.Trans(int(LAND_W * 500), int(h * 500))))
    os.makedirs(P.CACHE, exist_ok=True)
    ly.write(P.path("s2s_land"))
    with open(P.path("s2s_land", "net"), "w") as f:
        f.write("* s2s_land: a supply landing, scripts/l2_slot/stretto_s2d.py\n.subckt s2s_land p\n.ends\n")


def pin_cell():
    """s2s_pin: one Metal2 pin (1.00 x 0.38 um, label p) with its outline; placed at each pad pin's height on the
    west edge (and for the unused port en_3v3_b on the east edge), so that the router routes to the exact height
    and keeps every other net off it"""
    ly = db.Layout()
    ly.dbu = 0.001
    top = ly.create_cell("s2s_pin")
    b = db.DBox(0, 0, PIN_W, PIN_H).to_itype(ly.dbu)
    top.shapes(ly.layer(36, 0)).insert(b)
    top.shapes(ly.layer(0, 0)).insert(b)
    top.shapes(ly.layer(36, 10)).insert(db.Text("p", db.Trans(int(PIN_W * 500), int(PIN_H * 500))))
    os.makedirs(P.CACHE, exist_ok=True)
    ly.write(P.path("s2s_pin"))
    with open(P.path("s2s_pin", "net"), "w") as f:
        f.write("* s2s_pin: a Metal2 pin, scripts/l2_slot/stretto_s2d.py\n.subckt s2s_pin p\n.ends\n")


def generate():
    NA, LA = SO._nmos()
    rep = {}
    pin_cell()
    land_cell()
    ptap_cell()
    for name, s in specs().items():
        SB.write(name, LA.LineArray(s), pmos=(name in PMOS_GEN), loose=(name in LOOSE))
        rep[name] = f"claude/l1-nmos-arrays {SO.GEN['n']} line_array.py"
    for name in SRC:
        copy_cell(name)
        rep[name] = f"{SRC[name][0]} {SRC[name][1]}"
    sz = sizes()
    pf = os.path.join(P.CACHE, "provenance.json")
    prov = json.load(open(pf)) if os.path.exists(pf) else {}
    for name in CELLS:
        prov[name] = dict(commit=SRC[name][0] if name in SRC else SO.GEN["n"],
                          source=rep[name], size=sz[name], gds="generated / derived by scripts/l2_slot/stretto_s2d.py",
                          netlist="-")
    with open(pf, "w") as f:
        json.dump(prov, f, indent=1)
    return {n: dict(size=sz[n], source=rep[n]) for n in CELLS}


def sizes():
    out = {}
    for c in CELLS + ("s2s_pin", "s2s_ptap", "s2s_land"):
        ly = db.Layout()
        ly.read(P.path(c))
        t = ly.top_cell()
        pr = db.Region(t.shapes(ly.layer(0, 0))).bbox()
        b = (t.bbox() if pr.empty() else pr).to_dtype(ly.dbu)
        out[c] = (round(b.width(), 3), round(b.height(), 3))
    return out


# ---- placement (strip coordinates: x from the pad cell's edge, y 0 .. 75) -------------------------------------------
#   column A (NMOS, one ring): sink (bottom), cascodes on its north side, then the tree (on the cascodes' north side),
#            the switches, the keeper and BNC (ringless) on top
#   column IP: IP upright, 0.4 um from column A (its n-well 0.7 um from column A's ring COMP)
#   column B2: load cascodes and loads at the top; the bias tails, capl_pair and the PMOS switches below, at the east
#            edge (capl_pair's n+ plates keep away from IP's n-well); a substrate tap strip next to IP
H = 75.0
XW = 1.40          # west margin: two router tracks free of cell metal for the pad pins' stubs and jogs (the l1 cells'
                   # bus ends reach their outlines: the cascodes' vss Metal2 at y 55.3 blocked outn's row)
XIP = 0.40         # IP's gap to column A
XTAP = 1.50        # the substrate tap strip's gap to IP (its COMP 1.7 um from IP's n-well)
XE = 1.40          # east margin: the slot-side pin cells and supply landings (task R interface)
# the slot-side pins at the east end x = W (task R interface, agreed with the slot 8 Dec 17:30: p3slot.STRIP_PINS["in"],
# strip y, Metal2 0.38 um) and the supply landings (Metal2 + Metal3, p3slot.STRIP_SUPPLY["in"]): the slot's stubs and
# via stacks abut them
EAST = {"outp": 58.0, "outn": 54.0, "vcm": 46.0, "vref": 42.0, "iref": 30.0, "en_3v3": 22.0, "en_3v3_b": 18.0}
SUPPLY_E = {"vdd": (67.3, 74.7), "vss": (0.3, 7.7)}
LAND_W = 1.00
# the pad cell's core-edge pins (pad x, Metal2 0.4 um wide; macros/gf180mcu_IOPadSingle2Diff/pad75/layout/
# gf180mcu_IOPadSingle2Diff_route.json, "ports"); on the strip's west edge at y = 75.005 - pad x
PAD_X = {"vbp": 2.45, "outn": 6.65, "outp": 13.65, "y": 15.75, "x": 21.35, "vref": 26.95, "yc": 34.65, "xc": 37.45,
         "vcm": 41.65}
WEST = {n: round(75.005 - x, 3) for n, x in PAD_X.items()}


def place():
    S = sizes()
    w = {c: S[c][0] for c in CELLS}
    h = {c: S[c][1] for c in CELLS}
    wa = round(XW + max(w["s2s_sink"], w["s2s_casc"]), 3)
    ytop = round(h["s2s_sink"] + h["s2s_casc"], 3)                  # top strip of column A
    xip = round(wa + XIP, 3)
    xb2 = round(xip + w["s2s_ip"], 3)
    wb2 = max(w["s2s_loads"], w["s2s_lcas"], w["s2s_btail"], w["s2s_capl"])
    W = round(xb2 + wb2 + XE, 3)
    yld = round(H - h["s2s_loads"], 3)
    ylc = round(yld - h["s2s_lcas"], 3)
    xbt = round(W - XE - max(w["s2s_btail"], w["s2s_capl"]), 3)
    ycl = round(h["s2s_btail"], 3)
    yps = round(ycl + h["s2s_capl"], 3)
    xns = round(XW + w["s2s_tree"], 3)
    xne = round(xns + w["s2s_nsw"], 3)
    assert ytop + max(h["s2s_tree"], h["s2s_nsw"], h["s2s_nen"] + h["s2s_bnc"]) <= H + 1e-6, "column A top strip"
    assert h["s2s_ip"] + 0.2 <= H
    assert yps + h["s2s_psw"] <= ylc + 1e-6, "column B2 lower part"
    assert 1.0 + TAP_H <= ylc - 2.0 and xb2 + XTAP + TAP_W <= xbt - 2.0, "substrate tap strip"
    assert xne + w["s2s_nen"] <= wa + 1e-6
    return [("SK", "s2s_sink", XW, 0.0), ("CA", "s2s_casc", XW, round(h["s2s_sink"], 3)),
            ("TR", "s2s_tree", XW, ytop), ("NS", "s2s_nsw", xns, ytop), ("NE", "s2s_nen", xne, ytop),
            ("BN", "s2s_bnc", xne, round(ytop + h["s2s_nen"], 3)),
            ("IP", "s2s_ip", xip, 0.1),          # its n-well is 0.10 um beyond its outline (made PMOS): inside the strip
            ("LD", "s2s_loads", xb2, yld), ("LC", "s2s_lcas", xb2, ylc),
            ("BT", "s2s_btail", xbt, 0.0), ("CL", "s2s_capl", xbt, ycl), ("PS", "s2s_psw", xbt, yps),
            ("TP", "s2s_ptap", round(xb2 + XTAP, 3), 1.0)] + \
        [("P_" + n, "s2s_pin", 0.0, round(y0 - PIN_H / 2, 3)) for n, y0 in WEST.items()] + \
        [("PE_" + n, "s2s_pin", round(W - PIN_W, 3), round(y0 - PIN_H / 2, 3)) for n, y0 in EAST.items()] + \
        [("PS_" + n, "s2s_land", round(W - LAND_W, 3), y0) for n, (y0, y1) in SUPPLY_E.items()], (W, H)


def exclude():
    """join() keeps out of capl_pair (cap_nmos_06v0: its n+ plate strips are not ring bars)"""
    pl, _ = place()
    S = sizes()
    box = lambda i: [(x, y, x + S[c][0], y + S[c][1]) for n, c, x, y in pl if n == i][0]  # noqa: E731
    return {"tap": [box("CL")], "implant_seam": True}


def pins(gds, top_name):
    """top-level labels on the pin cells: the pad pins at their exact heights on the west edge, the slot-side pins and
    supply landings on the east edge"""
    ly = db.Layout()
    ly.read(gds)
    top = ly.cell(top_name)
    lab = ly.layer(36, 10)
    um = lambda v: int(round(v * 1000))  # noqa: E731
    W = db.Region(top.shapes(ly.layer(0, 0))).bbox().width() * ly.dbu
    have = {(sh.text.string, round(sh.text.x * ly.dbu, 2)) for sh in top.shapes(lab).each() if sh.is_text()}
    out = {}
    pts = [(n, 0.2, y0) for n, y0 in WEST.items()] + [(n, round(W - 0.2, 3), y0) for n, y0 in EAST.items()] + \
        [(n, round(W - LAND_W / 2, 3), round((y0 + y1) / 2, 3)) for n, (y0, y1) in SUPPLY_E.items()]
    for n, x, y0 in pts:
        if (n, round(x, 2)) not in have:
            top.shapes(lab).insert(db.Text(n, db.Trans(um(x), um(y0))))
        out[n] = (x, y0)
    ly.write(gds)
    return out


def join(gds, top_name):
    r = SO.join(gds, top_name, exclude=exclude())
    r["pins"] = pins(gds, top_name)
    return r


def assemble(gds, name="s2s_place"):
    ly = db.Layout()
    ly.dbu = 0.001
    top = ly.create_cell(name)
    pl, (W, Hh) = place()
    for inst, cell, x, y in pl:
        src = db.Layout()
        src.read(P.path(cell))
        c = ly.create_cell(cell) if not ly.has_cell(cell) else ly.cell(cell)
        c.copy_tree(src.top_cell())
        pr = db.Region(c.shapes(ly.layer(0, 0))).bbox()
        top.insert(db.CellInstArray(c.cell_index(), db.Trans(int(round(x * 1000)) - pr.left,
                                                             int(round(y * 1000)) - pr.bottom)))
    top.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, int(W * 1000), int(Hh * 1000)))
    ly.write(gds)
    SO.join(gds, name, exclude=exclude())
    return W, Hh


def bridge_boxes():
    tmp = os.path.join(P.CACHE, "s2s_place.gds")
    assemble(tmp)
    ly = db.Layout()
    ly.read(tmp)
    top = ly.cell("s2s_place")
    return [p.bbox().to_dtype(ly.dbu) for p in db.Region(top.shapes(ly.layer(34, 0))).merged().each()]


if __name__ == "__main__":
    for k, v in generate().items():
        print(f"{k:10s} {v['size'][0]:7.2f} x {v['size'][1]:6.2f}  {v['source']}")
    if len(sys.argv) > 1:
        print(place())
        print("assembled", assemble(sys.argv[1]))
