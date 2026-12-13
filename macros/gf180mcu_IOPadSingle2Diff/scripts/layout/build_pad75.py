#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""gf180mcu_IOPadSingle2Diff, pad part of the split (owner 2026-12-03: "input pair in the 75um pad for now", option B
of docs/migration/l2-input-pad/PAD75_PROPOSAL.md; cells, ports and pins: SPLIT_PROPOSAL.md). Session l2-input-pad.

Base: the 75 x 350 um gutted input pad, variant with the resistor-and-diode block moved 19.6 um right
(macros/gf180_cm_io/layout/variants/cdm_right/gf180_cm_io__asig_in.gds.gz, g1-pad-devices), with the clamp gate ties
of s2d_pad_in (build_pad_in.py). Pad-local um, core edge y = 350.

  D0' (x 2.5..39.75): pmos_unit_array4_g53 (A1 A2 = u0 u1, F2 = u2, F1 = u3) with deg_r4_ab in its channel, lower
      left corner (X0, Y0). South channel (Metal1 tracks TS between the gate-tie bars and the array), north channel
      (Metal1 tracks TN between the array and the core-edge tap ring).
  Lanes: the south nets that must reach the north side climb beside the array. x, vcm, y on Metal1 tracks right of
      the array at equal pitch, vcm in the middle (x 38.9 / 39.8 / 40.7, between the array's Metal1 and the moved
      block's Metal1 at 42.41), switching to Metal2 at y Y_SW below the north channel; vref alone on a Metal1 track
      left of the array (x 2.0). So each bias line sees x and y alike or not at all: their coupling to the fold nodes
      cancels for the differential signal (first build: x -> vref 17.3 fF, nothing from y; vcm 11.8 / 16.3 fF).
  ana: south pin -> Metal2 riser at x X_ANA_S into the left end of the block's ana stub (y 292.1), 0.67 um clear of
      the y lane; north pin -> north track east to x 57.075 -> Metal2 down onto the top of the ana stub (y 309.8).
      ana is not a port.
  D1' (right of the PAD riser): rtie_pair at RTIE_AT; the pg bar is lengthened to its pg pin.
  Core-edge pins (Metal2 0.38 um, reaching y = 350, labels 36/10): outn 20, outp 25, vref 30, vbp 36.97 (the array's
      vbp line, straight up), vcm 39.8 (its lane, straight up), x 45, y 50.
Metal3 and above: only the Via2 taps (Metal3 pads) under the pad's own rails: DVDD for the array's vdd lines and
rtie_pair's dvdd end, DVSS for deg_r4_ab's body and rtie_pair's dvss end. No Metal3 wiring.
The pad is used as g1-pad-devices delivers it: its top and base cells are *_cdmr, every other cell has the PDK name
and the PDK content (scripts/layout/check_pdk_cells.py checks the result against gf180mcu_ocd_io.gds).

usage: build_pad75.py [out.gds.gz] [--pad <gds>]   (--pad: another copy of the same pad file; default macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz)
"""
import json
import os
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import l2lib as L  # noqa: E402
import build_pad_in  # noqa: E402
import build_pad_wide  # noqa: E402
from l2route import Inst, Router, PITCH, HW  # noqa: E402
import build_dda  # noqa: E402

ROOT = L.ROOT
PS = os.path.join(ROOT, "macros/passives/layout/gds")
# the 4-unit array of l1-pmos-arrays (af5c76d1, two contact rows on the tail-well rings: LU.7 >= 3 %)
ARR4 = os.path.join(ROOT, "macros/l1_pmos_primitives/layout/pmos_unit_array4_g53")
# g1-pad-devices' cdm_right pad with its own cell names (31a2a1c5): the top and base cells, whose content differs from
# the default pad's, are *_cdmr; all other cells keep the PDK names and content (check_pdk_cells.py)
PAD = os.path.join(ROOT, "macros/gf180_cm_io/layout/variants/cdm_right/gf180_cm_io__asig_in_cdmr.gds.gz")
PAD_CELL = "gf180_cm_io__asig_in_cdmr"
ABUT = (0.0, 0.0, 75.0, 350.0)
TOP = "gf180mcu_IOPadSingle2Diff"

X0, Y0 = 2.0, 215.5                 # array lower left (its COMP from x 3.01, inside D0'); south channel below it
RTIE_AT = (59.5, 214.0)             # right of the PAD riser (Metal2 x 56.1..58.1)
TS = [round(213.3 + PITCH * k, 3) for k in range(5)]        # south tracks (Metal1), above the ng bar (y 212.8)
TN = [round(340.75 + PITCH * k, 3) for k in range(6)]       # north tracks (Metal1), below the tap ring (y 348.945)
Y_SW = 335.0                        # lane: Metal1 below, Metal2 above
X_ANA_S = 41.75                     # ana riser (Metal2) from the south channel into the block's ana stub
X_LANE_W = 2.0                      # vref's lane left of the array (Metal1; pad ring Metal1 to x 0.41, array's 3.51)
ANA_STUB_S = 292.6                  # 0.5 um into the stub's horizontal part (y 292.1..294.6, x 39.33..57.575)
X_ANA_N, ANA_STUB_N = 57.075, 309.3  # top of the stub's vertical part (x 56.575..57.575, to y 309.805)

UNIT4 = build_pad_wide.UNIT4        # u0 u1 = A1 A2 (ana / vref), u2 = F2 (outn / vcm), u3 = F1 (vcm / outp)
NAME = {"voutn": "outn", "voutp": "outp"}
# south: track index and lane x (right lane: the lower the track, the further right its lane, so no Metal1
# crossings; vref goes west on the lowest track, which it shares with ana going east; track 1 stays empty, so that
# ana's track has no fold node beside it)
SOUTH = {"ana": (0, None), "vref": (0, X_LANE_W), "y": (2, 40.7), "vcm": (3, 39.8), "x": (4, 38.9)}
# north: track index; outp above vref and x (its riser at x 25 passes their pin stubs at 24.61 / 25.37); ana's
# only neighbour is vref; x and y next to each other
NORTH = {"ana": 0, "vref": 1, "x": 2, "y": 3, "outp": 4, "outn": 5}
CORE = {"outn": 20.0, "outp": 25.0, "vref": 30.0, "vbp": None, "vcm": 39.8, "x": 45.0, "y": 50.0}
DVDD_TAPS = (265.5, 273.5, 281.5, 297.5)      # Via2 on the array's vdd lines under the DVDD rails 262-285, 294-301


class Pad75:
    def __init__(self):
        self.b = L.Builder(TOP)
        self.r = Router(self.b)
        self.i = {}

    def build(self):
        """Pad + gate ties + rtie_pair (l1-passives b8244125) + the routed six-unit DDA block s2d_dda (build_dda.py)
        at pad (OX, OY); its top pins run on to the core edge (y 350) over the tap ring."""
        b = self.b
        build_pad_in.build(b, pad_gds=PAD, pad_cell=PAD_CELL, ana_riser=False, drop=("ana", "IP_IN"),
                           rtie_at=RTIE_AT, rtie_gds=os.path.join(build_dda.RW, "rtie_pair.gds"))
        for li in b.layout.layer_indexes():
            sh = b.cell.shapes(li)
            for s in list(sh.each(kdb.Shapes.STexts)):
                if s.text_string == "PAD":
                    t = s.text
                    t.string = "pad"
                    sh.replace(s, t)
        dda_gds = os.path.join(build_dda.S.CACHE, "s2d_dda.gds")
        assert build_dda.build(dda_gds) == 0, "s2d_dda not fully routed"
        dda = L.load_cell(b, dda_gds, "s2d_dda")
        for li in b.layout.layer_indexes():                 # the pad's labels name the nets (vss tap = DVSS)
            sh = dda.shapes(li)
            for s in list(sh.each(kdb.Shapes.STexts)):
                sh.erase(s)
        dda.shapes(b.layout.layer(0, 0)).clear()
        L.place(b, dda, build_dda.OX, build_dda.OY)
        ytop = build_dda.OY + build_dda.BOX[1]
        for net, xc in build_dda.CORE.items():
            L.m_box(b, "m2", xc - HW, ytop - 0.4, xc + HW, 350.0)
            L.label(b, "m2", xc, 349.75, net)
        self.core = dict(build_dda.CORE)

    def flatten_primitives(self):
        """Flatten every primitive into the top cell (the pad stays a subcell): Magic reads Dualgate per cell
        (coordinator, 2026-12-01 18:09). One top cell, one 0/0 box (the pad's abutment box)."""
        ly = self.b.layout
        for inst in list(self.b.cell.each_inst()):
            if not inst.cell.name.startswith("gf180_cm_io__asig_in"):
                inst.flatten()
        ly.cleanup()
        for c in list(ly.top_cells()):
            if c.cell_index() != self.b.cell.cell_index():
                ly.prune_cell(c.cell_index(), -1)
        lb = ly.layer(0, 0)
        self.b.cell.shapes(lb).clear()
        self.b.cell.shapes(lb).insert(kdb.DBox(*ABUT))


def main():
    global PAD
    args = sys.argv[1:]
    if "--pad" in args:
        k = args.index("--pad")
        PAD = os.path.abspath(args[k + 1])
        del args[k:k + 2]
    out = args[0] if args else os.path.join(
        ROOT, "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz")
    p = Pad75()
    p.build()
    errs = p.r.check()
    for e in errs[:40]:
        print("CHECK:", e)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    p.b.write(out)
    print(f"wrote {out}; {len(errs)} spacing-check findings; core-edge pins {p.core}; "
          f"cells {sorted(c.name for c in p.b.layout.each_cell())}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
