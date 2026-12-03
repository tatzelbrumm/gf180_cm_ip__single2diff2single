#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""level_shift_5v: thresholds, delays, static current over vddh 3.0 / 3.3 / 5.0 / 5.5 V and vddl 3.0 / 3.3 V,
all corners and temperatures; then the fail-safe check (slot's 3.3 V off, ring up)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
from tb_levelshift import levelshift_tb, failsafe


def dut(vh):
    # level_shift_5v ports: in_n in_p out vdd vss
    return "X1 inn inp out vh 0 level_shift_5v\n"


T = ("Differential-input latch level shifter (cross-coupled pfet_05v0 1 um / 0.5 um x2, pull-down nfet_05v0 4 um / 0.6 um x2) "
     "with two inverter stages to out; supply vdd only, no low-voltage supply.")
if "failsafe" not in sys.argv[1:]:     # `run_levelshift.py failsafe`: the fail-safe part only
    levelshift_tb("level_shift_5v", dut, T)
failsafe("level_shift_5v", dut, T)
