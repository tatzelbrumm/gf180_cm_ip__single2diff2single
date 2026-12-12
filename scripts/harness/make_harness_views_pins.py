#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""make_harness_views_pins.py: macros/gf180_cm_io/scripts/make_harness_views.py (g1-pad-devices' script, unchanged)
with core-side pin lists from a JSON file instead of its built-in CELLS (pin-list variants; session h-harness).

usage: PDK_ROOT=... PDK=gf180mcuD python3 -I scripts/harness/make_harness_views_pins.py <pins.json> <outdir> [<rtdir>]
       <pins.json>: {"<cell>": [["pin", "input|output|inout"], ...], ...}; keys starting with "_" are comments.
       Only the cells in the file are written. <outdir>, <rtdir> as for make_harness_views.py.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "macros", "gf180_cm_io", "scripts"))
import make_harness_views as mhv  # noqa: E402


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    pins = json.load(open(sys.argv[1]))
    mhv.CELLS.clear()
    mhv.CELLS.update({c: [tuple(p) for p in v] for c, v in pins.items() if not c.startswith("_")})
    sys.argv = [sys.argv[0]] + sys.argv[2:]
    mhv.main()


if __name__ == "__main__":
    main()
