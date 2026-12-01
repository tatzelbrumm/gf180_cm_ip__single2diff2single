#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
"""sw_lvl_shift: thresholds, delays, static current over vddh 3.0 / 3.3 / 5.0 / 5.5 V and vddl 3.0 / 3.3 V; fail-safe."""
from tb_levelshift import levelshift_tb, failsafe


def dut(vh):
    # sw_lvl_shift ports (schematic): in_p in_n out outn avdd avss
    return "X1 inp inn out outn vh 0 sw_lvl_shift\nCon outn 0 20f\n"


T = ("Differential-input latch level shifter of the harness's analog switches (cross-coupled pfet_05v0 0.5/0.5 um, "
     "pull-down nfet_05v0 2/0.6 um), buffered outputs out and outn; supply avdd only.")
levelshift_tb("sw_lvl_shift", dut, T)
failsafe("sw_lvl_shift", dut, T)
