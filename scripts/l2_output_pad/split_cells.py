#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Cells of the output pad split (docs/migration/l2-output-pad/PARTITION_75UM.md, FLOORPLAN_SPLIT.md), output
macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims/:

  option (c), G+AB + XPS (owner 3 Dec ~14:10; the default): the divided cells of plan_split_cells.py, made with the
      owners' generators and parameters, only the device lists divided: d2s_pab_pad, d2s_nab_pad, d2s_psw_pad,
      d2s_nsw_pad, d2s_npdh30 (XPDH1 / XPDH2 0.5 / 30, the sheet since 3165a258) in the pad part; d2s_pab_slot,
      d2s_nab_slot, d2s_pbpc, d2s_nmisc4 in d2s_slot. XPS is not in the switch row d2s_psw_pad but its own cell
      d2s_pps (multi-finger, width XPS_W, default 40 um = 5 x 8 um, the sheet since 1ec72d79), so that its width can change
      without moving other cells
  --g7, cut G7 (kept, not in use since the owner's reversal): d2s_psa (XSA) and d2s_psw4 (XSABP, XBPC), d2s_psw3
      divided

    export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    [XPS_W=<um>] [SPLIT_PRIMS=<dir>] python3 scripts/l2_output_pad/split_cells.py [--g7]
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


PRIMS = os.environ.get("SPLIT_PRIMS") or os.path.join(C.R, "macros", "gf180mcu_IOPadDiff2Single", "layout", "klayout",
                                                     "prims")


XPS_W = float(os.environ.get("XPS_W", "40"))    # the sheet: 40u / 0.7u nf 5 (g2-output-pad 1ec72d79, migration a315b53d)


def pass_switch(w=XPS_W, name="d2s_pps"):
    """XPS on its own (coordinator 3 Dec 14:32: XPS may get wider): PMOS a - ag, gate en_bdp, two fingers of 4 um
    at 8 um, fingers of 8 um from 16 um on (the room above is used before the room to the right: at 32 um, 8 x 4 um left
    the OP-gate net ag unrouted, 4 x 8 um routes), alternating ag / a (ag outside), own n-well and n+ ring on DVDD
    (mos_array, as d2s_nsw_pad). Width 3.12 + 1.30 nf um, height 9.61 um (4 um fingers) / 13.61 um (8 um fingers)."""
    from mos_array import ArraySpec, Segment
    wf = 4.0 if w < 16.0 else 8.0
    nf = max(1, int(round(w / wf)))
    sds = ["ag" if k % 2 == 0 else "a" for k in range(nf + 1)]
    C.nmos(ArraySpec(name=name, rows=[[Segment(sds, ["en_bdp"] * nf, w=wf, l=0.7)]], w=wf, l=0.7, polarity="p",
                     ring_net="vdd"))


def main():
    import plan_split_cells as P      # (sets cells.OUT to the plan folder on import: set it back)
    P.C.OUT = PRIMS
    P.main()
    for ext in ("gds", "json", "spice"):    # the L 50 plan cell: not used (d2s_npdh30 is the sheet since 3165a258)
        f = os.path.join(PRIMS, f"d2s_npdh.{ext}")
        if os.path.exists(f):
            os.remove(f)
    # XPS out of the switch row (its W set the row's height): d2s_psw_pad keeps XSA XSABP XPIP, XPS is d2s_pps
    C.OUT = PRIMS
    C.pmos("switch", pmos_slot.switch_row, [("XSA", 2.0, 0.7, "vdd", "ag", "en_hvd"),
                                            ("XSABP", 1.0, 0.7, "vdd", "vabp", "en_hvd"),
                                            ("XPIP", 2.0, 0.7, "vdd", "en_bdp", "en_hvd")], "d2s_psw_pad")
    pass_switch()


if __name__ == "__main__":
    C.OUT = PRIMS
    main_g7() if "--g7" in sys.argv else main()
