#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
"""std_nor2_2 at 3.0 / 3.3 V, input A switching, B = 0 (non-controlling)."""
from tb_gate import gate_tb
gate_tb("std_nor2_2", lambda v: "X1 vdd 0 a 0 y std_nor2_2\n", [3.0, 3.3], True, "20f",
        "Avalon nor2_2 with tap_2; ports VDD VSS A B Y; A switching, B at 0. 3.0 and 3.3 V only.")
