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
import json
import os
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_pad as B

R = B.R
# the ring-widened wide pad (make_pad_wr.py: VSS tap ring at the cell edges, L2_integration_TASK "Finalizing the layouts")
B.PAD_GDS = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "layout", "klayout", "gf180_cm_io__asig_out_wr4_4.gds.gz")
B.PAD_CELL = "gf180_cm_io__asig_out_wr4_4"
B.PAD_PROBE = (37.4, 230.0)                 # the PAD strap x 36.5-38.5 (Metal2) in D0
B.GRID = (-39.5, 66.0, 114.5, 350.0)
B.SUPPLIES = ("DVDD", "DVSS", "VDD")
CELLDIR = "macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims"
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
for c in ("d2s_ptails2", "d2s_nsb", "d2s_lsn", "d2s_lsp", "d2s_edp", "d2s_edn3", "d2s_edc", "d2s_psw3", "d2s_nmisc3",
          "d2s_lsp2"):
    B.CELLS[c] = f"{CELLDIR}/{c}.gds"

DV, DS = "DVDD", "DVSS"


def bbox_of(cell):
    ly = db.Layout()
    ly.read(os.path.join(R, B.CELLS[cell]))
    return ly.top_cells()[0].dbbox()


# unit array (EL top) and its resistor block in the channel
UX, UY = -39.2, 221.9   # 0.335 um from the widened tap ring's COMP (DV.3: Dualgate to COMP 0.24)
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

# fold cascodes d2s_ncasc2: geometry from the generator's JSON (single contact-row ring since l1-nmos-arrays b38a9b66).
# The cell is placed so that its Metal2 buses keep the absolute y of the double-ring cell (b bottom bus centre at
# 315.29), so the hand escapes below line up with the router grid as before; NC_R follows the cell's right bus end.
_NCJ = json.load(open(os.path.join(R, CELLDIR, "d2s_ncasc2.json")))
NC_W, NC_H = _NCJ["width"], _NCJ["height"]
_NCW = {}
for _p in _NCJ["pins"]:
    if _p["side"] == "W" and _p["layer"] == "Metal2":
        _NCW.setdefault(_p["net"], []).append(_p["y"])
NC_X0 = 8.0
NC_Y0 = round(313.2 + 2.09 - min(_NCW["b"]), 3)
NC_BUS = dict(bot={n: min(_NCW[n]) - 0.25 for n in ("b", "y", "l1", "x")},
              mid=dict(vbnc=tuple(sorted(v - 0.25 for v in _NCW["vbnc"]))),
              top={n: max(_NCW[n]) - 0.25 for n in ("y", "b", "x", "l1")})
NC_L = NC_X0 + 0.14
NC_R = NC_X0 + max(_p["x"] for _p in _NCJ["pins"] if _p["side"] == "E" and _p["net"] == "b")   # bus ends

B.PLACE = [
    # --- EL: front end (units with their resistors, fold cascodes above, fold sinks below); talks to the pad part
    #     through the left crossing window (y 325-348: Metal2 over the pad's VSS ring)
    ("Xncasc", "d2s_ncasc2", NC_X0, NC_Y0, 0, dict(x="x", y="y", vbnc="vbnc", l1="l1", b="b", vss=DS)),
    ("Xunits", "d2s_units4", UX, UY, 0, umap),
    ("Xdeg", "deg_r4_ab", DEG_X, DEG_Y, 0, dmap),
    ("Xsink", "nsink_d2s_pad", -37.0, 158.0, 90, dict(x="x", y="y", vbn="vbn", vss=DS)),
    # --- D: output-stage control next to the gate stubs
    ("Xnab", "nab_d2s_pad", 2.6, 213.0, 0,
     dict(a="a", b="b", dabn="dabn", l1="l1", l2="l2", nda=None, ndl=None, vabn="vabn", vcn2="vcn2", vss=DS)),
    ("Xcma", "d2s_cma", 2.6, 237.8, 0, dict(a="a", pa="pa", vss=DS)),
    ("Xrsa", "d2s_rsa", 29.65, 250.0, 0, dict(pa="pa", pad="PAD", vss=DS)),
    ("Xdio", "d2s_dio", 31.6, 228.0, 90, dict(pa="pa", pb="pb", vss=DS, vdd=DV)),
    ("Xtubs", "pmos_d2s_classab_tubs", 46.09, 213.0, 0,
     dict(ABP_g="vabp", ABP_d="b", ABP_s="a", FPL_g="vabp", FPL_d="l1", FPL_s="l2", RP2_d="vabp", RP2_s="dabp")),
    # switches: SA / SABP on en_hvd, SB on en_bd (g2-output-pad, en_delay)
    ("Xpsw", "d2s_psw3", 46.09, 227.6, 0, dict(a="a", en_hvd="en_hvd", vabp="vabp", vbpc="vbpc", vdd=DV)),
    ("Xnsb", "d2s_nsb", 63.35, 213.0, 0, dict(b="b", en_b="en_bd", vss=DS)),
    ("Xrsb", "d2s_rsb", 39.0, 250.0, 0, dict(pb="pb", pad="PAD", vss=DS)),
    ("Xcmb", "d2s_cmb", 46.2, 237.8, 0, dict(pb="pb", b="b", vss=DS)),
    # --- EH: mirror, bias tree, enable (since ae7d3e20 d2s_nmisc3 above the tree, right under the shifter whose en_b /
    #     en_hv it takes; the tree next to the PMOS legs it feeds); talks to the pad part through the right crossing window (y 210-229.5:
    #     Metal1 under the pad's DVDD strap, Metal2 over its VSS ring)
    ("Xtree", "nmirror_tree_pad", 80.0, 190.0, 90,
     dict(ni="ni", vabp="vabp", vbp="vbp", vbpc="vbpc", vbn="vbn", vss=DS)),
    ("Xptails", "pmos_d2s_bias_tails", 80.0, 128.0, 0, dict(vbp="vbp", vbn="vbn", vbnc="vbnc", vdd=DV)),
    ("Xlcasc", "pmos_d2s_load_cascodes", 80.0, 104.0, 0, dict(a="a", l2="l2", pl="pl", pr="pr", vbpc="vbpc",
                                                               vdd=DV)),
    ("Xloads", "pmos_d2s_loads", 79.6, 78.0, 0, dict(l2="l2", pl="pl", pr="pr", vdd=DV)),
    ("Xptails2", "d2s_ptails2", 80.0, 154.0, 0, dict(vbp="vbp", vabn="vabn", vcn2="vcn2", vdd=DV)),
    ("Xnmisc", "d2s_nmisc3", 80.0, 265.6, 90,
     dict(iref="iref", ni="ni", en_hv="en_hv", en_b="en_b", en_bd="en_bd", vabn="vabn", vbnc="vbnc", vcn2="vcn2",
          dc1=None, dc2=None, pde=None, en_3v3="en_3v3", vss=DS)),
    # --- D top right, right of the CDM block: en_delay (XED), the delayed release of the switches. The MOS cells'
    #     Metal2 buses are reachable at their ends only: the gate capacitor XDC is a cell of its own (one bus), the
    #     switch and PMOS cells are turned so that their bus ends face up and down, where there is room
    ("Xedc", "d2s_edc", 56.5, 265.5, 0, dict(x="ed_x", vss=DS)),
    ("Xedn", "d2s_edn3", 58.0, 283.5, 90, dict(x="ed_x", en_b="en_b", en_bd="en_bd", en_hvd="en_hvd", vss=DS)),
    ("Xedp", "d2s_edp", 55.9, 298.0, 90, dict(x="ed_x", xs=None, vbp="vbp", en_b="en_b", en_bd="en_bd", en_hvd="en_hvd",
                                              vdd=DV)),
    # --- EH top: level shifter en_3v3 -> en_hv (glue level_shift_5v circuit, BACKANNOTATION.md) and its two input
    #     inverters (glue std_inv_2 on the pad's always-on VDD)
    # polarity of g2-output-pad ae7d3e20: inputs swapped (XM8 gate ls_inn, XM1 gate ls_inp), output en_b; en_hv from en_b
    # by XIEP (third row of d2s_lsp2) and XIEN (4 fingers in d2s_nmisc3)
    ("Xlsn", "d2s_lsn", 77.6, 329.0, 0, dict(net1="ls_net1", in_p="ls_inn", s1n="ls_s1n", in_n="ls_inp",
                                              s2n="ls_s2n", out="en_b", vss=DS)),
    ("Xlsp", "d2s_lsp2", 93.8, 327.2, 0, dict(net1="ls_net1", s1n="ls_s1n", s2n="ls_s2n", out="en_b", hv="en_hv",
                                               vdd=DV)),          # third row: XIEP (en_hv from en_b)
    ("Xinv1", "std_inv_2", 109.8, 339.9, 0, dict(A="en_3v3", Y="ls_inn", VDD="VDD", VSS=DS)),
    ("Xinv2", "std_inv_2", 109.8, 334.6, 0, dict(A="ls_inn", Y="ls_inp", VDD="VDD", VSS=DS)),
]
B.PIN_VIAS = {"Xinv1", "Xinv2"}          # cells whose small Metal1 signal pins get a Via1 + Metal2 pad (router access from above)
# Metal3 crossings (COMMON_RULES "Metal3 crossings in wide pads"): bias lines and enables only; the EH tap sits in the
# lane right of the EH cells, next to the cells that use the net. en_b (since ae7d3e20 the shifter's output, at the
# top of EH) crosses at y 309.5 (317.5 is narrowed by a base-cell Metal3 piece at x 74.6) and enters en_delay at d2s_edp's top, clear of ed_x between d2s_edc, d2s_edn3 and
# d2s_edp; en_hv no longer crosses (XIEP is in d2s_lsp2 at the top of EH, XIEN and TGN in d2s_nmisc3). vabn crosses at y 229.5 (the gap en_hv used) straight from
# the nab escape stub (x 43.73), so it needs no routing in the pad part. vbnc's crossing (gap y 325.5) is drawn by
# prewire_ncasc below.
B.BRIDGES = [("vbp", 285.5, [-1.5, 111.0]), ("vbn", 197.5, [-1.5, 109.5]),
             ("iref", 333.5, [53.0, 111.9]), ("vabp", 245.5, [40.0, 108.2]),
             ("en_b", 309.5, [55.3, 110.0]),
             ("vabn", 229.5, [43.73, 108.2]), ("vcn2", 261.5, [30.0, 108.2])]

# --- hand-drawn escapes of the fold cascodes (d2s_ncasc2 at (NC_X0, NC_Y0), above). The cell's Metal2 buses run its full width
# in two stacks of four (bottom row: b y l1 x, top row: y b x l1) plus vbnc/vss in the middle, reachable only at the
# ends; right of the cell is a pocket closed by the pad's DVSS Metal2 strip (x 45.6-47.6, y 286-333) and the CDM block
# below. Each net's two buses are joined by a Metal1 strap at one end: x, y on the left (then Metal2 through the left
# crossing window into EL), b, l1 on the right (then Metal1 under the DVSS strip into the open channel x 52-72), vbnc
# on the right (Metal2 to a Metal3 crossing in the gap y 325.5 to EH).


def _box(b, lay, x1, y1, x2, y2):
    s = db.Box(B.um(min(x1, x2)), B.um(min(y1, y2)), B.um(max(x1, x2)), B.um(max(y1, y2)))
    b.top.shapes(b.li[lay]).insert(s)
    return db.Region(s)


def _via1(b, x, y):
    _box(b, "via1", x - 0.13, y - 0.13, x + 0.13, y + 0.13)
    _box(b, "m1", x - 0.2, y - 0.2, x + 0.2, y + 0.2)
    _box(b, "m2", x - 0.2, y - 0.2, x + 0.2, y + 0.2)


def prewire_ncasc(b):
    bus = lambda row, n: NC_Y0 + NC_BUS[row][n] + 0.25          # bus centre line
    ncbox = db.Box(B.um(NC_X0), B.um(NC_Y0), B.um(NC_X0 + NC_W), B.um(NC_Y0 + NC_H))
    for net in ("x", "y", "b", "l1", "vbnc"):                      # the cell's bus terminals are replaced below
        b.terms[net] = [t for t in b.terms.get(net, []) if not (t[0] == "m2" and (t[1].bbox() & ncbox) == t[1].bbox())]
    # left: straps x 2.6 (y), 3.6 (x); bottom buses extended left to the straps; top buses on to x -2.5 (EL)
    for net, xs in (("y", 2.6), ("x", 3.6)):
        yb, yt = bus("bot", net), bus("top", net)
        _box(b, "m2", xs - 0.29, yb - 0.25, NC_L, yb + 0.25)
        _box(b, "m1", xs - 0.2, yb - 0.2, xs + 0.2, yt + 0.2)
        _via1(b, xs, yb); _via1(b, xs, yt)
        t = _box(b, "m2", -2.5, yt - 0.25, NC_L, yt + 0.25)
        b.add_term(net, "m2", t)
    # right: straps x 40.6 (l1, inner) and 42.0 (b, outer); exits on Metal1 to x 56: b at y 319.5 from its strap, l1 at
    # y 321.0 (Metal2 over the b strap, Via1 down at x 43.0)
    for net, xs in (("l1", 40.6), ("b", 42.0)):
        yb, yt = bus("bot", net), bus("top", net)
        _box(b, "m2", NC_R, yb - 0.25, xs + 0.29, yb + 0.25)
        _box(b, "m2", NC_R, yt - 0.25, xs + 0.29, yt + 0.25)
        _box(b, "m1", xs - 0.2, yb - 0.2, xs + 0.2, yt + 0.2)
        _via1(b, xs, yb); _via1(b, xs, yt)
    b.add_term("b", "m1", _box(b, "m1", 42.0, 319.31, 56.0, 319.69))
    _via1(b, 40.6, 321.0); _box(b, "m2", 40.4, 320.81, 43.2, 321.19); _via1(b, 43.0, 321.0)
    b.add_term("l1", "m1", _box(b, "m1", 42.8, 320.81, 56.0, 321.19))
    # vbnc: both buses joined at the right end, Metal2 to (44.6, 325.5), Metal3 in the gap to the EH tap (111.9, 325.5)
    y1, y2 = (NC_Y0 + v for v in NC_BUS["mid"]["vbnc"])
    _box(b, "m2", NC_R, y1, NC_R + 0.58, y2 + 0.5)
    _box(b, "m2", NC_R, 328.2, 44.79, 328.58)
    _box(b, "m2", 44.41, 325.31, 44.79, 328.58)
    li3 = b.ly.layer(42, 0)
    b.top.shapes(li3).insert(db.Box(B.um(44.41), B.um(325.31), B.um(112.09), B.um(325.69)))
    for x in (44.6, 111.9):
        _box(b, "via2", x - 0.13, 325.37, x + 0.13, 325.63)
        pad = _box(b, "m2", x - 0.19, 325.31, x + 0.19, 325.69)
    b.add_term("vbnc", "m2", pad)
    print("prewire: d2s_ncasc2 escapes (x, y left; b, l1 right; vbnc Metal3 at y 325.5)")


# --- hand-drawn escapes of the class-AB control nab_d2s_pad (single-ring cell of l1-nmos-arrays b38a9b66, 32.54 x 12.44
# um at (2.6, 213)). Its Metal2 buses (0.38 um at 0.66 um pitch, finer than the router grid) end at x 2.74 and 35.0; the
# west end faces the pad's Metal2 strap (x 0.67-1.76), the east end the PAD strap (x 36.5-38.5). Every signal bus leaves
# at the east end: Via1 in the bus end, Metal1 under the PAD strap into the channel x 38.8-46 (Xtubs, Xpsw, Xnsb moved
# right for it, by whole router grid steps), there Via1 up to a Metal2 stub at its own x. a: down onto the a bus (Metal1, y 209.9). b and dabn: down,
# back west on Metal1 under the PAD strap and on Metal2 under the cell to the pad's gate stubs ng0 / ng1 (b) and the
# replica leg ng2 / ng3 (dabn, which is then complete); b also up to a pad at y 227. vcn2, l2, vabn, l1: up to pads
# at y 227 for the router.
NAB_X0, NAB_Y0 = 2.6, 213.0
_NABJ = json.load(open(os.path.join(R, "macros", "nmos_primitives", "layout", "nab_d2s_pad.json")))
NAB_Y = {p["net"]: NAB_Y0 + p["y"] for p in _NABJ["pins"] if p["side"] == "E" and p["layer"] == "Metal2"}
NAB_E = NAB_X0 + max(p["x"] for p in _NABJ["pins"] if p["side"] == "E" and p["layer"] == "Metal2")   # bus end, 35.0
# stub x on router grid points (B.GRID x0 -39.5 + k * 0.29), pads at the grid row y 226.95: router wires meet them
# without slivers
NAB_ESC = [("dabn", 39.38, "down"), ("b", 40.25, "down"), ("a", 41.12, "down"), ("vcn2", 41.99, "up"), ("l2", 42.86, "up"),
           ("vabn", 43.73, "up"), ("l1", 44.60, "up")]
NAB_PAD_Y = 226.95


def _v1(b, x, y):
    """Via1 with 0.38 um Metal1 / Metal2 squares (enclosure 0.06), fits inside a 0.38 um line"""
    _box(b, "via1", x - 0.13, y - 0.13, x + 0.13, y + 0.13)
    _box(b, "m1", x - 0.19, y - 0.19, x + 0.19, y + 0.19)
    return _box(b, "m2", x - 0.19, y - 0.19, x + 0.19, y + 0.19)


def prewire_nab(b):
    w = 0.19
    nabbox = db.Box(B.um(NAB_X0), B.um(NAB_Y0), B.um(NAB_X0 + _NABJ["width"]), B.um(NAB_Y0 + _NABJ["height"]))
    for net, _, _ in NAB_ESC:                        # the cell's bus terminals are replaced by the escapes
        b.terms[net] = [t for t in b.terms.get(net, []) if not (t[0] == "m2" and (t[1].bbox() & nabbox) == t[1].bbox())]
    xv = NAB_E + 0.45                                # Via1 column in the bus ends, 0.52 um from the cell's Metal1 ring
    for net, xs, d in NAB_ESC:
        y = NAB_Y[net]
        _box(b, "m2", NAB_E - 0.1, y - w, xv + w, y + w)
        _v1(b, xv, y)
        _box(b, "m1", xv - w, y - w, xs + w, y + w)  # Metal1 under the PAD strap
        _v1(b, xs, y)
        if d == "up" and net == "vabn":      # on up to the Metal3 crossing's tap (BRIDGES, y 229.5): no routing
            _box(b, "m2", xs - w, y - w, xs + w, 229.5 + w)
        elif d == "up":
            _box(b, "m2", xs - w, y - w, xs + w, NAB_PAD_Y + w)
            b.add_term(net, "m2", _box(b, "m2", xs - w, NAB_PAD_Y - w, xs + w, NAB_PAD_Y + w))
    # a: Metal2 down onto the a bus (Metal1, y 209.65-210.15)
    xa = dict((n, x) for n, x, _ in NAB_ESC)["a"]
    _box(b, "m2", xa - w, 209.9 - w, xa + w, NAB_Y["a"] + w)
    _v1(b, xa, 209.9)
    # b (y 212.2) and dabn (y 211.4): down, Metal1 west under the PAD strap, Metal2 west under the cell, down to the stubs
    for net, yr, xd, bar in (("b", 212.2, 5.575, (4.875, 6.275)), ("dabn", 211.4, 7.375, (6.675, 8.115))):
        xs = dict((n, x) for n, x, _ in NAB_ESC)[net]
        _box(b, "m2", xs - w, yr - w, xs + w, NAB_Y[net] + w)
        _v1(b, xs, yr)
        _box(b, "m1", 35.9 - w, yr - w, xs + w, yr + w)
        _v1(b, 35.9, yr)
        _box(b, "m2", xd - w, yr - w, 35.9 + w, yr + w)
        _box(b, "m2", xd - w, 209.2, xd + w, yr + w)
        stub = _box(b, "m2", bar[0], 209.2, bar[1], 209.75)       # over the stub tops (209.615)
        if net == "dabn":       # complete: RN2 (in the cell) to the replica leg nrep; no routing left
            b.terms["dabn"] = [("m2", stub)]
        else:                   # ng0 / ng1 are joined here; the router connects the rest of b to this wire
            b.terms["b"] = [t for t in b.terms["b"] if t[1].bbox().right > B.um(9.0) or t[1].bbox().bottom > B.um(209.7)]
            _box(b, "m2", xs - w, NAB_Y[net], xs + w, NAB_PAD_Y + w)  # on up to the channel's open top
            b.add_term("b", "m2", _box(b, "m2", xs - w, NAB_PAD_Y - w, xs + w, NAB_PAD_Y + w))
    print("prewire: nab_d2s_pad escapes (east end; a onto the a bus, b to ng0/ng1, dabn to the replica leg)")


_prewire = B.Build.prewire


def _prewire_all(self):
    _prewire(self)
    prewire_ncasc(self)
    prewire_nab(self)


B.Build.prewire = _prewire_all
B.PORT_Y0 = {"en_3v3_b": 349.6}   # unused pin: short stub, so that en_3v3 can pass below it along the core edge
B.PORTS = [("vinp", 20.19), ("vinn", 25.19), ("vref", 30.19), ("iref", 35.19), ("en_3v3", 40.19), ("en_3v3_b", 45.19)]
_bands = [(70, 85, DS), (86, 101, DS), (102, 117, DS), (118, 125, DV), (126, 133, DS), (134, 149, DV), (150, 165, DV),
          (166, 181, DV), (182, 197, DV), (198, 205, DS), (206, 213, DV), (214, 229, DV), (230, 245, DS),
          (246, 253, "VSS"), (254, 261, "VDD"), (262, 269, DV), (270, 277, DV), (278, 285, DV), (286, 293, DS),
          (294, 301, DV), (302, 309, DS), (310, 317, "VDD"), (318, 325, "VSS"), (326, 333, DS), (334, 341, DV),
          (342, 348.39, DS)]
B.RAILS = [(n, float(a), float(b)) for a, b, n in _bands]
# the nets on d2s_nmisc3's bus ends first (routed after the long bias lines they found their pin access taken); ed_x
# (local to en_delay) and vbpc / vabp (to the tree's bus ends) before en_b, which shares their access columns
B.ROUTE_ORDER = ['ed_x', 'b', 'x', 'y', 'vbpc', 'vabp', 'en_b', 'en_bd', 'en_hv', 'iref', 'en_3v3', 'vcn2', 'vref', 'vfb', 'vbp', 'vbn', 'l1', 'vbnc', 'l2', 'a', 'vabn', 'en_hvd', 'ls_inn', 'ls_inp', 'ls_net1', 'ls_s1n', 'ls_s2n', 'dabn', 'dabp', 'rt_u2', 'rt_u0', 'rt_u1', 'rt_u3', 'rb_u2', 'rb_u0', 'rb_u1', 'rb_u3', 'pl', 'pr', 'vinp', 'vinn', 'ni', 'pa', 'pb', 'PAD']

if __name__ == "__main__":
    B.main()
