#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""lvlshift_up (PDK gf180mcu_ocd_io): thresholds, delays, static current over vddh 3.0 / 3.3 / 5.0 / 5.5 V and
vddl 3.0 / 3.3 V, all corners and temperatures; then the fail-safe check (slot's 3.3 V off, vddh up). The cell under
test is lvlshift_up_glue (the unchanged layout cell plus labels; same netlist). IN = in_p, INB = in_n from two
Avalon inv_2 on vddl (in io_lvlshft, INB comes from one 3.3 V inverter of IN: the same thing)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
import glue_sim as g
from tb_levelshift import levelshift_tb, failsafe

g.netlist = lambda cell: os.path.join(g.GLUE, "lvlshift_up", "netlist", "schematic", "lvlshift_up_glue_magic.spice")


def dut(vh):
    # lvlshift_up_glue ports: DVDD DVSS IN INB OUT
    return "X1 vh 0 inp inn out lvlshift_up_glue\n"


T = ("Latch core of the PDK pad library's level shifter io_lvlshft: nfet_06v0 / pfet_06v0 W 1.5 / L 0.7 um, cross-coupled "
     "PMOS, no output buffer (OUT is a latch node); supply DVDD only.")
if "failsafe" not in sys.argv[1:]:     # `run_levelshift.py failsafe`: the fail-safe part only
    levelshift_tb("lvlshift_up", dut, T)
failsafe("lvlshift_up", dut, T)
