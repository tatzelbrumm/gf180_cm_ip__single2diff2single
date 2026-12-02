#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Output pad on the wide pad gf180_cm_io__asig_out_w4_4 (155 x 350 um, COMMON_RULES "Wide pads"): the whole
gf180mcu_IOPadDiff2Single placed and routed in the strips EL / EH and the pad part D0-D3
(docs/migration/l2-output-pad/FLOORPLAN.md). Uses build_pad.Build with this file's configuration.

    export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    python3 scripts/l2_output_pad/cells.py
    python3 scripts/l2_output_pad/build_wide.py [--place-only]
"""
import os
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_pad as B

R = B.R
B.PAD_GDS = os.path.join(R, "macros", "gf180_cm_io", "layout", "gf180_cm_io__asig_out_w4_4.gds.gz")
B.PAD_CELL = "gf180_cm_io__asig_out_w4_4"
B.PAD_PROBE = (37.4, 230.0)                 # the PAD strap x 36.5-38.5 (Metal2) in D0
B.GRID = (-39.5, 66.0, 114.5, 350.0)
B.SUPPLIES = ("DVDD", "DVSS", "VDD")
CELLDIR = "macros/gf180mcu_IOPadDiff2Single/layout/cells"
B.CELLS.update({
    "d2s_units4": f"{CELLDIR}/d2s_units4.gds",
    "deg_r4_ab": "macros/passives/layout/gds/deg_r4_ab.gds",
    "nsink_d2s_pad": "macros/nmos_primitives/layout/gds/nsink_d2s_pad.gds",
    "nmirror_tree_pad": "macros/nmos_primitives/layout/gds/nmirror_tree_pad.gds",
    "nmisc_d2s_pad": "macros/nmos_primitives/layout/gds/nmisc_d2s_pad.gds",
    "pmos_d2s_bias_tails": "macros/l1_pmos_primitives/layout/pmos_d2s_bias_tails.gds",
    "pmos_d2s_classab_tubs": "macros/l1_pmos_primitives/layout/pmos_d2s_classab_tubs.gds",
    "pmos_d2s_switches": "macros/l1_pmos_primitives/layout/pmos_d2s_switches.gds",
    "std_inv_2": "macros/glue/std_inv_2/layout/std_inv_2.gds",
})
for c in ("d2s_ptails2", "d2s_nsb", "d2s_lsn", "d2s_lsp"):
    B.CELLS[c] = f"{CELLDIR}/{c}.gds"

DV, DS = "DVDD", "DVSS"


def bbox_of(cell):
    ly = db.Layout()
    ly.read(os.path.join(R, B.CELLS[cell]))
    return ly.top_cells()[0].dbbox()


# unit array (EL top) and its resistor block in the channel
UX, UY = -39.3, 221.9
_ub = bbox_of("d2s_units4")
CH = (-3.1, -27.0, 28.48, 27.0)             # channel in d2s_units4 cell coordinates (generator JSON)
DEG_X = UX + (CH[0] - _ub.left) + (CH[2] - CH[0] - 31.0) / 2
DEG_Y = UY + (CH[1] - _ub.bottom) + (CH[3] - CH[1] - 44.09) / 2
# units: u0 = XA (vinp, vref), u1 = XB (vref, vinn), u2 = XC1 (vref, vfb), u3 = XC2 (vref, vfb); columns u2 u0 u1 u3
GP = dict(u0="vinp", u1="vref", u2="vref", u3="vref")
GN = dict(u0="vref", u1="vinn", u2="vfb", u3="vfb")
umap = {"vdd": DV, "vbp": "vbp"}
for u in ("u0", "u1", "u2", "u3"):
    umap.update({f"{u}_gp": GP[u], f"{u}_gn": GN[u], f"{u}_x": "x", f"{u}_y": "y"})
# flip 0 (u2, u0): sa on the channel's top edge; flip 1 (u1, u3): sb on top
umap.update(u2_sa="rt_u2", u2_sb="rb_u2", u0_sa="rt_u0", u0_sb="rb_u0", u1_sb="rt_u1", u1_sa="rb_u1",
            u3_sb="rt_u3", u3_sa="rb_u3")
# resistor k (a_k top, b_k bottom) to the column order u2 u0 u1 u3
dmap = {"vss": DS}
for k, u in enumerate(("u2", "u0", "u1", "u3")):
    dmap[f"a{k}"] = f"rt_{u}"
    dmap[f"b{k}"] = f"rb_{u}"

B.PLACE = [
    # --- EL: front end (units with their resistors, fold cascodes above, fold sinks below); talks to the pad part
    #     through the left crossing window (y 325-348: Metal2 over the pad's VSS ring)
    ("Xncasc", "d2s_ncasc2", 8.0, 313.2, 0, dict(x="x", y="y", vbnc="vbnc", l1="l1", b="b", vss=DS)),
    ("Xunits", "d2s_units4", UX, UY, 0, umap),
    ("Xdeg", "deg_r4_ab", DEG_X, DEG_Y, 0, dmap),
    ("Xsink", "nsink_d2s_pad", -37.0, 158.0, 90, dict(x="x", y="y", vbn="vbn", vss=DS)),
    # --- D: output-stage control next to the gate stubs
    ("Xnab", "nab_d2s_pad", 2.6, 213.0, 0,
     dict(a="a", b="b", dabn="dabn", l1="l1", l2="l2", nda=None, ndl=None, vabn="vabn", vcn2="vcn2", vss=DS)),
    ("Xcma", "d2s_cma", 2.6, 237.8, 0, dict(a="a", pa="pa", vss=DS)),
    ("Xrsa", "d2s_rsa", 29.65, 250.0, 0, dict(pa="pa", pad="PAD", vss=DS)),
    ("Xdio", "d2s_dio", 31.6, 228.0, 90, dict(pa="pa", pb="pb", vss=DS, vdd=DV)),
    ("Xtubs", "pmos_d2s_classab_tubs", 40.0, 213.0, 0,
     dict(ABP_g="vabp", ABP_d="b", ABP_s="a", FPL_g="vabp", FPL_d="l1", FPL_s="l2", RP2_d="vabp", RP2_s="dabp")),
    ("Xpsw", "pmos_d2s_switches", 40.0, 227.6, 0,
     dict(a="a", en_b="en_b", en_hv="en_hv", vabp="vabp", vbpc="vbpc", vdd=DV)),
    ("Xnsb", "d2s_nsb", 59.0, 213.0, 0, dict(b="b", en_b="en_b", vss=DS)),
    ("Xrsb", "d2s_rsb", 39.0, 250.0, 0, dict(pb="pb", pad="PAD", vss=DS)),
    ("Xcmb", "d2s_cmb", 46.2, 237.8, 0, dict(pb="pb", b="b", vss=DS)),
    # --- EH: mirror, bias tree, enable; talks to the pad part through the right crossing window (y 210-229.5:
    #     Metal1 under the pad's DVDD strap, Metal2 over its VSS ring)
    ("Xtree", "nmirror_tree_pad", 80.0, 265.0, 90,
     dict(ni="ni", vabp="vabp", vbp="vbp", vbpc="vbpc", vbn="vbn", vss=DS)),
    ("Xptails", "pmos_d2s_bias_tails", 80.0, 148.8, 0, dict(vbp="vbp", vbn="vbn", vbnc="vbnc", vdd=DV)),
    ("Xlcasc", "pmos_d2s_load_cascodes", 80.0, 124.8, 0, dict(a="a", l2="l2", pl="pl", pr="pr", vbpc="vbpc",
                                                               vdd=DV)),
    ("Xloads", "pmos_d2s_loads", 79.6, 98.8, 0, dict(l2="l2", pl="pl", pr="pr", vdd=DV)),
    ("Xptails2", "d2s_ptails2", 80.0, 174.6, 0, dict(vbp="vbp", vabn="vabn", vcn2="vcn2", vdd=DV)),
    ("Xnmisc", "nmisc_d2s_pad", 80.0, 201.0, 90,
     dict(iref="iref", ni="ni", en_hv="en_hv", en_b="en_b", vabn="vabn", vbnc="vbnc", vcn2="vcn2", dc1=None,
          dc2=None, pde=None, en_3v3="en_3v3", vss=DS)),
    # --- EH top: level shifter en_3v3 -> en_hv (glue level_shift_5v circuit, BACKANNOTATION.md) and its two input
    #     inverters (glue std_inv_2 on the pad's always-on VDD)
    ("Xlsn", "d2s_lsn", 80.0, 329.0, 0, dict(net1="ls_net1", in_p="ls_inp", s1n="ls_s1n", in_n="ls_inn",
                                              s2n="ls_s2n", out="en_hv", vss=DS)),
    ("Xlsp", "d2s_lsp", 95.2, 331.0, 0, dict(net1="ls_net1", s1n="ls_s1n", s2n="ls_s2n", out="en_hv", vdd=DV)),
    ("Xinv1", "std_inv_2", 107.6, 318.8, 0, dict(A="en_3v3", Y="ls_inn", VDD="VDD", VSS=DS)),
    ("Xinv2", "std_inv_2", 107.6, 311.6, 0, dict(A="ls_inn", Y="ls_inp", VDD="VDD", VSS=DS)),
]
B.PIN_VIAS = {"Xinv1", "Xinv2"}          # cells whose small Metal1 signal pins get a Via1 + Metal2 pad (router access from above)
B.PORT_Y0 = {"en_3v3_b": 349.4}   # unused pin: short stub, so that en_3v3 can pass below it along the core edge
B.PORTS = [("vinp", 20.19), ("vinn", 25.19), ("vref", 30.19), ("iref", 35.19), ("en_3v3", 40.19), ("en_3v3_b", 45.19)]
_bands = [(70, 85, DS), (86, 101, DS), (102, 117, DS), (118, 125, DV), (126, 133, DS), (134, 149, DV), (150, 165, DV),
          (166, 181, DV), (182, 197, DV), (198, 205, DS), (206, 213, DV), (214, 229, DV), (230, 245, DS),
          (246, 253, "VSS"), (254, 261, "VDD"), (262, 269, DV), (270, 277, DV), (278, 285, DV), (286, 293, DS),
          (294, 301, DV), (302, 309, DS), (310, 317, "VDD"), (318, 325, "VSS"), (326, 333, DS), (334, 341, DV),
          (342, 348.39, DS)]
B.RAILS = [(n, float(a), float(b)) for a, b, n in _bands]
B.ROUTE_ORDER = ["x", "y", "vref", "vfb", "vbp", "vbn", "b", "l1", "vbnc", "l2", "a", "vbpc", "vabp", "vabn", "vcn2",
                 "en_hv", "en_b", "iref", "en_3v3", "dabn", "dabp", "rt_u2", "rt_u0", "rt_u1", "rt_u3", "rb_u2", "rb_u0",
                 "rb_u1", "rb_u3", "pl", "pr", "vinp", "vinn", "ni", "ls_inn", "ls_inp", "ls_net1", "ls_s1n", "ls_s2n", "pa", "pb", "PAD"]

if __name__ == "__main__":
    B.main()
