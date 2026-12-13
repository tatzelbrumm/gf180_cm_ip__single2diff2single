#!/usr/bin/env python3
"""Stretto of s2d_slot, the slot part of the input pad (owner, 13 Dec, via the coordinator: input pad floor redesign
approved, claude/g2-input-pad 3510adf9 = migration 54a0d32e; "Re-lay s2d_slot and pad_ref_rb (with separate bypass
capacitors) together"). Style of oa_core_pd / bg_core_pd / pad_ref_rb: small transistors as ringless gate lines, one
ring per well type where latch-up allows, shared ring sides and wells, no free columns.

Interface (task R, kept): a strip 75 um high in the input band at slot x 0, abutting the unchanged pad cell
gf180mcu_IOPadSingle2Diff; its west edge carries the pad cell's core-edge pins at fixed heights (Metal2: y 25.0,
x 30.0, vcm 35.2, vbp 38.03, vref 45.0, outp 50.0, outn 55.0); vref is a feed-through (no device in the strip). The
length is free; every slot-side pin is on the east edge (positions for the slot pass).

Sheets (macros/gf180mcu_IOPadSingle2Diff/netlist/source): s2d_slot.spice with s2d_units.spice (unit_r2) and
s2d_pd.spice (s2d_en, s2d_bias_tree, s2d_bias_diodes). Cells, pinned by commit:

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
    s2s_pairs   pmos_dda_pairs2 (l1-pmos-arrays 2fb8efe9 pmos_dda.py, built here): M1 = u0, M2 = u1 input devices
    s2s_tails   pmos_dda_tails2 (same): the four tail sources, under the pairs (same columns)
    s2s_loads   pmos_s2d_loads (2fb8efe9): LP, LN, D
    s2s_lcas    pmos_s2d_load_cascodes (2fb8efe9): LPC, LNC, DC
    s2s_btail   pmos_s2d_bias_tails (2fb8efe9): PBN, PBNC, BP
    s2s_deg     deg_r2 (l1-passives ecd95c71): the two units' degeneration resistors
    s2s_capl    capl_pair (ecd95c71): CLP, CLN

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
    "s2s_deg": (PASSIVES, "macros/passives/layout/gds/deg_r2.gds", "deg_r2", "a0 b0 a1 b1 vss"),
    "s2s_capl": (PASSIVES, "macros/passives/layout/gds/capl_pair.gds", "capl_pair", "voutp voutn vss"),
}
DDA = {"s2s_pairs": ("dda_pairs", dict(n_units=2, cell_name="s2s_pairs")),
       "s2s_tails": ("dda_tails", dict(n_units=2, cell_name="s2s_tails"))}
GEN = ("s2s_sink", "s2s_casc", "s2s_tree", "s2s_nen", "s2s_nsw", "s2s_bnc", "s2s_psw", "s2s_ip")
CELLS = GEN + tuple(DDA) + tuple(SRC)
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


def build_dda(name):
    """the 2-unit DDA cells with l1-pmos-arrays' generator at its pinned commit (pmos_build.finalize: outline,
    Dualgate)"""
    p = SO.gen_src("p")
    if p not in sys.path:
        sys.path.insert(0, p)
    import pmos_dda
    import pmos_build
    fn, kw = DDA[name]
    ly, top, info, ports = getattr(pmos_dda, fn)(**kw)
    pmos_build.finalize(ly, top, info)
    top.name = name
    os.makedirs(P.CACHE, exist_ok=True)
    ly.write(P.path(name))
    with open(P.path(name, "net"), "w") as f:
        f.write(f"* {name}: pmos_dda.{fn}({kw}) at {PMOS}\n.subckt {name} {' '.join(ports)}\n.ends\n")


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
    out["s2s_ip"] = SO._spec(NA, LA, "s2s_ip", [dict(gate="vss", l=50.0, islands=[I("IP", 1.0, "vdd", "en_b")])],
                             1.0, 50.0, dict(SO.OFF), ring_net="vdd")
    return out


PIN_W, PIN_H = 1.00, 0.38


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
    for name, s in specs().items():
        SB.write(name, LA.LineArray(s), pmos=(name in PMOS_GEN), loose=(name in LOOSE))
        rep[name] = f"claude/l1-nmos-arrays {SO.GEN['n']} line_array.py"
    for name in DDA:
        build_dda(name)
        rep[name] = f"claude/l1-pmos-arrays {PMOS} pmos_dda.py"
    for name in SRC:
        copy_cell(name)
        rep[name] = f"{SRC[name][0]} {SRC[name][1]}"
    sz = sizes()
    pf = os.path.join(P.CACHE, "provenance.json")
    prov = json.load(open(pf)) if os.path.exists(pf) else {}
    for name in CELLS:
        prov[name] = dict(commit=SRC[name][0] if name in SRC else (PMOS if name in DDA else SO.GEN["n"]),
                          source=rep[name], size=sz[name], gds="generated / derived by scripts/l2_slot/stretto_s2d.py",
                          netlist="-")
    with open(pf, "w") as f:
        json.dump(prov, f, indent=1)
    return {n: dict(size=sz[n], source=rep[n]) for n in CELLS}


def sizes():
    out = {}
    for c in CELLS + ("s2s_pin",):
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
#   column B1: the DDA tails, the input pairs above them (same columns: each unit's tails under its devices)
#   column IP: IP upright, in the tails' n-well
#   column B2: load cascodes and loads at the top; deg_r2, the bias tails, capl_pair and the PMOS switches below
H = 75.0
XW = 1.40          # west margin: two router tracks free of cell metal for the pad pins' stubs and jogs (the l1 cells'
                   # bus ends reach their outlines: the cascodes' vss Metal2 at y 55.3 blocked outn's row)
EN3B_Y = 18.0      # the unused port en_3v3_b: a pin on the east edge (as the previous strip)
WEST = {"y": 25.0, "x": 30.0, "vcm": 35.2, "vbp": 38.03, "vref": 45.0, "outp": 50.0, "outn": 55.0}


def place():
    S = sizes()
    w = {c: S[c][0] for c in CELLS}
    h = {c: S[c][1] for c in CELLS}
    wa = round(XW + max(w["s2s_sink"], w["s2s_casc"]), 3)
    ytop = round(h["s2s_sink"] + h["s2s_casc"], 3)                  # top strip of column A
    xb1 = round(wa, 3)
    wb1 = max(w["s2s_tails"], w["s2s_pairs"])
    xpa = round(xb1 + 9.03 - 6.94, 3)       # pairs over the tails' device columns (tails x 6.33 / 11.73, pairs 3.47 / 10.41)
    xip = round(xb1 + wb1, 3)
    xb2 = round(xip + w["s2s_ip"], 3)
    wb2 = max(w["s2s_loads"], w["s2s_lcas"], w["s2s_deg"] + max(w["s2s_btail"], w["s2s_capl"]))
    W = round(xb2 + wb2, 3)
    yld = round(H - h["s2s_loads"], 3)
    ylc = round(yld - h["s2s_lcas"], 3)
    xbt = round(xb2 + w["s2s_deg"], 3)
    ycl = round(h["s2s_btail"], 3)
    yps = round(ycl + h["s2s_capl"], 3)
    xns = round(XW + w["s2s_tree"], 3)
    xne = round(xns + w["s2s_nsw"], 3)
    assert ytop + max(h["s2s_tree"], h["s2s_nsw"], h["s2s_nen"] + h["s2s_bnc"]) <= H + 1e-6, "column A top strip"
    assert h["s2s_tails"] + h["s2s_pairs"] <= H + 1e-6 and h["s2s_ip"] + 0.2 <= H
    assert h["s2s_deg"] <= ylc + 1e-6 and yps + h["s2s_psw"] <= ylc + 1e-6, "column B2 lower part"
    assert xne + w["s2s_nen"] <= wa + 1e-6
    return [("SK", "s2s_sink", XW, 0.0), ("CA", "s2s_casc", XW, round(h["s2s_sink"], 3)),
            ("TR", "s2s_tree", XW, ytop), ("NS", "s2s_nsw", xns, ytop), ("NE", "s2s_nen", xne, ytop),
            ("BN", "s2s_bnc", xne, round(ytop + h["s2s_nen"], 3)),
            ("TA", "s2s_tails", xb1, 0.0), ("PA", "s2s_pairs", xpa, round(h["s2s_tails"], 3)),
            ("IP", "s2s_ip", xip, 0.1),          # its n-well is 0.10 um beyond its outline (made PMOS): inside the strip
            ("LD", "s2s_loads", xb2, yld), ("LC", "s2s_lcas", xb2, ylc), ("DG", "s2s_deg", xb2, 0.0),
            ("BT", "s2s_btail", xbt, 0.0), ("CL", "s2s_capl", xbt, ycl), ("PS", "s2s_psw", xbt, yps)] + \
        [("P_" + n, "s2s_pin", 0.0, round(y0 - PIN_H / 2, 3)) for n, y0 in WEST.items()] + \
        [("P_en_3v3_b", "s2s_pin", round(W - PIN_W, 3), round(EN3B_Y - PIN_H / 2, 3))], (W, H)


def exclude():
    """join() keeps out of capl_pair (cap_nmos_06v0: its n+ plate strips are not ring bars) and keeps the pairs'
    tubs (n-wells on the units' sources) apart from the vdd wells"""
    pl, _ = place()
    S = sizes()
    box = lambda i: [(x, y, x + S[c][0], y + S[c][1]) for n, c, x, y in pl if n == i][0]  # noqa: E731
    return {"tap": [box("CL")], "nwell_keep": [box("PA")], "implant_seam": True}


def pins(gds, top_name):
    """top-level labels on the pin cells: the pad pins at their exact heights on the west edge, en_3v3_b east"""
    ly = db.Layout()
    ly.read(gds)
    top = ly.cell(top_name)
    lab = ly.layer(36, 10)
    um = lambda v: int(round(v * 1000))  # noqa: E731
    W = db.Region(top.shapes(ly.layer(0, 0))).bbox().width() * ly.dbu
    have = {(sh.text.string, round(sh.text.x * ly.dbu, 2)) for sh in top.shapes(lab).each() if sh.is_text()}
    out = {}
    for n, y0 in list(WEST.items()) + [("en_3v3_b", EN3B_Y)]:
        x = 0.2 if n in WEST else round(W - 0.2, 3)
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
