#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Floorplan of the output pad split, option (c) G+AB + XPS (working assumption, coordinator 3 Dec 13:15;
docs/migration/l2-output-pad/PARTITION_75UM.md). PLAN ONLY: placement, no routing, no final layout before
g2-output-pad's sheets are accepted.

  pad part  gf180mcu_IOPadDiff2Single on the standard 75 x 350 um gutted pad gf180_cm_io__asig_out: the pad-part cells
            in the free zone D0-D3 (macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md), the seven core-edge pins at pad
            x 26..56 (Metal2, 0.38 um, y 348.4..350), the routing lanes
  slot part d2s_slot in the box 155 x 135 um at slot (4.2, 2) (l2-slot): the slot-part cells, the seven west pins at
            slot y = 162.355 - pad x, the frame's Metal3 strip keep-out (no Metal3 / Via2 at slot x 0..4.52,
            y 102.4..147.3)

Cells: the accepted cells of the 155 um layout where the split keeps them whole; the divided ones from
scripts/l2_output_pad/plan_split_cells.py (macros/gf180mcu_IOPadDiff2Single/layout/plan/prims/).
Checks: every cell inside its zone / box, pairwise gaps >= GAP, Metal1 / Metal2 of the placed cells against the pad's
own Metal1 / Metal2 (spacing, nets not known: any closeness is reported), Metal3 / Via2 in the keep-out.

    export PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    python3 scripts/l2_output_pad/plan_split.py  ->  macros/gf180mcu_IOPadDiff2Single/layout/plan/*.gds, render/plan_*.png,
                                                     stdout (docs/migration/l2-output-pad/FLOORPLAN_SPLIT.md tables)
"""
import itertools
import os
import subprocess
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
MAC = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single")
PLAN = os.path.join(MAC, "layout", "plan")
PRIMS = os.path.join(MAC, "layout", "klayout", "prims")
PPRIMS = os.path.join(PLAN, "prims")
PAD_GDS = os.path.join(R, "macros", "gf180_cm_io", "layout", "gf180_cm_io__asig_out.gds.gz")
PAD_CELL = "gf180_cm_io__asig_out"

CELLS = {c: os.path.join(PRIMS, c + ".gds") for c in (
    "d2s_cma", "d2s_cmb", "d2s_rsa", "d2s_rsb", "d2s_dio", "d2s_units4", "d2s_ncasc2", "d2s_ptails2", "d2s_edc",
    "d2s_edn3", "d2s_edp", "d2s_lsn", "d2s_lsp2")}
CELLS.update({
    "deg_r4_ab": os.path.join(R, "macros/passives/layout/gds/deg_r4_ab.gds"),
    "nsink_d2s_pad": os.path.join(R, "macros/nmos_primitives/layout/gds/nsink_d2s_pad.gds"),
    "nmirror_tree_pad": os.path.join(R, "macros/nmos_primitives/layout/gds/nmirror_tree_pad.gds"),
    "pmos_d2s_bias_tails": os.path.join(R, "macros/l1_pmos_primitives/layout/pmos_d2s_bias_tails.gds"),
    "pmos_d2s_loads": os.path.join(R, "macros/l1_pmos_primitives/layout/pmos_d2s_loads.gds"),
    "pmos_d2s_load_cascodes": os.path.join(R, "macros/l1_pmos_primitives/layout/pmos_d2s_load_cascodes.gds"),
    "std_inv_2": os.path.join(R, "macros/glue/std_inv_2/layout/std_inv_2.gds"),
})
CELLS.update({c: os.path.join(PPRIMS, c + ".gds") for c in (
    "d2s_pab_pad", "d2s_nab_pad", "d2s_psw_pad", "d2s_nsw_pad", "d2s_npdh30", "d2s_pab_slot", "d2s_nab_slot",
    "d2s_pbpc", "d2s_nmisc4")})

GAP = 1.0           # um between cell outlines (each cell carries its own ring)
# pairs closer than GAP exactly as in the DRC-clean 155 um layout (cfefa3e2, same pad base coordinates)
PROVEN = {frozenset(("Xcma", "Xrsa")), frozenset(("Xrsb", "Xcmb")), frozenset(("Xunits", "Xdeg"))}
M1, V1, M2, V2, M3 = (34, 0), (35, 0), (36, 0), (38, 0), (42, 0)
SPACE = {M1: 0.23, M2: 0.28}

# ---- pad part (pad coordinates; lower left of the outline after rotation) ----
ZONES = {"D0": (2.5, 209.75, 72.5, 264.25), "D1": (2.5, 311.75, 72.5, 346.75),
         "D2": (2.5, 264.5, 20.25, 311.75), "D3": (54.75, 264.5, 72.5, 311.75)}
PAD_PLACE = [
    # (instance, cell, x, y, rot, why)
    ("Xnab", "d2s_nab_pad", 2.6, 211.0, 0, "NCA ABN RN2: over the nrep stubs ng2 / ng3 (dabn) and ng0 / ng1 (b)"),
    ("Xpsw", "d2s_psw_pad", 19.6, 211.0, 0, "XSA XSABP XPIP XPS: XPS between a and the OP gates ag, beside the PMOS stubs"),
    ("Xpab", "d2s_pab_pad", 46.0, 211.0, 0, "ABP RP2: right of the PAD strap, ABP between ag and b"),
    ("Xnsw", "d2s_nsw_pad", 60.0, 211.0, 0, "XSB XSABN XPIN: over the ON stubs ng4..ng7 (b)"),
    ("Xdio", "d2s_dio", 31.6, 228.0, 90, "as in the 155 um layout"),
    ("Xcma", "d2s_cma", 2.6, 237.8, 0, "as in the 155 um layout"),
    ("Xrsa", "d2s_rsa", 29.65, 250.0, 0, "as in the 155 um layout"),
    ("Xrsb", "d2s_rsb", 39.0, 250.0, 0, "as in the 155 um layout"),
    ("Xcmb", "d2s_cmb", 46.2, 237.8, 0, "as in the 155 um layout (right edge 72.64: 0.14 um into D0's 2 um margin to the side tap ring; DRC to confirm)"),
    ("Xpdh", "d2s_npdh30", 3.0, 271.0, 90, "XPDH1 / XPDH2 (L 30) in D2, beside the left lane"),
]
PAD_PINS = [("en_hvd", 26), ("vfb", 31), ("vabp", 36), ("a", 41), ("vcn2", 46), ("b", 51), ("vabn", 56)]
LANES = [  # (name, x0, y0, x1, y1, use)
    ("band", 0.5, 333.3, 74.5, 348.4, "Metal1 jogs from the pins to the lanes (Metal2 free over the whole width)"),
    ("left", 12.5, 264.5, 19.25, 333.3, "Metal2 down to D0: en_hvd, a, vcn2 (x 2.25..12.2 is Xpdh)"),
    ("right", 52.5, 264.25, 74.25, 333.3, "Metal2 down to D0: vabp, b, vabn"),
    ("vfb", 30.8, 309.7, 31.2, 350.0, "vfb straight down onto the ana stub (Metal2 free x 19.25..45.25, y 312..350)"),
]

# ---- slot part (box coordinates; box lower left = slot (4.2, 2)) ----
BOX = (155.0, 135.0)
BOX_ORG = (4.2, 2.0)
KEEPOUT = (0.0 - BOX_ORG[0], 102.4 - BOX_ORG[1], 4.52 - BOX_ORG[0], 147.3 - BOX_ORG[1])   # frame Metal3 strip + space
UNITS_XY = (52.5, 5.0)
UNITS_CH = (-3.1, -27.0, 28.48, 27.0)     # the resistor channel in d2s_units4 cell coordinates (as build_wide.py)
SLOT_PLACE = [
    # column W (x 5.5 .. 50.8): the drivers of the crossing nets next to the west pins, bias legs, en_delay
    ("Xlcasc", "pmos_d2s_load_cascodes", 6.0, 113.5, 0, "PCR drives a (pin y 119.4)"),
    ("Xpabs", "d2s_pab_slot", 27.5, 113.5, 0, "FPL (l1 / l2) next to PCL"),
    ("Xbpc", "d2s_pbpc", 27.5, 127.5, 0, "BPC (vbpc) next to the cascodes"),
    ("Xedp", "d2s_edp", 37.5, 112.0, 0, "XD3 drives en_hvd (pin y 134.4)"),
    ("Xloads", "pmos_d2s_loads", 6.0, 83.0, 0, "PL PR under their cascodes"),
    ("Xedn", "d2s_edn3", 41.3, 96.0, 0, "en_delay NMOS"),
    ("Xpt2", "d2s_ptails2", 6.0, 52.0, 0, "PABN / PCN2 drive vabn / vcn2 (pins y 104.4 / 114.4)"),
    ("Xnabs", "d2s_nab_slot", 32.0, 56.0, 0, "NCL FNL (l1 / l2 / ndl)"),
    ("Xptails", "pmos_d2s_bias_tails", 6.0, 20.0, 0, "BP PBN PBNC"),
    ("Xedc", "d2s_edc", 34.0, 25.0, 0, "en_delay gate capacitor"),
    # column M: the front end with its degeneration resistors in the units' channel (as in the 155 um layout)
    ("Xunits", "d2s_units4", UNITS_XY[0], UNITS_XY[1], 0, "A B C1 C2 (vinp vinn vref from the north edge, vfb from the west)"),
    ("Xdeg", "deg_r4_ab", "units_ch", None, 0, "in the units' channel, as in the 155 um layout"),
    # column E (x 91.5 .. 154.5): fold cascodes and sinks, bias tree, level shifter
    ("Xnmisc", "d2s_nmisc4", 91.5, 1.5, 0, "TGN TDN TDI IEN BNC DC1-3 PDE1-2 (DC3 on vcn2)"),
    ("Xtree", "nmirror_tree_pad", 91.5, 30.5, 0, "NI NBP NABP NBPC BN (NABP drives vabp)"),
    ("Xsink", "nsink_d2s_pad", 91.5, 63.5, 0, "SX SY (x / y)"),
    ("Xncasc", "d2s_ncasc2", 91.5, 94.5, 0, "CX CY (x / y, l1, b)"),
    ("Xinv1", "std_inv_2", 124.5, 101.5, 0, "en_3v3 -> ls_inn (slot vdd_3v3), en_3v3 from the north edge"),
    ("Xinv2", "std_inv_2", 130.5, 101.5, 0, "ls_inn -> ls_inp"),
    ("Xlsn", "d2s_lsn", 124.5, 110.0, 0, "level shifter NMOS"),
    ("Xlsp", "d2s_lsp2", 139.5, 108.5, 0, "level shifter PMOS + XIEP"),
]
SLOT_PINS = [(n, 162.355 - x - BOX_ORG[1]) for n, x in PAD_PINS]          # box y of the west pins
# north / east ports as l2-slot asked (coordinator 13:22, claude/l2-slot b4e1a753 p3d2s.py): (net, edge, centre, width)
#   vdd / vss on the north edge at slot x about 140..158 (east of l2s_pd and its Metal4 drop), vdd3 on the east edge
#   near slot y 10 (the vdd_3v3 Metal5 trunk y 9..17 from x 160), the slot nets on the north / east edges, iref toward
#   bias_dist_pd (slot x 179.2, y 101.5..134.6); no Metal4 / Metal5 in the cell
EDGE_PINS = [
    ("vinp", "north", 62.0, 0.38), ("vinn", "north", 68.0, 0.38), ("vref", "north", 74.0, 0.38),   # above the units
    ("en_3v3", "north", 126.6, 0.38), ("en_3v3_b", "north", 131.0, 0.38),                          # above the shifter
    ("vdd", "north", 139.5, 6.0), ("vss", "north", 148.5, 6.0),                                     # slot x 140.7..156.7
    ("iref", "east", 112.0, 0.38),                                                                  # slot y 114
    ("vdd3", "east", 8.0, 2.0),                                                                     # slot y 10
]


def load(ly, name):
    src = db.Layout()
    src.read(CELLS[name])
    sc = src.cell(name) or src.top_cell()
    c = ly.create_cell(name)
    c.copy_tree(sc)
    return c


def place(ly, top, plan, cells):
    out = []
    for inst, cname, x, y, rot, why in plan:
        if cname not in cells:
            cells[cname] = load(ly, cname)
        c = cells[cname]
        if x == "units_ch":       # centred in the channel of d2s_units4 (build_wide.py DEG_X / DEG_Y)
            ub = cells["d2s_units4"].dbbox()
            x = UNITS_XY[0] + (UNITS_CH[0] - ub.left) + (UNITS_CH[2] - UNITS_CH[0] - c.dbbox().width()) / 2
            y = UNITS_XY[1] + (UNITS_CH[1] - ub.bottom) + (UNITS_CH[3] - UNITS_CH[1] - c.dbbox().height()) / 2
        bb = db.DCplxTrans(1.0, rot, False, 0, 0) * c.dbbox()
        t = db.DCplxTrans(1.0, rot, False, x - bb.left, y - bb.bottom)
        top.insert(db.DCellInstArray(c.cell_index(), t))
        out.append((inst, cname, t * c.dbbox(), why))
    return out


def overlaps(placed, gap):
    bad = []
    for (a, _, ba, _), (b, _, bb, _) in itertools.combinations(placed, 2):
        if frozenset((a, b)) in PROVEN:
            continue
        if ba.enlarged(gap / 2, gap / 2).overlaps(bb.enlarged(gap / 2, gap / 2)):
            bad.append(f"{a} / {b}")
    return bad


def metal_clash(ly, top, pad_cell, placed_cells):
    """Metal1 / Metal2 of the placed cells closer than the spacing rule to the pad's own Metal1 / Metal2"""
    res = {}
    for lay, sp in SPACE.items():
        li = ly.layer(*lay)
        padr = db.Region(pad_cell.begin_shapes_rec(li)).merged()
        own = db.Region()
        for inst in top.each_inst():
            if inst.cell.name == pad_cell.name:
                continue
            it = ly.begin_shapes(inst.cell, li)
            while not it.at_end():
                own.insert(it.shape().polygon.transformed(inst.cplx_trans * it.trans()))
                it.next()
        hit = own.merged().sized(int(round(sp / ly.dbu))) & padr
        res[lay] = [b.to_dtype(ly.dbu) for b in hit.merged().each()] if not hit.is_empty() else []
    return res


def pad_plan():
    ly = db.Layout()
    ly.dbu = 0.001
    ly.read(PAD_GDS)
    pad = ly.cell(PAD_CELL)
    top = ly.create_cell("gf180mcu_IOPadDiff2Single_plan")
    top.insert(db.CellInstArray(pad.cell_index(), db.Trans()))
    cells = {}
    placed = place(ly, top, PAD_PLACE, cells)
    m2, lbl = ly.layer(36, 0), ly.layer(36, 10)
    for n, x in PAD_PINS:
        top.shapes(m2).insert(db.DBox(x - 0.19, 348.4, x + 0.19, 350.0))
        top.shapes(lbl).insert(db.DText(n, db.DTrans(x, 349.6)))
    note = ly.layer(255, 0)
    for n, x0, y0, x1, y1, _ in LANES:
        top.shapes(note).insert(db.DBox(x0, y0, x1, y1))
        top.shapes(note).insert(db.DText("lane " + n, db.DTrans(x0 + 0.2, y0 + 0.2)))
    zone_bad = []
    for inst, cname, bb, _ in placed:
        if not any(bb.left >= z[0] - 1e-6 and bb.bottom >= z[1] - 1e-6 and bb.right <= z[2] + 0.15
                   and bb.top <= z[3] + 1e-6 for z in ZONES.values()):
            zone_bad.append(f"{inst} {bb}")
    clash = metal_clash(ly, top, pad, cells)
    path = os.path.join(PLAN, "gf180mcu_IOPadDiff2Single_plan.gds.gz")
    ly.write(path)
    return placed, overlaps(placed, GAP), zone_bad, clash, path


def slot_plan():
    ly = db.Layout()
    ly.dbu = 0.001
    top = ly.create_cell("d2s_slot")             # the cell name slot_16 places (p3d2s.py checks it)
    cells = {}
    placed = place(ly, top, SLOT_PLACE, cells)
    top.shapes(ly.layer(0, 0)).insert(db.DBox(0, 0, *BOX))                 # outline (PR boundary layer)
    # (no annotation shapes in d2s_slot: l2-slot's p3d2s.py wants nothing outside the outline and compares cells with
    # slot_16's; the keep-out is checked below and described in FLOORPLAN_SPLIT.md)
    m2, lbl = ly.layer(36, 0), ly.layer(36, 10)
    for n, y in SLOT_PINS:
        top.shapes(m2).insert(db.DBox(0, y - 0.19, 1.2, y + 0.19))
        top.shapes(lbl).insert(db.DText(n, db.DTrans(0.2, y)))
    for n, edge, c, w in EDGE_PINS:
        if edge == "north":
            top.shapes(m2).insert(db.DBox(c - w / 2, BOX[1] - 1.2, c + w / 2, BOX[1]))
            top.shapes(lbl).insert(db.DText(n, db.DTrans(c, BOX[1] - 0.2)))
        else:
            top.shapes(m2).insert(db.DBox(BOX[0] - 1.2, c - w / 2, BOX[0], c + w / 2))
            top.shapes(lbl).insert(db.DText(n, db.DTrans(BOX[0] - 0.2, c)))
    box_bad = [f"{i} {bb}" for i, _, bb, _ in placed
               if bb.left < 0.5 or bb.bottom < 0.5 or bb.right > BOX[0] - 0.5 or bb.top > BOX[1] - 0.5]
    ko = db.DBox(*KEEPOUT).enlarged(0.3, 0.3)
    ko_bad = []
    for lay in (M3, V2):
        li = ly.layer(*lay)
        r = db.Region(top.begin_shapes_rec(li)) & db.Region(ko.to_itype(ly.dbu))
        if not r.is_empty():
            ko_bad.append(f"{lay}: {r.count()}")
    area = sum(bb.width() * bb.height() for i, _, bb, _ in placed if i != "Xdeg")    # deg lies inside the units' outline
    path = os.path.join(PLAN, "d2s_slot_plan.gds.gz")
    ly.write(path)
    return placed, overlaps(placed, GAP), box_bad, ko_bad, area, path


def render(gds, png, box, width):
    env = dict(os.environ, PDKPATH=os.environ.get("PDKPATH", "/foss/pdks/gf180mcuD"))
    subprocess.run([sys.executable, os.path.join(HERE, "render_zone.py"), gds, png, *map(str, box), str(width),
                    "22/0,21/0,30/0,34/0,36/0,31/0,32/0,0/0,255/0"], check=True, env=env, capture_output=True)


def main():
    os.makedirs(PLAN, exist_ok=True)
    rend = os.path.join(MAC, "render")
    placed, ov, zb, clash, gds = pad_plan()
    print("## Pad part (pad coordinates, um)\n")
    print("| instance | cell | x0 .. x1 | y0 .. y1 | size | why here |\n| --- | --- | --- | --- | --- | --- |")
    for inst, c, bb, why in placed:
        print(f"| {inst} | `{c}` | {bb.left:.2f} .. {bb.right:.2f} | {bb.bottom:.2f} .. {bb.top:.2f} | "
              f"{bb.width():.2f} x {bb.height():.2f} | {why} |")
    print(f"\ncells {sum(bb.width() * bb.height() for _, _, bb, _ in placed):.0f} um2; overlaps (gap {GAP} um): "
          f"{ov or 'none'}; outside D0-D3: {zb or 'none'}")
    for lay, hits in clash.items():
        print(f"- {lay} closer than {SPACE[lay]} um to the pad's own {lay}: "
              f"{'none' if not hits else '; '.join(str(h) for h in hits[:8]) + (' ...' if len(hits) > 8 else '')}")
    render(gds, os.path.join(rend, "plan_pad_part.png"), (0, 200, 75, 350), 900)
    placed, ov, bb_bad, ko_bad, area, gds = slot_plan()
    print("\n## d2s_slot (box coordinates, um; slot = box + (4.2, 2))\n")
    print("| instance | cell | x0 .. x1 | y0 .. y1 | size | why here |\n| --- | --- | --- | --- | --- | --- |")
    for inst, c, bb, why in placed:
        print(f"| {inst} | `{c}` | {bb.left:.2f} .. {bb.right:.2f} | {bb.bottom:.2f} .. {bb.top:.2f} | "
              f"{bb.width():.2f} x {bb.height():.2f} | {why} |")
    print(f"\nbox {BOX[0]} x {BOX[1]} = {BOX[0] * BOX[1]:.0f} um2; cell outlines {area:.0f} um2 = "
          f"{100 * area / (BOX[0] * BOX[1]):.1f} %; overlaps (gap {GAP} um): {ov or 'none'}; outside the box: "
          f"{bb_bad or 'none'}; Metal3 / Via2 in the frame-strip keep-out: {ko_bad or 'none'}")
    print("west pins (box y): " + ", ".join(f"{n} {y:.3f}" for n, y in SLOT_PINS))
    print("north / east ports (box): " + ", ".join(f"{n} {e} {c:g} (w {w:g})" for n, e, c, w in EDGE_PINS))
    render(gds, os.path.join(rend, "plan_d2s_slot.png"), (-2, -2, BOX[0] + 2, BOX[1] + 2), 1400)


if __name__ == "__main__":
    main()
