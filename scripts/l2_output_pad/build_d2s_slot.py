#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Output pad split (docs/migration/l2-output-pad/PARTITION_75UM.md, FLOORPLAN_SPLIT.md): the slot part d2s_slot, a
block of 155 x 135 um placed by l2-slot at slot (4.2, 2).

SPLIT_CUT=c (default; option (c), owner 3 Dec ~14:10, g2-output-pad's d2s_slot sheet 7b459279): the level shifter
(XI1 XI2 on vdd3, XM1..XM10, XIEP XIEN), XPDE1/2, the bias tree (with BPC: d2s_pbpc), en_delay, the units with their
degeneration, fold sinks and cascodes, the PMOS mirror and its cascodes, the copy branch FPL (d2s_pab_slot) and NCL FNL
(d2s_nab_slot); d2s_nmisc4 = d2s_nmisc3 without SABN. Pad nets: en_hvd vfb vabp a vcn2 b vabn.
SPLIT_CUT=g7 (kept; not in use since the owner's reversal): as above plus the whole class-AB control (nab_d2s_pad,
pmos_d2s_classab_tubs), SABP / BPC (d2s_psw4), d2s_nmisc3; pad nets en_hvd en_bd vfb dabp a dabn b.

Ports (l2-slot, claude/l2-slot b4e1a753 / 28626503 p3d2s.py):
  west    the seven pad nets, Metal2 stubs reaching x 0 at box y = 160.355 - pad x (pad x 26..56)
  north   vinp vinn vref (above the units), en_3v3 / en_3v3_b (above the shifter), vdd / vss (box x 136.5..151.5,
          east of l2s_pd and its Metal4 drop)
  east    iref (box y 112, toward bias_dist_pd), vdd3 (box y 8, beside the vdd_3v3 Metal5 trunk)
Supplies: a Metal3 comb (vss spine at the west edge, vdd spine at the east edge, stripes of 2 um alternating every
5.5 um), tapped by Via1 / Via2 stacks on the cells' rings (build_pad.supplies_direct) or routed rings; the vdd / vss
ports are Metal2 straps with Via2 onto the top stripes of their net. No Metal4 / Metal5. Frame strip keep-out: no
Metal3 / Via2 west of box x 0.6 (the spine starts at x 1.0). Signals on Metal1 / Metal2 (router of build_pad).

    export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    python3 scripts/l2_output_pad/split_cells.py
    [SLOT_PLAN=east|middle] [SLOT_ORDER=local|pad] [SLOT_SEED=<n>] [SLOT_PASSES=3] [SLOT_ROUNDS=6] [SLOT_LANE=0.9] \
        python3 scripts/l2_output_pad/build_d2s_slot.py [--place-only] [--out <gds>]
"""
import argparse
import json
import os
import re
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_pad as B  # noqa: E402

R = B.R
MAC = B.MAC
um = B.um
TOP = "d2s_slot"
BOX = (155.0, 135.0)
B.GRID = (0.3, 0.3, 154.7, 134.7)
B.SUPPLIES = ("vdd", "vss")
B.BRIDGES = []
B.STUBS = {}
CELLDIR = "macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims"
B.CELLS.update({
    "deg_r4_ab": "macros/passives/layout/gds/deg_r4_ab.gds",
    "nsink_d2s_pad": "macros/nmos_primitives/layout/gds/nsink_d2s_pad.gds",
    "nmirror_tree_pad": "macros/nmos_primitives/layout/gds/nmirror_tree_pad.gds",
    "nab_d2s_pad": "macros/nmos_primitives/layout/gds/nab_d2s_pad.gds",
    "pmos_d2s_bias_tails": "macros/l1_pmos_primitives/layout/pmos_d2s_bias_tails.gds",
    "pmos_d2s_classab_tubs": "macros/l1_pmos_primitives/layout/pmos_d2s_classab_tubs.gds",
    "pmos_d2s_loads": "macros/l1_pmos_primitives/layout/pmos_d2s_loads.gds",
    "pmos_d2s_load_cascodes": "macros/l1_pmos_primitives/layout/pmos_d2s_load_cascodes.gds",
    "std_inv_2": "macros/glue/std_inv_2/layout/std_inv_2.gds",
})
CUT = os.environ.get("SPLIT_CUT", "c")
for c in ("d2s_units4", "d2s_ncasc2", "d2s_ptails2", "d2s_nmisc3", "d2s_edc", "d2s_edn3", "d2s_edp", "d2s_lsn",
          "d2s_lsp2", "d2s_psw4", "d2s_pab_slot", "d2s_nab_slot", "d2s_pbpc", "d2s_nmisc4"):
    B.CELLS[c] = f"{CELLDIR}/{c}.gds"

V, S = "vdd", "vss"
UNITS = (52.5, 5.0)
_umap = {"vdd": V, "vbp": "vbp", "u0_gp": "vinp", "u0_gn": "vref", "u0_x": "x", "u0_y": "y", "u1_gp": "vref",
         "u1_gn": "vinn", "u1_x": "x", "u1_y": "y", "u2_gp": "vref", "u2_gn": "vfb", "u2_x": "x", "u2_y": "y",
         "u3_gp": "vref", "u3_gn": "vfb", "u3_x": "x", "u3_y": "y", "u2_sa": "rt_u2", "u2_sb": "rb_u2",
         "u0_sa": "rt_u0", "u0_sb": "rb_u0", "u1_sb": "rt_u1", "u1_sa": "rb_u1", "u3_sb": "rt_u3", "u3_sa": "rb_u3"}
_dmap = {"vss": S, "a0": "rt_u2", "b0": "rb_u2", "a1": "rt_u0", "b1": "rb_u0", "a2": "rt_u1", "b2": "rb_u1",
         "a3": "rt_u3", "b3": "rb_u3"}
_common = [
    # column W, top: en_delay next to the en_hvd pin
    ("Xedp", "d2s_edp", 6.0, 119.0, 0, dict(x="ed_x", xs=None, vbp="vbp", en_b="en_b", en_bd="en_bd",
                                             en_hvd="en_hvd", vdd=V)),
    ("Xedn", "d2s_edn3", 18.5, 124.0, 0, dict(x="ed_x", en_b="en_b", en_bd="en_bd", en_hvd="en_hvd", vss=S)),
    ("Xedc", "d2s_edc", 29.0, 120.0, 0, dict(x="ed_x", vss=S)),
    # column W: PCR drives a; the fold cascodes drive b; the loads
    ("Xlcasc", "pmos_d2s_load_cascodes", 6.0, 94.5, 0, dict(a="a", l2="l2", pl="pl", pr="pr", vbpc="vbpc", vdd=V)),
    ("Xncasc", "d2s_ncasc2", 6.0, 41.0, 0, dict(x="x", y="y", vbnc="vbnc", l1="l1", b="b", vss=S)),
    ("Xloads", "pmos_d2s_loads", 6.0, 8.0, 0, dict(l2="l2", pl="pl", pr="pr", vdd=V)),
    # column M: the front end, its degeneration in the units' channel (as build_wide.py)
    ("Xunits", "d2s_units4", UNITS[0], UNITS[1], 0, _umap),
    ("Xdeg", "deg_r4_ab", None, None, 0, _dmap),
    # column E: bias tree, fold sinks, tails, level shifter (the NE corner stays free for the vdd / vss straps)
    ("Xtree", "nmirror_tree_pad", 91.5, 30.0, 0, dict(ni="ni", vabp="vabp", vbp="vbp", vbpc="vbpc", vbn="vbn", vss=S)),
    ("Xsink", "nsink_d2s_pad", 91.5, 60.5, 0, dict(x="x", y="y", vbn="vbn", vss=S)),
    ("Xptails", "pmos_d2s_bias_tails", 91.5, 89.0, 0, dict(vbp="vbp", vbn="vbn", vbnc="vbnc", vdd=V)),
    ("Xptails2", "d2s_ptails2", 119.5, 89.0, 0, dict(vbp="vbp", vabn="vabn", vcn2="vcn2", vdd=V)),
    ("Xinv1", "std_inv_2", 91.5, 115.5, 0, dict(A="en_3v3", Y="ls_inn", VDD="vdd3", VSS=S)),
    ("Xinv2", "std_inv_2", 97.0, 115.5, 0, dict(A="ls_inn", Y="ls_inp", VDD="vdd3", VSS=S)),
    ("Xlsn", "d2s_lsn", 103.0, 115.5, 0, dict(net1="ls_net1", in_p="ls_inn", s1n="ls_s1n", in_n="ls_inp",
                                               s2n="ls_s2n", out="en_b", vss=S)),
    ("Xlsp", "d2s_lsp2", 117.5, 115.0, 0, dict(net1="ls_net1", s1n="ls_s1n", s2n="ls_s2n", out="en_b", hv="en_hv",
                                                vdd=V)),
]
PLAN = os.environ.get("SLOT_PLAN", "east")
if PLAN == "east":
    # the units at the east edge, bias / sinks / tails / shifter in the middle: the W - middle and middle - units channels
    # are 7.8 um wide and nothing has to cross the 124 um tall unit array (the first plan, units in the middle, left
    # 8 nets open: they all crossed it)
    UNITS = (117.5, 5.0)
    _move = {"Xunits": UNITS, "Xtree": (50.5, 30.0), "Xsink": (50.5, 60.5), "Xptails": (50.5, 89.0),
             "Xptails2": (78.5, 89.0), "Xinv1": (50.5, 115.5), "Xinv2": (56.0, 115.5), "Xlsn": (62.0, 115.5),
             "Xlsp": (76.5, 115.0)}
    _common = [(n, c, *_move.get(n, (x, y)), r, m) for n, c, x, y, r, m in _common]
_nmx = 50.5 if PLAN == "east" else 91.5
if CUT == "c":
    B.PLACE = _common + [
        ("Xpabs", "d2s_pab_slot", 27.5, 101.5, 0, dict(FPL_g="vabp", FPL_d="l1", FPL_s="l2")),
        ("Xbpc", "d2s_pbpc", 34.0, 104.0, 0, dict(vdd=V, vbpc="vbpc")),
        ("Xnabs", "d2s_nab_slot", 6.0, 74.0, 0, dict(l1="l1", l2="l2", ndl=None, vabn="vabn", vcn2="vcn2", vss=S)),
        ("Xnmisc", "d2s_nmisc4", _nmx, 1.5, 0,
         dict(iref="iref", ni="ni", en_hv="en_hv", en_b="en_b", vbnc="vbnc", vcn2="vcn2", dc1=None, dc2=None,
              pde=None, en_3v3="en_3v3", vss=S)),
    ]
    WEST = [("en_hvd", 26.0), ("vfb", 31.0), ("vabp", 36.0), ("a", 41.0), ("vcn2", 46.0), ("b", 51.0),
            ("vabn", 56.0)]
else:
    B.PLACE = _common + [
        ("Xtubs", "pmos_d2s_classab_tubs", 28.0, 101.5, 0,
         dict(ABP_g="vabp", ABP_d="b", ABP_s="a", FPL_g="vabp", FPL_d="l1", FPL_s="l2", RP2_d="vabp",
              RP2_s="dabp")),
        ("Xnab", "nab_d2s_pad", 6.0, 78.0, 0, dict(a="a", b="b", dabn="dabn", l1="l1", l2="l2", nda=None, ndl=None,
                                                    vabn="vabn", vcn2="vcn2", vss=S)),
        ("Xpsw", "d2s_psw4", 39.5, 80.0, 0, dict(en_hvd="en_hvd", vabp="vabp", vbpc="vbpc", vdd=V)),
        ("Xnmisc", "d2s_nmisc3", _nmx, 1.5, 0,
         dict(iref="iref", ni="ni", en_hv="en_hv", en_b="en_b", en_bd="en_bd", vabn="vabn", vbnc="vbnc",
              vcn2="vcn2", dc1=None, dc2=None, pde=None, en_3v3="en_3v3", vss=S)),
    ]
    WEST = [("en_hvd", 26.0), ("en_bd", 31.0), ("vfb", 36.0), ("dabp", 41.0), ("a", 46.0), ("dabn", 51.0),
            ("b", 56.0)]
# the degeneration resistors centred in the units' channel (build_wide.py CH)
_CH = (-3.1, -27.0, 28.48, 27.0)


def _deg_xy():
    ly = db.Layout()
    ly.read(os.path.join(R, B.CELLS["d2s_units4"]))
    ub = ly.top_cells()[0].dbbox()
    ly2 = db.Layout()
    ly2.read(os.path.join(R, B.CELLS["deg_r4_ab"]))
    db_ = ly2.top_cells()[0].dbbox()
    return (UNITS[0] + (_CH[0] - ub.left) + (_CH[2] - _CH[0] - db_.width()) / 2,
            UNITS[1] + (_CH[1] - ub.bottom) + (_CH[3] - _CH[1] - db_.height()) / 2)


_dx, _dy = _deg_xy()
B.PLACE = [(n, c, _dx, _dy, r, m) if n == "Xdeg" else (n, c, x, y, r, m) for n, c, x, y, r, m in B.PLACE]

# pad nets on the west edge: box y = 162.355 - pad x - 2
WEST = [(n, round(160.355 - x, 3)) for n, x in WEST]
if PLAN == "east":
    NORTH = [("vinp", 122.0), ("vinn", 127.0), ("vref", 132.0), ("en_3v3", 52.5), ("en_3v3_b", 57.0)]
    EAST = [("iref", 132.5), ("vdd3", 8.0)]      # iref above the units, toward bias_dist_pd
else:
    NORTH = [("vinp", 62.0), ("vinn", 68.0), ("vref", 74.0), ("en_3v3", 93.5), ("en_3v3_b", 98.0)]
    EAST = [("iref", 112.0), ("vdd3", 8.0)]
VDD_PORT = (136.5, 142.5)          # x range of the vdd strap (north edge)
VSS_PORT = (145.5, 151.5)
# Metal3 supply comb
STRIPE_H, STRIPE_P = 2.0, 5.5
STRIPES = []                       # (net, y0, y1)
for k in range(24):
    y0 = 2.0 + STRIPE_P * k
    STRIPES.append((V if k % 2 == 0 else S, y0, y0 + STRIPE_H))
VSS_SPINE = (1.0, 3.0)             # x range, west edge
VDD_SPINE = (152.0, 154.0)         # x range, east edge
STRIPE_X = {V: (4.0, 154.0), S: (1.0, 151.0)}
B.RAILS = STRIPES
B.ROUTE_ORDER = (["a", "b", "vabp", "vabn", "vcn2"] if CUT == "c" else ["dabn", "dabp", "a", "b"]) + [
                 "x", "y", "l1", "l2", "pl", "pr", "vfb", "vabp", "vabn", "vcn2", "vbpc",
                 "vbnc", "vbp", "vbn", "ni", "en_hvd", "en_bd", "ed_x", "en_b", "en_hv", "ls_inn", "ls_inp",
                 "ls_net1", "ls_s1n", "ls_s2n", "en_3v3", "iref", "vdd3", "vinp", "vinn", "vref",
                 "rt_u0", "rb_u0", "rt_u1", "rb_u1", "rt_u2", "rb_u2", "rt_u3", "rb_u3"]
B.ROUTE_ORDER = list(dict.fromkeys(B.ROUTE_ORDER))
if os.environ.get("SLOT_ORDER", "local") == "local":
    # the local nets with many terminals first (each routes alone; in the pad-nets-first order they were blocked),
    # then the pad nets and the long bias / input nets, which can detour
    _first = ["ni", "vbn", "vbnc", "ed_x", "en_b", "en_bd", "ls_s2n", "ls_net1", "ls_s1n", "ls_inn", "ls_inp", "en_hv",
              "y", "x", "l1", "l2", "pl", "pr", "rt_u0", "rb_u0", "rt_u1", "rb_u1", "rt_u2", "rb_u2", "rt_u3", "rb_u3"]
    B.ROUTE_ORDER = [n for n in _first if n in B.ROUTE_ORDER] + [n for n in B.ROUTE_ORDER if n not in _first]
if os.environ.get("SLOT_SEED"):
    # another order of the same nets (the router is sequential: which net goes first decides who gets the rail ends
    # of the sink / tree); the local group stays ahead of the long nets, each group shuffled
    import random
    _rng = random.Random(int(os.environ["SLOT_SEED"]))
    _n = len([n for n in B.ROUTE_ORDER if n in _first]) if os.environ.get("SLOT_ORDER", "local") == "local" else 0
    _a, _b = B.ROUTE_ORDER[:_n], B.ROUTE_ORDER[_n:]
    _rng.shuffle(_a)
    _rng.shuffle(_b)
    B.ROUTE_ORDER = _a + _b
PASSES = int(os.environ.get("SLOT_PASSES", "3"))
ROUNDS = int(os.environ.get("SLOT_ROUNDS", "6"))
LANE = float(os.environ.get("SLOT_LANE", "0.9"))      # access lanes in front of rail ends (SlotBuild.access_lanes)


class SlotBuild(B.Build):
    def route(self, nets=None, passes=None):
        return super().route(nets, passes=passes or PASSES)

    def ripup_reroute(self, rt, bad, rounds=None):
        return super().ripup_reroute(rt, bad, rounds=rounds or ROUNDS)

    def place(self):
        super().place()
        self.reserve = self.access_lanes(LANE) if LANE > 0 else {}

    def access_lanes(self, r, rail=5.0, thin=1.0, near=0.8):
        """Access lanes in front of the ends of the cells' long pin rails (Metal1 / Metal2 terminals at least `rail` um
        long and at most `thin` um wide, ending within `near` um of their cell's edge: the buses of the sink, tree,
        fold cascodes and nmisc, reachable only at their ends). A lane is r um long, as wide as the rail, and counts as
        foreign metal for every other net (router.Router.reserve): wires of other nets keep out of it and cannot shut
        a rail end off by running along the cell edge in front of it, as they did in the first runs. Other nets'
        terminals (with 0.5 um) are cut out of the lanes."""
        ibs = [i.bbox() for i in self.top.each_inst()]
        lanes = {}
        for net, ts in self.terms.items():
            if net in B.SUPPLIES or net is None:
                continue
            for lay, reg in ts:
                for poly in reg.each_merged():
                    bb = poly.bbox()
                    if min(bb.width(), bb.height()) > um(thin):
                        continue
                    ib = next((b for b in ibs if b.contains(bb.center())), None)
                    if ib is None:
                        continue
                    out = []
                    if bb.width() >= um(rail):
                        if bb.left - ib.left <= um(near):
                            out.append(db.Box(bb.left - um(r), bb.bottom, bb.left, bb.top))
                        if ib.right - bb.right <= um(near):
                            out.append(db.Box(bb.right, bb.bottom, bb.right + um(r), bb.top))
                    if bb.height() >= um(rail):
                        if bb.bottom - ib.bottom <= um(near):
                            out.append(db.Box(bb.left, bb.bottom - um(r), bb.right, bb.bottom))
                        if ib.top - bb.top <= um(near):
                            out.append(db.Box(bb.left, bb.top, bb.right, bb.top + um(r)))
                    for b in out:
                        lanes.setdefault(net, {}).setdefault(lay, db.Region()).insert(b)
        n = 0
        for net, rs in lanes.items():
            for lay in list(rs):
                others = db.Region()
                for n2, ts in self.terms.items():
                    if n2 != net:
                        for l2, reg in ts:
                            if l2 == lay:
                                others += reg
                rs[lay] = (rs[lay] - others.sized(um(0.5))).merged()
                n += rs[lay].count()
        print(f"access lanes: {n} ({r} um) on {len(lanes)} nets: {sorted(lanes)}")
        return lanes

    def __init__(self):
        self.ly = db.Layout()
        self.ly.dbu = 0.001
        self.pad = None
        self.top = self.ly.create_cell(TOP)
        self.li = {k: self.ly.layer(*v) for k, v in B.L.items()}
        self.terms = {}

    def prewire(self):
        """The Metal3 supply comb and the vdd / vss port straps with their Via2 onto the top stripes."""
        m3 = self.top.shapes(self.ly.layer(42, 0))
        for net, y0, y1 in STRIPES:
            x0, x1 = STRIPE_X[net]
            m3.insert(db.Box(um(x0), um(y0), um(x1), um(y1)))
        vs = [s for s in STRIPES if s[0] == S]
        vd = [s for s in STRIPES if s[0] == V]
        m3.insert(db.Box(um(VSS_SPINE[0]), um(vs[0][1]), um(VSS_SPINE[1]), um(vs[-1][2])))
        if PLAN == "east":
            # the units fill the NE corner up to y 129.08: vdd gets a Metal3 bar above them (y 131.5..133.5, joined to
            # the east spine, which goes up to it), the vss strap starts 0.6 um above the units on the top vss stripe
            m3.insert(db.Box(um(VDD_SPINE[0]), um(vd[0][1]), um(VDD_SPINE[1]), um(133.5)))
            m3.insert(db.Box(um(VDD_PORT[0] - 0.5), um(131.5), um(VDD_SPINE[1]), um(133.5)))
            ports = ((V, VDD_PORT, (V, 131.5, 133.5), 131.3), (S, VSS_PORT, vs[-1], 129.7))
        else:
            m3.insert(db.Box(um(VDD_SPINE[0]), um(vd[0][1]), um(VDD_SPINE[1]), um(vd[-1][2])))
            ports = ((V, VDD_PORT, vd[-1], vd[-1][1]), (S, VSS_PORT, vs[-1], vs[-1][1]))
        for net, (x0, x1), stripe, ys in ports:
            strap = db.Box(um(x0), um(ys), um(x1), um(BOX[1]))
            self.top.shapes(self.li["m2"]).insert(strap)
            self.top.shapes(self.li["m2_lbl"]).insert(db.Text(net, db.Trans(um((x0 + x1) / 2), um(BOX[1] - 0.3))))
            for xx in range(um(x0 + 0.4), um(x1 - 0.4), um(0.6)):
                for yy in range(um(max(stripe[1], ys) + 0.4), um(stripe[2] - 0.3), um(0.6)):
                    self.top.shapes(self.li["via2"]).insert(db.Box(xx - um(0.13), yy - um(0.13), xx + um(0.13),
                                                                    yy + um(0.13)))
        print(f"supply comb: {len(STRIPES)} stripes, vss spine x {VSS_SPINE}, vdd spine x {VDD_SPINE}")

    def supplies_direct(self):
        """Each supply ring to the stripes of its net that cross it: a Via1 + Via2 stack on the ring's centre line
        inside the stripe (0.3 um from its edges), where no other metal of Metal2 comes within 0.29 um of the 0.38 um
        Metal2 pad; up to 2 stacks per ring and stripe, at most 6 per ring. Rings no stripe reaches are routed
        (build_pad.supplies_routed)."""
        m2 = db.Region(self.top.begin_shapes_rec(self.li["m2"])).merged()
        for _n, _t in self.terms.items():
            for _l, _r in _t:
                if _l == "m2" and _n not in B.SUPPLIES:
                    m2 += _r
        m2.merge()
        m3 = db.Region(self.top.begin_shapes_rec(self.ly.layer(42, 0))).merged()
        failed, n_ok, n_via = [], 0, 0
        for net in B.SUPPLIES:
            for pr in self.supply_rings(net):
                k = 0
                for snet, y0, y1 in STRIPES:
                    if snet != net or k >= 6:
                        continue
                    win = pr & db.Region(db.Box(um(0), um(y0 + 0.3), um(BOX[0]), um(y1 - 0.3)))
                    # no slivers: a ring side touching the window by a few nm joined two sides into one U-shaped piece,
                    # whose bounding box was then taken for one wide side (task R: a vdd tap across d2s_edp's interior
                    # landed on en_bd's Metal1)
                    win = win.sized(-um(0.13)).sized(um(0.13))
                    for piece in win.each():
                        bb = piece.bbox()
                        if bb.width() < um(0.26) or bb.height() < um(0.26):
                            continue
                        done = 0
                        cands = []
                        if bb.width() <= bb.height():       # vertical ring side: centre x, along y
                            xc = (bb.left + bb.right) // 2 // 5 * 5
                            cands = [(xc, (bb.bottom + bb.top) // 2 // 5 * 5)]
                        else:                               # horizontal ring side inside the stripe: along x
                            yc = (bb.bottom + bb.top) // 2 // 5 * 5
                            cands = [(xx // 5 * 5, yc) for xx in range(bb.left + um(0.3), bb.right - um(0.3), um(0.7))]
                        for xx, yy in cands:
                            if done >= 2:
                                break
                            pad = db.Box(xx - um(0.19), yy - um(0.19), xx + um(0.19), yy + um(0.19))
                            if not (db.Region(db.Box(xx - um(0.13), yy - um(0.13), xx + um(0.13), yy + um(0.13)))
                                    - pr).is_empty():
                                continue                    # the cut must sit on the ring's own Metal1
                            if not (m2 & db.Region(pad.enlarged(um(0.29), um(0.29)))).is_empty():
                                continue
                            if not (db.Region(pad.enlarged(um(0.01), um(0.01))) - m3).is_empty():
                                continue
                            cut = db.Box(xx - um(0.13), yy - um(0.13), xx + um(0.13), yy + um(0.13))
                            self.top.shapes(self.li["via1"]).insert(cut)
                            self.top.shapes(self.li["via2"]).insert(cut)
                            self.top.shapes(self.li["m2"]).insert(pad)
                            # Metal1 enclosure of the Via1 along the ring (the ring may be narrower than the pad)
                            if bb.width() <= bb.height():
                                self.top.shapes(self.li["m1"]).insert(db.Box(xx - um(0.13), yy - um(0.19),
                                                                             xx + um(0.13), yy + um(0.19)))
                            else:
                                self.top.shapes(self.li["m1"]).insert(db.Box(xx - um(0.19), yy - um(0.13),
                                                                             xx + um(0.19), yy + um(0.13)))
                            m2 += db.Region(pad)
                            done += 1
                            n_via += 1
                        k += done
                n_ok += k > 0
                if k == 0:
                    failed.append((net, pr))
        print(f"supplies: {n_ok} rings tapped in place ({n_via} stacks), {len(failed)} to route")
        self.supply_straps()
        return failed

    def bridges(self):
        pass

    def rail_labels(self):
        pass

    def ports(self):
        """Metal2 stubs at the edges, the label 0.25 um inside the edge it serves (p3d2s.py files a label under the
        nearest edge: en_hvd's stub is 0.645 um below the north edge, so its label must be nearer the west edge)."""
        def stub(net, box, lx, ly_):
            self.top.shapes(self.li["m2"]).insert(box)
            self.top.shapes(self.li["m2_lbl"]).insert(db.Text(net, db.Trans(um(lx), um(ly_))))
            self.add_term(net, "m2", db.Region(box))
        for net, y in WEST:
            stub(net, db.Box(0, um(y - 0.25), um(2.0), um(y + 0.25)), 0.25, y)
        for net, x in NORTH:
            stub(net, db.Box(um(x - 0.25), um(BOX[1] - 1.6), um(x + 0.25), um(BOX[1])), x, BOX[1] - 0.25)
        for net, y in EAST:
            stub(net, db.Box(um(BOX[0] - 1.6), um(y - 0.25), um(BOX[0]), um(y + 0.25)), BOX[0] - 0.25, y)

    def write(self, path):
        B.drop_close_vias(self.ly, self.top)
        B.fill_same_net_notches(self.ly, self.top)
        top = self.top
        for inst in list(top.each_inst()):
            inst.flatten()
        for c in list(self.ly.top_cells()):
            if c.cell_index() != top.cell_index():
                self.ly.prune_cell(c.cell_index(), -1)
        keep = {(34, 0), (36, 0), (36, 10)}
        for li in self.ly.layer_indexes():
            info = self.ly.get_info(li)
            if (info.layer, info.datatype) not in keep:
                for s in [s for s in top.shapes(li).each() if s.is_text()]:
                    top.shapes(li).erase(s)
        # the slot's vss is the substrate (vss_5v0 = vss_3v3, l2-slot): no ISOSUB; one PR boundary, the box
        top.shapes(self.ly.layer(23, 5)).clear()
        top.shapes(self.ly.layer(0, 0)).clear()
        top.shapes(self.ly.layer(0, 0)).insert(db.Box(0, 0, um(BOX[0]), um(BOX[1])))
        B.write_gds(self.ly, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--place-only", action="store_true")
    ap.add_argument("--out", default=os.path.join(MAC, "layout", "klayout", TOP + ".gds.gz"))
    a = ap.parse_args()
    b = SlotBuild()
    b.place()
    b.prewire()
    b.ports()
    if not a.place_only:
        b.route()
        b.net_labels()
        for line in b.rt.log:
            if any(n in line for n in b.failed):
                print("  ", line)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    b.write(a.out)
    print("wrote", a.out)
    json.dump({n: [(lay, str(r.bbox().to_dtype(0.001))) for lay, r in t] for n, t in b.terms.items()},
              open(re.sub(r"\.gds(\.gz)?$", ".terms.json", a.out), "w"), indent=1)


if __name__ == "__main__":
    main()
