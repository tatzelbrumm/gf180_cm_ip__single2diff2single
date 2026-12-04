#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Deck model of the DELIVERED split input pad, both parts extracted with R and C (session l2-input-pad, task V).
The acceptance deck's DUT gf180mcu_IOPadSingle2Diff with its 12 pins, holding
- the pad part: pads/gf180mcu_IOPadSingle2Diff of the hand-off package (gf180_cm_slot16 914eea3; the same bytes in
  handoff/gf180_cm_slot16/ on migration), extracted by rcx_magic.sh -> verification/delivered/rcx_pad/;
- the slot part: cell s2d_slot of the delivered final/gds/slot_16.gds (md5 05e0f3ab...), extracted by rcx_magic.sh ->
  verification/delivered/rcx_s2d_slot/;
joined as the migration schematic s2d_sys: vdd = DVDD, vss = DVSS, the seven core-edge nets between the parts.

The wiring between the parts is slot_16's top-level routing (l2-slot), which is not in either extracted cell; it is
estimated [I] as before (split_pex_model.py): CW_OUT on outp and outn each, CW_STUB on x, y, vbp, vcm (.param, so a
run can change them; task V row 5 delivers the extracted slot).

usage: split_rcx_model.py [--out <model.spice>] [cw_out_fF] [cw_stub_fF]   (default 20 1)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.abspath(os.path.join(HERE, "../.."))
REPO = os.path.abspath(os.path.join(MAC, "../.."))
PAD = os.path.join(MAC, "verification/delivered/rcx_pad/gf180mcu_IOPadSingle2Diff_rcx.spice")
SLOT = os.path.join(MAC, "verification/delivered/rcx_s2d_slot/s2d_slot_rcx.spice")
OUT = os.path.join(MAC, "verification/cace/models/gf180mcu_IOPadSingle2Diff_rcx.spice")


def renamed(path, old, new):
    t = open(path).read()
    t = re.sub(rf"\b{old}_rcx\b", f"{new}_rcx", t)
    t = re.sub(rf"(^\.(?:subckt|ends)\s+){old}\b", rf"\g<1>{new}", t, flags=re.M)
    return t


def main():
    global OUT
    args = sys.argv[1:]
    if "--out" in args:
        k = args.index("--out")
        OUT = os.path.abspath(args[k + 1])
        del args[k:k + 2]
    cw_out = float(args[0]) if len(args) > 0 else 20.0
    cw_stub = float(args[1]) if len(args) > 1 else 1.0
    pad = renamed(PAD, "gf180mcu_IOPadSingle2Diff", "s2d_padpart")
    slot = renamed(SLOT, "s2d_slot", "s2d_slotpart")
    rel = lambda p: os.path.relpath(p, REPO)  # noqa: E731
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write("* gf180mcu_IOPadSingle2Diff, DELIVERED SPLIT, both parts extracted with R and C (session l2-input-pad,\n"
                "* scripts/sim_l2/split_rcx_model.py). Joined as the migration schematic s2d_sys. Inputs:\n"
                f"* {rel(PAD)}\n* {rel(SLOT)}\n"
                f"* Wiring between the parts (slot_16 top level) estimated [I]: {cw_out} fF on outp and on outn,"
                f" {cw_stub} fF on x y vbp vcm.\n")
        f.write(f".param cw_out={cw_out}f cw_stub={cw_stub}f\n")
        f.write(".subckt gf180mcu_IOPadSingle2Diff DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b\n"
                "Xpad DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y s2d_padpart\n"
                "Xslot DVDD DVSS iref en_3v3 en_3v3_b vcm vbp x y outp outn s2d_slotpart\n"
                "Cwop outp DVSS {cw_out}\nCwon outn DVSS {cw_out}\n"
                "Cwx x DVSS {cw_stub}\nCwy y DVSS {cw_stub}\nCwvbp vbp DVSS {cw_stub}\nCwvcm vcm DVSS {cw_stub}\n"
                ".ends gf180mcu_IOPadSingle2Diff\n\n")
        f.write("* ---- pad part (rcx_magic.sh, pin order DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y)\n")
        f.write(pad + "\n")
        f.write("* ---- slot part (rcx_magic.sh, pin order vdd vss iref en_3v3 en_3v3_b vcm vbp x y outp outn)\n")
        f.write(slot + "\n")
    print("wrote", rel(OUT))


if __name__ == "__main__":
    main()
