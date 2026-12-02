#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Structural reference netlist of the output pad layout (session l2-output-pad): one instance per placed cell
(build_wide.PLACE) with its pins on the top-level nets, the cells' own reference netlists inlined, and the pad's
device netlist. Used for Magic + netgen LVS of the integrated layout (does the routing make the intended
connections?). Its equivalence to the design schematic is checked separately (lvs_equiv.sh).

    python3 scripts/l2_output_pad/lvs_ref.py   ->  macros/gf180mcu_IOPadDiff2Single/netlist/layout/
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_wide  # noqa: F401  (sets build_pad's configuration)
import build_pad as B

R = B.R
OUT = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "netlist", "layout")
NETLIST = {   # cell -> reference netlist (Magic/netgen dialect)
    "nab_d2s_pad": "macros/nmos_primitives/netlist/schematic/nab_d2s_pad_magic.spice",
    "nsink_d2s_pad": "macros/nmos_primitives/netlist/schematic/nsink_d2s_pad_magic.spice",
    "nmirror_tree_pad": "macros/nmos_primitives/netlist/schematic/nmirror_tree_pad_magic.spice",
    "nmisc_d2s_pad": "macros/nmos_primitives/netlist/schematic/nmisc_d2s_pad_magic.spice",
    "pmos_d2s_bias_tails": "macros/l1_pmos_primitives/netlist/schematic/pmos_d2s_bias_tails.spice",
    "pmos_d2s_classab_tubs": "macros/l1_pmos_primitives/netlist/schematic/pmos_d2s_classab_tubs.spice",
    "pmos_d2s_switches": "macros/l1_pmos_primitives/netlist/schematic/pmos_d2s_switches.spice",
    "pmos_d2s_loads": "macros/l1_pmos_primitives/netlist/schematic/pmos_d2s_loads.spice",
    "pmos_d2s_load_cascodes": "macros/l1_pmos_primitives/netlist/schematic/pmos_d2s_load_cascodes.spice",
    "deg_r4_ab": "macros/passives/netlist/source/deg_r4_ab.spice",
    "std_inv_2": "macros/glue/std_inv_2/netlist/schematic/std_inv_2_magic.spice",
}
CELLDIR = "macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims"
PADNET = "macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_out.spice"


def subckt_text(path, name):
    t = open(os.path.join(R, path)).read()
    m = re.search(r"^\.subckt\s+%s\b(.*?)^\.ends" % re.escape(name), t, re.S | re.M | re.I)
    if not m:
        raise SystemExit(f"{name} not in {path}")
    body = ".subckt " + name + m.group(1) + ".ends " + name + "\n"
    lines = body.split("\n")
    head = lines[0]
    for ln in lines[1:]:
        if ln.startswith("+"):
            head += " " + ln[1:]
        else:
            break
    ports = [t for t in head.split()[2:] if "=" not in t]
    return body, ports, t


def main():
    os.makedirs(OUT, exist_ok=True)
    defs, inst = {}, []
    extra = []
    for name, cell, x, y, rot, netmap in B.PLACE:
        path = NETLIST.get(cell, f"{CELLDIR}/{cell}.spice")
        body, ports, full = subckt_text(path, cell)
        if cell == "std_inv_2":   # the glue cell instantiates library cells: take the whole file
            defs[cell] = full
        else:
            defs[cell] = body
        conn = []
        for p in ports:
            n = netmap.get(p, f"{name}_{p}") if p in netmap else f"{name}_{p}"
            conn.append(n if n is not None else f"{name}_{p}")
        inst.append(f"{name} {' '.join(conn)} {cell}")
    pbody, pports, _ = subckt_text(PADNET, "gf180_cm_io__asig_out")
    defs["gf180_cm_io__asig_out"] = pbody
    stub = dict(B.STUBS, PAD="PAD", DVDD="DVDD", DVSS="DVSS", VDD="VDD", VSS="VSS")
    inst.insert(0, "Xpad " + " ".join(stub.get(p, p) for p in pports) + " gf180_cm_io__asig_out")
    ports = "PAD vinp vinn vref iref en_3v3 en_3v3_b DVDD DVSS VDD VSS"
    top = (f"* gf180mcu_IOPadDiff2Single: structural reference of the layout (scripts/l2_output_pad/lvs_ref.py)\n"
           + "".join(v if v.endswith("\n") else v + "\n" for v in defs.values())
           + f"\n.subckt gf180mcu_IOPadDiff2Single {ports}\n" + "\n".join(inst) + "\n.ends gf180mcu_IOPadDiff2Single\n")
    path = os.path.join(OUT, "gf180mcu_IOPadDiff2Single_struct.spice")
    open(path, "w").write(top)
    print(path)
    # Magic's extraction joins DVSS to VSS through the p-substrate: both carry substrate taps (the pad's VSS straps along
    # the cell edges, macros/gf180_cm_io/README.md; the cells' DVSS taps), and the substrate is one node. For that LVS the
    # reference names DVSS VSS at the top level; that the two are separate in metal is checked by conn_check.py.
    sub = re.sub(r"\bDVSS\b", "VSS", "\n".join(inst))
    top_sub = (f"* gf180mcu_IOPadDiff2Single: structural reference, DVSS joined to VSS (substrate; lvs_ref.py)\n"
               + "".join(v if v.endswith("\n") else v + "\n" for v in defs.values())
               + f"\n.subckt gf180mcu_IOPadDiff2Single {ports.replace(' DVSS', '')}\n" + sub
               + "\n.ends gf180mcu_IOPadDiff2Single\n")
    path = os.path.join(OUT, "gf180mcu_IOPadDiff2Single_struct_sub.spice")
    open(path, "w").write(top_sub)
    print(path)


if __name__ == "__main__":
    main()
