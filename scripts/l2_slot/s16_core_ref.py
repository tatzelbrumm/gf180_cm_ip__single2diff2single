#!/usr/bin/env python3
"""Reference netlist of s16_core (session l2-slot) for layout-versus-schematic and simulation.

RETIRED (13 Dec 2026): s16_core is no longer built (phase 3: one block per sheet, each with its reference written
from its sheet by p3block.py). This file stays as the record of phase 1, frozen at its source (g2-slot cd9e1fb): its
copies of the replica sizes (BNC 1 / 15 um, F 40 / 2 um nf 4) are not updated for the input pad floor redesign; the
live ones are in pad_ref_rb's sheet (g2-slot 88f27345: BNC 1 / 6 um, F 120 / 3 um nf 8).

Source: g2-slot DEVICES.md v4 netlists, branch claude/g2-slot @ cd9e1fb (macros/oa_core_pd, bias_dist_pd, bg_core_pd,
pad_ref_rb `netlist/source/*.spice`), flattened with the block's net names. The block holds:
  oa_core_pd      all devices (vpg -> vpg_oa, vpc -> vpc_oa, en -> oa5, en_b -> oa5_b, ks -> ks_oa)
  bias_dist_pd    the OA legs PO / POC, the output switches PS0..2 (en0_b..en2_b = en5_b, as slot_16 ties them),
                  the select switches TSN / TSP / SPU; the BG legs PB / PBC / PBV / PBCV sit in s16_bg (outside)
  bg_core_pd      only SPG (in pmos_slot_switches; en -> bg5)
  pad_ref_rb      bias_tree_rb, vcm_rb without RVCM, vref_s2d_rb (iref -> iout0, en -> en5, en_b -> en5_b,
                  vcm -> vcm_rb, vref -> vref_rb); bypass_rb sits outside
Dummies: those the primitives draw (their own reference netlists), in place of the schematic's MDPBN, MDTN6/7,
MDT0/1, MDM0/1 (BACKANNOTATION.md).

    python3 scripts/l2_slot/s16_core_ref.py   -> macros/s16_core/netlist/source/s16_core.cdl (M cards, KLayout LVS)
                                                 macros/s16_core/netlist/source/s16_core.spice (X cards, ngspice)
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "macros", "s16_core", "netlist", "source")
PORTS = ["vdd", "vss", "vref_rb", "ivcm", "vcm_rb", "en5", "en5_b", "iout1", "iout2", "d0", "d1", "d2", "vpcl",
         "vpc_bg", "vpg_bg", "selbg", "selbg_b", "oa5", "oa5_b", "bg5"]

P, N = "pfet_06v0", "nfet_06v0"
# name, d, g, s, b, model, W, L, nf (nf: as the schematic; KLayout compares total W with combine=true)
DEV = [
    # oa_core_pd
    ("P0", "vpg_oa", "vpg_oa", "vdd", "vdd", P, 4, 4, 1), ("P0C", "vpc_oa", "vpc_oa", "vpg_oa", "vdd", P, 1, 1, 1),
    ("P8", "c8", "vpg_oa", "vdd", "vdd", P, 32, 4, 8), ("P8C", "vnc", "vpc_oa", "c8", "vdd", P, 8, 1, 2),
    ("P2", "c2", "vpg_oa", "vdd", "vdd", P, 8, 4, 2), ("P2C", "vbr", "vpc_oa", "c2", "vdd", P, 2, 1, 1),
    ("M11", "vnc", "vnc", "vss", "vss", N, 45, 2, 9), ("M10", "d10", "vnc", "vres", "vss", N, 90, 2, 18),
    ("MC10", "vpc_oa", "vbr", "d10", "vss", N, 10, 1, 1),
    ("MCS", "vbr", "vbr", "vss", "vss", N, 2, 17.5, 2), ("MCL", "vres", "vbr", "vss", "vss", N, 2, 17.5, 2),
    ("MS1A", "ms1", "oa5_b", "vdd", "vdd", P, 0.5, 50, 1), ("MS1B", "ks_oa", "oa5_b", "ms1", "vdd", P, 0.5, 50, 1),
    ("MS2", "ks_oa", "vbr", "vss", "vss", N, 10, 1, 1), ("MS3", "vpc_oa", "ks_oa", "vss", "vss", N, 0.5, 2, 1),
    ("SVPG", "vpg_oa", "oa5", "vdd", "vdd", P, 1, 1, 1), ("SKS", "ks_oa", "oa5_b", "vss", "vss", N, 1, 1, 1),
    # bias_dist_pd, OA legs, switches
    ("PO0", "co0", "vpg_oa", "vdd", "vdd", P, 80, 4, 20), ("POC0", "d0", "vpc_oa", "co0", "vdd", P, 20, 1, 5),
    ("PS0", "iout0", "en5_b", "d0", "vdd", P, 4, 1, 1),
    ("PO1", "co1", "vpg_oa", "vdd", "vdd", P, 80, 4, 20), ("POC1", "d1", "vpc_oa", "co1", "vdd", P, 20, 1, 5),
    ("PS1", "iout1", "en5_b", "d1", "vdd", P, 4, 1, 1),
    ("PO2", "co2", "vpg_oa", "vdd", "vdd", P, 80, 4, 20), ("POC2", "d2", "vpc_oa", "co2", "vdd", P, 20, 1, 5),
    ("PS2", "iout2", "en5_b", "d2", "vdd", P, 4, 1, 1),
    ("TSN", "vpc_bg", "selbg", "vpcl", "vss", N, 1, 1, 1), ("TSP", "vpc_bg", "selbg_b", "vpcl", "vdd", P, 1, 1, 1),
    ("SPU", "vpcl", "selbg", "vdd", "vdd", P, 1, 1, 1),
    # bg_core_pd: SPG
    ("SPG", "vpg_bg", "bg5", "vdd", "vdd", P, 1, 1, 1),
    # bias_tree_rb
    ("TGN", "iout0", "en5", "ni", "vss", N, 1, 1, 1), ("TGP", "ni", "en5_b", "iout0", "vdd", P, 1, 1, 1),
    ("TDN", "ni", "en5_b", "vss", "vss", N, 1, 1, 1), ("NI", "ni", "ni", "vss", "vss", N, 6, 6, 5),
    ("NBP", "vbp", "ni", "vss", "vss", N, 2.4, 6, 2), ("BP", "vbp", "vbp", "vdd", "vdd", P, 8, 4, 1),
    ("PBNC", "vbnc", "vbp", "vdd", "vdd", P, 8, 4, 1), ("BNC", "vbnc", "vbnc", "vss", "vss", N, 1, 15, 1),
    # vcm_rb (without RVCM)
    ("BT", "bt", "vbp", "vdd", "vdd", P, 20, 4, 2), ("BA", "bd", "ivcm", "bt", "bt", P, 20, 1, 2),
    ("BB", "vcm_rb", "vcm_rb", "bt", "bt", P, 20, 1, 2), ("BD", "bd", "bd", "vss", "vss", N, 6, 6, 4),
    ("BM", "vcm_rb", "bd", "vss", "vss", N, 6, 6, 4), ("SPDC", "vcm_rb", "en5_b", "vss", "vss", N, 1, 1, 1),
    # vref_s2d_rb
    ("F", "vdd", "vbnc", "vref_rb", "vss", N, 40, 2, 4), ("SF", "vref_rb", "ni", "vss", "vss", N, 2, 6, 2),
    ("SPDR", "vref_rb", "en5_b", "vss", "vss", N, 1, 1, 1),
    # dummies as drawn by the primitives
    ("DOAE", "vdd", "vdd", "vdd", "vdd", P, 24, 4, 6),      # pmos_oa_mirror row ends (6 x 4/4)
    ("DOAP0", "vpg_oa", "vdd", "vdd", "vdd", P, 4, 4, 1),   # pmos_oa_mirror, beside P0
    ("DNPR", "vres", "vnc", "vres", "vss", N, 10, 2, 2),    # oa_npair_slot ends (on vres)
    ("DTRI", "vbr", "vbr", "vbr", "vss", N, 2, 17.5, 2),    # oa_triode_slot ends (on vbr)
    ("DNRB", "vss", "ni", "vss", "vss", N, 2.4, 6, 2),      # nmirror_rb_slot ends
    ("DNBD", "vss", "bd", "vss", "vss", N, 3, 6, 2),        # nmirror_bd_slot ends
    ("DFLD", "vdd", "vbnc", "vdd", "vss", N, 20, 2, 2),     # nfold_rb_slot ends (on vdd)
    ("DTL", "vdd", "vbp", "vdd", "vdd", P, 8, 4, 8),        # pmos_rb_tails ends (2 x 4/4)
]
CAPS = [("CB", "vcm_rb", "vss", "cap_nmos_06v0_b", 12, 12)]


def write():
    os.makedirs(OUT, exist_ok=True)
    head = ["* s16_core: slot circuits under papst_text (session l2-slot), generated by scripts/l2_slot/s16_core_ref.py",
            "* from claude/g2-slot @ cd9e1fb (DEVICES.md v4); see the docstring of that script"]
    with open(os.path.join(OUT, "s16_core.cdl"), "w") as f:
        f.write("\n".join(head) + "\n")
        f.write(f".subckt s16_core {' '.join(PORTS)}\n")
        for n, d, g, s, b, m, w, l, nf in DEV:
            f.write(f"M{n} {d} {g} {s} {b} {m} W={w:g}u L={l:g}u\n")
        for n, a, b, m, w, l in CAPS:
            f.write(f"C{n} {a} {b} {m} W={w:g}u L={l:g}u\n")
        f.write(".ends s16_core\n")
    with open(os.path.join(OUT, "s16_core.spice"), "w") as f:
        f.write("\n".join(head) + "\n")
        f.write(f".subckt s16_core {' '.join(PORTS)}\n")
        for n, d, g, s, b, m, w, l, nf in DEV:
            f.write(f"X{n} {d} {g} {s} {b} {m} W={w:g}u L={l:g}u nf={nf}\n")
        for n, a, b, m, w, l in CAPS:
            f.write(f"X{n} {a} {b} {m} c_width={w:g}u c_length={l:g}u\n")
        f.write(".ends s16_core\n")


if __name__ == "__main__":
    write()
    print(f"{len(DEV)} MOS + {len(CAPS)} capacitor, ports {len(PORTS)}")
