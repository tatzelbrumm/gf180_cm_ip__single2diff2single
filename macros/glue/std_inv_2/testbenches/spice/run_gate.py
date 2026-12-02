#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
"""std_inv_2 (Avalon inv_2 + tap_2) at 3.0 / 3.3 V: threshold, delays, static current."""
from tb_gate import gate_tb
gate_tb("std_inv_2", lambda v: "X1 vdd 0 a y std_inv_2\n", [3.0, 3.3], True, "20f",
        "Avalon gf180mcu_as_sc_mcu7t3v3__inv_2 with tap_2; ports VDD VSS A Y. 3.3 V devices: 3.0 and 3.3 V only.")
