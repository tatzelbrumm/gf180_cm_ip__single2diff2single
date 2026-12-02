#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""ls_up_fs: fail-safe and function over vddh 3.0 / 3.3 / 5.0 / 5.5 V, all corners and temperatures.

    run_lsfs.py              the cell (xschem netlist netlist/schematic/ls_up_fs_magic.spice): fail-safe + function
    run_lsfs.py nocap        the cell without XCX (fail-safe only): why XCX is there
    run_lsfs.py ingated      the leaker gates on `in` as in IHP (fail-safe + function): why they are on vss now
    run_lsfs.py ingated_nocap  both (fail-safe only)
Results: testbenches/spice/results/<tag>.md and .csv. Variants are derived from netlist/source/ls_up_fs.spice.
"""
import os, sys, re
here = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("LSFS_DUAL", "1")       # the cell has the complementary input in_b (2026-12-02)
sys.path.insert(0, os.path.join(here, "../../../scripts"))
from tb_lsfs import run_all
cell = os.path.abspath(os.path.join(here, "../.."))
mode = sys.argv[1] if len(sys.argv) > 1 else "cell"
T = ("Inputs in and in_b (in_b from a second Avalon inv_2 on the slot's 3.3 V). XN1 nfet_06v0 1/1 um; XN2 (in_b, pulls y low) "
     "nfet_06v0 2/1 um; leaker 10 x pfet_06v0 0.5/20 um in series, gates on vss; XPF pfet_06v0 0.5/5 um; XCX "
     "pfet_06v0 4/4 um as a capacitor from x to vddh; first inverter pfet_06v0 1/2 um + nfet_06v0 1/1 um; the other inverters pfet_06v0 2/1 um + nfet_06v0 1/1 um.")


def variant(nocap, ingated):
    src = open(os.path.join(cell, "netlist/source/ls_up_fs.spice")).read()
    if nocap:
        src = re.sub(r"^XCX .*$", "* XCX removed for this comparison", src, flags=re.M)
    if ingated:
        src = re.sub(r"^(XPL\d+ \S+) vss (\S+ vddh pfet_06v0)", r"\1 in \2", src, flags=re.M)
    os.makedirs(os.path.join(here, "runs"), exist_ok=True)
    p = os.path.join(here, "runs", f"ls_up_fs_{mode}.spice")
    open(p, "w").write(src)
    return p


if mode == "cell":
    run_all("ls_up_fs", os.path.join(cell, "netlist/schematic/ls_up_fs_magic.spice"), "ls_up_fs", T)
elif mode == "nocap":
    run_all("ls_up_fs", variant(True, False), "ls_up_fs_nocap", T + " **Without XCX** (comparison).", do_function=False)
elif mode == "ingated":
    run_all("ls_up_fs", variant(False, True), "ls_up_fs_ingated", T + " **Leaker gates on in** (IHP; comparison).")
elif mode == "ingated_nocap":
    run_all("ls_up_fs", variant(True, True), "ls_up_fs_ingated_nocap", T + " **Leaker gates on in, without XCX** (comparison).",
            do_function=False)
else:
    sys.exit(f"unknown mode {mode}")
