#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""gate_drive_3v3: 3.3 V inverting driver (Avalon inv_2, then 11/8 um and 44/32 um 3.3 V stages), 1 pF load."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
from tb_gate import gate_tb
gate_tb("gate_drive_3v3", lambda v: "X1 vdd 0 y a gate_drive_3v3\n", [3.0, 3.3], True, "1p",
        "3.3 V inverting driver: Avalon inv_2, then two inverters (pfet_03v3 11.04 / nfet_03v3 8 um and the output "
        "stage 44.16 / 32 um, L 0.28 um); out = NOT in; ports dvdd dvss out in. 3.3 V devices: supplies 3.0 and 3.3 V "
        "only. Tolerances relaxed to reltol 1e-3, abstol 1e-12 (with the defaults of tb_gate.py ngspice stopped on "
        "'timestep too small' at the output stage's edges).",
        opts=".option gmin=1e-15 reltol=1e-3 abstol=1e-12 vntol=1e-6\n")
