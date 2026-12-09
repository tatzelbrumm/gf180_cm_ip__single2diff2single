#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Plan cells for the output pad split, option (c) G+AB + XPS (docs/migration/l2-output-pad/PARTITION_75UM.md):
the cells that the split divides, re-made with the same l1 generators and parameters (not modified, only called), so
that the floorplan uses true sizes. PLAN ONLY: the final cells follow the accepted sheets (g2-output-pad) and their
owners (l1-pmos-arrays: pmos_d2s_classab_tubs; l1-nmos-arrays: nab_d2s_pad; this session: d2s_psw3, d2s_nmisc3).

pad part
    d2s_pab_pad   ABP 8/1, RP2 6.5/1 (diode): pmos_d2s_classab_tubs without FPL (tub_row, n-wells on their sources)
    d2s_nab_pad   NCA 8/1 (4 x 2 um, gate vcn2), ABN 4/1, RN2 3.25/1 (diode): nab_d2s_pad without NCL / FNL
    d2s_psw_pad   XSA 2/0.7 (ag, en_hvd), XSABP 1/0.7 (vabp, en_hvd), XPIP 2/0.7 (en_bdp, en_hvd), XPS 8/0.7 (pass
                  switch a - ag, gate en_bdp): switch_row, one n-well on DVDD
    d2s_nsw_pad   XSB 2/0.7 (b, en_bdp), XSABN 1/0.7 (vabn, en_bdp), XPIN 1/0.7 (en_bdp, en_hvd)
    d2s_npdh      XPDH1 / XPDH2 0.5/50 in series (pull-down on en_hvd), one per row
    d2s_npdh30    the same at L 30 (fits D2 turned; the plan uses this one)
slot part
    d2s_pab_slot  FPL 8/1 (tub)
    d2s_nab_slot  NCL 8/1 (4 x 2 um, gate vcn2), FNL 12/1 (3 x 4 um, gate vabn)
    d2s_pbpc      XBPC 1/4 (vbpc diode): what stays of d2s_psw3
    d2s_nmisc4    d2s_nmisc3 without SABN

    export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    python3 scripts/l2_output_pad/plan_split_cells.py   ->  macros/gf180mcu_IOPadDiff2Single/layout/plan/prims/
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cells as C  # noqa: E402

C.OUT = os.path.join(C.R, "macros", "gf180mcu_IOPadDiff2Single", "layout", "plan", "prims")
from mos_array import ArraySpec, Segment  # noqa: E402
from nmos_arrays import finger_row  # noqa: E402
import pmos_slot  # noqa: E402


def main():
    os.makedirs(C.OUT, exist_ok=True)
    # pad part
    C.pmos("tub", pmos_slot.tub_row, [("ABP", 8.0, 1.0, 1, False), ("RP2", 6.5, 1.0, 1, True)], "d2s_pab_pad")
    dA = dict(A=dict(s="nda", d="a", g="vcn2"))
    C.nmos(ArraySpec(name="d2s_nab_pad", rows=[
        finger_row(list("AAAA"), dA, dummy_gate="vcn2", dummy_strip="vss"),
        [Segment(["vss", "vss"], ["vss"], w=4.0), Segment(["b", "nda"], ["vabn"], w=4.0),
         Segment(["dabn", "vabn"], ["vabn"], w=3.25), Segment(["vss", "vss"], ["vss"], w=3.25)]],
        w=2.0, l=1.0, polarity="n", ring_net="vss"))
    C.pmos("switch", pmos_slot.switch_row, [("XSA", 2.0, 0.7, "vdd", "ag", "en_hvd"),
                                            ("XSABP", 1.0, 0.7, "vdd", "vabp", "en_hvd"),
                                            ("XPIP", 2.0, 0.7, "vdd", "en_bdp", "en_hvd"),
                                            ("XPS", 8.0, 0.7, "ag", "a", "en_bdp")], "d2s_psw_pad")
    C.nmos(ArraySpec(name="d2s_nsw_pad", rows=[[Segment(["b", "vss"], ["en_bdp"], w=2.0, l=0.7),
                                                Segment(["vss", "vabn"], ["en_bdp"], w=1.0, l=0.7),
                                                Segment(["vss", "en_bdp"], ["en_hvd"], w=1.0, l=0.7)]],
                     w=1.0, l=0.7, polarity="n", ring_net="vss"))
    C.nmos(ArraySpec(name="d2s_npdh", rows=[[Segment(["en_hvd", "pdh"], ["en_hvd"], w=0.5, l=50.0)],
                                            [Segment(["vss", "pdh"], ["en_hvd"], w=0.5, l=50.0)]],
                     w=0.5, l=50.0, polarity="n", ring_net="vss"))
    # L 30 instead of 50 (as XPDE1 / XPDE2 in the 155 um layout, BACKANNOTATION.md): the L 50 cell (55.5 um wide, Metal2
    # buses over its whole width) fits no free rectangle of the pad without crossing the CDM block's Metal2 or a lane;
    # the L 30 cell fits D2 turned by 90 deg
    C.nmos(ArraySpec(name="d2s_npdh30", rows=[[Segment(["en_hvd", "pdh"], ["en_hvd"], w=0.5, l=30.0)],
                                              [Segment(["vss", "pdh"], ["en_hvd"], w=0.5, l=30.0)]],
                     w=0.5, l=30.0, polarity="n", ring_net="vss"))
    # slot part
    C.pmos("tub", pmos_slot.tub_row, [("FPL", 8.0, 1.0, 1, False)], "d2s_pab_slot")
    dL = dict(L=dict(s="ndl", d="l2", g="vcn2"))
    C.nmos(ArraySpec(name="d2s_nab_slot", rows=[
        finger_row(list("LLLL"), dL, dummy_gate="vcn2", dummy_strip="vss"),
        [Segment(["vss", "vss"], ["vss"], w=4.0), Segment(["l1", "ndl", "l1", "ndl"], ["vabn"] * 3, w=4.0),
         Segment(["vss", "vss"], ["vss"], w=4.0)]],
        w=2.0, l=1.0, polarity="n", ring_net="vss"))
    C.pmos("switch", pmos_slot.switch_row, [("XBPC", 1.0, 4.0, "vdd", "vbpc", "vbpc")], "d2s_pbpc")
    r0 = [Segment(["iref", "ni"], ["en_hv"], w=2.0, l=0.7),                        # TGN
          Segment(["iref", "vss", "ni"], ["en_b", "en_b"], w=1.0, l=0.7),          # TDI, TDN
          Segment(["en_hv", "vss", "en_hv", "vss", "en_hv"], ["en_b"] * 4, w=1.0, l=0.7),   # IEN 4 x 1 um
          Segment(["vss", "vbnc"], ["vbnc"], w=1.0, l=12.0),                        # BNC
          Segment(["vss", "dc1", "dc2", "vcn2"], ["dc1", "dc2", "vcn2"], w=2.0, l=2.0)]   # DC1..DC3
    r1 = [Segment(["pde", "en_3v3"], ["en_3v3"], w=0.5, l=50.0)]
    r2 = [Segment(["vss", "pde"], ["en_3v3"], w=0.5, l=50.0)]
    C.nmos(ArraySpec(name="d2s_nmisc4", rows=[r0, r1, r2], w=1.0, l=0.7, polarity="n", ring_net="vss"))


if __name__ == "__main__":
    main()
