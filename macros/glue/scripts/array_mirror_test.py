# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Mirrored row of level shifters, as in Tim Edwards's bias_generator_be0n / be1n / be1p (gf180mcu_ocd_ip__biasgen
96a93f8; cells not used by his delivered bias generator). level_shift_5v lies on its side, alternately r270 and m135
(left-right mirror images): neighbours face vdd5 side to vdd5 side 0.14 um apart, and vss side to vss side
overlapping by 0.64 um, as Tim places them.

The parent block draws in each seam:
- vdd5 sides facing (0.14 um apart): Metal1, Metal2, n-well and Dualgate joined across the gap;
- vss sides overlapping (0.64 um): the Dualgate seam filled (the two Dualgate edges end up 0.07 um apart, DV.2).
  Nothing else is joined there: a generic join at the overlap bridges shapes of both cells and breaks LVS.

Checks: KLayout DRC; KLayout LVS against N level_shift_5v (flattened into devices, as scripts/l2_slot/p3block.py
does, because the substrate becomes a sixth pin of a glue cell inside a parent); a negative test (one input tied to its
neighbour's in the reference must fail). vdd5 is one net per facing pair (vdd01, vdd23, ...): the parent's rail
joins the pairs.

    python3 macros/glue/scripts/array_mirror_test.py <N (even)> <out_dir>
"""
import os
import sys

import klayout.db as db

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(R, "scripts", "l2_slot"))
sys.path.insert(0, os.path.join(R, "scripts", "l2_slot", ".cache", "src_pmos_abut", "scripts", "primitives"))
import l1_checks  # noqa: E402
import p3block as PB  # noqa: E402

G_VDD, G_VSS = 0.14, -0.64          # Tim's seams (be0n / be1n / be1p)
N, out = int(sys.argv[1]), sys.argv[2]
os.makedirs(out, exist_ok=True)
ly = db.Layout()
ly.dbu = 0.001
src = db.Layout()
src.read(os.path.join(R, "macros", "glue", "level_shift_5v", "layout", "level_shift_5v.gds"))
LS = ly.create_cell("level_shift_5v")
LS.copy_tree(src.top_cell())
top = ly.create_cell("ls_row_mirrored")
x = 0.0
for k in range(N):                  # r270: vss side left, vdd5 side right; m135: its mirror image
    tr = db.DCplxTrans(1, 270, k % 2 == 1, 0, 0)
    b = LS.dbbox().transformed(tr)
    if k:
        x += G_VDD if k % 2 else G_VSS
    top.insert(db.DCellInstArray(LS.cell_index(), db.DCplxTrans(x - b.left, -b.bottom) * tr))
    x += b.width()
H = LS.dbbox().width()              # the row height (the cell's width, turned)
bx = sorted((i.dbbox() for i in top.each_inst()), key=lambda b: b.left)
dbu = ly.dbu
for a, b in zip(bx, bx[1:]):
    x0, x1 = min(a.right, b.left), max(a.right, b.left)
    if b.left < a.right:            # vss sides overlapping: Dualgate only
        top.shapes(ly.layer(55, 0)).insert(db.DBox(x0 - 0.5, 0.0, x1 + 0.5, H))
        continue
    for lay in ((34, 0), (36, 0), (55, 0), (21, 0)):       # vdd5 sides facing: join the facing shapes
        li = ly.layer(*lay)
        reg = db.Region(top.begin_shapes_rec(li)).merged()
        left = reg & db.Region(db.DBox(x0 - 0.7, -1, x0, H + 1).to_itype(dbu))
        right = reg & db.Region(db.DBox(x1, -1, x1 + 0.7, H + 1).to_itype(dbu))
        for pl in left.each():
            bl = pl.bbox().to_dtype(dbu)
            if abs(bl.right - x0) > 0.75:
                continue
            for pr in right.each():
                br = pr.bbox().to_dtype(dbu)
                y0, y1 = max(bl.bottom, br.bottom), min(bl.top, br.top)
                if abs(br.left - x1) <= 0.75 and y1 - y0 > 0.3:
                    top.shapes(li).insert(db.DBox(bl.right, y0, br.left, y1))
# top-level pin labels: vdd5 per facing pair, vss shared, signals per bit
pins = [(li, s.text.string, s.dtext.position()) for li in ly.layer_indexes() for s in LS.shapes(li).each()
        if s.is_text()]
vdd = lambda k: f"vdd{k // 2 * 2}{k // 2 * 2 + 1}"  # noqa: E731
for k, inst in enumerate(sorted(top.each_inst(), key=lambda i: i.dbbox().left)):
    for li, name, pos in pins:
        net = vdd(k) if name == "vdd" else "vss" if name == "vss" else f"{name}{k}"
        top.shapes(li).insert(db.DText(net, db.DTrans(inst.dcplx_trans * pos)))
gds = os.path.join(out, "ls_row_mirrored.gds")
ly.write(gds)
lib = open(os.path.join(R, "macros", "glue", "level_shift_5v", "netlist", "schematic",
                        "level_shift_5v_klayout.cdl")).read()
vdds = list(dict.fromkeys(vdd(k) for k in range(N)))
ref = (f".subckt ls_row_mirrored {' '.join(vdds)} vss " + " ".join(f"in_n{k} in_p{k} out{k}" for k in range(N)) + "\n"
       + "".join(f"X{k} in_n{k} in_p{k} out{k} {vdd(k)} vss level_shift_5v\n" for k in range(N)) + ".ends ls_row_mirrored\n")
neg = ref.replace(f"X{N - 1} in_n{N - 1} in_p{N - 1}", f"X{N - 1} in_n{N - 1} in_p{N - 2}")
for name, txt in (("ref", ref), ("neg", neg)):
    with open(os.path.join(out, f"ls_row_mirrored_{name}.cdl"), "w") as f:
        f.write(PB.flatten_glue(txt, lib))
n, per, _ = l1_checks.drc(gds, "ls_row_mirrored", os.path.join(out, "drc"))
ok, _ = l1_checks.lvs(gds, "ls_row_mirrored", os.path.join(out, "ls_row_mirrored_ref.cdl"), os.path.join(out, "lvs"))
nok, _ = l1_checks.lvs(gds, "ls_row_mirrored", os.path.join(out, "ls_row_mirrored_neg.cdl"),
                       os.path.join(out, "lvs_negative"))
print(f"{N} level_shift_5v mirrored, {top.dbbox().width():.2f} x {top.dbbox().height():.2f} um: KLayout DRC {n} "
      f"{per or ''}; KLayout LVS {'match' if ok else 'MISMATCH'}; negative "
      f"{'fails as expected' if not nok else 'DID NOT FAIL'}")
