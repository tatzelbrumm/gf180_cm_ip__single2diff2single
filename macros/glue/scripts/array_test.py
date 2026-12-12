# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Array test of the glue cells (Tim's biasgen pattern): N level_shift_5v in a row (one orientation, pitch P_LS, rings
overlapping), a 3.3 V row of std_inv_2 above (one per bit, gap G_STD to the shifters), a row of hv_inv_1 below (pitch
P_HV, gap G_HV). Orientation as in Tim's ben1um: shifters R180 (vdd5 n-well at the bottom, NMOS half up).
JOIN adds what a parent block draws anyway: a vdd5 Metal2 bridge between neighbouring shifters (their vdd5 plates are
0.25 um apart at pitch 8.91) and one vdd5 n-well under the hv_inv_1 row and the shifters. Unrouted: a placement and
DRC check of the pitches, not a block.

    python3 macros/glue/scripts/array_test.py '{"N":4,"P_LS":8.91,"G_STD":0.5,"P_HV":2.68,"G_HV":0.5,"JOIN":1}' <out_dir>
"""
import os, sys, json, klayout.db as db
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, R + "/scripts/l2_slot/.cache/src_pmos_abut/scripts/primitives")
import l1_checks
cfg = json.loads(sys.argv[1]); out = sys.argv[2]
N, P_LS, G_STD, P_HV, G_HV = cfg["N"], cfg["P_LS"], cfg["G_STD"], cfg["P_HV"], cfg["G_HV"]
ly = db.Layout(); ly.dbu = 0.001
def load(c):
    t = db.Layout(); t.read(f"{R}/macros/glue/{c}/layout/{c}.gds")
    cc = ly.create_cell(c); cc.copy_tree(t.top_cell()); return cc
LS, HV, INV = load("level_shift_5v"), load("hv_inv_1"), load("std_inv_2")
top = ly.create_cell("arr")
def put(cell, rot, mirror, x, y):    # place so that the transformed bbox's lower left lands at (x, y)
    t = db.DCplxTrans(1, rot, mirror, 0, 0); b = cell.dbbox().transformed(t)
    top.insert(db.DCellInstArray(cell.cell_index(), db.DCplxTrans(x - b.left, y - b.bottom) * t))
    return cell.dbbox().transformed(t).height()
h_hv = 0
if P_HV:
    for k in range(N): h_hv = put(HV, 0, False, k * P_HV, 0)
y_ls = h_hv + G_HV if P_HV else 0
for k in range(N): h_ls = put(LS, cfg.get("LS_ROT", 180), False, k * P_LS, y_ls)
if G_STD is not None:
    # std_inv_2 placed by its bbox (0.43 um overhang); one per bit
    for k in range(N): put(INV, 0, False, k * P_LS, y_ls + h_ls + G_STD)
if cfg.get("JOIN"):   # what the parent block draws: vdd5 Metal2 joins between shifters, one vdd5 n-well under hv row + shifters
    m2, nw = ly.layer(36, 0), ly.layer(21, 0)
    for k in range(1, N):
        top.shapes(m2).insert(db.DBox(k * P_LS + 0.40, y_ls, k * P_LS + 0.80, y_ls + 0.97))
    if P_HV:
        top.shapes(nw).insert(db.DBox(0.03, h_hv - 0.2, (N - 1) * P_HV + 3.14, y_ls + 0.4))
os.makedirs(out, exist_ok=True); g = f"{out}/arr.gds"
ly.write(g, db.SaveLayoutOptions())
n, per, rep = l1_checks.drc(g, "arr", f"{out}/drc")
print(json.dumps(cfg), "bbox", top.dbbox(), "KLayout DRC", n, per or "")
