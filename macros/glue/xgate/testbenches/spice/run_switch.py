#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""xgate: on-resistance and leakage over the signal range, vdd 3.0 / 3.3 / 5.0 / 5.5 V, all corners and temperatures.
ena / ena_b are ideal sources at vdd / 0 (on) and 0 / vdd (off): xgate has no level shifter of its own."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
from tb_switch import switch_tb


def dut(on, vdd):
    ena, enab = (vdd, 0) if on else (0, vdd)
    # xgate ports: ena_b vdd in out vss ena
    return f"Vdd vdd 0 {vdd}\nVena ena 0 {ena}\nVenab enab 0 {enab}\nX1 enab vdd in out 0 ena xgate\n"


switch_tb("xgate", dut, title="Transmission gate nfet_05v0 W 2 / L 0.6 um parallel to pfet_05v0 W 2 / L 0.5 um; "
          "enables ena (to the NMOS gate) and ena_b (to the PMOS gate) at the vdd level.")
