#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
from tb_switch import unpowered_tb
"""xgate unpowered: vdd, ena, ena_b at 0 V."""
unpowered_tb("xgate", "X1 0 dead in out 0 0 xgate\n")
