#!/usr/bin/env python3
"""Stretto of pad_ref_rb (owner, 12 Dec: "start pad_ref_rb"), in the style settled for oa_core_pd and bg_core_pd:
small transistors as ringless gate lines, one ring per well type where latch-up allows, shared ring sides and wells,
no free columns. The four sub-sheets (bias_tree_rb, vcm_rb, vref_s2d_rb, bypass_rb) are placed as one flat block
(one routing pass; the LVS references keep the sub-sheets, which KLayout's align and netgen flatten). Helpers from
stretto_oa.py / stretto_bg.py. Cells, pinned by commit:

    prs_fold    nfold_rb_slot_line()      l1-nmos-arrays eb731a63 (F, one 40 um island), closed ring; its north
                                          side is the south side of prs_bd and prs_tree
    prs_bd      nmirror_bd_slot_line()    eb731a63 (BD / BM, dummies MDM), ring S off
    prs_tree    nmirror_tree_rb (r2)      eb731a63 (NI / NBP, end dummies MDTN7; MDTN6 not drawn), ring S, W off
    prs_sf      SF (ni, L 6, 2 x 1 um)    gate line, no ring
    prs_sw      TDN, SPD (vcm), SPD (vref) on en_b; TGN on en      two gate lines, no ring
    prs_bnc     BNC (vbnc, 1 / 15 um)     gate line, no ring, turned by 90 degrees
    prs_tgp     TGP (en_b, 1 / 1 um)      gate line, no ring, made PMOS, in the tail's n-well
    prs_tmir    pmos_tree_mirror          l1-pmos-arrays 2fb8efe9 (BP, PBNC, MDPBN; east side open)
    prs_tail    pmos_vcm_tail             2fb8efe9 (BT, MDT0 / MDT1; west side open): P2 joint with prs_tmir
    prs_tubs    pmos_rb_tubs              2fb8efe9 (BA, BB in one n-well on bt)
    prs_cvref   capb_vref                 l1-passives ecd95c71 (CBR, 36 x 36 um)
    prs_cvcm    capb_vcm                  ecd95c71 (CBM, 24 x 24 um)
    prs_ccb     capb_cb                   ecd95c71 (CB, 12 x 12 um)
    prs_rvcm    l2s_rvcm                  l2-slot b7ad4fa8 (RVCM 26 stripes + 4 end stripes, as the sheet)

    python3 scripts/l2_slot/stretto_rb.py [placement.gds]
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
SRC = {  # derived cell: (commit, path in the repository, cell name there, subckt ports)
    "prs_tmir": (PMOS, "macros/l1_pmos_primitives/layout/pmos_tree_mirror.gds", "pmos_tree_mirror", "vbp vbnc vdd"),
    "prs_tail": (PMOS, "macros/l1_pmos_primitives/layout/pmos_vcm_tail.gds", "pmos_vcm_tail", "bt vbp vdd"),
    "prs_tubs": (PMOS, "macros/l1_pmos_primitives/layout/pmos_rb_tubs.gds", "pmos_rb_tubs", "BA_g BA_d BB_d bt"),
    "prs_cvref": (PASSIVES, "macros/passives/layout/gds/capb_vref.gds", "capb_vref", "vref vss"),
    "prs_cvcm": (PASSIVES, "macros/passives/layout/gds/capb_vcm.gds", "capb_vcm", "vcm vss"),
    "prs_ccb": (PASSIVES, "macros/passives/layout/gds/capb_cb.gds", "capb_cb", "vcm vss"),
    "prs_rvcm": ("b7ad4fa8", "macros/s16_core/layout/klayout/prims/l2s_rvcm.gds", "l2s_rvcm", "ivcm vssv sub"),
}
GEN = ("prs_fold", "prs_bd", "prs_tree", "prs_sf", "prs_sw", "prs_bnc", "prs_tgp")
CELLS = GEN + tuple(SRC)
LOOSE = ("prs_sf", "prs_sw", "prs_bnc", "prs_tgp")
CAPS = ("prs_cvref", "prs_cvcm", "prs_ccb")


def copy_cell(name):
    """a released cell from git, renamed (geometry unchanged)"""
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


def specs():
    NA, LA = SO._nmos()
    I = SO._isl
    out = {}
    s = NA.nfold_rb_slot_line()                                         # closed ring
    s.name = "prs_fold"
    out["prs_fold"] = s
    s = NA.nmirror_bd_slot_line(ring=dict(N=True, S=False, E=True, W=True))    # S: prs_fold's north side
    s.name = "prs_bd"
    out["prs_bd"] = s
    s = NA.PRIMITIVES["nmirror_tree_rb"](ring=dict(N=True, S=False, E=True, W=False))   # W: prs_bd's east side
    s.name = "prs_tree"
    out["prs_tree"] = s
    out["prs_sf"] = SO._spec(NA, LA, "prs_sf", [dict(gate="ni", l=6.0, islands=[
        I("SF", 1.0, "vss", "vref"), I("SF", 1.0, "vss", "vref")])], 1.0, 6.0, dict(SO.OFF))
    out["prs_sw"] = SO._spec(NA, LA, "prs_sw", [
        dict(gate="en_b", l=1.0, islands=[I("TDN", 1.0, "vss", "ni"), I("SPDC", 1.0, "vss", "vcm"),
                                          I("SPDR", 1.0, "vss", "vref")]),
        dict(gate="en", l=1.0, islands=[I("TGN", 1.0, "ni", "iref")])], 1.0, 1.0, dict(SO.OFF))
    out["prs_bnc"] = SO._spec(NA, LA, "prs_bnc", [dict(gate="vbnc", l=15.0, islands=[
        I("BNC", 1.0, "vss", "vbnc")])], 1.0, 15.0, dict(SO.OFF), opts=dict(rotate=90))
    out["prs_tgp"] = SO._spec(NA, LA, "prs_tgp", [dict(gate="en_b", l=1.0, islands=[
        I("TGP", 1.0, "iref", "ni")])], 1.0, 1.0, dict(SO.OFF), ring_net="vdd")
    return out


def generate():
    NA, LA = SO._nmos()
    rep = {}
    for name, s in specs().items():
        SB.write(name, LA.LineArray(s), pmos=(name == "prs_tgp"), loose=(name in LOOSE))
        rep[name] = f"claude/l1-nmos-arrays {SO.GEN['n']} line_array.py"
    for name in SRC:
        copy_cell(name)
        rep[name] = f"{SRC[name][0]} {SRC[name][1]}"
    sz = sizes()
    pf = os.path.join(P.CACHE, "provenance.json")
    prov = json.load(open(pf)) if os.path.exists(pf) else {}
    for name in CELLS:
        prov[name] = dict(commit=SRC[name][0] if name in SRC else SO.GEN["n"], source=rep[name], size=sz[name],
                          gds="generated / derived by scripts/l2_slot/stretto_rb.py", netlist="-")
    with open(pf, "w") as f:
        json.dump(prov, f, indent=1)
    return {n: dict(size=sz[n], source=rep[n]) for n in CELLS}


def sizes():
    out = {}
    for c in CELLS:
        ly = db.Layout()
        ly.read(P.path(c))
        t = ly.top_cell()
        pr = db.Region(t.shapes(ly.layer(0, 0))).bbox()
        b = (t.bbox() if pr.empty() else pr).to_dtype(ly.dbu)
        out[c] = (round(b.width(), 3), round(b.height(), 3))
    return out


# ---- placement ------------------------------------------------------------------------------------------------------
#   top row:     capb_vref | SF, BD (under capb_vcm) | TREE, BNC, switches, capb_cb   (column 3)
#   bottom row:  tree mirror | tail (P2 joint) | tubs (TGP above) | l2s_rvcm, nfold above it (its north ring side
#                under BD and TREE: one NMOS ring)
# Caps unturned: their n-well (the vss plate) is 1.6 um above their outline's bottom, so the PMOS wells below stay
# NW.2b_MV apart; their top-plate pins are on their top edges, reached over them in Metal2 (they have almost none).
NW_SEP = 1.71      # NW.2b_MV 1.70: TGP's n-well (0.10 beyond its outline) above the tubs' (0.85 inside their outline)


def place():
    S = sizes()
    wtm, htm = S["prs_tmir"]
    wtl, htl = S["prs_tail"]
    wtu, htu = S["prs_tubs"]
    wrv, hrv = S["prs_rvcm"]
    wfo, hfo = S["prs_fold"]
    wca, hca = S["prs_cvref"]
    wcb, hcb = S["prs_cvcm"]
    wcc, hcc = S["prs_ccb"]
    wbd, hbd = S["prs_bd"]
    wtr, htr = S["prs_tree"]
    wsf, hsf = S["prs_sf"]
    wsw, hsw = S["prs_sw"]
    wbn, hbn = S["prs_bnc"]
    wtg, htg = S["prs_tgp"]
    h2 = max(htm, htl)                                     # bottom row
    xtl = wtm
    xtu = round(xtl + wtl, 3)
    ytg = round(htu - 0.85 + NW_SEP + 0.10, 3)
    xrv = round(xtu + wtu, 3)
    x3 = round(wca + wcb, 3)                               # column 3
    w3 = max(wtr, wcc, wbn, wsw)
    W = round(max(x3 + w3, xrv + wrv), 3)
    xfo = round(W - wfo, 3)
    xbd = round(x3 - wbd, 3)
    y0 = h2
    ybn = round(y0 + htr, 3)                               # BNC and the switches on the tree's ring (their
    ysw = round(ybn + hbn, 3)                              # substrate taps: the caps have one strip each, at
    ycc = round(ysw + hsw, 3)                              # their bottom), capb_cb above them
    H = round(y0 + max(hca, hbd + hcb, htr + hcc + hbn + hsw, hsf), 3)
    assert ytg + htg <= h2 + 1e-6, "TGP above the bottom row"
    assert hrv <= h2 - hfo + 1e-6, "rvcm and nfold taller than the bottom row"
    assert xfo >= xtu + wtu - 1e-6 and xfo <= xbd + 1e-6, ("nfold position", xfo, xbd)
    assert wca + wsf <= xbd + 1e-6, "SF runs into BD"
    assert hsf <= hbd + 1e-6
    return [("TM", "prs_tmir", 0.0, 0.0), ("TL", "prs_tail", xtl, 0.0), ("TU", "prs_tubs", xtu, 0.0),
            ("TG", "prs_tgp", xtu, ytg), ("RV", "prs_rvcm", xrv, 0.0), ("FO", "prs_fold", xfo, round(h2 - hfo, 3)),
            ("CA", "prs_cvref", 0.0, y0), ("SF", "prs_sf", wca, y0), ("BD", "prs_bd", xbd, y0),
            ("CB", "prs_cvcm", wca, round(y0 + hbd, 3)), ("TR", "prs_tree", x3, y0), ("CC", "prs_ccb", x3, ycc),
            ("BN", "prs_bnc", x3, ybn), ("SW", "prs_sw", x3, ysw)], (W, H)


def exclude():
    """join() keeps out of the caps (their n+ plate strips are not ring bars) and keeps the tubs' n-well (bt) apart"""
    pl, _ = place()
    S = sizes()
    box = lambda i: [(x, y, x + S[c][0], y + S[c][1]) for n, c, x, y in pl if n == i][0]  # noqa: E731
    return {"tap": [box(i) for i in ("CA", "CB", "CC")], "nwell": [box(i) for i in ("CA", "CB", "CC")],
            "nwell_keep": [box("TU")], "implant_seam": True}


def join(gds, top_name):
    return SO.join(gds, top_name, exclude=exclude())


def assemble(gds, name="prs_place"):
    """placement only (no routing), (x, y) = the outline's lower left as in the router; then the post step"""
    ly = db.Layout()
    ly.dbu = 0.001
    top = ly.create_cell(name)
    pl, (W, H) = place()
    for inst, cell, x, y in pl:
        src = db.Layout()
        src.read(P.path(cell))
        c = ly.create_cell(cell) if not ly.has_cell(cell) else ly.cell(cell)
        c.copy_tree(src.top_cell())
        pr = db.Region(c.shapes(ly.layer(0, 0))).bbox()
        top.insert(db.CellInstArray(c.cell_index(), db.Trans(int(round(x * 1000)) - pr.left,
                                                             int(round(y * 1000)) - pr.bottom)))
    top.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, int(W * 1000), int(H * 1000)))
    ly.write(gds)
    join(gds, name)
    return W, H


def bridge_boxes():
    tmp = os.path.join(P.CACHE, "prs_place.gds")
    assemble(tmp)
    ly = db.Layout()
    ly.read(tmp)
    top = ly.cell("prs_place")
    return [p.bbox().to_dtype(ly.dbu) for p in db.Region(top.shapes(ly.layer(34, 0))).merged().each()]


if __name__ == "__main__":
    for k, v in generate().items():
        print(f"{k:10s} {v['size'][0]:7.2f} x {v['size'][1]:6.2f}  {v['source']}")
    if len(sys.argv) > 1:
        print(place())
        print("assembled", assemble(sys.argv[1]))
