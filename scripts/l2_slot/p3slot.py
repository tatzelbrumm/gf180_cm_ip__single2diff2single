#!/usr/bin/env python3
"""slot_16 floorplan, phase 3 (session l2-slot): the instances of g2-slot's slot_16 sheet (fd5d2c48) as the checked
phase 3 blocks, the slot-level devices, and the room reserved for s2d_slot (built by l2-input-pad), in the slot frame
of tatzelbrumm/gf180_cm_slot16 @ 0033b25 (1274.27 x 412.71 um, path in slot_frame.py; its wrapper pins kept except the input pad's old
ones, which become Metal2 stubs over the pad's core-edge pins; the art cells left out: owner, 2026-12-03, "ignore the art and its
shield for now. I'll add them back in the end if there is space").

Placement only (routing is the next step): writes macros/slot_16/layout/plan/slot_16_plan.gds, a render and the free
area (docs/migration/l2-slot/SLOT_PLAN.md).

Signal flow, west to east: the two pads' pins on the west edge (output pad s16_an_1 at y 117..142, input pad s16_an_0
at y 251..336); s2d_slot directly behind the input pad; s16_ctrl between the pads (its switch matrix next to the pad
nets); pad_ref_rb east of s16_ctrl (vcm_rb / vref_rb to the switches T9 / T10); bias_dist_pd below pad_ref_rb (iout0 /
ivcm up to it, iout1 / iout2 west to the pads); oa_core_pd and bg_core_pd (mirrored, ports up) below bias_dist_pd,
facing it across one channel. The harness pins (digital, analog_bus, supplies) are on the east edge: the digital
inputs, bus nets and supplies run west in one bundle (channel between bias_dist_pd and pad_ref_rb, then east);
the bus resistors and the dig_out pull-downs sit at the east edge next to their pins.

    python3 scripts/l2_slot/p3slot.py plan
"""
import json
import os
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3block as PB  # noqa: E402
import slot_frame as F  # noqa: E402

ROOT = PB.ROOT
W, H = 1274.27, 412.71
OUT = os.path.join(ROOT, "macros", "slot_16", "layout", "plan")
DOC = os.path.join(ROOT, "docs", "migration", "l2-slot")
OLD = os.path.join(ROOT, "macros", "s16_core", "layout", "klayout", "prims")   # l2s_pd / l2s_do / l2s_rbus @ b7ad4fa8

# phase 3's s2d_slot / d2s_slot boxes (112 x 133 at (4.2, 225.4); 155 x 135 at (4.2, 2)): retired by task R, see below.
PAD1_Y = [136.355, 131.355, 126.355, 121.355, 116.355, 111.355, 106.355]     # top to bottom
# the crossing nets in that order (top to bottom). The owner chose cut G7 at 13:42 UTC (migration 98b32e74) and
# reversed it to option (c) at about 14:10 UTC: the harness RTL turns slot 16's supplies off after every reset and
# whenever another slot is selected, so G7's supply rule cannot be met (coordinator 14:12)
PAD1_NETS = {"c": ["en_hvd", "vfb", "vabp", "a", "vcn2", "b", "vabn"],
             "G7": ["en_hvd", "en_bd", "vfb", "dabp", "a", "dabn", "b"]}            # G7: chosen 13:42, reversed
PAD1_CUT = "c"
CUT_NAME = {"c": "option (c)", "G7": "cut G7"}
# ---- task R (8 Dec): the pads re-joined; their slot parts become 75 um-wide strips at x = 0 in the pads' bands -------
# (docs/migration/l2-slot/FLOORPLAN_R.md, plan_r.py). Strip lengths from the pad sessions (drafts; env overrides).
import plan_r as PR  # noqa: E402
STRIP_L = {"in": float(os.environ.get("STRIP_L_IN", PR.STRIP_L["in"])),
           "out": float(os.environ.get("STRIP_L_OUT", PR.STRIP_L["out"]))}
BANDS = PR.BANDS
S2D = (0.0, BANDS["in"][0], STRIP_L["in"], BANDS["in"][1])          # the input strip (s2d_slot), slot frame
D2S = (0.0, BANDS["out"][0], STRIP_L["out"], BANDS["out"][1])       # the output strip (d2s_slot)
# the strips' slot-side signal pins at their east end (x = L): slot net -> strip y (band south edge = 0); Metal2 0.38.
# Input: as l2-input-pad proposed (cf699c96), agreed 8 Dec 17:30. Output: l2-output-pad's final numbers (8 Dec 17:33).
STRIP_PINS = {"in": {"s16_an_0_outp": 58.0, "s16_an_0_outn": 54.0, "vcm": 46.0, "vref": 42.0, "s2d_iref": 30.0,
                     "en_3v3": 22.0, "en_3v3_b": 18.0},
              "out": {"d2s_vinp": 18.25, "d2s_vinn": 23.75, "vcm": 29.25, "d2s_iref": 34.75, "en_3v3": 40.25,
                      "en_3v3_b": 45.75}}       # l2-output-pad, final (8 Dec 17:33)
STRIP_PORT = {"in": {"s16_an_0_outp": "outp", "s16_an_0_outn": "outn", "vcm": "vcm", "vref": "vref",
                     "s2d_iref": "iref", "en_3v3": "en_3v3", "en_3v3_b": "en_3v3_b"},
              "out": {"d2s_vinp": "vinp", "d2s_vinn": "vinn", "vcm": "vref", "d2s_iref": "iref", "en_3v3": "en_3v3",
                      "en_3v3_b": "en_3v3_b"}}
# supply landings at x = L (strip y ranges; Metal2 + Metal3): the via stacks of plan_r.stacks() meet them
STRIP_SUPPLY = {"in": {"vdd_5v0": (67.3, 74.7), "vss_5v0": (0.3, 7.7)},
                "out": {"vss_5v0": (0.3, 7.7), "vdd_3v3": (10.3, 13.0), "vdd_5v0": (67.3, 74.7)}}
STUB = 2.1          # slot-side Metal2 stub x L .. L + 2.1 over each signal pin (the router's terminal)
# (instance, cell, x, y, orient): lower left of the outline after orient, slot frame; on the 0.7 um grid
PLACE = [
    # slot pass of 13 Dec (owner's go 03:10 UTC; coordinator): the checked blocks of migration dc058d3c. XC keeps the
    # decoder's place (l1-logic-macros' s16_sm_decoder replaces s16_ctrl when checked); oa_core_pd and bias_dist_pd
    # placed apart (the stretto oa_core_pd's mirror rows sit 12.29 um below bias_dist_pd's and its width is off the
    # 0.7 um grid, so the P1 abutment would put bias_dist_pd off the routing grid; each block is checked alone)
    ("XC", "s16_ctrl", 16.8, 16.8, "MY"),           # R1, below the output band; MY: the pad nets on its east edge
    ("XPD", "l2s_pd", 142.1, 63.0, None),           # XPDV / XPDR next to s16_ctrl's vcm / vref (its east edge, 138.6)
    ("XBG", "bg_core_pd", 252.7, 21.0, None),       # R0 per the sheet (was MX): ports on its south edge
    ("XOA", "oa_core_pd", 104.3, 168.0, None),      # R3
    ("XD", "bias_dist_pd", 165.9, 195.3, None),     # R3, 4.68 um east of oa_core_pd (old sheet)
    ("XR", "pad_ref_rb", 8.4, 338.8, None),         # R5, above the input band, ports bottom
    ("XCBR", "bypass_cap_1296", 84.0, 338.8, None),  # R5: vref_rb's bypass cap (macros/bypass_cap), plates north
    ("XCBM", "bypass_cap_576", 128.1, 338.8, None),  # R5: vcm_rb's bypass cap
    ("XDO", "l2s_do", 1225.0, 120.0, None),         # XDO0..11: dig_out0..11 held low, next to their pins
    ("XRB", "l2s_rbus", 1199.6, 192.0, "R270"),     # RB0..3 next to the analog_bus pins
    # switch-matrix mode (owner 13 Dec, option B): l1-logic-macros' s16_switch_matrix in the former art reserve (box
    # agreed with the coordinator: lower left fixed, east edge x <= 1180, top y <= 372); it replaces XC, XDO and XRB,
    # which p3slotroute places only while the sheet has them; XSM only when the sheet has an s16_switch_matrix
    ("XSM", "s16_switch_matrix", 384.3, 21.0, None),
    # with it (g2-slot 899dbfd8): the pads' en_3v3_b inverters XIS / XID (std_inv_2, 3.3 V) between bg_core_pd and the
    # block, and the three bias receivers (s16_bias_rx, inside the matrix on the sheet, beside it in the layout) east
    # of the block, above the harness pins' fan-in, their ports facing down
    ("XIS", "std_inv_2", 364.0, 66.5, None),
    ("XID", "std_inv_2", 371.0, 66.5, None),
    ("XRX0", "s16_bias_rx", 602.0, 245.0, None),
    ("XRX1", "s16_bias_rx", 651.0, 245.0, None),
    ("XRXE", "s16_bias_rx", 700.0, 245.0, None),
]
# g2-slot 169c15ca (bias_dist_pd redesigned, 199.5 x 98): above the switch matrix (top y 231.14), ports facing it
PLACE_SM = {"XD": (392.0, 245.0)}
# owner 13 Dec 06:15 ("why is it so HORRIBLY far away from the bias distribution block?"): the bias cluster above the
# switch matrix: oa_core_pd and bg_core_pd at its west end, bias_dist_pd (receivers absorbed) east of them, its mirror
# arrays' gate pins facing the cores (sketch docs/migration/l2-slot/render/bias_cluster_plan.png)
PLACE_SM.update({"XOA": (392.0, 248.5), "XBG": (392.0, 300.3), "XD": (506.8, 248.5)})
# floorplan v2 (owner 13 Dec 07:00 GO on sketch 27b4cefa, docs/migration/l2-slot/render/slot_plan_v2.png: "the bias
# blocks could move further west, as can bias_dist_pd"): oa_core_pd (R270: its west-edge pins face north) and
# bg_core_pd in the gap between the two pad strips, with the two bypass caps east of them (vcm_rb / vref_rb near the
# input strip's vcm / vref pins); bias_dist_pd east of the input strip (17 um channel for the strip's pins), ports
# facing down to the cores and the matrix; the inverters XIS / XID east of the output strip; the matrix 26.6 um east
# of bias_dist_pd (analog band S drops into that gap). Values (x, y[, orientation]), all on the 0.7 um grid
PLACE_SM = {"XOA": (4.2, 168.0, "R270"), "XBG": (55.3, 175.0), "XCBR": (167.3, 172.2), "XCBM": (211.4, 172.2),
            "XD": (140.0, 250.6), "XIS": (249.9, 39.9), "XID": (256.9, 39.9), "XSM": (379.4, 21.0)}
# band S (13 Dec 09:38): the matrix 7 um further east (x 379.4), so the routes crossing the band on Metal1 have 12.4 um
# between the band (east edge 366.95) and the matrix's west-edge pins to climb back to Metal2 / Metal3
CAP_CELL = {"XCBR": "bypass_cap_1296", "XCBM": "bypass_cap_576"}   # the sheet's bypass_cap area=1296 / 576
HALO = 5.0      # routing room counted around every block for the free area
# the input pad's core-edge pins (Metal2, 0.38 um, reaching the pad's core edge; l2-input-pad 09789c70), slot y =
# 332.355 - pad x; slot_16 connects by overlapping them with its own Metal2 at the slot's west edge (h-harness run 8:
# the frame does not strap custom pad pins)
PAD0 = {"s16_an_0_outn": 312.355, "s16_an_0_outp": 307.355, "s16_an_0_vref": 302.355, "s16_an_0_vbp": 295.385,
        "s16_an_0_vcm": 292.555, "s16_an_0_x": 287.355, "s16_an_0_y": 282.355}


def pad_stubs(ly, top):
    """drop the wrapper's old s16_an_0 / s16_an_1 pins (dummy positions, old names, Metal3 under the harness strips);
    draw slot_16's Metal2 stubs over the input pad's core-edge pins: x 0 .. 4.2 (to s2d_slot's west edge), vref
    0 .. 2.8 (it turns into the lane); and over the output pad's (to d2s_slot's west edge; PAD1_CUT's names)"""
    m3, lab3 = ly.layer(42, 0), ly.layer(42, 10)
    m2, lab2 = ly.layer(36, 0), ly.layer(36, 10)
    for sh in list(top.shapes(lab3).each()):
        if sh.text_string.startswith(("s16_an_0_", "s16_an_1_")):
            y = sh.text.y
            for b in list(top.shapes(m3).each()):
                bb = b.bbox()
                if bb.left == 0 and bb.bottom <= y <= bb.top:
                    top.shapes(m3).erase(b)
            top.shapes(lab3).erase(sh)
    for n, y in PAD0.items():
        x1 = 2.8 if n.endswith("vref") else S2D[0]
        top.shapes(m2).insert(db.Box(0, int(round((y - 0.19) * 1000)), int(x1 * 1000), int(round((y + 0.19) * 1000))))
        top.shapes(lab2).insert(db.Text(n, db.Trans(120, int(round(y * 1000)))))
    for n, y in zip(PAD1_NETS[PAD1_CUT], PAD1_Y):
        top.shapes(m2).insert(db.Box(0, int(round((y - 0.19) * 1000)), int(D2S[0] * 1000), int(round((y + 0.19) * 1000))))
        top.shapes(lab2).insert(db.Text("s16_an_1_" + n, db.Trans(120, int(round(y * 1000)))))


CAP_DIR = os.path.join(ROOT, "macros", "bypass_cap", "layout")      # bypass_cap.py's cells


def gds_of(cell):
    if cell in PB.BLOCKS:
        return PB.block_gds(cell)
    if cell.startswith("bypass_cap_"):
        return os.path.join(CAP_DIR, cell + ".gds")
    return os.path.join(OLD, cell + ".gds")


def outline(c):
    pr = db.Region(c.begin_shapes_rec(c.layout().layer(0, 0))).bbox()
    return c.bbox() if pr.empty() else pr


ORIENT = {None: (0, False), "R0": (0, False), "MX": (0, True), "MY": (2, True), "R180": (2, False), "R270": (3, False)}


def plan():
    ly = db.Layout()
    ly.dbu = 0.001
    base = db.Layout()
    base.read(F.SLOT16)
    top = ly.create_cell("slot_16")
    bt = base.top_cell()
    for li in base.layer_indexes():          # the wrapper's own shapes (pins, PR boundary), not the art instances
        info = base.get_info(li)
        top.shapes(ly.layer(info)).insert(bt.shapes(li))
    pad_stubs(ly, top)
    boxes = {}
    cells = {}
    for name, cell, x, y, orient in PLACE:
        if cell not in cells:
            src = db.Layout()
            src.read(gds_of(cell))
            nc = ly.create_cell(cell)
            nc.copy_tree(src.cell(cell) if src.has_cell(cell) else src.top_cell())
            cells[cell] = nc
        tro = db.Trans(*ORIENT[orient], 0, 0)
        bb = outline(cells[cell]).transformed(tro)
        tr = db.Trans(db.Vector(int(round(x * 1000)) - bb.left, int(round(y * 1000)) - bb.bottom)) * tro
        top.insert(db.CellInstArray(cells[cell].cell_index(), tr))
        boxes[name] = (cell, outline(cells[cell]).transformed(tr).to_dtype(0.001))
    res = ly.create_cell("s2d_slot_reserved")
    res.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, int((S2D[2] - S2D[0]) * 1000), int((S2D[3] - S2D[1]) * 1000)))
    res.shapes(ly.layer(235, 4)).insert(db.Box(0, 0, int((S2D[2] - S2D[0]) * 1000), int((S2D[3] - S2D[1]) * 1000)))
    top.insert(db.CellInstArray(res.cell_index(), db.Trans(int(S2D[0] * 1000), int(S2D[1] * 1000))))
    boxes["XS2D"] = ("s2d_slot (reserved)", db.DBox(*S2D))
    res = ly.create_cell("d2s_slot_reserved")
    for lay in ((0, 0), (235, 4)):
        res.shapes(ly.layer(*lay)).insert(db.Box(0, 0, int(round((D2S[2] - D2S[0]) * 1000)),
                                                 int(round((D2S[3] - D2S[1]) * 1000))))
    top.insert(db.CellInstArray(res.cell_index(), db.Trans(int(round(D2S[0] * 1000)), int(round(D2S[1] * 1000)))))
    boxes["XD2S"] = ("d2s_slot (reserved)", db.DBox(*D2S))
    # checks: inside the frame, no overlaps (halo not required between blocks, the channels are planned)
    for n, (c, b) in boxes.items():
        assert b.left >= -1e-6 and b.bottom >= -1e-6 and b.right <= W + 1e-6 and b.top <= H + 1e-6, (n, b)
    ns = list(boxes)
    for i, a in enumerate(ns):
        for b in ns[i + 1:]:
            ov = boxes[a][1] & boxes[b][1]
            assert ov.empty() or ov.area() < 1e-9, (a, b, ov)
    os.makedirs(OUT, exist_ok=True)
    gds = os.path.join(OUT, "slot_16_plan.gds")
    ly.write(gds)
    return gds, boxes


def free_area(boxes):
    import free_area as FA
    occ = db.Region()
    for n, (c, b) in boxes.items():
        occ.insert(db.Box(int((b.left - HALO) * 1000), int((b.bottom - HALO) * 1000), int((b.right + HALO) * 1000),
                          int((b.top + HALO) * 1000)))
    occ.insert(db.Box(0, 0, int(10 * 1000), int(H * 1000)))              # west edge: pad pins and their fan-in
    occ.insert(db.Box(int((W - 10) * 1000), 0, int(W * 1000), int(H * 1000)))   # east edge: harness pins, fan-out
    occ &= db.Region(db.Box(0, 0, int(W * 1000), int(H * 1000)))
    used = occ.merged().area() * 1e-6
    free = ~FA.raster(occ.merged(), W, H)
    rs = FA.rects(free, int(2000 / FA.G ** 2))
    return used, rs


def main():
    gds, boxes = plan()
    used, rs = free_area(boxes)
    sys.path.insert(0, os.path.join(HERE))
    import relayout_prims as RP
    os.makedirs(os.path.join(DOC, "render"), exist_ok=True)
    png = os.path.join(DOC, "render", "slot_16_plan.png")
    RP.draw(gds, png, top_labels_only=True)
    blk_area = sum(b.width() * b.height() for n, (c, b) in boxes.items())
    rows = "\n".join(f"| {n} | `{c}` | {b.left:.2f}, {b.bottom:.2f} | {b.width():.2f} x {b.height():.2f} | "
                     f"{b.width() * b.height():.0f} |" for n, (c, b) in boxes.items())
    frs = "\n".join(f"| {k + 1} | {x0:.1f}, {y0:.1f} to {x1:.1f}, {y1:.1f} | {x1 - x0:.1f} x {y1 - y0:.1f} | "
                    f"{(x1 - x0) * (y1 - y0):.0f} |" for k, (x0, y0, x1, y1) in enumerate(rs[:12]))
    json.dump({n: dict(cell=c, box=[b.left, b.bottom, b.right, b.top]) for n, (c, b) in boxes.items()},
              open(os.path.join(OUT, "slot_16_plan.json"), "w"), indent=1)
    d2 = boxes["XD2S"][1]
    clr = []
    for n, (c, b) in boxes.items():          # clearance of the d2s_slot box to its neighbours (within 25 um)
        if n == "XD2S":
            continue
        dx = max(b.left - d2.right, d2.left - b.right, 0.0)
        dy = max(b.bottom - d2.top, d2.bottom - b.top, 0.0)
        if max(dx, dy) < 25.0:
            clr.append(f"{n} ({c}) {max(dx, dy):.1f} um {'east' if dx > dy and b.left > d2.right else 'above' if dy >= dx else 'west'}")
    md = f"""# slot_16 floorplan, phase 3 (session l2-slot): placement, before routing

Rerun: `SLOT16_GDS=<checkout of tatzelbrumm/gf180_cm_slot16 @ 0033b25>/final/gds/slot_16.gds python3
scripts/l2_slot/p3slot.py plan`.

Slot frame 1274.27 x 412.71 um = {W * H:.0f} um2 (`gf180_cm_slot16` @ 0033b25, wrapper pins kept except the input
and output pads' old ones; Metal2 stubs over the two pads' seven core-edge pins each instead; art left out). Blocks: the checked
phase 3 blocks (`BLOCKS.md`); s2d_slot and d2s_slot: the boxes agreed with l2-input-pad / decided for
l2-output-pad (empty here). Script: `python3 scripts/l2_slot/p3slot.py plan` (`scripts/l2_slot/p3slot.py` holds the
placement and the reasons). Render: `render/slot_16_plan.png`; GDS `macros/slot_16/layout/plan/slot_16_plan.gds`.

| inst | cell | lower left (um) | size (um) | area (um2) |
| --- | --- | --- | --- | --- |
{rows}

Blocks and reservation: {blk_area:.0f} um2 ({100 * blk_area / (W * H):.1f} % of the slot). Counted as used for the
free area: every outline grown by {HALO} um (routing), and 10 um strips along the west and east edges (pin fan-in /
fan-out): {used:.0f} um2. Free: {W * H - used:.0f} um2 ({100 * (W * H - used) / (W * H):.1f} %), before the slot-level
routing (the bundle of digital inputs, bus nets and supplies from the east edge, about 20 nets over about 900 um,
will take a corridor of about 15 um x 900 um = 13500 um2 of it).

Largest free rectangles (disjoint, largest first, from 2000 um2):

| # | from, to (um) | size (um) | area (um2) |
| --- | --- | --- | --- |
{frs}

## Open before routing

1. s2d_slot: g2-slot's sheet with XS2D is accepted (claude/g2-slot 0c4561a9). The input pad's core-edge pins are
   Metal2 at slot y 312.355 (outn), 307.355 (outp), 302.355 (vref), 295.385 (vbp), 292.555 (vcm), 287.355 (x),
   282.355 (y). Box agreed with l2-input-pad: 150 x 140 at (4.2, 225.4), compacted to 112 x 133 (e28c3c62); its outn / outp / vbp / vcm / x / y on its west
   edge at those y (straight 4.2 um Metal2 stubs from the pad pins), the lane x 0 .. 4.2 for vref and for the
   branches of outp / outn / vcm down to s16_ctrl (Metal3), iref / en_3v3 / en_3v3_b / vdd / vss on its south edge.
   l2-input-pad confirmed the box and the pins (`p3slot.S2D_PINS`); en_3v3_b is a lone stub inside s2d_slot (fail-safe
   enable), routed to for LVS.
2. d2s_slot (the output pad's split, built by l2-output-pad, {CUT_NAME[PAD1_CUT]}, the owner's choice): box decided by the coordinator
   (3 Dec 13:16), {D2S[2] - D2S[0]:g} x {D2S[3] - D2S[1]:g} at ({D2S[0]}, {D2S[1]}), up to ({D2S[2]}, {D2S[3]}); {'nothing else moves (l2s_pd stays)' if D2S_BOX == '135' else 'fallback: l2s_pd moved to ' + str(XPD_AT)}.
   Fallback if the 135 um box does not close: 155 x 145 with l2s_pd at (128.8, 214.9) above s16_ctrl
   (`D2S_BOX=145`). Clearances: {'; '.join(clr)}.
   The output pad's seven core-edge pins (Metal2) at slot y {', '.join(f'{y:g}' for y in PAD1_Y)} (pad x 26 .. 56,
   l2-output-pad 6596c001), straight 4.2 um Metal2 stubs to d2s_slot's west pins; all inside the harness Metal3 strip
   s16_an[1] (y 102.695 .. 147.015), so Metal2 only at x < 4.52 there. Crossing nets in that order
   ({CUT_NAME[PAD1_CUT]}): {' '.join(PAD1_NETS[PAD1_CUT])}. Placed and routed (d2s_slot at l2-output-pad 16c69ca0; `SLOT_16.md`).
3. Keepers on the level shifters: none (owner, 3 Dec 11:35). s16_ls5 and s16_ctrl stay as built (they never had
   keeper room).
4. The slot-level devices l2s_pd (XPDV / XPDR), l2s_do (XDO0..11) and l2s_rbus (RB0..3) stay as accepted with
   slot_16 on 2 Dec (coordinator); checked like the other cells by `scripts/l2_slot/p3slotcells.py` (all pass;
   l2s_rbus has four dummy stripes RR0 / RR1 / RR6 / RR7 that the sheet does not list, added to its reference).

## Routing (next step, planned)

Wrapper pins: one fan-in cell per edge (staggered Metal3 stubs from the pins to columns of their own, Via2, an
on-grid Metal2 landing labelled with the net; the east pins are 0.58 um apart). Supplies: Metal4 trunks for vdd_5v0 /
vss_5v0 (and vdd_3v3 / vss_3v3 for the control block) from the east Metal5 pins (Via4) west over the block cluster,
with Via3 drops that the router reaches on Metal3 (the owner allows supply routing above Metal3). Everything else on
Metal1 to Metal3 with the block router (`s16_core.py` glue mode), every block's port stubs on the slot's 0.7 um grid.
"""
    open(os.path.join(DOC, "SLOT_PLAN.md"), "w").write(md)
    print(md)


if __name__ == "__main__":
    main()
