#!/usr/bin/env python3
"""slot_16 floorplan, phase 3 (session l2-slot): the instances of g2-slot's slot_16 sheet (fd5d2c48) as the checked
phase 3 blocks, the slot-level devices, and the room reserved for s2d_slot (built by l2-input-pad), in the slot frame
of tatzelbrumm/gf180_cm_slot16 @ 0033b25 (1274.27 x 412.71 um; its 63 wrapper pins kept, the input pad's pins moved
to their real positions as in slot16_top.py; the art cells left out: owner, 2026-12-03, "ignore the art and its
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
import slot16_top as T  # noqa: E402

ROOT = PB.ROOT
W, H = 1274.27, 412.71
OUT = os.path.join(ROOT, "macros", "slot_16", "layout", "plan")
DOC = os.path.join(ROOT, "docs", "migration", "l2-slot")
OLD = os.path.join(ROOT, "macros", "s16_core", "layout", "klayout", "prims")   # l2s_pd / l2s_do / l2s_rbus @ b7ad4fa8

# room for s2d_slot (l2-input-pad: about 11000 um2 of outlines, about 20000 um2 routed; ports vdd vss iref en_3v3
# en_3v3_b vcm vbp x y outp outn): against the west edge, over the input pad's pins (y 251.2 .. 335.5)
S2D = (0.0, 225.0, 150.0, 365.0)
# (instance, cell, x, y, orient): lower left of the outline after orient, slot frame; on the 0.7 um grid
PLACE = [
    ("XC", "s16_ctrl", 8.4, 150.5, None),           # ports left (pad nets) and right (to the blocks, from the east)
    ("XR", "pad_ref_rb", 179.2, 151.2, None),       # ports left, facing s16_ctrl across a 13.3 um channel
    ("XD", "bias_dist_pd", 179.2, 101.5, None),     # ports bottom
    ("XOA", "oa_core_pd", 179.2, 21.0, None),       # ports top
    ("XBG", "bg_core_pd", 252.7, 21.0, "MX"),       # mirrored: ports facing up
    ("XPD", "l2s_pd", 128.8, 140.0, None),          # XPDV / XPDR: vcm / vref pulled down while disabled
    ("XDO", "l2s_do", 1225.0, 120.0, None),         # XDO0..11: dig_out0..11 held low, next to their pins (as slot16_top.py)
    ("XRB", "l2s_rbus", 1199.6, 192.0, "R270"),     # RB0..3 next to the analog_bus pins (as slot16_top.py: y 192 .. 207.4)
]
HALO = 5.0      # routing room counted around every block for the free area


def gds_of(cell):
    if cell in PB.BLOCKS:
        return PB.block_gds(cell)
    return os.path.join(OLD, cell + ".gds")


def outline(c):
    pr = db.Region(c.begin_shapes_rec(c.layout().layer(0, 0))).bbox()
    return c.bbox() if pr.empty() else pr


ORIENT = {None: (0, False), "R0": (0, False), "MX": (0, True), "MY": (2, True), "R180": (2, False), "R270": (3, False)}


def plan():
    ly = db.Layout()
    ly.dbu = 0.001
    base = db.Layout()
    base.read(T.SLOT16)
    top = ly.create_cell("slot_16")
    bt = base.top_cell()
    for li in base.layer_indexes():          # the wrapper's own shapes (pins, PR boundary), not the art instances
        info = base.get_info(li)
        top.shapes(ly.layer(info)).insert(bt.shapes(li))
    T.repin(ly, top)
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
    md = f"""# slot_16 floorplan, phase 3 (session l2-slot): placement, before routing

Slot frame 1274.27 x 412.71 um = {W * H:.0f} um2 (`gf180_cm_slot16` @ 0033b25, wrapper pins kept, input pad pins at
their real positions, art left out). Blocks: the checked phase 3 blocks (`BLOCKS.md`); s2d_slot: room reserved for
l2-input-pad's block. Script: `python3 scripts/l2_slot/p3slot.py plan` (`scripts/l2_slot/p3slot.py` holds the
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

1. The s2d_slot room covers the input pad's pins (y 251.2 .. 335.5 on the west edge). With s2d_slot inside the slot,
   the pad-to-slot interface changes: the pad feeds s2d_slot's x / y, and outp / outn come from s2d_slot instead of
   the pad. slot_16's sheet (g2-slot fd5d2c48) still has the pad's outp / outn / iref / vcm / vref / en_3v3 pins and no
   s2d_slot instance. The slot routing waits for the new pin list and the s2d_slot outline and port positions.
2. s16_ctrl has no room for the level shifters' keepers (owner's open decision). With them, each s16_ls5 grows by
   about 2 x 52 um (a 0.5 / 50 um x 4 PMOS stack), about 900 um2 for the eight.
3. The slot-level devices l2s_pd (XPDV / XPDR), l2s_do (XDO0..11) and l2s_rbus (RB0..3) are l2-slot's cells of the
   earlier slot builds (b7ad4fa8), not yet accepted as phase 3 primitives.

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
