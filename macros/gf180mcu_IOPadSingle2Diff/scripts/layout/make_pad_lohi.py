#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Wide input pad cell with lo fill10 stripes on the low-x side and hi on the high-x side, its VSS tap ring
enclosing the full width (session l2-input-pad, compaction pass).

Base: macros/gf180_cm_io/layout/gf180_cm_io__asig_in_w4_4.gds.gz (g1-pad-devices, make_pad_layouts.py --wide 4):
the 75 um gutted pad with 4 rails-only stripes (gf180_cm_io__fill10_rails) per side.

  1. stripes: the instances beyond lo (low side) / hi (high side) are removed; the abutment box (0/0 in the top cell)
     becomes (-10 lo, 0, 75 + 10 hi, 350); the top cell is renamed gf180_cm_io__asig_in_w<lo>_<hi>
     (the harness's custom-pad naming, 75 + 10 (lo + hi) wide);
  2. the VSS tap ring of 3LM_METAL_RAIL (COMP 22/0, Pplus 31/0, Contact 33/0, Metal1 34/0) and the 0/0 boxes of
     3LM_METAL_RAIL / 5LM_METAL_RAIL are widened to the full cell width (owner, L2_integration_TASK "Finalizing the
     layouts", 03:20: "the area enclosed by the 5LM_METAL_RAIL structure ... widened to the full pad width; the rail
     itself stays as narrow as it is, and the height stays the same"): the ring keeps its widths (sides 0.465 um,
     bottom / top 0.95 um) and heights; its sides move from x 0 / 75 to the cell's edges, so the strips and the pad
     part lie in one ring. Contacts are redrawn on the ring at the pad's own pitch (0.22 um, 0.47 um pitch, the pad's
     row positions). Metal3..Metal5 rails (4LM / 5LM_METAL_RAIL, fill10_rails) are not touched.
  3. the changed cells get new names (3LM_METAL_RAIL<tag>, 4LM_...<tag>, 5LM_METAL_RAIL<tag>,
     5LM_METAL_RAIL_PAD_60<tag>, tag = _wr<lo>_<hi>) so that they cannot clash with the PDK cells of the other pads
     when the harness merges the GDS; the pad's top cell is gf180_cm_io__asig_in_wr<lo>_<hi> ("r": ring widened), so
     it cannot clash with g1-pad-devices' gf180_cm_io__asig_in_w4_4 (ring not widened) either. Everything else keeps
     its name.

usage: make_pad_lohi.py <lo> <hi> [out.gds.gz]
       (default macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180_cm_io__asig_in_wr<lo>_<hi>.gds.gz)
"""
import os
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
SRC = os.path.join(ROOT, "macros/gf180_cm_io/layout/gf180_cm_io__asig_in_w4_4.gds.gz")
SRC_TOP = "gf180_cm_io__asig_in_w4_4"
RING = {  # layer: (bottom side y0, y1), (top side y0, y1), side width (low side x0, x1 relative to the cell edge)
    (22, 0): ((65.485, 66.435), (348.89, 349.84), (0.0, 0.465)),
    (31, 0): ((65.465, 66.455), (348.87, 349.86), (-0.02, 0.485)),
    (34, 0): ((65.54, 66.38), (348.945, 349.785), (-0.16, 0.41)),
}
CO = 0.22
CO_PITCH = 0.47
CO_ROWS = (65.615, 66.085, 349.02, 349.49)        # horizontal sides: the pad's own row positions
CO_SIDE_X = 0.13                                  # vertical sides: column 0.13 um inside the edge
CO_SIDE_Y = (66.745, 348.275)


def build(lo, hi):
    ly = kdb.Layout()
    ly.read(SRC)
    top = ly.cell(SRC_TOP)
    u = 1.0 / ly.dbu
    xl, xh = -10.0 * lo, 75.0 + 10.0 * hi
    # 1. stripes
    for inst in list(top.each_inst()):
        if inst.cell.name == "gf180_cm_io__fill10_rails":
            x = inst.dtrans.disp.x
            if x < xl - 1e-6 or x > xh - 10.0 + 1e-6:
                inst.delete()
    bl = ly.layer(0, 0)
    top.shapes(bl).clear()
    top.shapes(bl).insert(kdb.DBox(xl, 0, xh, 350.0))
    name = f"gf180_cm_io__asig_in_wr{lo}_{hi}"
    top.name = name
    # 3. copies of the rail chain under new names
    tag = f"_wr{lo}_{hi}"
    chain = ["5LM_METAL_RAIL_PAD_60", "5LM_METAL_RAIL", "4LM_METAL_RAIL", "3LM_METAL_RAIL"]
    new = {}
    for cn in chain:
        c = ly.cell(cn)
        nc = ly.cell(ly.add_cell(cn + tag))
        nc.copy_shapes(c)
        for inst in c.each_inst():
            nc.insert(inst.cell_inst)
        new[cn] = nc
    # re-point the instances inside the copies and in the top cell
    for cn in chain[:-1]:
        child = chain[chain.index(cn) + 1]
        for inst in list(new[cn].each_inst()):
            if inst.cell.name == child:
                inst.cell_index = new[child].cell_index()
    for inst in list(top.each_inst()):
        if inst.cell.name == "5LM_METAL_RAIL_PAD_60":
            inst.cell_index = new["5LM_METAL_RAIL_PAD_60"].cell_index()
    # 2. the ring and the boxes
    r3 = new["3LM_METAL_RAIL"]
    for (l, d), ((b0, b1), (t0, t1), (s0, s1)) in RING.items():
        li = ly.layer(l, d)
        r3.shapes(li).clear()
        r3.shapes(li).insert(kdb.DBox(xl + s0, b0, xh - s0, b1))              # bottom side
        r3.shapes(li).insert(kdb.DBox(xl + s0, t0, xh - s0, t1))              # top side
        r3.shapes(li).insert(kdb.DBox(xl + s0, b1, xl + s1, t0))              # low-x side
        r3.shapes(li).insert(kdb.DBox(xh - s1, b1, xh - s0, t0))              # high-x side
    lc = ly.layer(33, 0)
    r3.shapes(lc).clear()
    x = xl + CO_SIDE_X
    while x + CO <= xh - CO_SIDE_X + 1e-6:
        for y in CO_ROWS:
            r3.shapes(lc).insert(kdb.DBox(x, y, x + CO, y + CO))
        x = round(x + CO_PITCH, 4)
    y = CO_SIDE_Y[0]
    while y <= CO_SIDE_Y[1] + 1e-6:
        r3.shapes(lc).insert(kdb.DBox(xl + CO_SIDE_X, y, xl + CO_SIDE_X + CO, y + CO))
        r3.shapes(lc).insert(kdb.DBox(xh - CO_SIDE_X - CO, y, xh - CO_SIDE_X, y + CO))
        y = round(y + CO_PITCH, 4)
    for cn in ("3LM_METAL_RAIL", "5LM_METAL_RAIL"):
        c = new[cn]
        c.shapes(bl).clear()
        c.shapes(bl).insert(kdb.DBox(xl, 65.485, xh, 350.0))
    # the originals are no longer referenced: prune them (children still used by the copies stay)
    for c in list(ly.top_cells()):
        if c.name != name:
            ly.prune_cell(c.cell_index(), -1)
    return ly, name


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(
        ROOT, f"macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180_cm_io__asig_in_wr{lo}_{hi}.gds.gz")
    ly, name = build(lo, hi)
    ly.write(out)
    print(f"wrote {out}: cell {name}, {75 + 10 * (lo + hi)} x 350 um, abutment {-10 * lo} 0 {75 + 10 * hi} 350; "
          f"cells {sorted(c.name for c in ly.each_cell() if 'RAIL' in c.name)}")


if __name__ == "__main__":
    main()
