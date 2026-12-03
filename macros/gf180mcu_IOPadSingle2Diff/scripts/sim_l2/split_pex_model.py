#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Deck model of the split input pad from both extracted parts (session l2-input-pad): the acceptance deck's DUT
gf180mcu_IOPadSingle2Diff with its 12 pins, holding the extracted pad part and the extracted slot part, joined as
g2-input-pad's s2d_sys (98cbd21c): vdd = DVDD, vss = DVSS; the seven core-edge nets between them.

The wiring between the parts is l2-slot's (slot_16), not drawn yet; estimated [I]: CW_OUT on outp and outn each
(the branch of about 100 um Metal3 down l2-slot's lane to s16_ctrl's switches, the 4.2 um stubs, the switches'
diffusion), CW_STUB on x, y, vbp, vcm (4.2 um Metal2 stubs). Both are parameters of the model (.param).

Inputs: verification/gf180mcu_IOPadSingle2Diff/pex/gf180mcu_IOPadSingle2Diff_pex.spice (pad part) and
verification/s2d_slot/pex/s2d_slot_pex.spice (slot part), both from pex_magic.sh; their subcircuits are renamed
(s2d_padpart, s2d_padpart_pex, s2d_slotpart, s2d_slotpart_pex) so that nothing clashes with the deck's DUT.
Writes verification/acceptance/models/gf180mcu_IOPadSingle2Diff_pexsplit.spice (run_deck.py --model pexsplit).

usage: split_pex_model.py [cw_out_fF] [cw_stub_fF] [--slot <slot pex.spice>] [--out <model.spice>]   (default 20 1)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.abspath(os.path.join(HERE, "../.."))
PAD = os.path.join(MAC, "verification/gf180mcu_IOPadSingle2Diff/pex/gf180mcu_IOPadSingle2Diff_pex.spice")
SLOT = os.path.join(MAC, "verification/s2d_slot/pex/s2d_slot_pex.spice")
OUT = os.path.join(MAC, "verification/acceptance/models/gf180mcu_IOPadSingle2Diff_pexsplit.spice")


def renamed(path, old, new):
    t = open(path).read()
    t = re.sub(rf"\b{old}_pex\b", f"{new}_pex", t)
    t = re.sub(rf"(^\.(?:subckt|ends)\s+){old}\b", rf"\g<1>{new}", t, flags=re.M)
    return t


def main():
    global SLOT, OUT
    args = sys.argv[1:]
    for opt in ("--slot", "--out"):
        if opt in args:
            k = args.index(opt)
            v = os.path.abspath(args[k + 1])
            del args[k:k + 2]
            if opt == "--slot":
                SLOT = v
            else:
                OUT = v
    cw_out = float(args[0]) if len(args) > 0 else 20.0
    cw_stub = float(args[1]) if len(args) > 1 else 1.0
    pad = renamed(PAD, "gf180mcu_IOPadSingle2Diff", "s2d_padpart")
    slot = renamed(SLOT, "s2d_slot", "s2d_slotpart")
    rel = lambda p: os.path.relpath(p, os.path.abspath(os.path.join(MAC, "../..")))  # noqa: E731
    with open(OUT, "w") as f:
        f.write("* gf180mcu_IOPadSingle2Diff, SPLIT: extracted pad part + extracted slot part (session l2-input-pad,\n"
                "* scripts/sim_l2/split_pex_model.py). Joined as g2-input-pad's s2d_sys (98cbd21c). Inputs:\n"
                f"* {rel(PAD)}\n* {rel(SLOT)}\n"
                f"* Wiring between the parts (l2-slot's, not drawn yet) estimated [I]: {cw_out} fF on outp and on outn,"
                f" {cw_stub} fF on x y vbp vcm.\n")
        f.write(f".param cw_out={cw_out}f cw_stub={cw_stub}f\n")
        f.write(".subckt gf180mcu_IOPadSingle2Diff DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b\n"
                "Xpad DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y s2d_padpart\n"
                "Xslot DVDD DVSS iref en_3v3 en_3v3_b vcm vbp x y outp outn s2d_slotpart\n"
                "Cwop outp DVSS {cw_out}\nCwon outn DVSS {cw_out}\n"
                "Cwx x DVSS {cw_stub}\nCwy y DVSS {cw_stub}\nCwvbp vbp DVSS {cw_stub}\nCwvcm vcm DVSS {cw_stub}\n"
                ".ends gf180mcu_IOPadSingle2Diff\n\n")
        f.write("* ---- pad part (pex_magic.sh, pin order DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y)\n")
        f.write(pad + "\n")
        f.write("* ---- slot part (pex_magic.sh, pin order vdd vss iref en_3v3 en_3v3_b vcm vbp x y outp outn)\n")
        f.write(slot + "\n")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
