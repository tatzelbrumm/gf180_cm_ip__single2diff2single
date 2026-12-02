#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
"""std_tiel_4: output level at 3.0 / 3.3 V with a 1 uA load."""
from tb_tie import tie_tb
tie_tb("std_tiel_4", "ZERO")
