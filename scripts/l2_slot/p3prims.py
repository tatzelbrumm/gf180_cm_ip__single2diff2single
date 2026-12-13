#!/usr/bin/env python3
"""Phase 3 primitives (session l2-slot): the cells the per-sheet blocks are built from, pinned to the commits the
coordinator accepted (migration ACCEPTANCE.md, 2026-12-03): l1-pmos-arrays f1a75251 (three mirrors fddad169), l1-nmos-arrays 89ed17e7 (slot
cells), passives a242703, l2-slot's own cells (b7ad4fa8; l2s_n_w2l6nf2 75230c7b). Read with `git show` into
scripts/l2_slot/.cache/p3/ (git-ignored), separate from prims.py's cache (the retired s16_core / s16_bg builds).

    python3 scripts/l2_slot/p3prims.py fetch            # fill the cache
    python3 scripts/l2_slot/p3prims.py pins [cell ...]  # outline and labelled pins
"""
import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CACHE = os.path.join(ROOT, "scripts", "l2_slot", ".cache", "p3")

PMOS = ("f1a75251", "macros/l1_pmos_primitives/layout/{c}.gds", "macros/l1_pmos_primitives/netlist/schematic/{c}.cdl")
NMOS = ("89ed17e7", "macros/nmos_primitives/layout/gds/{c}.gds",
        "macros/nmos_primitives/netlist/schematic/{c}_klayout.cdl")
PASS = ("a242703", "macros/passives/layout/gds/{c}.gds", "macros/passives/netlist/source/{c}.spice")
MINE = ("b7ad4fa8", "macros/l2_slot_primitives/layout/{c}.gds", "macros/l2_slot_primitives/netlist/{c}.cdl")
MINE_SF = ("75230c7b", MINE[1], MINE[2])
MINE_PBCV = ("797633ce", MINE[1], MINE[2])
MINE_RX = ("a9628c47", MINE[1], MINE[2])
# generic cells made on demand by p3block's automatic placer (slot pass 13 Dec): read from the working tree until
# committed (commit None), then pinned like the others
WORKTREE = (None, MINE[1], MINE[2])
# matched arrays of bias_dist_pd / s16_bias_rx (bd_prims.py, l1-pmos-arrays' generator 52fd4122)
BD = (None, "macros/l2_slot_primitives/bd/layout/{c}.gds", "macros/l2_slot_primitives/bd/netlist/schematic/{c}.cdl")
# l1-logic-macros' s16_switch_matrix (17 xgates, against g2-slot 169c15ca; ACCEPTANCE bb20468f on migration): GDS and its
# hierarchical netgen reference; the KLayout reference is its flattened .cdl (p3slotroute.SM_CDL)
# the clean-up of 13 Dec (owner: "clean up the HORRIFIC switch matrix layout"; pin edges agreed with l2-slot: analog
# west, harness digital east, select lines and vdd5 / vss top-west, vdd3 bottom): 272.3 x 162.8 um, claude/l1-logic-macros
# cba81ac7 (was dba6c16b, 578.2 x 210.14); 3c636399: decoder logic en_bg = valid (g2-slot 5957df7b), same outline and pins
SM = ("3c636399", "macros/s16_ctrl/layout/{c}.gds", "macros/s16_ctrl/netlist/lvs/{c}.spice")
BDN = (None, "macros/l2_slot_primitives/bd_n/layout/gds/{c}.gds",
       "macros/l2_slot_primitives/bd_n/netlist/schematic/{c}_klayout.cdl")       # NMOS gate lines (rx_mn)    # s16_bias_rx's mirrors (slot pass 13 Dec)     # l2s_p_w12l1nf2 with two tap contact rows (accepted 02:46)
# l1-pmos-arrays' receiver arrays of bias_dist_pd (owner 13 Dec 07:00: "The s16_bias_rx must get absorbed into matched
# transistor arrays on l1 level"): bd_rxh0_pmos / bd_rxh1_pmos / bd_rxe_pmos, each MPR + its legs (2-D common
# centroid) and MPRC + the legs' cascodes, checked at claude/l1-pmos-arrays 3fec6251
PMOS_RX = ("537fa1d4", PMOS[1], PMOS[2])     # 537fa1d4: h1 / e without the ivcm leg (g2-slot 2ccae785); h0 unchanged
PMOS2 = ("fddad169", PMOS[1], PMOS[2])          # mirrors with a second contact row (owner, LU.7; accepted 02:36)
NMOS_TREE = ("6a567e6a", NMOS[1], NMOS[2])      # nmirror_tree_rb (NI, NBP, MDTN6, MDTN7), accepted 02:17
# glue cells (l1-logic-macros / harness / PDK cells) of migration @ 2475ada6, as accepted for s16_ctrl (2 Dec)
GLUE = ("2475ada6", "macros/glue/{c}/layout/{c}.gds", "macros/glue/{c}/netlist/schematic/{c}_klayout.cdl")
MAGIC = {"glue": "macros/glue/{c}/netlist/schematic/{c}_magic.spice"}   # netgen references of the glue cells
# s2d_slot: l2-input-pad's slot part of the split input pad, compacted to 112 x 133 (claude/l2-input-pad e28c3c62,
# DRC 0, LVS match; the first build, 150 x 140, was d062c2ed), placed by l2-slot in slot_16; its LVS reference is
# l2-input-pad's s2d_slot_lvs.spice (= g2's sheet by lvs_equiv)
S2D = ("e28c3c62", "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/{c}.gds.gz",
       "macros/gf180mcu_IOPadSingle2Diff/netlist/lvs/{c}_lvs.spice")
# d2s_slot: l2-output-pad's slot part of the split output pad, option (c) (box 155 x 135 at slot (4.2, 2); final in
# layout at claude/l2-output-pad 16c69ca0, unchanged since 61ae4656; coordinator 3 Dec 16:07). Its LVS reference is the
# netlist l2-output-pad's own LVS matched ("Circuits match uniquely"): the schematic hierarchy lvs_src/<c>_sch_lvs.spice;
# p3slotroute.refs flattens it (FLAT_PARTS: the GDS is one flat cell, and std_inv_2 / inv_2 / tap_2 are also layout
# cells in s16_ctrl, so KLayout would not flatten them inside d2s_slot)
D2S = ("16c69ca0", "macros/gf180mcu_IOPadDiff2Single/layout/klayout/{c}.gds.gz",
       "macros/gf180mcu_IOPadDiff2Single/verification/split/slot/lvs_src/{c}_sch_lvs.spice")
# task R: l2-output-pad's re-joined strip d2s_slot (240 x 75 at slot (0, 87.355); final and clean on claude/l2-output-pad
# 0a6e1678: DRC die coverage only, LVS match); its LVS reference is the strip's own schematic-hierarchy netlist
D2S_R = ("0a6e1678", "macros/gf180mcu_IOPadDiff2Single/layout/klayout/strip/{c}.gds.gz",
         "macros/gf180mcu_IOPadDiff2Single/verification/strip/lvs_src/{c}_sch_lvs.spice")
# task R: l2-input-pad's re-joined strip s2d_slot (195 x 75 at slot (0, 257.355), claude/l2-input-pad 87e73f13; ports
# now end in vref, the feed-through to the pad); used once S16_STRIP_IN=1 (p3slotroute.STRIPS_DELIVERED)
S2D_R = ("87e73f13", "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/s2d_slot_strip.gds.gz",
         "macros/gf180mcu_IOPadSingle2Diff/netlist/lvs/{c}_lvs.spice")
OLDMINE = ("b7ad4fa8", "macros/s16_core/layout/klayout/prims/{c}.gds", "macros/s16_core/layout/klayout/prims/{c}.cdl")
# l2s_su_bg relaid by l1-pmos-arrays like l2s_su_oa (MS1A / MS1B under one 30 um gate, 34.42 x 6.92 um; was 67.30 x
# 6.58), released by the owner for task R (migration a5f9c000, 8 Dec)
# task R step 1 (owner's decisions 8 Dec, all on migration 163a80d9): l1-pmos-arrays P1 (pmos_oa_core_mirror E side
# open + pmos_dist_oa_mirror W side open: one gate line across oa_core_pd | bias_dist_pd), P2 (pmos_tree_mirror E open +
# pmos_vcm_tail W open, across bias_tree_rb | vcm_rb), P7 (pmos_rb_tubs one n-well, ports BA_g BA_d BB_d bt);
# l1-nmos-arrays narrow end dummies (oa_npair_slot, nmirror_bd_slot, bg_npair_slot) and nfold_rb_slot's F as one
# island; l1-passives P1 (bottom tap strip: bg_res, capb_*) and P3 (pnp8 without the outer ring)
R1 = "163a80d9"
PMOS_R = (R1, PMOS[1], PMOS[2])
# P9 (l1-pmos-arrays 1bdf9f4d, 8 Dec, on l2-slot's request): bias_dist_pd's row with shared ring sides, the four cells
# abutted: pmos_dist_oa_mirror 89.16 (W open for P1, E shared), pmos_oa_cascodes 9.62 x 20.20 and pmos_dist_bg_cascodes
# 5.06 x 26.20 (both sides shared; sources / drains on N / S), pmos_dist_bg_mirror 41.12 (E shared)
PMOS_P9 = ("1bdf9f4d", PMOS[1], PMOS[2])
NMOS_R = (R1, NMOS[1], NMOS[2])
PASS_R = (R1, PASS[1], PASS[2])
SUBG = ("a5f9c000", "macros/l1_pmos_primitives/layout/{c}.gds", "macros/l1_pmos_primitives/netlist/schematic/{c}.cdl")
# oa_core_pd stretto (owner 12 Dec, via the coordinator): the revised PMOS library, claude/l1-pmos-arrays 2fb8efe9
# (pmos_oa_core_mirror 22.11 x 25.46, E side open for the P1 joint; drains / gate as Metal1 labels)
PMOS_S = ("2fb8efe9", PMOS[1], PMOS[2])

LOCK = {
    # PMOS (decisions 1-3)
    "pmos_oa_core_mirror": PMOS_S, "pmos_dist_oa_mirror": PMOS_P9, "pmos_oa_cascodes": PMOS_P9,
    "pmos_dist_bg_mirror": PMOS_P9, "pmos_dist_bg_cascodes": PMOS_P9, "pmos_bg_mirror": PMOS, "pmos_bg_cascodes": PMOS, "pmos_tree_mirror": PMOS_R,
    "pmos_vcm_tail": PMOS_R, "pmos_rb_tubs": PMOS_R,
    # NMOS
    "oa_npair_slot": NMOS_R, "oa_triode_slot": NMOS, "bg_npair_slot": NMOS_R, "nmirror_bd_slot": NMOS_R,
    "nfold_rb_slot": NMOS_R, "nmirror_tree_rb": NMOS_TREE,
    # passives
    "capb_cb": PASS_R, "capb_vcm": PASS_R, "capb_vref": PASS_R, "pnp8": PASS_R, "bg_res": PASS_R,
    # l2-slot: single transistors and own cells
    "l2s_n_w10l1": MINE, "l2s_n_w1l1": MINE, "l2s_n_w0p5l2": MINE, "l2s_n_w1l15": MINE, "l2s_p_w4l1": MINE,
    "l2s_p_w1l1": MINE, "l2s_p_w2l1": MINE, "l2s_p_w8l1nf2": MINE, "l2s_p_w12l1nf2": MINE_PBCV, "l2s_n_w2l6nf2": MINE_SF, "l2s_n_w6l6": MINE_RX, "l2s_p_w20l4nf2": MINE_RX,
    "l2s_su_oa": MINE, "l2s_tgp": MINE, "l2s_tsn": MINE, "l2s_su_bg": SUBG, "l2s_rvcm": OLDMINE,
    # slot_16's own devices (accepted with slot_16 on 2 Dec; checked by p3slotcells.py)
    "l2s_pd": OLDMINE, "l2s_do": OLDMINE, "l2s_rbus": OLDMINE,
    "s2d_slot": S2D_R, "d2s_slot": D2S_R,
    # control: s16_mode gates, s16_ls5 (std_inv_2, level_shift_5v, hv_inv_1), switch matrix, en_3v3 drivers
    "std_inv_2": GLUE, "std_nand2_2": GLUE, "std_nor2_2": GLUE, "level_shift_5v": GLUE, "hv_inv_1": GLUE,
    "xgate": GLUE,
    "s16_switch_matrix": SM,
}
LOCK.update({c: PMOS_RX for c in ("bd_rxh0_pmos", "bd_rxh1_pmos", "bd_rxe_pmos")})
# l1-nmos-arrays' combined receiver NMOS array (owner OK 13 Dec ~09:38): MN1 / MN2 of h0, h1, e on three gate lines, one
# ring, end dummies 2 x 1/6 per line (d7110607)
NMOS_RX = ("d7110607", NMOS[1], NMOS[2])
LOCK["bd_nmos"] = NMOS_RX
LABEL_LAYERS = {(34, 10): (34, 0), (36, 10): (36, 0), (42, 10): (42, 0)}


def path(cell, kind="gds"):
    return os.path.join(CACHE, f"{cell}.{kind if kind in ('gds', 'mspice') else 'net'}")


def fetch(cells=None):
    os.makedirs(CACHE, exist_ok=True)
    prov = {}
    for cell in cells or LOCK:
        commit, gpath, npath = LOCK[cell]
        for kind, p in (("gds", gpath), ("net", npath)):
            if commit is None:                       # WORKTREE: the file as it is in the working tree
                data = open(os.path.join(ROOT, p.format(c=cell)), "rb").read()
            else:
                data = subprocess.run(["git", "-C", ROOT, "show", f"{commit}:{p.format(c=cell)}"], capture_output=True,
                                      check=True).stdout
            if p.endswith(".gz"):
                import gzip
                data = gzip.decompress(data)
            with open(path(cell, kind), "wb") as f:
                f.write(data)
        prov[cell] = {"commit": commit, "gds": gpath.format(c=cell), "netlist": npath.format(c=cell)}
        if LOCK[cell] is GLUE:          # the glue cells' netgen (Magic dialect) netlist as well
            mp = MAGIC["glue"].format(c=cell)
            data = subprocess.run(["git", "-C", ROOT, "show", f"{commit}:{mp}"], capture_output=True, check=True).stdout
            with open(path(cell, "mspice"), "wb") as f:
                f.write(data)
            prov[cell]["netgen"] = mp
    pf = os.path.join(CACHE, "provenance.json")
    if cells and os.path.exists(pf):         # a partial fetch updates the record, it does not replace it
        prov = dict(json.load(open(pf)), **prov)
    with open(pf, "w") as f:
        json.dump(prov, f, indent=1)
    # the check library (l1_checks, render) the blocks' checks use: relayout_prims.py's pinned generator sources
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import relayout_prims
    relayout_prims.fetch()
    print(f"fetched {len(prov)} primitives into {CACHE} (and the check library)")


def pins(cell):
    """Outline (PR boundary 0/0, else bounding box) and the top cell's labelled pins: [(net, layer, x, y, bbox)]."""
    import klayout.db as db
    ly = db.Layout()
    ly.read(path(cell))
    top = ly.top_cell()
    bnd = db.Region(top.begin_shapes_rec(ly.layer(0, 0))).bbox()
    bnd = (top.bbox() if bnd.empty() else bnd).to_dtype(ly.dbu)
    out = []
    for (ll, ld), (dl, dd) in LABEL_LAYERS.items():
        li = ly.find_layer(ll, ld)
        if li is None:
            continue
        draw = db.Region(top.begin_shapes_rec(ly.layer(dl, dd))).merged()
        for sh in top.shapes(li).each():
            if not sh.is_text():
                continue
            t = sh.text
            p = db.Point(t.x, t.y)
            hit = [poly for poly in draw.each() if poly.inside(p) or poly.bbox().contains(p)]
            out.append((t.string, (dl, dd), t.x * ly.dbu, t.y * ly.dbu, hit[0].bbox().to_dtype(ly.dbu) if hit else None))
    return bnd, out


def subckt_ports(cell):
    for line in open(path(cell, "net")):
        t = line.split()
        if t and t[0].lower() == ".subckt" and t[1] == cell:
            return [x for x in t[2:] if "=" not in x]
    return []


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "pins"
    if cmd == "fetch":
        fetch(sys.argv[2:] or None)
    else:
        for cell in sys.argv[2:] or LOCK:
            bnd, ps = pins(cell)
            print(f"## {cell}: {bnd.width():.2f} x {bnd.height():.2f} ports {subckt_ports(cell)}")
            for n, lay, x, y, bb in sorted(ps, key=lambda q: (q[0], q[2])):
                print(f"   {n:10s} {lay[0]}/{lay[1]} ({x:7.2f},{y:6.2f}) {bb}")
