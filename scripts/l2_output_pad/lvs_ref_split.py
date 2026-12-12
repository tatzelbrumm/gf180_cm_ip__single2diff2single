#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Structural reference netlists of the output pad split, option (c) (SPLIT_CUT=g7: cut G7; session l2-output-pad): one instance per placed cell
with its pins on the top-level nets, the cells' own reference netlists inlined (lvs_ref.NETLIST), and for the pad part
the pad's device netlist with its stubs on their nets. Used for Magic + netgen LVS of each part (does the routing make
the intended connections?), and as the source of the primitives' dummies for the comparison against the design
netlists (lvs_split.py).

    [SPLIT_CUT=g7] [SPLIT_PRIMS=<dir>] python3 scripts/l2_output_pad/lvs_ref_split.py pad    ->  netlist/layout/gf180mcu_IOPadDiff2Single_struct.spice
    python3 scripts/l2_output_pad/lvs_ref_split.py slot   ->  netlist/layout/d2s_slot_struct.spice
    python3 scripts/l2_output_pad/lvs_ref_split.py strip  ->  netlist/layout/strip/d2s_slot_struct.spice (task R strip)
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lvs_ref as LR  # noqa: E402  (imports build_wide; the part's own build module is loaded after it)

if os.environ.get("SPLIT_PRIMS"):        # cells from another folder (split_cells.py SPLIT_PRIMS, e.g. an XPS_W variant)
    LR.CELLDIR = os.environ["SPLIT_PRIMS"]

CUT = os.environ.get("SPLIT_CUT", "c")
XING = "en_hvd vfb vabp a vcn2 b vabn" if CUT == "c" else "en_hvd en_bd vfb dabp a dabn b"
PARTS = {
    "pad": dict(module="build_split_pad", top="gf180mcu_IOPadDiff2Single", ports=f"PAD {XING} DVDD DVSS VDD VSS"),
    "slot": dict(module="build_d2s_slot", top="d2s_slot",
                 ports=f"vdd vss vdd3 vinp vinn vref iref en_3v3 en_3v3_b {XING}"),
    # task R: the strip cell d2s_slot (build_strip.py), its reference in netlist/layout/strip/
    "strip": dict(module="build_strip", top="d2s_slot", out="strip",
                  ports=f"vdd vss vdd3 vinp vinn vref iref en_3v3 en_3v3_b {XING}"),
}
# this round's l1 cells (build_strip.py)
LR.NETLIST.setdefault("ncasc_d2s_pad", "macros/nmos_primitives/netlist/schematic/ncasc_d2s_pad_magic.spice")


def struct(part):
    cfg = PARTS[part]
    mod = importlib.import_module(cfg["module"])
    B = mod.B
    defs, inst = {}, []
    for name, cell, x, y, rot, netmap in B.PLACE:
        path = LR.NETLIST.get(cell, f"{LR.CELLDIR}/{cell}.spice")
        body, ports, full = LR.subckt_text(path, cell)
        defs[cell] = full if cell == "std_inv_2" else body
        conn = []
        for p in ports:
            n = netmap.get(p) if p in netmap else None
            conn.append(n if n is not None else f"{name}_{p}")
        inst.append(f"{name} {' '.join(conn)} {cell}")
    if part == "pad":
        pbody, pports, _ = LR.subckt_text(LR.PADNET, "gf180_cm_io__asig_out")
        defs["gf180_cm_io__asig_out"] = pbody
        stub = dict(B.STUBS, PAD="PAD", DVDD="DVDD", DVSS="DVSS", VDD="VDD", VSS="VSS")
        inst.insert(0, "Xpad " + " ".join(stub.get(p, p) for p in pports) + " gf180_cm_io__asig_out")
    top = cfg["top"]
    txt = (f"* {top}: structural reference of the layout (scripts/l2_output_pad/lvs_ref_split.py {part})\n"
           + "".join(v if v.endswith("\n") else v + "\n" for v in defs.values())
           + f"\n.subckt {top} {cfg['ports']}\n" + "\n".join(inst) + f"\n.ends {top}\n")
    odir = os.path.join(LR.OUT, cfg["out"]) if cfg.get("out") else LR.OUT
    path = os.path.join(odir, f"{top}_struct.spice")
    os.makedirs(odir, exist_ok=True)
    open(path, "w").write(txt)
    return path


if __name__ == "__main__":
    print(struct(sys.argv[1]))
