#!/usr/bin/env python3
"""Stretto of pad_ref_rb, second form (owner, 13 Dec, via the coordinator: "pad_ref_rb should have the huge bypass
capacitors split off as separate macros"; "Re-lay s2d_slot and pad_ref_rb (with separate bypass capacitors) together").
Sheets: claude/g2-slot 88f27345 (bypass_rb removed: CBR / CBM are slot-level bypass_cap macros, scripts/l2_slot/
bypass_cap.py; XF = 4 x CX = 120 / 3 um nf 8; XBNC 1 / 6 um). Style of oa_core_pd and bg_core_pd: small transistors as
ringless gate lines, one ring per well type where latch-up allows, shared ring sides and wells, no free columns. The four
sub-sheets (bias_tree_rb, vcm_rb, vref_s2d_rb) are placed as one flat block (the LVS references keep the sub-sheets,
which KLayout's align and netgen flatten). Helpers from stretto_oa.py / stretto_bg.py. Cells, pinned by commit:

    prs_fold    F (vbnc, L 3): 4 lines of 2 x 15 um (CX's fingers)   l1-nmos-arrays eb731a63 LineArray, closed ring;
                                          its east side is the west side of prs_bd and prs_tree
    prs_bd      nmirror_bd_slot_line()    eb731a63 (BD / BM, dummies MDM), ring W off
    prs_tree    nmirror_tree_rb (r2)      eb731a63 (NI / NBP, end dummies MDTN7; MDTN6 not drawn), ring W, N off
    prs_sf      SF (ni, L 6, 2 x 1 um)    gate line, no ring
    prs_sw      TDN, SPD (vcm), SPD (vref) on en_b; TGN on en      two gate lines, no ring
    prs_bnc     BNC (vbnc, 1 / 6 um)      gate line, no ring
    prs_tgp     TGP (en_b, 1 / 1 um)      gate line, no ring, made PMOS, in the tail's n-well
    prs_tmir    pmos_tree_mirror          l1-pmos-arrays 2fb8efe9 (BP, PBNC, MDPBN; east side open)
    prs_tail    pmos_vcm_tail             2fb8efe9 (BT, MDT0 / MDT1; west side open): P2 joint with prs_tmir
    prs_tubs    pmos_rb_tubs              2fb8efe9 (BA, BB in one n-well on bt)
    prs_ccb     capb_cb                   l1-passives ecd95c71 (CB, 12 x 12 um, the vcm buffer's compensation)
    prs_rvcm    l2s_rvcm                  l2-slot b7ad4fa8 (RVCM 26 stripes + 4 end stripes, as the sheet), turned
                                          by 90 degrees (stripes horizontal)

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
    "prs_ccb": (PASSIVES, "macros/passives/layout/gds/capb_cb.gds", "capb_cb", "vcm vss"),
    "prs_rvcm": ("b7ad4fa8", "macros/s16_core/layout/klayout/prims/l2s_rvcm.gds", "l2s_rvcm", "ivcm vssv sub"),
}
GEN = ("prs_fold", "prs_bd", "prs_tree", "prs_sf", "prs_sw", "prs_bnc", "prs_tgp")
CELLS = GEN + tuple(SRC)
LOOSE = ("prs_sf", "prs_sw", "prs_bnc", "prs_tgp")
TURN = {"prs_rvcm": 90}    # degrees, counter-clockwise (geometry unchanged otherwise)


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
    top = ly.top_cell()
    top.name = name
    if name in TURN:                                    # turned; the outline's lower left back at the origin
        top.transform(db.Trans({90: db.Trans.R90, 180: db.Trans.R180, 270: db.Trans.R270}[TURN[name]]))
        pr = db.Region(top.shapes(ly.layer(0, 0))).bbox()
        top.transform(db.Trans(-pr.left, -pr.bottom))
    ly.write(P.path(name))
    with open(P.path(name, "net"), "w") as f:
        f.write(f"* {name}: {orig} at {commit} ({path}), renamed\n.subckt {name} {ports}\n.ends\n")


def specs():
    NA, LA = SO._nmos()
    I = SO._isl
    out = {}
    F = lambda: I("F", 15.0, "vref", "vdd")   # noqa: E731
    out["prs_fold"] = NA._line_spec("prs_fold", [dict(gate="vbnc", l=3.0, islands=[F(), F()]) for _ in range(4)],
                                    15.0, 3.0, opts=dict(NA.COMPACT), **NA.CKW)      # closed ring
    s = NA.nmirror_bd_slot_line(ring=dict(N=True, S=True, E=True, W=False))    # W: prs_fold's east side
    s.name = "prs_bd"
    out["prs_bd"] = s
    s = NA.PRIMITIVES["nmirror_tree_rb"](ring=dict(N=False, S=True, E=True, W=False))   # W: prs_fold; N: prs_bd
    s.name = "prs_tree"
    out["prs_tree"] = s
    out["prs_sf"] = SO._spec(NA, LA, "prs_sf", [dict(gate="ni", l=6.0, islands=[
        I("SF", 1.0, "vss", "vref"), I("SF", 1.0, "vss", "vref")])], 1.0, 6.0, dict(SO.OFF))
    out["prs_sw"] = SO._spec(NA, LA, "prs_sw", [
        dict(gate="en_b", l=1.0, islands=[I("TDN", 1.0, "vss", "ni"), I("SPDC", 1.0, "vss", "vcm"),
                                          I("SPDR", 1.0, "vss", "vref")]),
        dict(gate="en", l=1.0, islands=[I("TGN", 1.0, "ni", "iref")])], 1.0, 1.0, dict(SO.OFF))
    out["prs_bnc"] = SO._spec(NA, LA, "prs_bnc", [dict(gate="vbnc", l=6.0, islands=[
        I("BNC", 1.0, "vss", "vbnc")])], 1.0, 6.0, dict(SO.OFF))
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
#   west:    l2s_rvcm, turned (stripes horizontal), full height
#   middle:  F (top) over the PMOS row: tree mirror | tail (P2 joint) | tubs (TGP above them, in the tail's n-well)
#   east:    BD (top) and the tree under it, both on F's east ring side (one NMOS ring: F + BD + tree); below them
#            the switches and BNC on the tree's south ring side, capb_cb with SF beside it at the bottom
NW_SEP = 1.71      # NW.2b_MV 1.70: TGP's n-well (0.10 beyond its outline) above the tubs' (0.85 inside their outline)


def place():
    S = sizes()
    wrv, hrv = S["prs_rvcm"]
    wtm, htm = S["prs_tmir"]
    wtl, htl = S["prs_tail"]
    wtu, htu = S["prs_tubs"]
    wfo, hfo = S["prs_fold"]
    wbd, hbd = S["prs_bd"]
    wtr, htr = S["prs_tree"]
    wcc, hcc = S["prs_ccb"]
    wsf, hsf = S["prs_sf"]
    wsw, hsw = S["prs_sw"]
    wbn, hbn = S["prs_bnc"]
    wtg, htg = S["prs_tgp"]
    xm = wrv                                               # middle column
    wmid = max(wtm + wtl + wtu, wfo)
    x3 = round(xm + wmid, 3)                               # east column
    w3 = max(wbd, wtr, wcc + wsf, wsw + wbn)
    hlow = max(hcc, hsf) + max(hsw, hbn)                   # east column below the tree
    H = round(max(hrv, htm + hfo, hlow + htr + hbd), 3)
    W = round(x3 + w3, 3)
    xtl = round(xm + wtm, 3)
    xtu = round(xtl + wtl, 3)
    ytg = round(htu - 0.85 + NW_SEP + 0.10, 3)
    yfo = round(H - hfo, 3)
    xfo = round(x3 - wfo, 3)                               # F's east side on the east column
    ybd = round(H - hbd, 3)
    ytr = round(ybd - htr, 3)
    ysw = round(ytr - max(hsw, hbn), 3)
    assert ytr >= yfo - 1e-6, ("the tree hangs below F's east side", ytr, yfo)
    assert ysw >= max(hcc, hsf) - 1e-6
    assert htm <= yfo + 1e-6 and ytg + htg <= htm + 1e-6
    return [("RV", "prs_rvcm", 0.0, 0.0), ("TM", "prs_tmir", xm, 0.0), ("TL", "prs_tail", xtl, 0.0),
            ("TU", "prs_tubs", xtu, 0.0), ("TG", "prs_tgp", xtu, ytg), ("FO", "prs_fold", xfo, yfo),
            ("BD", "prs_bd", x3, ybd), ("TR", "prs_tree", x3, ytr), ("SW", "prs_sw", x3, ysw),
            ("BN", "prs_bnc", round(x3 + wsw, 3), ysw), ("CC", "prs_ccb", x3, 0.0),
            ("SF", "prs_sf", round(x3 + wcc, 3), 0.0)], (W, H)


def exclude():
    """join() keeps out of capb_cb (its n+ plate strips are not ring bars) and keeps the tubs' n-well (bt) apart"""
    pl, _ = place()
    S = sizes()
    box = lambda i: [(x, y, x + S[c][0], y + S[c][1]) for n, c, x, y in pl if n == i][0]  # noqa: E731
    return {"tap": [box("CC")], "nwell": [box("CC")], "nwell_keep": [box("TU")], "implant_seam": True}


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
