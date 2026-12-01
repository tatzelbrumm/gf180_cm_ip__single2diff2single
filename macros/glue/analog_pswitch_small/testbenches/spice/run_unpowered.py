#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
from tb_switch import unpowered_tb
"""analog_pswitch_small unpowered: dvdd and enable at 0 V, avdd = the dead rail."""
unpowered_tb("analog_pswitch_small", "X1 0 0 dead in 0 0 out analog_pswitch_small\n")
