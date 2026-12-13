#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""LVS reference of the wide input pad layout (build_pad_wide.py), session l2-input-pad.

The layout is built from primitives whose own netlists were checked against their layouts (KLayout and netgen).
This netlist instantiates exactly those netlists and wires them as the source netlists of g2-input-pad
(netlist/source/s2d_*.spice, gf180mcu_IOPadSingle2Diff.spice) prescribe: unit assignment A1 A2 = u0 u1, F1 = u3,
F2 = u2 of the 4-unit array; M1 M2 = u0 u1 of the 2-unit array; one deg_r*_ab resistor (4 x 37.6 kOhm) per unit
between its sources. Differences from the source netlist (BACKANNOTATION.md): the primitives' dummies and finger
splits; KP as two series devices (nen_s2d_pad); the gate ties' resistor bodies on VSS; NMOS bulks on DVSS through
their own taps (ISOSUB regions); the unused port en_3v3_b.

usage: write_lvs_netlist.py [out.spice]   (default macros/gf180mcu_IOPadSingle2Diff/netlist/lvs/gf180mcu_IOPadSingle2Diff_lvs.spice)
       write_lvs_netlist.py --pad-part [out.spice]
       (the pad part of the split, build_pad75.py: pad, rtie_pair, the 4-unit array with deg_r4_ab; ports
       DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y, SPLIT_PROPOSAL.md; default
       macros/gf180mcu_IOPadSingle2Diff/netlist/lvs/gf180mcu_IOPadSingle2Diff_pad75_lvs.spice)
       write_lvs_netlist.py --slot-part [--sink <nsink cell>] [out.spice]
       (the slot part s2d_slot: everything but the pad part; supplies vdd / vss; ports vdd vss iref en_3v3 en_3v3_b
       vcm vbp x y outp outn, g2-input-pad's s2d_slot.spice; sink form default nsink_s2d_pad; default
       macros/gf180mcu_IOPadSingle2Diff/netlist/lvs/s2d_slot_lvs.spice)
The output is self-contained (the primitive netlists are copied in).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
M = os.path.join(ROOT, "macros")
OWN = os.path.join(M, "gf180mcu_IOPadSingle2Diff/layout/klayout/prims")
SRC = {
    "gf180_cm_io__asig_in": f"{M}/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice",
    "rtie_pair": f"{M}/passives/netlist/source/rtie_pair.spice",
    "pmos_unit_array4_g53": f"{M}/l1_pmos_primitives/netlist/schematic/pmos_unit_array4_g53.spice",
    "pmos_unit_array2_g50": f"{OWN}/pmos_unit_array2_g50.spice",
    "deg_r4_ab": f"{M}/passives/netlist/source/deg_r4_ab.spice",
    "deg_r2_ab": f"{OWN}/passives/netlist/source/deg_r2_ab.spice",
    "nsink_s2d_el": f"{M}/nmos_primitives/netlist/schematic/nsink_s2d_el_magic.spice",
    "nsink_s2d_pad": f"{M}/nmos_primitives/netlist/schematic/nsink_s2d_pad_magic.spice",
    "nsink_s2d_narrow": f"{M}/nmos_primitives/netlist/schematic/nsink_s2d_narrow_magic.spice",
    "capl_pair": f"{M}/passives/netlist/source/capl_pair.spice",
    "ncasc_s2d_pad": f"{M}/nmos_primitives/netlist/schematic/ncasc_s2d_pad_magic.spice",
    "nmirror_tree_s2d_pad": f"{M}/nmos_primitives/netlist/schematic/nmirror_tree_s2d_pad_magic.spice",
    "nsw_s2d_pad": f"{M}/nmos_primitives/netlist/schematic/nsw_s2d_pad_magic.spice",
    "nen_s2d_pad": f"{M}/nmos_primitives/netlist/schematic/nen_s2d_pad_magic.spice",
    "pmos_s2d_loads": f"{M}/l1_pmos_primitives/netlist/schematic/pmos_s2d_loads.spice",
    "pmos_s2d_load_cascodes": f"{M}/l1_pmos_primitives/netlist/schematic/pmos_s2d_load_cascodes.spice",
    "pmos_s2d_bias_tails": f"{M}/l1_pmos_primitives/netlist/schematic/pmos_s2d_bias_tails.spice",
    "pmos_s2d_pd_switches": f"{M}/l1_pmos_primitives/netlist/schematic/pmos_s2d_pd_switches.spice",
    "pmos_s2d_ip": f"{OWN}/pmos_s2d_ip.spice",
}

# 6-unit DDA in the pad part (owner, 13 Dec): cells read at pinned commits into .cache/l1_rework (build_dda.py)
RW = os.path.join(M, "gf180mcu_IOPadSingle2Diff/scripts/layout/.cache/l1_rework")
SRC6 = {"pmos_dda_pairs6_narrow": f"{RW}/pmos_dda_pairs6_narrow.spice",
        "pmos_dda_tails6_narrow": f"{RW}/pmos_dda_tails6_narrow.spice",
        "deg_r6_slim": f"{RW}/deg_r6_slim.spice", "rtie_pair": f"{RW}/rtie_pair.spice"}
UNIT6 = {"u0": ("ana", "vref", "x", "y"), "u1": ("ana", "vref", "x", "y"),            # A1, A2
         "u2": ("voutp", "vcm", "xc", "yc"), "u3": ("voutn", "vcm", "xc", "yc"),      # M1, M2
         "u4": ("vcm", "voutp", "x", "y"), "u5": ("voutn", "vcm", "x", "y")}          # F1, F2
UNIT4 = {"u0": ("ana", "vref", "x", "y"), "u1": ("ana", "vref", "x", "y"),
         "u2": ("voutn", "vcm", "x", "y"), "u3": ("vcm", "voutp", "x", "y")}
UNIT2 = {"u0": ("voutp", "vcm", "xc", "yc"), "u1": ("voutn", "vcm", "xc", "yc")}


def subckt_text(path, name):
    """The .subckt ... .ends block of `name` in `path` (continuation lines kept)."""
    txt = open(path).read()
    m = re.search(rf"^\.subckt\s+{re.escape(name)}\b.*?^\.ends.*?$", txt, re.S | re.M | re.I)
    if not m:
        raise SystemExit(f"{name} not in {path}")
    return m.group(0)


def ports(block):
    head = []
    for line in block.splitlines():
        if not head:
            head.append(line)
        elif line.startswith("+"):
            head.append(line[1:])
        else:
            break
    return " ".join(head).split()[2:]


def inst(name, cell, conn, blocks):
    p = ports(blocks[cell])
    missing = [q for q in p if q not in conn]
    assert not missing, f"{name}: unconnected ports {missing}"
    return f"X{name} " + " ".join(conn[q] for q in p) + f" {cell}"


PAD_PART = ("gf180_cm_io__asig_in", "rtie_pair", "pmos_dda_pairs6_narrow", "pmos_dda_tails6_narrow", "deg_r6_slim")
PAD_PART_PORTS = "DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y xc yc"   # xc yc: the CMFB units, 13 Dec
SLOT_PART_PORTS = "vdd vss iref en_3v3 en_3v3_b vcm vbp x y outp outn vref"  # vref: feed-through (task R strip)
SINKS = ("nsink_s2d_el", "nsink_s2d_pad", "nsink_s2d_narrow")


def main():
    args = sys.argv[1:]
    pad_part = "--pad-part" in args
    slot_part = "--slot-part" in args
    sink = "nsink_s2d_pad" if slot_part else "nsink_s2d_el"
    if "--sink" in args:
        k = args.index("--sink")
        sink = args[k + 1]
        del args[k:k + 2]
    assert sink in SINKS, sink
    args = [a for a in args if a not in ("--pad-part", "--slot-part")]
    name = "s2d_slot" if slot_part else "gf180mcu_IOPadSingle2Diff" + ("_pad75" if pad_part else "")
    out = args[0] if args else os.path.join(M, f"gf180mcu_IOPadSingle2Diff/netlist/lvs/{name}_lvs.spice")
    keep = PAD_PART if pad_part else None
    if pad_part:
        SRC.update(SRC6)
    blocks = {k: subckt_text(v, k) for k, v in SRC.items()
              if (keep is None or k in keep) and (k not in SINKS or k == sink)
              and not (slot_part and k in ("gf180_cm_io__asig_in", "rtie_pair", "pmos_unit_array4_g53", "deg_r4_ab"))}
    L = []
    if slot_part:
        return slot(L, blocks, out, sink)
    if pad_part:
        return pad6(L, blocks, out)
    pad = {"PAD": "pad", "ana": "ana", "DVDD": "DVDD", "DVSS": "DVSS", "VDD": "VDD", "VSS": "VSS"}
    pad.update({f"ng{k}": "ng" for k in range(8)})
    pad.update({f"pg{k}": "pg" for k in range(8)})
    L.append(inst("pad", "gf180_cm_io__asig_in", pad, blocks))
    L.append(inst("tie", "rtie_pair", dict(ng="ng", dvss="DVSS", pg="pg", dvdd="DVDD", vss="VSS"), blocks))
    arrays = (("pmos_unit_array4_g53", UNIT4, "a4"),) if pad_part else \
        (("pmos_unit_array4_g53", UNIT4, "a4"), ("pmos_unit_array2_g50", UNIT2, "a2"))
    for cell, units, tag in arrays:
        c = {"vdd": "DVDD", "vbp": "vbp"}
        for u, (gp, gn, xn, yn) in units.items():
            c.update({f"{u}_gp": gp, f"{u}_gn": gn, f"{u}_x": xn, f"{u}_y": yn,
                      f"{u}_sa": f"{tag}_{u}_sa", f"{u}_sb": f"{tag}_{u}_sb"})
        L.append(inst(tag, cell, c, blocks))
        rcell = "deg_r4_ab" if tag == "a4" else "deg_r2_ab"
        rc = {"vss": "DVSS"}
        for u in units:
            rc[f"a{u[1]}"] = f"{tag}_{u}_sa"
            rc[f"b{u[1]}"] = f"{tag}_{u}_sb"
        L.append(inst("r" + tag, rcell, rc, blocks))
    if pad_part:
        return finish(L, blocks, out, PAD_PART_PORTS, "pad part of the split (build_pad75.py)")
    amp_rest(L, blocks, sink)
    return finish(L, blocks, out, "DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b", None)


def pad6(L, blocks, out):
    """Pad part with the six DDA units (build_pad75.py + build_dda.py): pad, gate ties, input pairs, tails, resistors."""
    pad = {"PAD": "pad", "ana": "ana", "DVDD": "DVDD", "DVSS": "DVSS", "VDD": "VDD", "VSS": "VSS"}
    pad.update({f"ng{k}": "ng" for k in range(8)})
    pad.update({f"pg{k}": "pg" for k in range(8)})
    L.append(inst("pad", "gf180_cm_io__asig_in", pad, blocks))
    L.append(inst("tie", "rtie_pair", dict(ng="ng", dvss="DVSS", pg="pg", dvdd="DVDD", vss="VSS"), blocks))
    c = {}
    for u, (gp, gn, xn, yn) in UNIT6.items():
        c.update({f"{u}_gp": gp, f"{u}_gn": gn, f"{u}_x": xn, f"{u}_y": yn, f"{u}_sa": f"{u}_sa", f"{u}_sb": f"{u}_sb"})
    L.append(inst("pairs", "pmos_dda_pairs6_narrow", c, blocks))
    tc = {f"{u}_{s}": f"{u}_{s}" for u in UNIT6 for s in ("sa", "sb")}
    tc.update(vbp="vbp", vdd="DVDD")
    L.append(inst("tails", "pmos_dda_tails6_narrow", tc, blocks))
    rc = {f"{a}{u[1]}": f"{u}_s{a}" for u in UNIT6 for a in ("a", "b")}
    rc["vss"] = "DVSS"
    L.append(inst("res", "deg_r6_slim", rc, blocks))
    return finish(L, blocks, out, PAD_PART_PORTS, "pad part with the six DDA units (build_pad75.py, build_dda.py)")


def slot(L, blocks, out, sink):
    """s2d_slot: the 2-unit array with deg_r2_ab and the rest of the amplifier; supplies vdd / vss."""
    c = {"vdd": "DVDD", "vbp": "vbp"}
    for u, (gp, gn, xn, yn) in UNIT2.items():
        c.update({f"{u}_gp": gp, f"{u}_gn": gn, f"{u}_x": xn, f"{u}_y": yn,
                  f"{u}_sa": f"a2_{u}_sa", f"{u}_sb": f"a2_{u}_sb"})
    L.append(inst("a2", "pmos_unit_array2_g50", c, blocks))
    rc = {"vss": "DVSS"}
    for u in UNIT2:
        rc[f"a{u[1]}"] = f"a2_{u}_sa"
        rc[f"b{u[1]}"] = f"a2_{u}_sb"
    L.append(inst("ra2", "deg_r2_ab", rc, blocks))
    amp_rest(L, blocks, sink)
    L = [re.sub(r"\bDVSS\b", "vss", re.sub(r"\bDVDD\b", "vdd", l)) for l in L]
    return finish(L, blocks, out, SLOT_PART_PORTS, f"slot part s2d_slot of the split (sink form {sink})",
                  top="s2d_slot")


def amp_rest(L, blocks, sink):
    """Everything of the amplifier outside the pad and the unit arrays."""
    L.append(inst("sink", sink, dict(y="y", x="x", vbn="vbn", vss="DVSS", xc="xc", yc="yc"), blocks))
    L.append(inst("capl", "capl_pair", dict(voutp="outp", voutn="outn", vss="DVSS"), blocks))
    nets = {"voutp": "outp", "voutn": "outn"}
    L.append(inst("ncasc", "ncasc_s2d_pad", dict(xc="xc", vcmfb="vcmfb", x="x", voutp="outp", voutn="outn", y="y",
                                                 yc="yc", vdd="DVDD", vss="DVSS", vbnc="vbnc"), blocks))
    L.append(inst("tree", "nmirror_tree_s2d_pad", dict(ni="ni", vss="DVSS", vbp="vbp", vbpc="vbpc"), blocks))
    L.append(inst("nsw", "nsw_s2d_pad", dict(iref="iref", ni="ni", voutp="outp", vcm="vcm", voutn="outn",
                                             vbnc="vbnc", en_3v3="en_3v3", en_3v3_b="en_b", vss="DVSS"), blocks))
    L.append(inst("nen", "nen_s2d_pad", dict(en_b="en_b", en_3v3="en_3v3", kpm="kpm", vss="DVSS"), blocks))
    L.append(inst("loads", "pmos_s2d_loads", dict(vcmfb="vcmfb", dd="dd", lp="lp", ln="ln", vdd="DVDD"), blocks))
    L.append(inst("lcas", "pmos_s2d_load_cascodes", dict(voutp="outp", lp="lp", vcmfb="vcmfb", dd="dd",
                                                         voutn="outn", ln="ln", vbpc="vbpc", vdd="DVDD"), blocks))
    L.append(inst("tails", "pmos_s2d_bias_tails", dict(vbn="vbn", vbnc="vbnc", vbp="vbp", vdd="DVDD"), blocks))
    L.append(inst("pdsw", "pmos_s2d_pd_switches", dict(en_3v3="en_3v3", voutp="outp", voutn="outn", vbpc="vbpc",
                                                       vcm="vcm", vdd="DVDD"), blocks))
    L.append(inst("ip", "pmos_s2d_ip", dict(vss="DVSS", en_b="en_b", vdd="DVDD"), blocks))


def finish(L, blocks, out, port_list, note, top="gf180mcu_IOPadSingle2Diff"):
    body = "\n".join(L)
    # the unit gates named voutp / voutn above are the outputs outp / outn
    body = re.sub(r"\bvoutp\b", "outp", body)
    body = re.sub(r"\bvoutn\b", "outn", body)
    hdr = __doc__.split("usage:")[0].strip().replace("\n", "\n* ")
    with open(out, "w") as f:
        f.write("* " + hdr + "\n\n")
        if note:
            f.write(f"* this file: {note}\n\n")
        for k, v in blocks.items():
            f.write(f"* --- {k}: {os.path.relpath(SRC[k], ROOT)}\n{v}\n\n")
        f.write(f".subckt {top} {port_list}\n")
        f.write(body + f"\n.ends {top}\n")
    print("wrote", out)
    return 0


if __name__ == "__main__":
    main()
