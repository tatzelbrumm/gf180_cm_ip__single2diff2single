#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
"""analog_pswitch_small: on-resistance and leakage over the signal range 0 .. avdd, avdd 3.0 / 3.3 / 5.0 / 5.5 V, all corners and
temperatures; enable at dvdd = 3.0 V (the 3.3 V logic at its lowest; the switch gates are driven from avdd by the
cell's own level shifter, so dvdd does not set the on-resistance)."""
from tb_switch import switch_tb


def dut(on, vdd):
    en = 3.0 if on else 0.0
    # ports: dvdd dvss avdd in avss enable out
    return f"Vdvdd dvdd 0 3.0\nVavdd avdd 0 {vdd}\nVen en 0 {en}\nX1 dvdd 0 avdd in 0 en out analog_pswitch_small\n"


switch_tb("analog_pswitch_small", dut, note="Supplies: dvdd = 3.0 V (logic), avdd swept; the signal range is 0 .. avdd.")
