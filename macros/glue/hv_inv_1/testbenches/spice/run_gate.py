#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
"""hv_inv_1: 5 V inverter (pfet_05v0 2/0.5, nfet_05v0 1/0.6) at 3.0 / 3.3 / 5.0 / 5.5 V."""
from tb_gate import gate_tb
gate_tb("hv_inv_1", lambda v: "X1 vdd a y 0 hv_inv_1\n", [3.0, 3.3, 5.0, 5.5], True, "20f",
        "5 V inverter pfet_05v0 W 2 / L 0.5 um, nfet_05v0 W 1 / L 0.6 um; ports vdd A X vss.")
