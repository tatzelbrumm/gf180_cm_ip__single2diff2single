#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
"""std_nand2_2 at 3.0 / 3.3 V, input A switching, B = VDD (non-controlling)."""
from tb_gate import gate_tb
gate_tb("std_nand2_2", lambda v: "X1 vdd 0 a vdd y std_nand2_2\n", [3.0, 3.3], True, "20f",
        "Avalon nand2_2 with tap_2; ports VDD VSS A B Y; A switching, B at VDD. 3.0 and 3.3 V only.")
