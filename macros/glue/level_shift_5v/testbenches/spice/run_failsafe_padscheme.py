#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""level_shift_5v in the enable scheme of docs/migration/g2-slot/INTERFACE.md (inverters on the pads' always-on VDD)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../scripts"))
from tb_levelshift import failsafe_padscheme
failsafe_padscheme("level_shift_5v", lambda vh: "X1 inn inp out vh 0 level_shift_5v\n")
