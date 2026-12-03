#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Cells of the output pad split (docs/migration/l2-output-pad/PARTITION_75UM.md, FLOORPLAN_SPLIT.md), output
macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims/:

  option (c), G+AB + XPS (owner 3 Dec ~14:10; the default): the divided cells of plan_split_cells.py, made with the
      owners' generators and parameters, only the device lists divided: d2s_pab_pad, d2s_nab_pad, d2s_psw_pad,
      d2s_nsw_pad, d2s_npdh30 (XPDH1 / XPDH2 0.5 / 30, the sheet since 3165a258) in the pad part; d2s_pab_slot,
      d2s_nab_slot, d2s_pbpc, d2s_nmisc4 in d2s_slot
  --g7, cut G7 (kept, not in use since the owner's reversal): d2s_psa (XSA) and d2s_psw4 (XSABP, XBPC), d2s_psw3
      divided

    export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    python3 scripts/l2_output_pad/split_cells.py [--g7]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cells as C  # noqa: E402
import pmos_slot  # noqa: E402


def main_g7():
    C.pmos("switch", pmos_slot.switch_row, [("XSA", 2.0, 0.7, "vdd", "a", "en_hvd")], "d2s_psa")
    C.pmos("switch", pmos_slot.switch_row, [("XSABP", 1.0, 0.7, "vdd", "vabp", "en_hvd"),
                                            ("XBPC", 1.0, 4.0, "vdd", "vbpc", "vbpc")], "d2s_psw4")


PRIMS = os.path.join(C.R, "macros", "gf180mcu_IOPadDiff2Single", "layout", "klayout", "prims")


def main():
    import plan_split_cells as P      # (sets cells.OUT to the plan folder on import: set it back)
    P.C.OUT = PRIMS
    P.main()


if __name__ == "__main__":
    C.OUT = PRIMS
    main_g7() if "--g7" in sys.argv else main()
