#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Output pad split (docs/migration/l2-output-pad/PARTITION_75UM.md, FLOORPLAN_SPLIT.md): the pad part
gf180mcu_IOPadDiff2Single on the standard 75 x 350 um gutted pad gf180_cm_io__asig_out (CDM block in place).

SPLIT_CUT=c (default; option (c) G+AB + XPS, owner 3 Dec ~14:10, g2-output-pad's sheets 7b459279 / 3165a258): the pad's
own output stage OP / ON with the replica legs RP1 (prep) / RN1 (nrep); the Miller capacitors CMA / CMB with their
2 kOhm stages; the clamps SA / SB; the class-AB control ABP NCA ABN with the replica halves RP2 RN2 and their clamps
SABP SABN; the inverter XPIP / XPIN (en_bdp), the pull-down XPDH1 / XPDH2 (0.5 / 30, turned, in D2) and the pass switch
XPS between the crossing net a and the OP gates ag (its own cell d2s_pps, with room to grow: split_cells.py XPS_W). Core-edge pins at pad x 26..56: en_hvd vfb vabp a vcn2 b vabn.
SPLIT_CUT=g7 (kept; not in use since the owner's reversal): output stage, CMA / CMB with the 2 kOhm stages, SA, SB;
pins en_hvd en_bd vfb dabp a dabn b.
The cells sit in the free zone D0 / D2 at the positions of the 155 um layout where they were there (cfefa3e2, same pad
base coordinates) and of the floorplan (plan_split.py) otherwise.

    export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    python3 scripts/l2_output_pad/split_cells.py          # [--g7]
    python3 scripts/l2_output_pad/build_split_pad.py [--place-only] [--out <gds>]

Configures build_pad.py (as build_wide.py did for the 155 um pad) and runs its main().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_pad as B  # noqa: E402

R = B.R
B.PAD_GDS = os.path.join(R, "macros", "gf180_cm_io", "layout", "gf180_cm_io__asig_out.gds.gz")
B.PAD_CELL = "gf180_cm_io__asig_out"
B.PAD_PROBE = (37.4, 230.0)              # the PAD strap x 36.5..38.5 (Metal2) in D0
B.GRID = (0.7, 209.7, 74.3, 350.0)
B.SUPPLIES = ("DVDD", "DVSS")
B.BRIDGES = []
CELLDIR = os.environ.get("SPLIT_PRIMS") or "macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims"
CUT = os.environ.get("SPLIT_CUT", "c")
for c in ("d2s_cma", "d2s_cmb", "d2s_rsa", "d2s_rsb", "d2s_dio", "d2s_psa", "d2s_nsb", "d2s_nab_pad", "d2s_psw_pad",
          "d2s_pab_pad", "d2s_nsw_pad", "d2s_npdh30", "d2s_pps"):
    B.CELLS[c] = f"{CELLDIR}/{c}.gds"
DV, DS = "DVDD", "DVSS"
# Miller capacitors and the 2 kOhm stages: as in the 155 um layout (G = the net on the OP gates)
_miller = lambda G: [  # noqa: E731
    ("Xdio", "d2s_dio", 31.6, 228.0, 90, dict(pa="pa", pb="pb", vss=DS, vdd=DV)),
    ("Xcma", "d2s_cma", 2.6, 237.8, 0, dict(a=G, pa="pa", vss=DS)),
    ("Xrsa", "d2s_rsa", 29.65, 250.0, 0, dict(pa="pa", pad="PAD", vss=DS)),
    ("Xrsb", "d2s_rsb", 39.0, 250.0, 0, dict(pb="pb", pad="PAD", vss=DS)),
    ("Xcmb", "d2s_cmb", 46.2, 237.8, 0, dict(pb="pb", b="b", vss=DS)),
]
if CUT == "c":
    GATE = "ag"                    # the OP gates behind the pass switch XPS
    B.PLACE = [
        # NCA ABN RN2 over the nrep stubs ng2 / ng3 (dabn) and ng0 / ng1 (b)
        ("Xnab", "d2s_nab_pad", 2.6, 211.0, 0, dict(a="ag", nda=None, vcn2="vcn2", b="b", vabn="vabn", dabn="dabn",
                                                     vss=DS)),
        # XSA XSABP XPIP beside the PMOS gate stubs
        ("Xpsw", "d2s_psw_pad", 19.6, 211.0, 0, dict(vdd=DV, ag="ag", en_hvd="en_hvd", vabp="vabp", en_bdp="en_bdp")),
        # XPS (d2s_pps) in the largest free rectangle of D0, x 57.1..72.5, y 221.4..236.8, from its lower left corner:
        # 40 um (the sheet, 5 x 8 um) = 9.62 x 13.61; from 16 um on 8 um fingers, 13.61 high, 3.12 + 1.30 nf wide: up
        # to 64 um (8 x 8 um, 13.52 x 13.61, x 58.0..71.52, y 222.4..236.01) without moving other cells (coordinator
        # 3 Dec 14:32); 8 um (2 x 4 um) = 5.72 x 9.61
        ("Xpps", "d2s_pps", 58.0, 222.4, 0, dict(vdd=DV, ag="ag", a="a", en_bdp="en_bdp")),
        # ABP RP2 right of the PAD strap
        ("Xpab", "d2s_pab_pad", 46.0, 211.0, 0, dict(ABP_g="vabp", ABP_d="b", ABP_s="ag", RP2_d="vabp", RP2_s="dabp")),
        # XSB XSABN XPIN over the ON stubs ng4..ng7
        ("Xnsw", "d2s_nsw_pad", 60.0, 211.0, 0, dict(b="b", vss=DS, en_bdp="en_bdp", vabn="vabn", en_hvd="en_hvd")),
        # XPDH1 / XPDH2 (L 30) in D2, turned
        ("Xpdh", "d2s_npdh30", 3.0, 271.0, 90, dict(en_hvd="en_hvd", pdh=None, vss=DS)),
    ] + _miller("ag")
    B.PORTS = [("en_hvd", 26.0), ("vfb", 31.0), ("vabp", 36.0), ("a", 41.0), ("vcn2", 46.0), ("b", 51.0),
               ("vabn", 56.0)]
    B.ROUTE_ORDER = ["dabn", "dabp", "ag", "b", "vfb", "a", "en_bdp", "en_hvd", "vabp", "vabn", "vcn2", "pa", "pb",
                     "PAD"]
else:
    GATE = "a"
    B.PLACE = [
        ("Xpsa", "d2s_psa", 20.0, 212.0, 0, dict(a="a", en_hvd="en_hvd", vdd=DV)),
        ("Xnsb", "d2s_nsb", 63.35, 213.0, 0, dict(b="b", en_b="en_bd", vss=DS)),
    ] + _miller("a")
    B.PORTS = [("en_hvd", 26.0), ("en_bd", 31.0), ("vfb", 36.0), ("dabp", 41.0), ("a", 46.0), ("dabn", 51.0),
               ("b", 56.0)]
    B.ROUTE_ORDER = ["dabn", "dabp", "a", "b", "vfb", "en_hvd", "en_bd", "pa", "pb", "PAD"]
B.STUBS = dict(ng0="b", ng1="b", ng4="b", ng5="b", ng6="b", ng7="b", nrep="dabn", prep="dabp", ana="vfb",
               pg0=GATE, pg1=GATE, pg2=GATE, pg4=GATE, pg5=GATE, pg6=GATE, pg7=GATE)
_prewire0 = B.Build.prewire


def _prewire(self):
    """build_pad's Metal1 bus over the PMOS gate stubs (it replaces the stubs as terminals), on the OP-gate net of
    this cut: the terminals of GATE are handed to it under the name it uses ("a") and taken back"""
    if GATE == "a":
        return _prewire0(self)
    saved = self.terms.pop("a", None)
    self.terms["a"] = self.terms.pop(GATE, [])
    _prewire0(self)
    self.terms[GATE] = self.terms.pop("a")
    if saved is not None:
        self.terms["a"] = saved


B.Build.prewire = _prewire

if __name__ == "__main__":
    B.main()
