"""Abutment test of s16_ls5 (task R P1): two instances side by side (r0 r0, r0 MY, MY r0) and top to top (r0 MX),
each checked with the PDK KLayout DRC deck (l1_checks.drc, the check library of scripts/l2_slot).

    python3 macros/glue/scripts/s16_ls5_abut.py macros/s16_ctrl/s16_ls5/layout/s16_ls5.gds <out_dir>
"""
import os, sys, klayout.db as db
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts", "l2_slot", ".cache", "src_pmos_abut", "scripts", "primitives"))
import l1_checks
src, OUT = sys.argv[1], sys.argv[2]
W, H = 18.9, 17.0
cases = {   # name: list of (DCplxTrans) for instances
 "row_r0_r0": [db.DCplxTrans(0, 0), db.DCplxTrans(W, 0)],
 "row_r0_my": [db.DCplxTrans(0, 0), db.DCplxTrans(1, 180, True, 2 * W, 0)],     # hv faces hv
 "row_my_r0": [db.DCplxTrans(1, 180, True, W, 0), db.DCplxTrans(W, 0)],         # std faces std
 "top_r0_mx": [db.DCplxTrans(0, 0), db.DCplxTrans(1, 0, True, 0, 2 * H)],       # top edges touch
}
for name, trs in cases.items():
    ly = db.Layout(); ly.read(src)
    cell = ly.cell("s16_ls5"); top = ly.create_cell(name)
    for t in trs:
        top.insert(db.DCellInstArray(cell.cell_index(), t))
    bb = top.dbbox()
    out = os.path.join(OUT, name + ".gds")
    os.makedirs(OUT, exist_ok=True)
    opt = db.SaveLayoutOptions(); opt.add_cell(top.cell_index())
    ly.write(out, opt)
    n, per, rep = l1_checks.drc(out, name, os.path.join(OUT, "drc_" + name))
    print(f"{name}: bbox {bb}  KLayout DRC {n} {per or ''}", flush=True)
