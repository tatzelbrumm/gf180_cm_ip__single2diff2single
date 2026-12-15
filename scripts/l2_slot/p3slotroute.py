#!/usr/bin/env python3
"""slot_16 assembly and routing, phase 3 (session l2-slot). Placement from p3slot.py (PLACE, S2D); nets from g2-slot's
slot_16 sheet (macros/slot_16/netlist/source/slot_16.spice at the checkout given, 0c4561a9 or later: XS2D, the input
pad split); router of the blocks (s16_core.py glue mode, Metal1 to Metal3, 0.7 um grid) over the whole slot frame.

Terminals the router sees (all as labelled pins of cells it places):
  blocks         the phase 3 blocks and s2d_slot (l2-input-pad e28c3c62): their port stubs
  slot cells     l2s_pd, l2s_do, l2s_rbus (b7ad4fa8)
  p3_pad0        Metal2 stubs over the input pad's seven core-edge pins (x 0 .. 4.2: they abut s2d_slot's west pins;
                 vref 0 .. 2.8, into the lane); the overlap with the pad pins is checked (check_pad_stubs)
  p3_pinw1       the output pad's six wrapper pins (west edge, 5 um apart: reached directly), drawn on Metal2 (the
                 harness strip below); until the output pad split
  p3_pad1        after the split (g2-slot's sheet with XD2S): Metal2 stubs x 0 .. 4.2 over the output pad's seven
                 core-edge pins (p3slot.PAD1_Y), abutting d2s_slot's west pins, each named by the sheet net on that
                 XD2S port; d2s_slot itself is placed at p3slot.D2S (pre-check of its GDS: p3d2s.py), its supply ports
                 need D2S_TAPS entries (route() stops without them)
  p3_fane        the east harness pins: dig_out0..11, dig_in0..6 and enable, 0.58 um apart, each with a Metal3 stub
                 to a staggered column of its own, Via2 and an on-grid Metal2 landing (as slot_route.py did); the
                 unused pins of that run are drawn too (obstacles)
  p3_pinbus      analog_bus0..3 (Metal3, 2.3 um high: reached directly) and vbias / ibias0 / ibias1 (unused)
  p3_tap         supply taps: every supply port of a block gets a net of its own (e.g. vdd_5v0~XR), routed to a tap
                 beside it (Metal3 pad, Via3, Metal4 pad); the taps are joined after routing by Metal4 drops from
                 Metal5 trunks that run along the slot's top (vdd_5v0, vss_5v0) and bottom (vdd_3v3) edges to the
                 wrapper's Metal5 supply pins (supply routing above Metal3: owner, via the coordinator)
A keep-out over the middle of the slot (x 380 .. 1190, y above 14) keeps the routing in a corridor along the bottom
edge, so the free area stays in one piece (art later).

The harness wrapper (slot16_wrapper and chipalooza_frame of Tim's harness) draws one Metal3 strip per analog pin
inside the slot's west edge (STRIPS); in the chip each strip is one net and would short every slot Metal3 shape it
touches (found by h-harness's test build 912d235b, coordinator 3 Dec 11:41). The router treats both strips as fixed
Metal3 (s16_core.FIXED_M3, from x 0, 0.02 um larger than the strip each way); the pad nets come in on Metal2 and go
up to Metal3 only east of the strip; check() ANDs the slot's Metal3 and Via2 with the strips grown by the Metal3 space
(must be empty) and repeats the chip-level probe (strips inserted into a copy, LVS, every pad net separate).

    python3 scripts/l2_slot/p3prims.py fetch
    python3 scripts/l2_slot/p3slotroute.py <checkout of claude/g2-slot> [route|supplies|all]
"""
import json
import math
import os
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3block as PB  # noqa: E402
import p3prims as P  # noqa: E402
import p3slot as SL  # noqa: E402
import plan_r as PR  # noqa: E402
import band_s as BS  # noqa: E402
import router as R  # noqa: E402
import s16_core as B  # noqa: E402
import slot_frame as F  # noqa: E402

ROOT = PB.ROOT
W, H = SL.W, SL.H
OUT = os.path.join(ROOT, "macros", "slot_16", "layout")
HELP = os.path.join(OUT, "p3")                     # helper cells (pins, fan-in, taps)
SHEET = "macros/slot_16/netlist/source/slot_16.spice"
# the sheet's 0 V joins (one net each in the layout) and s16_ctrl's own (bg5 = en5, bg5_b = en5_b)
JOIN = {"s16_an_1_en_3v3": "en_3v3", "s16_an_1_en_3v3_b": "en_3v3_b", "s16_an_0_vcm": "vcm", "s16_an_1_vref": "vcm",
        "s16_an_0_vref": "vref", "bg5": "en5", "bg5_b": "en5_b"}
KEEPOUT = [(k, 380.0, 14.0, 1190.0, H) for k in range(3)]
# switch-matrix mode (owner 13 Dec, option B): the sheet's s16_switch_matrix (l1-logic-macros' block: decoder, switch
# columns, pull-downs, bus resistors) replaces s16_ctrl, l2s_do (dig_out pull-downs) and l2s_rbus (bus resistors); it is
# placed as XSM in the former art reserve (p3slot.PLACE), so the keep-out goes, and every harness pin of the east run
# is used. On by itself when the slot sheet instantiates it (S16_SM=0 / 1 forces it).
SM_CELL = "s16_switch_matrix"


def _sm_mode():
    env = os.environ.get("S16_SM")
    if env is not None:
        return env == "1"
    try:
        txt = open(os.path.join(ROOT, SHEET)).read().replace("\n+", " ")
    except OSError:
        return False
    return any(t and t[0][:1].upper() == "X" and SM_CELL in t for t in (ln.split() for ln in txt.splitlines()))


SM = _sm_mode()
# window for the aloisius_art cell (137.4 x 206.8 um, every layer from COMP to Metal5; owner 13 Dec "Do you have room
# for Aloisius Art?", coordinator's proposal): east of the switch matrix, clear of the supply risers; the harness
# fan-in runs below it. The art goes in at the end (owner, 3 Dec). Kept free on every layer (check: art_window_check)
ART_WINDOW = (1000.0, 160.0, 1145.0, 375.0)
# the art itself (owner 13 Dec: "Add Aloisius"): cell aloisius_art copied from the slot frame (slot_frame.SLOT16,
# identical to art/aloisius_art.gds of branch art/aloisius-qsl), centred in ART_WINDOW. Its cell box is
# (-0.1, 0; 137.3, 206.8), so it keeps 3.8 um (x) and 4.1 um (y) from the window edges
ART_CELL = "aloisius_art"
ART_AT = (1003.9, 164.1)
# papst_text (owner 13 Dec: "add papst_text in band A with the vss_5v0 plate"): cell papst_text (Metal5 only, cell box
# (-0.1, 0; 455.25, 37.35)) copied from the slot frame, placed in band A (x 326..1268, y 23..73: no Metal4 / Metal5 /
# Via3 / Via4 there, 1 um clear); under it a Metal4 plate 3 um larger on each side, tied to vss_5v0 by a Metal4 strap
# west to the vss_5v0 Metal5 spine (SPINE, x 290..305; it passes under the vdd_5v0 spine x 310..325, Metal5 only
# there) with Via4 under the spine. Plate, strap and vias in their own cell PAPST_SHIELD (check: papst_check)
PAPST_CELL, PAPST_SHIELD = "papst_text", "papst_shield"
# floorplan v2 (owner 13 Dec 07:00: "Papst can move further northeast, closer to" aloisius_art; 06:40: "in its own
# area with nothing under it"): plate east edge 2.05 um west of ART_WINDOW, plate top 2.05 um below band S (y 377),
# text (Metal5) top 6.55 um below the vdd_5v0 trunk (y 378.5); the plate area is a router keep-out on Metal1..3 and
# papst_check finds nothing else under it. The plate's vss_5v0 tie: a 6 um Metal4 strap from its west bar straight
# up to the vss_5v0 trunk (under the vdd_5v0 trunk, Metal5 only there), Via4 where it meets the trunk
PAPST_AT = (539.7, 334.6)
PAPST_BOX = (-0.1, 0.0, 455.25, 37.35)                 # papst_text's cell box
PAPST_MARGIN = 3.0                                     # plate "a bit bigger than the text" (owner, 13 Dec 06:40)
PAPST_PLATE = tuple(round(v, 3) for v in (PAPST_AT[0] + PAPST_BOX[0] - PAPST_MARGIN, PAPST_AT[1] + PAPST_BOX[1] -
                    PAPST_MARGIN, PAPST_AT[0] + PAPST_BOX[2] + PAPST_MARGIN, PAPST_AT[1] + PAPST_BOX[3] + PAPST_MARGIN))
# the plate as drawn: MSLOT4.1 allows Metal4 at most 30 um wide without slots, so two strips 21.2 / 21.15 um high
# with a 1 um gap, joined by a 6 um bar at the west end (where the strap lands)
_px0, _py0, _px1, _py1 = PAPST_PLATE
PAPST_PLATE_SHAPES = [(_px0, _py0, _px1, round(_py0 + 21.2, 3)), (_px0, round(_py0 + 22.2, 3), _px1, _py1),
                      (_px0, _py0, round(_px0 + 6.0, 3), _py1)]
# owner, 13 Dec 06:40: "metal4 plate a bit bigger than the text, coincident with metal5 and above nofill, the fill
# beneath doesn't matter then": the metal no-fill marker PMNDMY (152/5) drawn again over the whole plate, in
# PAPST_SHIELD; NDMY (111/5, COMP / poly fill) stays as papst_text has it (the fill beneath does not matter; one NDMY
# box over the plate would also break DE.3, NDMY > 15000 um2 with a side > 80 um)
PAPST_NOFILL = {"PMNDMY": (152, 5)}
PAPST_STRAP = (_px0, round(_py1 - 1.0, 3), round(_px0 + 6.0, 3), 412.0)     # into the vss_5v0 trunk (y 400 .. 412.2)
PAPST_BAND = (326.0, 23.0, 1268.0, 73.0)
if SM:
    KEEPOUT = [(k, *ART_WINDOW) for k in range(3)] + [(k, *PAPST_PLATE) for k in range(3)]   # nothing under either
# PLACE entries that stand for sheet instances of another name: placed only while the sheet has that instance
PRESENT = {"l2s_pd": "XPDV", "l2s_do": "XDO0", "l2s_rbus": "XRB0"}
# the switch matrix's supply pins (labels on its top or bottom edge, Metal3 or Metal4) and the slot supply each joins
SM_SUPPLY = {"vdd3": "vdd_3v3", "vdd5": "vdd_5v0", "vss": "vss_5v0"}
SM_SUPPLY_NETS = {"vdd_3v3", "vdd_5v0", "vss_5v0", "vss_3v3"}
SM_SHEET = os.path.join(ROOT, "macros", "slot_16", "netlist", "lvs", "s16_switch_matrix_sheet.spice")
SM_CDL = (P.LOCK["s16_switch_matrix"][0], "macros/s16_ctrl/netlist/lvs/s16_switch_matrix.cdl")   # flattened to devices
RX_CELL = "s16_bias_rx"
SM_PAD = 1.4          # depth of the switch matrix's supply pads (3.0 x 1.4 um Metal3 at its edges)
SM_EDGE = 3.0          # a supply pin within this distance of the block's bottom / top edge gets a strap to the trunk


def _subckt(text, cell):
    """(ports, [(inst, nodes, cell)]) of .subckt <cell> in a SPICE text"""
    lines = text.replace("\n+", " ").splitlines()
    ports, insts, inside = None, [], False
    for ln in lines:
        t = ln.split()
        if not t:
            continue
        if t[0].lower() == ".subckt" and t[1] == cell:
            ports, inside = [x for x in t[2:] if "=" not in x], True
        elif inside and t[0].lower() == ".ends":
            break
        elif inside and t[0][:1] in "Xx":
            nodes = [x for x in t[1:] if "=" not in x]
            insts.append((t[0], nodes[:-1], nodes[-1]))
    return ports, insts


def sm_block_ports():
    """ports of the switch-matrix block as drawn (l1-logic-macros' LVS netlist), else the sheet's"""
    f = P.path(SM_CELL, "net")
    if os.path.exists(f):
        ports, _ = _subckt(open(f).read(), SM_CELL)
        if ports:
            return ports
    return _subckt(open(SM_SHEET).read(), SM_CELL)[0]


def sm_nets(smap):
    """{block port: slot net} for the block as drawn: the sheet's port nets, "sm_<port>" for the nets the sheet keeps
    inside (the receivers' nets, which the drawn block brings out)"""
    return {p: (smap[p] if p in smap else "sm_" + p) for p in sm_block_ports()}


def rx_insts(smap):
    """the receivers of the sheet's switch matrix: {inst: {rx port: slot net}} (matrix ports -> their slot nets, the
    matrix's inner nets -> "sm_<net>")"""
    if rx_absorbed():                                  # inside bias_dist_pd: no receiver at slot level
        return {}
    txt = open(SM_SHEET).read()
    sp, insts = _subckt(txt, SM_CELL)
    rports = _subckt(txt, RX_CELL)[0]                  # the receiver's pins in the sheet (169c15ca: en iin vpg vpc vdd vss)
    out = {}
    for name, nodes, cell in insts:
        if cell == RX_CELL:
            out[name] = {p: (smap[n] if n in smap else "sm_" + n) for p, n in zip(rports, nodes)}
    return out


def sm_smap(inst):
    """{matrix sheet port: slot net} from the slot sheet's instance of the matrix (dig_in[k] -> dig_ink etc.)"""
    name = next(n for n, v in inst.items() if v["cell"] == SM_CELL)
    return dict(zip(_subckt(open(SM_SHEET).read(), SM_CELL)[0], inst[name]["nodes"]))


def sm_supply_pins(gds, at):
    """[(slot net, layer 'M3' | 'M4', pin box in the slot frame, 'bottom' | 'top')] of the switch matrix placed R0 with
    its lower left at <at>: every Metal3 / Metal4 shape of the top cell under a supply label, near an edge"""
    ly = db.Layout()
    ly.read(gds)
    c = ly.cell(SM_CELL) or ly.top_cell()
    bb = c.dbbox()
    dx, dy = at[0] - bb.left, at[1] - bb.bottom
    out = []
    for lay, (dl, tl) in (("M3", ((42, 0), (42, 10))), ("M4", ((46, 0), (46, 10)))):
        shapes = db.Region(c.shapes(ly.layer(*dl))).merged()
        for t in c.shapes(ly.layer(*tl)).each():
            if not t.is_text() or t.text.string not in SM_SUPPLY:
                continue
            pt = t.text.trans.disp
            px, py = pt.x * ly.dbu, pt.y * ly.dbu
            side = "bottom" if py - bb.bottom < SM_EDGE else "top" if bb.top - py < SM_EDGE else None
            if side is None:
                continue
            # the pad only: the supply's Metal3 inside the block runs on from the pad (dba6c16b: vss 58 um, vdd5 97 um
            # long), so the strap and its Via3 cover the label's 3.2 x 1.4 um at the edge, never the whole polygon
            clip = (db.DBox(px - 1.6, bb.top - SM_PAD, px + 1.6, bb.top) if side == "top" else
                    db.DBox(px - 1.6, bb.bottom, px + 1.6, bb.bottom + SM_PAD))
            for poly in shapes.each():
                if poly.inside(pt) or poly.bbox().contains(pt):
                    r = db.Region(poly) & db.Region(clip.to_itype(ly.dbu))
                    if not r.is_empty():
                        pb = r.bbox().to_dtype(ly.dbu)
                        out.append((SM_SUPPLY[t.text.string], lay,
                                    (pb.left + dx, pb.bottom + dy, pb.right + dx, pb.top + dy), side))
                    break
    return out
# the harness wrapper's Metal3 strips over the slot's west edge (slot frame, um): one net each in the chip
STRIPS = {"s16_an[0]": (0.24, 272.695, 4.24, 317.015), "s16_an[1]": (0.24, 102.695, 4.24, 147.015)}
STRIP_NETS = {"s16_an[0]": "s16_an_0_", "s16_an[1]": "s16_an_1_"}     # the slot labels each strip lies over
M3_SPACE = 0.28        # PDK deck metal.rb, Metal3 min_space (M3.2b, 0.3, is for metal wider and longer than 10 um)
STRIP_MARGIN = 0.02    # router obstacle = strip from x 0, grown by this: the router keeps M3_SPACE + STRIP_MARGIN
# the pads' core-edge Metal1 rails (cell 3LM_METAL_RAIL, pad x -0.16 .. 75.16, ending at pad y 349.785 = slot x 0.025;
# harness run 11 full-chip DRC, M1.2a 0.125 um against slot Metal1 at x 0.15; coordinator 4 Dec 03:05 UTC): slot frame
RAILS = {"s16_an[0]": (-1.0, 257.195, 0.025, 332.515), "s16_an[1]": (-1.0, 87.195, 0.025, 162.515)}
M1_SPACE = 0.23        # PDK deck metal.rb, Metal1 min_space (M1.2a): slot Metal1 at x >= 0.255 along the rails
EAST_USED = [f"dig_out[{k}]" for k in range(12)] + [f"dig_in[{k}]" for k in range(24 if SM else 7)] + ["enable"]
BUS_USED = [f"analog_bus{k}" for k in range(4)] + (["vbias", "ibias0", "ibias1"] if SM else [])
SUPPLY_PORT = {"vdd": "vdd_5v0", "vss": "vss_5v0", "vdd5": "vdd_5v0", "vdd3": "vdd_3v3", "sub": "vss_5v0"}
# supply taps (lower left, slot frame; 1.4 x 1.4, on the 0.7 grid): instance port -> position. Task R (8 Dec): the
# blocks between and below the pad bands (R1, R3) cannot drop straight to the top trunks (a strip lies above them), so
# their taps sit on horizontal Metal4 straps to the Metal5 spines (plan_r: vss x 290 .. 305, vdd x 310 .. 325); the
# others drop vertically to their trunk as before. TAP_ROUTE: ("v", net) = vertical Metal4 drop to the net's trunk,
# ("h", net) = horizontal Metal4 strap at the tap's centre line to the net's spine
TAPS = {
    # R1 straps (y 82.1 .. 83.1 vss, 84.2 .. 85.2 vdd), above bg_core_pd (top 81.04): s16_ctrl (MY, supply ports on
    # its west edge), l2s_pd, bg_core_pd
    ("XC", "vss"): (9.1, 81.9), ("XC", "vdd5"): (11.2, 84.0), ("XC", "vdd3"): (9.1, 18.2),
    ("XPD", "vss"): (146.3, 81.9),
    ("XBG", "vss"): (296.1, 81.9), ("XBG", "vdd"): (316.4, 84.0),
    # R3: oa_core_pd's taps on the straps above the oa + dist row (y 251.5 .. 252.5 vss, 253.6 .. 254.6 vdd);
    # bias_dist_pd's below it (y 185.7 .. 186.7 vss, 187.8 .. 188.8 vdd)
    ("XOA", "vss"): (131.6, 251.3), ("XOA", "vdd"): (142.1, 253.4),
    ("XD", "vdd"): (271.6, 187.6), ("XD", "vss"): (352.1, 185.5),
    # R5: pad_ref_rb's and the bypass caps' taps below them (under their supply pins), vertical drops over them to the
    # top trunks
    ("XR", "vdd"): (35.0, 333.9), ("XR", "vss"): (72.8, 333.9),
    ("XCBR", "vss"): (102.9, 333.9), ("XCBM", "vss"): (141.4, 333.9),
    # east zone, as delivered
    ("XRB", "sub"): (1190.8, 196.0),
    ("XDO", "g"): (1220.1, 128.1), ("XDO", "vss"): (1242.5, 125.3),
}
TAP_NET = {("XDO", "g"): "vdd_3v3", ("XDO", "vss"): "vss_3v3"}
# switch-matrix mode: the inverters XIS / XID (vdd on the bottom trunk, vss by strap to the vss spine, y 82.1 .. 83.1
# as s16_ctrl's was), the receivers' supplies by vertical drops beside them to the top trunks
TAPS.update({("XIS", "VDD"): (364.0, 18.2), ("XIS", "VSS"): (364.0, 81.9),
             ("XID", "VDD"): (371.0, 18.2), ("XID", "VSS"): (371.0, 81.9)})
for _n, _x in (("XRX0", 602.0), ("XRX1", 651.0), ("XRXE", 700.0)):   # in the gap west of each receiver
    TAPS.update({(_n, "vdd"): (round(_x - 6.3, 2), 238.7), (_n, "vss"): (round(_x - 3.5, 2), 238.7)})
# bias_dist_pd above the matrix (switch-matrix mode): taps below its west end, vertical drops beside it to the top trunks
TAPS_SM = {("XD", "vdd"): (387.1, 238.7), ("XD", "vss"): (389.9, 238.7)}
# the bias cluster above the matrix (owner 06:15): every tap a vertical Metal4 drop to the top trunks, none in band A;
# XD's in the gap between XBG (x <= 498.6) and XD (x >= 506.8), XOA's west of the cluster, XBG's above it
TAPS_SM.update({("XD", "vdd"): (500.5, 241.5), ("XD", "vss"): (503.3, 241.5),
                ("XOA", "vdd"): (386.4, 252.0), ("XOA", "vss"): (389.2, 252.0),
                ("XBG", "vdd"): (470.4, 344.4), ("XBG", "vss"): (473.2, 344.4)})
# floorplan v2 (owner 07:00 GO; p3slot.PLACE_SM): every tap beside its block's supply pin, on a horizontal Metal4 strap
# to the Metal5 spines (vss x 290 .. 305, vdd x 310 .. 325), none crossing a block of another net's strap: the cores'
# above their top edges (bg y 217.7 / 220.5, oa 226.1 / 228.9), the caps' below them (y 169.4), bias_dist_pd's below
# its port edge (vdd 244.3, vss 247.1); the inverters' VSS on one strap (y 35.0), their VDD by vertical drops to the
# vdd_3v3 trunk. The matrix's top supply pads: SM_TOP_STRAP
TAPS_SM = {("XOA", "vss"): (30.1, 226.1), ("XOA", "vdd"): (42.7, 228.9),
           ("XBG", "vss"): (136.5, 217.7), ("XBG", "vdd"): (149.1, 220.5),
           ("XCBR", "vss"): (186.9, 169.4), ("XCBM", "vss"): (224.7, 169.4),
           ("XD", "vss"): (160.3, 247.1), ("XD", "vdd"): (232.4, 244.3),
           ("XIS", "VDD"): (249.9, 18.2), ("XIS", "VSS"): (249.9, 35.0),
           ("XID", "VDD"): (256.9, 18.2), ("XID", "VSS"): (256.9, 35.0)}
TAPS_SM_ROUTE = {k: ("v" if k[1] == "VDD" else "h") for k in TAPS_SM}
# the matrix's top supply pads (vdd5 slot x 472.85, vss 578.55 at y 230.94) would cross the papst plate on their way up
# to the trunks: a short Metal4 stub up from each pad, then a horizontal Metal4 strap west to its spine, at these
# centre lines (vdd5 below vss, so neither stub crosses the other strap)
SM_TOP_STRAP = {"vdd_5v0": 186.3, "vss_5v0": 189.1}   # cleaned-up matrix (cba81ac7 / 3c636399): top y 183.95
# analog band S (owner 13 Dec 09:38, option (a); band_s.py): in switch-matrix mode the seven harness analog lines run
# shielded from their pins to two exits (p3_bsi, p3_bsb); the band is a router keep-out on Metal2 / Metal3, crossings go
# under it on Metal1. Its Metal4 plane is cut where the matrix's vdd_5v0 strap (y 186.3) crosses (band_s.PLANE_CUTS)
BAND = SM
# bias_dist_pd with the receivers absorbed (its pins iin_* / en_* where the sheet had vpg_* / vpc_* of h0, h1, e): the
# slot nets of those pins while the slot sheet still has the old instance (g2-slot's new slot sheet replaces this)
XD_RX = {"iin_h0": "ibias0", "en_h0": "sm_en_rxh0", "iin_h1": "ibias1", "en_h1": "sm_en_rxh1",
         "iin_e": "sm_rx_ext_in", "en_e": "sm_en_rxe"}
XD_OLD = {"iin_h0": "vpg_h0", "en_h0": "vpc_h0", "iin_h1": "vpg_h1", "en_h1": "vpc_h1", "iin_e": "vpg_e", "en_e": "vpc_e"}


def rx_absorbed():
    """True when bias_dist_pd's sheet has the receivers inside (pins iin_h0 ...)"""
    try:
        return "iin_h0" in sheet_ports(ROOT, "bias_dist_pd")
    except Exception:
        return False


def xd_fix(bmap):
    """bias_dist_pd's pin -> slot net, with the absorbed receivers' pins mapped while the slot sheet is the old one"""
    return {p: (XD_RX[p] if p in XD_RX and n in (XD_OLD[p],) else n) for p, n in bmap.items()}
TAP_NET.update({("XIS", "VDD"): "vdd_3v3", ("XIS", "VSS"): "vss_5v0", ("XID", "VDD"): "vdd_3v3",
                ("XID", "VSS"): "vss_5v0"})
TAP_ROUTE = {k: ("h" if k[0] in ("XC", "XPD", "XBG", "XOA", "XD") and k[1] != "vdd3" else "v") for k in TAPS}
TAP_ROUTE.update({("XIS", "VSS"): "h", ("XID", "VSS"): "h"})
if SM:
    TAPS.update(TAPS_SM)
    TAP_ROUTE.update(TAPS_SM_ROUTE)
    for _k in [k for k in TAPS if k[0] in ("XOA", "XBG", "XD", "XCBR", "XCBM") and k not in TAPS_SM]:
        del TAPS[_k]
    SL.PLACE = [(n, c, *((SL.PLACE_SM[n] + (o,))[:3] if n in SL.PLACE_SM else (x, y, o))) for n, c, x, y, o in SL.PLACE]
SM_ONLY = ("XSM", "XIS", "XID", "XRX0", "XRX1", "XRXE")


def taps(pad1=None):
    """the supply taps in use (task R: the strips are fed by via stacks, not taps); in switch-matrix mode without those
    of s16_ctrl, l2s_do and l2s_rbus"""
    gone = ("XC", "XDO", "XRB", "XPD") if SM else SM_ONLY
    if SM and rx_absorbed():
        gone = gone + ("XRX0", "XRX1", "XRXE")
    return {k: v for k, v in TAPS.items() if k[0] not in gone}


def tap_net(iname, port):
    """the local net of a supply port: <supply>~<instance>"""
    return f"{TAP_NET[(iname, port)] if (iname, port) in TAP_NET else SUPPLY_PORT[port]}~{iname}"


# trunks (y range) a vertical drop ends in, and spines (x range) a strap ends in: plan_r.supplies(); vss_3v3 as before
TRUNK = {"vss_5v0": (400.0, 412.2), "vdd_5v0": (378.5, 398.0), "vdd_3v3": (9.0, 17.0), "vss_3v3": (116.0, 124.0)}
SPINE = {"vss_5v0": (290.0, 305.0), "vdd_5v0": (310.0, 325.0)}


def um(v):
    return int(round(v * 1000))


def wrapper():
    base = db.Layout()
    base.read(F.SLOT16)
    t = base.top_cell()
    pins = {}
    for s in t.shapes(base.layer(42, 10)).each():
        y = s.text.y
        for b in t.shapes(base.layer(42, 0)).each():
            bb = b.bbox()
            if bb.bottom <= y <= bb.top and bb.left <= s.text.x <= bb.right:
                pins[s.text_string] = bb.to_dtype(base.dbu)
    m5 = {}
    for s in t.shapes(base.layer(81, 10)).each():
        for b in t.shapes(base.layer(81, 0)).each():
            if b.bbox().contains(db.Point(s.text.x, s.text.y)):
                m5[s.text_string] = b.bbox().to_dtype(base.dbu)
    return pins, m5


def new_cell(name):
    ly = db.Layout()
    ly.dbu = 0.001
    return ly, ly.create_cell(name)


def write_gds(ly, path):
    """GDS without timestamps (deterministic bytes for the same layout)"""
    opt = db.SaveLayoutOptions()
    opt.gds2_write_timestamps = False
    ly.write(path, opt)


def save(ly, name):
    os.makedirs(HELP, exist_ok=True)
    write_gds(ly, os.path.join(HELP, name + ".gds"))


def helper_cells(pins, pad1=None):
    """the helper cells, in slot coordinates (each placed at its own bounding box, i.e. untransformed); with pad1
    (d2s_slot placed): p3_pad1, Metal2 stubs over the output pad's core-edge pins, instead of p3_pinw1"""
    L = lambda ly, a, b: ly.layer(a, b)  # noqa: E731
    out = {}
    # task R: the pads' pins at x = 0 lie inside the strips now; the slot meets each strip at its east end with
    # Metal2 stubs x L .. L + STUB over the strip's signal pins (labelled with the slot net)
    for k, cname in (("in", "p3_sin"), ("out", "p3_sout")):
        Ls, y0 = SL.STRIP_L[k], SL.BANDS[k][0]
        ly, c = new_cell(cname)
        for n, v in SL.STRIP_PINS[k].items():
            y = y0 + v
            c.shapes(L(ly, 36, 0)).insert(db.Box(um(Ls), um(y - 0.19), um(Ls + SL.STUB), um(y + 0.19)))
            c.shapes(L(ly, 36, 10)).insert(db.Text(n, db.Trans(um(Ls + SL.STUB - 0.35), um(y))))
        save(ly, cname)
        out[cname] = c.bbox().to_dtype(0.001)
    # east digital run: every pin from dig_out[0] to clk (obstacles), the used ones with a staggered fan-in
    ly, c = new_cell("p3_fane")
    run = sorted([(n, bb) for n, bb in pins.items() if bb.left > 1260 and 150.0 < bb.bottom < 174.0],
                 key=lambda t: t[1].bottom)
    ranks, prev, r = {}, None, 0
    for n, bb in run:                     # rank within runs of used pins closer than 3 um
        if n not in EAST_USED:
            continue
        y = (bb.bottom + bb.top) / 2
        r = r + 1 if prev is not None and y - prev < 3.0 else 0
        ranks[n] = r
        prev = y
    g = R.Grid(0.35, 0.35, int((W - 0.35) / R.P) + 1, int((H - 0.35) / R.P) + 1)
    # switch-matrix mode (37 used pins in one run): every landing on a grid row of its own, at or below its pin, rows
    # given top down (the lower pins drop further); a Metal3 drop at the pin's column reaches it (no other stub
    # crosses a column below its pin), so each landing is an on-grid node with a free Metal2 row to the west
    rows, nxt = {}, None
    for n, bb in reversed([t for t in run if t[0] in EAST_USED]):
        jj = int(((bb.bottom + bb.top) / 2 - 0.35) / R.P + 1e-9)
        jj = jj if nxt is None else min(jj, nxt - 1)
        rows[n], nxt = jj, jj
    for n, bb in run:
        c.shapes(L(ly, 42, 0)).insert(db.Box(um(bb.left), um(bb.bottom), um(bb.right), um(bb.top)))
        if n not in EAST_USED:
            continue
        if SM:
            yb5 = math.ceil(bb.bottom / 0.005 - 1e-6) * 0.005
            yt5 = math.floor(bb.top / 0.005 + 1e-6) * 0.005
            x = g.x(g.ci(bb.left) - 3 - 2 * ranks[n])
            yg = g.y(rows[n])
            c.shapes(L(ly, 42, 0)).insert(db.Box(um(x - 0.19), um(yb5), um(bb.left), um(yt5)))
            c.shapes(L(ly, 42, 0)).insert(db.Box(um(x - 0.19), um(yg - 0.19), um(x + 0.19), um(yt5)))
            c.shapes(L(ly, 38, 0)).insert(db.Box(um(x - 0.13), um(yg - 0.13), um(x + 0.13), um(yg + 0.13)))
            c.shapes(L(ly, 36, 0)).insert(db.Box(um(x - 0.19), um(yg - 0.19), um(x + 0.19), um(yg + 0.19)))
            c.shapes(L(ly, 36, 10)).insert(db.Text(n, db.Trans(um(x), um(yg))))
            continue
        yb5 = math.ceil(bb.bottom / 0.005 - 1e-6) * 0.005
        yt5 = math.floor(bb.top / 0.005 + 1e-6) * 0.005
        yp = round((yb5 + yt5) / 2 / 0.005) * 0.005
        i = g.ci(bb.left) - 3 - 2 * ranks[n]
        x = g.x(i)
        j = g.cj(yp)
        c.shapes(L(ly, 42, 0)).insert(db.Box(um(x - 0.19), um(yb5), um(bb.left), um(yt5)))
        c.shapes(L(ly, 38, 0)).insert(db.Box(um(x - 0.13), um(yp - 0.13), um(x + 0.13), um(yp + 0.13)))
        m2 = db.Region(db.Box(um(x - 0.19), um(yp - 0.19), um(x + 0.19), um(yp + 0.19)))
        m2 += db.Region(db.Box(um(x - 0.19), um(min(yp, g.y(j)) - 0.19), um(x + 0.19), um(max(yp, g.y(j)) + 0.19)))
        c.shapes(L(ly, 36, 0)).insert(m2.merged())
        c.shapes(L(ly, 36, 10)).insert(db.Text(n, db.Trans(um(x), um(g.y(j)))))
    save(ly, "p3_fane")
    out["p3_fane"] = c.bbox().to_dtype(0.001)
    # east bus run: analog_bus0..3 (reached directly) and vbias / ibias0 / ibias1 (unused, obstacles)
    ly, c = new_cell("p3_pinbus")
    for n, bb in pins.items():
        if bb.left > 1260 and 174.0 < bb.bottom < 210.0:
            c.shapes(L(ly, 42, 0)).insert(db.Box(um(bb.left), um(bb.bottom), um(bb.right), um(bb.top)))
            if n in BUS_USED and not (BAND and n in BS.ORDER):     # band S: the band takes these from the pin
                c.shapes(L(ly, 42, 10)).insert(db.Text(n, db.Trans(um(bb.left + 1.0), um((bb.bottom + bb.top) / 2))))
    save(ly, "p3_pinbus")
    out["p3_pinbus"] = c.bbox().to_dtype(0.001)
    # supply tap: Metal3 pad 1.4 x 1.4, four Via3, Metal4 pad
    ly, c = new_cell("p3_tap")
    for a, b in ((42, 0), (46, 0), (0, 0)):
        c.shapes(L(ly, a, b)).insert(db.Box(0, 0, um(1.4), um(1.4)))
    for vx in (0.4, 1.0):
        for vy in (0.4, 1.0):
            c.shapes(L(ly, 40, 0)).insert(db.Box(um(vx - 0.13), um(vy - 0.13), um(vx + 0.13), um(vy + 0.13)))
    c.shapes(L(ly, 42, 10)).insert(db.Text("t", db.Trans(um(0.7), um(0.7))))
    save(ly, "p3_tap")
    out["p3_tap"] = c.bbox().to_dtype(0.001)
    if BAND:                                           # band S's router terminals (ibias exits, bus / vbias ends)
        out.update(BS.terminal_cells(new_cell, save, BS.geometry(pins)))
    return out


SLOT_PARTS = {"s2d_slot": "gf180mcu_IOPadSingle2Diff", "d2s_slot": "gf180mcu_IOPadDiff2Single"}   # the pads' slot parts


def sheet_ports(sheets, cell):
    """port order of a sheet subcircuit (the block's own sheet netlist, or a pad's slot part: s2d_slot, d2s_slot)"""
    if cell in PB.BLOCKS:
        nl = PB.BLOCKS[cell]["netlist"]
        nl = nl[0] if isinstance(nl, (list, tuple)) else nl       # the block's own sheet comes first
        m = __import__("re").match(r"^([0-9a-f]{7,40}):(.+)$", nl)
        if m:                                                     # a sheet at a pinned commit (p3block)
            import subprocess
            f = f"{m.group(1)}:{m.group(2)}"
            txt = subprocess.run(["git", "-C", sheets, "show", f], capture_output=True, check=True,
                                 text=True).stdout.replace("\n+", " ")
        else:
            f = os.path.join(sheets, nl)
            txt = open(f).read().replace("\n+", " ")
    elif cell == SM_CELL:                          # the switch matrix: the xschem netlist of g2-slot's sheet
        f = SM_SHEET
        txt = open(f).read().replace("\n+", " ")
    else:
        f = os.path.join(sheets, "macros", SLOT_PARTS[cell], "netlist", "source", cell + ".spice")
        txt = open(f).read().replace("\n+", " ")
    for line in txt.splitlines():
        t = line.split()
        if t and t[0].lower() == ".subckt" and t[1] == cell:
            return [x for x in t[2:] if "=" not in x]
    raise SystemExit(f"no .subckt {cell} in {f}")


def slot_insts(sheets):
    sys.path.insert(0, os.path.join(sheets, "scripts", "g2slot"))
    import xs
    return xs.read_spice(os.path.join(sheets, SHEET))["slot_16"]["insts"]


def d2s_west_pins(gds):
    """d2s_slot's pad-side pins: Metal2 labels within 1.5 um of its west edge -> slot y (placed at SL.D2S)"""
    ly = db.Layout()
    ly.read(gds)
    t = ly.top_cell()
    pr = db.Region(t.begin_shapes_rec(ly.layer(0, 0))).bbox()
    bb = (t.bbox() if pr.empty() else pr).to_dtype(ly.dbu)
    out = {}
    for s in t.shapes(ly.layer(36, 10)).each():
        if s.is_text() and s.text.x * ly.dbu - bb.left < 1.5:
            out[s.text_string] = round(SL.D2S[1] + s.text.y * ly.dbu - bb.bottom, 3)
    return out


def d2s_pad1(sheets):
    """None without XD2S on the sheet; else {slot net: slot y} of the output pad's core-edge pins: d2s_slot's west
    pins (from its GDS), each named by the sheet net on that XD2S port; their y must be SL.PAD1_Y"""
    inst = slot_insts(sheets)
    if "XD2S" not in inst:
        return None
    ports = dict(zip(sheet_ports(sheets, "d2s_slot"), inst["XD2S"]["nodes"]))
    west = d2s_west_pins(P.path("d2s_slot"))
    pad1 = {ports[p]: y for p, y in west.items()}
    assert sorted(pad1.values()) == sorted(SL.PAD1_Y), ("d2s_slot west pins", west, SL.PAD1_Y)
    return pad1


def prim_gds(c):
    if c in PB.BLOCKS:
        return PB.block_gds(c)
    if c.startswith("bypass_cap_"):
        return SL.gds_of(c)
    if c.startswith("p3_"):
        return os.path.join(HELP, c + ".gds")
    return P.path(c)


def placements(sheets, boxes, pad1=None):
    """(instance, cell, x, y, orient, {cell pin: slot net}) for the router"""
    sys.path.insert(0, os.path.join(sheets, "scripts", "g2slot"))
    import xs
    subs = xs.read_spice(os.path.join(sheets, SHEET))
    inst = subs["slot_16"]["insts"]
    j = lambda n: JOIN.get(n, n)  # noqa: E731
    out = []
    parts = []                      # task R: the strips are not router instances (stubs p3_sin / p3_sout, keep-outs)
    smap = {p: j(n) for p, n in sm_smap(inst).items()} if SM else {}
    rx = rx_insts(smap) if SM else {}
    for name, cell, x, y, orient in SL.PLACE + parts:
        key = PRESENT.get(cell, name)
        if cell == SM_CELL:                          # the sheet's instance of the switch matrix (XC in 899dbfd8)
            if not SM:
                continue
            nets = {p: (f"_{n}~XSM" if n in SM_SUPPLY_NETS else n) for p, n in sm_nets(smap).items()}  # "_": straps
            nets.update({p: f"_{n}~XSM" for p, n in SM_SUPPLY.items()})     # (supplies()), not routed
        elif cell == RX_CELL and name not in inst:   # a receiver of the matrix, placed beside it (slot-level
            if name not in rx:                       # receivers of a later sheet: the block branch below)
                continue
            nets = dict(rx[name])
        elif key not in inst or (key == name and inst[name]["cell"] not in (cell, "bypass_cap")):
            continue                                 # not in this sheet (switch-matrix mode: XC as s16_ctrl, XDO, XRB)
        elif cell in P.LOCK and P.LOCK[cell] is P.GLUE:      # a standard cell of the sheet (XIS / XID)
            gp = _subckt(open(P.path(cell, "net")).read(), cell)[0]
            nets = {p: j(n) for p, n in zip(gp, inst[name]["nodes"])}
        elif cell in PB.BLOCKS or cell in SLOT_PARTS:
            nets = {p: j(n) for p, n in zip(sheet_ports(sheets, cell), inst[name]["nodes"])}
            if cell == "bias_dist_pd" and SM:
                nets = xd_fix(nets)
            if cell == "s16_ctrl":
                nets = {p: n for p, n in nets.items() if p not in ("bg5", "bg5_b")}   # joined inside the block
        elif cell == "l2s_pd":
            nets = {"vcm": "vcm", "vref": "vref", "en_b": j(inst["XPDV"]["nodes"][1]), "vss": "vss_5v0"}
        elif cell == "l2s_do":
            nets = dict({f"do{k}": inst[f"XDO{k}"]["nodes"][0] for k in range(12)}, g="vdd_3v3", vss="vss_3v3")
        elif cell.startswith("bypass_cap_"):           # the sheet's XCBR / XCBM: plate c, body vss
            nets = {"c": j(inst[name]["nodes"][0]), "vss": "vss_5v0"}
        elif cell == "l2s_rbus":
            nets = {"sub": "vss_5v0"}
            for k in range(4):
                a, b = inst[f"XRB{k}"]["nodes"][:2]
                nets[a] = a
                nets[{0: "bus0_i", 1: "bus1_i", 2: "vcm", 3: "vref"}[k]] = j(b)
        sup_tap = {}
        for (iname, port) in taps(pad1):          # supply ports: a net of their own, to the tap
            if iname == name:
                nets[port] = tap_net(iname, port)
                sup_tap[TAP_NET.get((iname, port)) or SUPPLY_PORT[port]] = tap_net(iname, port)
        if SM and sup_tap:                        # other ports the sheet ties to a supply (bias_dist_pd's selbg, iout2,
            sup_tap.setdefault("vss_3v3", sup_tap.get("vss_5v0"))   # en2_b): to the block's tap of that supply
            nets = {p: (sup_tap.get(n) or n) for p, n in nets.items()}
        out.append((name, cell, x, y, orient, nets))
    for c, bb in boxes.items():
        if c == "p3_tap":
            continue
        if c in ("p3_sin", "p3_sout") and SM:      # the strip ports' nets as the sheet has them (en_s2d / en_d2s)
            k = "in" if c == "p3_sin" else "out"
            cell, iname = ("s2d_slot", "XS2D") if k == "in" else ("d2s_slot", "XD2S")
            pm = dict(zip(sheet_ports(sheets, cell), inst[iname]["nodes"]))
            nets = {n: j(pm[SL.STRIP_PORT[k][n]]) for n in SL.STRIP_PINS[k]}
        elif c in ("p3_sin", "p3_sout"):
            nets = {n: j(n) for n in SL.STRIP_PINS["in" if c == "p3_sin" else "out"]}
        elif c == "p3_pad0":
            nets = {n: j(n) for n in SL.PAD0}
        elif c == "p3_pad1":
            nets = {n: j(n) for n in pad1}
        elif c == "p3_pinw1":
            nets = {n: j(n) for n in ("s16_an_1_vinp", "s16_an_1_vinn", "s16_an_1_vref", "s16_an_1_iref",
                                      "s16_an_1_en_3v3", "s16_an_1_en_3v3_b")}
        elif c == "p3_fane":
            nets = {n: n.replace("[", "").replace("]", "") for n in EAST_USED}
        elif c in ("p3_bsi", "p3_bsb"):                # band S terminals
            nets = {n: n for n in BS.ORDER if (n in BS.EXITS) == (c == "p3_bsi")}
        elif c == "p3_pinbus" and BAND:                # band S takes the pins: obstacles only
            nets = {}
        else:
            nets = {n: n for n in BUS_USED}
        out.append((c.upper(), c, bb.left, bb.bottom, None, nets))
    for (iname, port), (x, y) in taps(pad1).items():
        net = tap_net(iname, port)
        out.append((f"T_{iname}_{port}", "p3_tap", x, y, None, {"t": net}))
    return out


def strip_keepout():
    """task R: the router stays out of the strips (x 0 .. L, the band, KEEP around it but not east of x = L: the stubs
    begin there) and out of the via-stack zones at their east ends (x L .. L + 10.8, Metal1 to Metal3)"""
    ko = []
    for k, sk in (("in", SL.S2D), ("out", SL.D2S)):
        for lay in range(3):
            ko.append((lay, -1.0, sk[1] - PR.KEEP, sk[2], sk[3] + PR.KEEP))
    for n, sk, bx, lv in PR.stacks(SL.STRIP_L):
        L = SL.STRIP_L[sk]
        for lay in range(3):
            ko.append((lay, L, bx[1], L + 10.8, bx[3]))
    return ko


MAX_EXP = 4000000      # A* expansions per path: the harness pins' nets detour through the bottom corridor (about
#                        2000 grid steps, most of the west region explored); the block default (600000) is too few


def route(sheets):
    import functools
    if not getattr(R.Grid.route, "slot_patched", False):
        orig = R.Grid.route

        @functools.wraps(orig)
        def route_more(self, net, sources, targets, cost=None, max_exp=None):
            return orig(self, net, sources, targets, cost=cost, max_exp=MAX_EXP)
        route_more.slot_patched = True
        R.Grid.route = route_more
    pins, m5 = wrapper()
    pad1 = None                     # task R: the output pad's pins at x = 0 are inside its strip
    boxes = helper_cells(pins, pad1)
    pl = placements(sheets, boxes, pad1)
    B.I.clear()
    for name, cell, x, y, orient, nets in pl:
        B.place(name, cell, x, y, nets, orient)
    B.BOX_W, B.BOX_H, B.CELL = W, H, "slot_16"
    B.PORTS, B.GROUND, B.SHIELD, B.GLUE = {}, "vss_5v0", None, True
    B.GLUE_COST = {0: (3.0, 3.0), 1: (1.0, 1.6), 2: (4.0, 4.0)}
    # the pads' Metal1 rails as fixed Metal1 (KEEPOUT blocks like metal: nodes and wires keep the Metal1 space)
    B.KEEPOUT, B.PORT_EDGE = list(KEEPOUT) + [(0, *r) for r in RAILS.values()] + strip_keepout(), "bottom"
    if BAND:                                           # band S: Metal2 / Metal3 keep-out (routes cross on Metal1)
        _g = BS.geometry(pins)
        B.KEEPOUT += [(k, *b) for b in _g["keep"] for k in (1, 2)] + [(0, *b) for b in _g["keep_m1"]]
    B.FIXED_M3 = [(0.0, y0 - STRIP_MARGIN, x1 + STRIP_MARGIN, y1 + STRIP_MARGIN) for _, y0, x1, y1 in STRIPS.values()]
    B.prim_gds = prim_gds
    B.prims = P
    B.M2_PIN_JOG = True
    B.WIDTH_FIX = True
    os.makedirs(OUT, exist_ok=True)
    gds = os.path.join(OUT, "slot_16_routed.gds")
    first = []
    for attempt in range(10):
        r = B.build(gds, os.path.join(OUT, "slot_16_route.json"), first)
        bad = [f.split(":")[0] for f in r["failed"]]
        print(f"slot_16: attempt {attempt}: failed {r['failed']}", flush=True)
        if not bad:
            break
        first = list(dict.fromkeys(bad + first))
    print("merged", PB.dedupe(gds))
    return gds, r


BRANCH_W = 1.0       # Metal4 drop / strap width (DC supply currents of a few uA to some 100 uA)
LAY = {"M2": (36, 0), "M3": (42, 0), "M4": (46, 0), "M5": (81, 0), "V2": (38, 0), "V3": (40, 0), "V4": (41, 0)}
VIA_LOWER = {"V2": "M2", "V3": "M3", "V4": "M4"}
VIA_UPPER = {"V2": "M3", "V3": "M4", "V4": "M5"}


def via_array(box, enc=0.06):
    """0.26 um vias at 0.62 um pitch filling box (x1, y1, x2, y2) less enc on every side, centred"""
    x1, y1, x2, y2 = box[0] + enc, box[1] + enc, box[2] - enc, box[3] - enc
    nx, ny = int((x2 - x1 - 0.26) / 0.62 + 1e-9) + 1, int((y2 - y1 - 0.26) / 0.62 + 1e-9) + 1
    if x2 - x1 < 0.26 or y2 - y1 < 0.26:
        return []
    ox = x1 + (x2 - x1 - (0.26 + 0.62 * (nx - 1))) / 2
    oy = y1 + (y2 - y1 - (0.26 + 0.62 * (ny - 1))) / 2
    return [(ox + 0.62 * i, oy + 0.62 * j, ox + 0.62 * i + 0.26, oy + 0.62 * j + 0.26) for i in range(nx) for j in range(ny)]


# slot ports that reach the input strip's east-end stubs (the sheet's names, RN): labelled there at the top level
STUB_PORT = {"s16_an_0_outp": "s16_an_0_outp", "s16_an_0_outn": "s16_an_0_outn", "vcm": "s16_an_0_vcm",
             "vref": "s16_an_0_vref"}
# task R: the pad sessions' strip cells in place of the placeholders. Off by default (the owner holds the global placement,
# 8 Dec 18:20; the pushed slot_16 stays as it is): S16_STRIP_OUT=1 puts l2-output-pad's delivered d2s_slot (D2S_R) in,
# S16_STRIP_IN=1 the input strip once its cell and lock exist.
# Slot pass of 13 Dec: both strips are in (the input strip is this session's block s2d_slot, built by p3block; the
# output strip l2-output-pad's d2s_slot, P.LOCK D2S_R); S16_STRIP_IN=0 / S16_STRIP_OUT=0 bring the placeholders back
STRIPS_DELIVERED = {"in": os.environ.get("S16_STRIP_IN", "1") == "1", "out": os.environ.get("S16_STRIP_OUT", "1") == "1"}
STRIP_OF = {"s2d_slot": "in", "d2s_slot": "out"}


def strip_cell(ly, k):
    """placeholder strip until the pad session delivers it: the outline (PR boundary) and its east-end pins (Metal2
    signal pins x L - 1 .. L; supply landings Metal2 + Metal3), no devices"""
    name = {"in": "s2d_slot", "out": "d2s_slot"}[k]
    c = ly.create_cell(name)
    L, w = SL.STRIP_L[k], SL.BANDS[k][1] - SL.BANDS[k][0]
    c.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, um(L), um(w)))
    for n, v in SL.STRIP_PINS[k].items():          # unlabelled: the slot's stub labels name these nets
        c.shapes(ly.layer(36, 0)).insert(db.Box(um(L - 1.0), um(v - 0.19), um(L), um(v + 0.19)))
    for n, (v0, v1) in SL.STRIP_SUPPLY[k].items():
        for lay in ("M2", "M3"):
            c.shapes(ly.layer(*LAY[lay])).insert(db.Box(um(L - 1.0), um(v0), um(L), um(v1)))
    return c


def supplies(routed, final, pad1=None):
    """task R supply network (plan_r.supplies / stacks: Metal5 trunks, spines and feed plates, Metal4 crossings), Via4
    where Metal4 meets Metal5 of its net, the via stacks at the strips' east ends with their Metal2 / Metal3 landings
    abutting the strips' supply pins, Metal4 drops (vertical, to a trunk) and straps (horizontal, to a spine) from
    every tap, the wrapper's Metal5 pins and labels, and the strips (placeholders until delivered). Checks: Metal4 /
    Metal5 of different supplies at least 0.3 / 0.5 um apart"""
    pins, m5 = wrapper()
    for n, (y0, y1) in PR.M5_PIN_Y.items():            # a wrapper Metal5 pin drawn only in part (vdd_5v0: the pin bar)
        bb = m5[n]
        assert bb.bottom <= y0 < y1 <= bb.top, (n, bb, y0, y1)
        m5[n] = db.DBox(bb.left, y0, bb.right, y1)
    ly = db.Layout()
    ly.read(routed)
    top = ly.cell("slot_16")
    li = {k: ly.layer(*v) for k, v in LAY.items()}
    by = {}                                            # (net, layer) -> Region
    add = lambda n, lay, b: by.setdefault((n, lay), db.Region()).insert(db.Box(*[um(v) for v in b]))  # noqa: E731
    for n, lay, nm, b in PR.supplies(SL.STRIP_L):
        add(n, lay, b)
    for n, bb in m5.items():                           # the wrapper's Metal5 pins
        add(n, "M5", (bb.left, bb.bottom, bb.right, bb.top))
    add("vss_3v3", "M5", (1236.0, TRUNK["vss_3v3"][0], W - 0.02, TRUNK["vss_3v3"][1]))
    vias = []
    for n, sk, bx, lv in PR.stacks(SL.STRIP_L):        # via stacks and landings (x L .. stack east end)
        L = SL.STRIP_L[sk]
        land = (L, bx[1], bx[2], bx[3])
        for v in lv:
            add(n, VIA_LOWER[v], land if VIA_LOWER[v] in ("M2", "M3") else bx)
            add(n, VIA_UPPER[v], land if VIA_UPPER[v] in ("M2", "M3") else bx)
            vias += [(v, q) for q in via_array(bx)]
    for (iname, port), (x, y) in taps(pad1).items():   # drops and straps from the taps
        net = TAP_NET.get((iname, port)) or SUPPLY_PORT[port]
        xc, yc = x + 0.7, y + 0.7
        add(net, "M4", (x, y, x + 1.4, y + 1.4))
        if TAP_ROUTE[(iname, port)] == "v":
            y0, y1 = TRUNK[net]
            add(net, "M4", (xc - BRANCH_W / 2, min(y, y0), xc + BRANCH_W / 2, max(y + 1.4, y1)))
        else:
            x0, x1 = SPINE[net]
            add(net, "M4", (min(x, x0), yc - BRANCH_W / 2, max(x + 1.4, x1), yc + BRANCH_W / 2))
    if SM:                                             # the switch matrix's supply pins: Metal4 straps to the trunks
        at = next((x, y) for n, cell, x, y, o in SL.PLACE if cell == SM_CELL)
        pins_sm = sm_supply_pins(prim_gds(SM_CELL), at)
        assert {n for n, *_ in pins_sm} >= {"vdd_3v3", "vdd_5v0", "vss_5v0"}, ("switch-matrix supply pins", pins_sm)
        for net, lay, (x0, y0, x1, y1), side in pins_sm:
            t0, t1 = TRUNK[net]
            assert (side == "bottom") == (t1 < y0), ("supply pin on the far side from its trunk", net, side)
            sx0, sx1 = (x0, x1) if x1 - x0 >= BRANCH_W else ((x0 + x1 - BRANCH_W) / 2, (x0 + x1 + BRANCH_W) / 2)
            if side == "top" and net in SM_TOP_STRAP:   # stub up, strap west to the spine (floorplan v2)
                yh = SM_TOP_STRAP[net]
                add(net, "M4", (sx0, y0, sx1, yh + BRANCH_W / 2))
                p0, p1 = SPINE[net]
                add(net, "M4", (min(p0, sx0), yh - BRANCH_W / 2, max(p1, sx1), yh + BRANCH_W / 2))
            else:
                add(net, "M4", (sx0, min(y0, t0 + 0.5), sx1, max(y1, t1 - 0.5)))
            if lay == "M3":                            # Via3 over the pin's overlap with the strap
                vias += [("V3", q) for q in via_array((max(x0, sx0), y0, min(x1, sx1), y1))]
    if BAND:                                           # band S's Metal4 straps into the vss_5v0 trunk (Via4 below)
        for b in BS.geometry(pins)["straps"]:
            add("vss_5v0", "M4", b)
    # Via4 wherever a net's Metal4 meets its Metal5 (overlap boxes, 0.1 um inside)
    for (n, lay), r in list(by.items()):
        if lay != "M4" or (n, "M5") not in by:
            continue
        ov = (r.merged() & by[(n, "M5")].merged())
        for p in ov.each():
            bb = p.bbox().to_dtype(0.001)
            vias += [("V4", q) for q in via_array((bb.left, bb.bottom, bb.right, bb.top), enc=0.1)]
    # checks: different supplies apart on Metal4 (0.3) and Metal5 (0.5)
    nets = sorted({n for n, _ in by})
    for lay, sp in (("M4", 0.3), ("M5", 0.5), ("M3", 0.3), ("M2", 0.3)):
        for i, a in enumerate(nets):
            for b in nets[i + 1:]:
                if (a, lay) in by and (b, lay) in by:
                    near = by[(a, lay)].merged().sized(um(sp)) & by[(b, lay)].merged()
                    assert near.is_empty(), (lay, a, b, near.bbox().to_dtype(0.001))
    for (n, lay), r in by.items():
        top.shapes(li[lay]).insert(r.merged())
    for v, q in vias:
        top.shapes(li[v]).insert(db.Box(*[um(t) for t in q]))
    # labels: wrapper Metal5 pins, the harness Metal3 pins (east)
    for n, bb in m5.items():
        top.shapes(ly.layer(81, 10)).insert(db.Text(n, db.Trans(um(bb.left + 3.155), um((bb.bottom + bb.top) / 2))))
    for n, bb in pins.items():
        if n.startswith(("s16_an_0_", "s16_an_1_")):
            continue
        top.shapes(ly.layer(42, 10)).insert(db.Text(n, db.Trans(um(bb.left + 3.155), um((bb.bottom + bb.top) / 2))))
    for n, v in SL.STRIP_PINS["in"].items():           # top-level names of the slot ports on the input strip's stubs
        if n in STUB_PORT:
            top.shapes(ly.layer(36, 10)).insert(db.Text(STUB_PORT[n], db.Trans(um(SL.STRIP_L["in"] + 0.35),
                                                                            um(SL.BANDS["in"][0] + v))))
    for k in ("in", "out"):                            # the strips (placeholders until delivered)
        if STRIPS_DELIVERED[k]:
            name = {"in": "s2d_slot", "out": "d2s_slot"}[k]
            src = db.Layout()
            src.read(PB.block_gds(name) if name in PB.BLOCKS else P.path(name))
            c = ly.create_cell(name)
            c.copy_tree(src.cell(name))
            bb = c.bbox().to_dtype(ly.dbu)
            assert abs(bb.width() - SL.STRIP_L[k]) < 1e-3 and abs(bb.height() - 75.0) < 1e-3, (name, bb)
        else:
            c = strip_cell(ly, k)
        top.insert(db.CellInstArray(c.cell_index(), db.Trans(0, um(SL.BANDS[k][0]))))
    if STRIPS_DELIVERED["in"]:                         # top-level names of the input pad's nets at its pins (x 0)
        import stretto_s2d as S2
        for n, y in S2.WEST.items():
            top.shapes(ly.layer(36, 10)).insert(db.Text("s16_an_0_" + n, db.Trans(um(0.12), um(SL.BANDS["in"][0] + y))))
    if STRIPS_DELIVERED["out"]:                        # top-level names of the output pad's nets at its pins (x 0)
        for n, y in zip(SL.PAD1_NETS[SL.PAD1_CUT], SL.PAD1_Y):
            top.shapes(ly.layer(36, 10)).insert(db.Text("s16_an_1_" + n, db.Trans(um(0.12), um(y))))
    if BAND:                                           # band S (signals, guards, planes, vias, exit pads)
        top.insert(db.CellInstArray(BS.write_cell(ly, BS.geometry(pins)).cell_index(), db.Trans()))
    if SM:                                             # the art in its window
        src = db.Layout()
        src.read(F.SLOT16)
        art = ly.create_cell(ART_CELL)
        art.copy_tree(src.cell(ART_CELL))
        top.insert(db.CellInstArray(art.cell_index(), db.Trans(um(ART_AT[0]), um(ART_AT[1]))))
        pt = ly.create_cell(PAPST_CELL)                # papst_text and its vss_5v0 plate in band A
        pt.copy_tree(src.cell(PAPST_CELL))
        top.insert(db.CellInstArray(pt.cell_index(), db.Trans(um(PAPST_AT[0]), um(PAPST_AT[1]))))
        sh = ly.create_cell(PAPST_SHIELD)
        for b in PAPST_PLATE_SHAPES + [PAPST_STRAP]:
            sh.shapes(li["M4"]).insert(db.Box(*[um(v) for v in b]))
        for lay in PAPST_NOFILL.values():
            sh.shapes(ly.layer(*lay)).insert(db.Box(*[um(v) for v in PAPST_PLATE]))
        t0, t1 = TRUNK["vss_5v0"]
        for q in via_array((PAPST_STRAP[0], max(t0, PAPST_STRAP[1]), PAPST_STRAP[2], min(t1, PAPST_STRAP[3])), enc=0.1):
            sh.shapes(li["V4"]).insert(db.Box(*[um(t) for t in q]))
        top.insert(db.CellInstArray(sh.cell_index(), db.Trans()))
    write_gds(ly, final)
    return {f"{n} {lay}": round(r.merged().area() * 1e-6, 1) for (n, lay), r in sorted(by.items())}


def art_window_check(gds):
    """shapes of the slot other than the art (all drawn layers, the wrapper's PR boundary excepted) inside
    ART_WINDOW: must be none; the art: one instance of ART_CELL at ART_AT, its box inside ART_WINDOW"""
    ly = db.Layout()
    ly.read(gds)
    top = ly.cell("slot_16")
    win = db.Region(db.DBox(*ART_WINDOW).to_itype(ly.dbu))
    art = ly.cell(ART_CELL)
    hit = {}
    for li in ly.layer_indexes():
        inf = ly.get_info(li)
        if inf.layer == 0 or inf.datatype not in (0,):
            continue
        it = top.begin_shapes_rec(li)
        if art is not None:
            it.unselect_cells([art.cell_index()])
        r = db.Region(it) & win
        if not r.is_empty():
            hit[inf.to_s()] = round(r.area() * ly.dbu ** 2, 2)
    insts = [i for i in top.each_inst() if art is not None and i.cell_index == art.cell_index()]
    placed = len(insts) == 1 and insts[0].trans.disp == db.Vector(um(ART_AT[0]), um(ART_AT[1])) and \
        insts[0].dbbox().inside(db.DBox(*ART_WINDOW))
    return dict(window=ART_WINDOW, ok=not hit and placed, shapes=hit, art=ART_CELL, art_at=ART_AT, art_placed=placed)


def papst_check(gds):
    """papst_text at PAPST_AT inside PAPST_PLATE; nothing but papst_text and PAPST_SHIELD on Metal4 / Metal5 / Via3 /
    Via4 inside PAPST_PLATE, nor on Metal4 / Via3 / Via4 within 0.3 um of plate or strap, nor anything on any drawn
    layer under the plate (floorplan v2: "nothing under it"); the plate joined to vss_5v0 (Via4 where its strap meets
    the vss_5v0 trunk); the no-fill markers over the whole plate"""
    ly = db.Layout()
    ly.read(gds)
    top = ly.cell("slot_16")
    pt, sh = ly.cell(PAPST_CELL), ly.cell(PAPST_SHIELD)
    ins = [i for i in top.each_inst() if pt is not None and i.cell_index == pt.cell_index()]
    placed = len(ins) == 1 and ins[0].trans.disp == db.Vector(um(PAPST_AT[0]), um(PAPST_AT[1])) and \
        ins[0].dbbox().inside(db.DBox(*PAPST_PLATE))
    plate = db.Region(db.DBox(*PAPST_PLATE).to_itype(ly.dbu))
    near = plate + db.Region(db.DBox(*PAPST_STRAP).to_itype(ly.dbu))
    near = near.sized(um(0.3))
    hit = {}
    for n in ("M4", "M5", "V3", "V4"):
        li = ly.find_layer(*LAY[n])
        if li is None:
            continue
        it = top.begin_shapes_rec(li)
        it.unselect_cells([c.cell_index() for c in (pt, sh) if c is not None])
        r = db.Region(it) & (plate if n == "M5" else near)
        if not r.is_empty():
            hit[n] = round(r.area() * ly.dbu ** 2, 2)
    v4 = sh is not None and not db.Region(sh.begin_shapes_rec(ly.find_layer(*LAY["V4"]))).is_empty()
    under = {}                                         # anything else under the plate, any drawn layer: must be none
    skip = [c.cell_index() for c in (pt, sh) if c is not None]
    for li in ly.layer_indexes():
        inf = ly.get_info(li)
        if inf.layer == 0 or inf.datatype != 0:
            continue
        it = top.begin_shapes_rec(li)
        it.unselect_cells(skip)
        r = db.Region(it) & plate
        if not r.is_empty():
            under[inf.to_s()] = round(r.area() * ly.dbu ** 2, 2)
    hit.update({f"under {k}": v for k, v in under.items()})
    nofill = {}                                        # plate area not under each no-fill marker: must be 0
    for n, lay in PAPST_NOFILL.items():
        li = ly.find_layer(*lay)
        cov = db.Region(top.begin_shapes_rec(li)) if li is not None else db.Region()
        nofill[n] = round((plate - cov).area() * ly.dbu ** 2, 2)
    return dict(at=PAPST_AT, plate=PAPST_PLATE, strap=PAPST_STRAP, placed=placed, shield_v4=v4, shapes=hit,
                nofill_open=nofill, ok=placed and v4 and not hit and not any(nofill.values()))


def check_pad_stubs(final, pad1=None):
    """each input pad core-edge pin (Metal2, 0.38 high, at the slot's west edge) is overlapped by slot_16's Metal2 in
    the 0.24 um strip x 0 .. 0.24 over its whole height"""
    ly = db.Layout()
    ly.read(final)
    m2 = db.Region(ly.cell("slot_16").begin_shapes_rec(ly.layer(36, 0))).merged()
    res = {}
    for n, y in list(SL.PAD0.items()) + list((pad1 or {}).items()):
        strip = db.Region(db.Box(0, um(y - 0.19), um(0.24), um(y + 0.19)))
        res[n] = (strip - m2).is_empty()
    return res


def strip_zone(grow=0.0):
    """the two harness strips, from the slot edge x 0 (nothing of the slot's Metal3 / Via2 may lie there), grown"""
    z = db.Region()
    for _, y0, x1, y1 in STRIPS.values():
        z.insert(db.Box(0, um(y0), um(x1), um(y1)))
    return z.sized(um(grow)) if grow else z


def strip_check(final):
    """slot_16's Metal3 and Via2 (flat) AND the strips grown by the Metal3 space: must be empty; also at 0.30 um"""
    ly = db.Layout()
    ly.read(final)
    t = ly.cell("slot_16")
    res = {}
    for lname, lay in (("Metal3", (42, 0)), ("Via2", (38, 0))):
        r = db.Region(t.begin_shapes_rec(ly.layer(*lay))).merged()
        for g in (M3_SPACE, M3_SPACE + STRIP_MARGIN):
            hit = r & strip_zone(g)
            res[f"{lname}_within_{g:.2f}"] = [str(p.bbox().to_dtype(0.001)) for p in hit.each()]
    res["ok"] = not any(v for v in res.values())
    return res


def rail_zone(grow=M1_SPACE):
    """where slot Metal1 must not be: the rails grown by the Metal1 space (x < 0.255 along both pad spans, and the
    corners at the span ends)"""
    z = db.Region()
    for x0, y0, x1, y1 in RAILS.values():
        z.insert(db.Box(um(x0), um(y0), um(x1), um(y1)))
    return z.sized(um(grow))


def rail_check(final, extra=None):
    """slot Metal1 (flat) against the pads' Metal1 rails: AND with the rails grown by 0.23 um must be empty, and the
    rails' separation check against the slot's Metal1 (the chip's M1.2a) must report nothing. `extra`: a Metal1 box
    added to a copy first (the negative test)"""
    ly = db.Layout()
    ly.read(final)
    t = ly.cell("slot_16")
    m1 = db.Region(t.begin_shapes_rec(ly.layer(34, 0))).merged()
    if extra:
        m1 = (m1 + db.Region(db.Box(*[um(v) for v in extra]))).merged()
    rails = db.Region()
    for x0, y0, x1, y1 in RAILS.values():
        rails.insert(db.Box(um(x0), um(y0), um(x1), um(y1)))
    hit = m1 & rail_zone()
    sep = rails.separation_check(m1, um(M1_SPACE))
    return dict(within=[str(p.bbox().to_dtype(0.001)) for p in hit.each()],
                m1_2a=[str(e.to_dtype(0.001)) for e in sep.each()][:10], ok=hit.is_empty() and sep.is_empty())


def label_nets(gds, strips=False):
    """metal connectivity (Metal1 .. Metal5, Via1 .. Via4) of slot_16's labels: {label: net id}; with strips=True the
    two harness strips are added on Metal3 with their wrapper labels (the chip as the harness builds it)"""
    ly = db.Layout()
    ly.read(gds)
    t = ly.cell("slot_16")
    if strips:
        for n, (x0, y0, x1, y1) in STRIPS.items():
            t.shapes(ly.layer(42, 0)).insert(db.Box(um(x0), um(y0), um(x1), um(y1)))
            t.shapes(ly.layer(42, 10)).insert(db.Text(n, db.Trans(um((x0 + x1) / 2), um((y0 + y1) / 2))))
    l2n = db.LayoutToNetlist(db.RecursiveShapeIterator(ly, t, []))
    mets = [(34, 0), (36, 0), (42, 0), (46, 0), (81, 0)]
    vias = [(35, 0), (38, 0), (40, 0), (41, 0)]
    M = [l2n.make_layer(ly.layer(*m), f"m{k}") for k, m in enumerate(mets)]
    V = [l2n.make_layer(ly.layer(*v), f"v{k}") for k, v in enumerate(vias)]
    for k in range(5):
        l2n.connect(M[k])
    for k in range(4):
        l2n.connect(V[k])
        l2n.connect(M[k], V[k])
        l2n.connect(V[k], M[k + 1])
    l2n.extract_netlist()
    out = {}
    for k, m in enumerate(mets):          # the top cell's own labels only (the slot's pins; sub-cells repeat names)
        for s in t.shapes(ly.layer(m[0], 10)).each():
            if not s.is_text():
                continue
            net = l2n.probe_net(M[k], db.Point(s.text.x, s.text.y))
            if net is not None:           # a label on no metal of its layer names nothing
                out[s.text_string] = (net.circuit().name, net.cluster_id)   # ids repeat across circuits
    return out


def strip_probe(final, cdl, d):
    """h-harness's chip-level probe: the strips inserted into a copy of slot_16. (1) KLayout LVS of the copy (strips
    without labels) against the slot reference must match; (2) the labels' metal nets with the labelled strips equal
    those without: each strip's net carries no slot label, the 7 input pad nets and the 6 output pad nets stay apart
    (except the sheet's own join s16_an_0_vcm = s16_an_1_vref)"""
    import shutil
    import tempfile
    sys.path.insert(0, PB.CHECKS)
    import l1_checks
    os.makedirs(d, exist_ok=True)
    ly = db.Layout()
    ly.read(final)
    t = ly.cell("slot_16")
    for x0, y0, x1, y1 in STRIPS.values():
        t.shapes(ly.layer(42, 0)).insert(db.Box(um(x0), um(y0), um(x1), um(y1)))
    tmp = tempfile.mkdtemp()               # the copy is slot_16.gds + STRIPS; the lvsdb below holds its geometry
    probe = os.path.join(tmp, "slot_16.gds")
    ly.write(probe)
    ok, log = l1_checks.lvs(probe, "slot_16", cdl, os.path.join(d, "lvs"), check_ports=False)
    shutil.rmtree(tmp, ignore_errors=True)
    a, b = label_nets(final), label_nets(final, strips=True)
    groups = lambda m: sorted(sorted(n for n in m if m[n] == v) for v in set(m.values()))  # noqa: E731
    ga = groups(a)
    gb = [g for g in groups(b) if not set(g) & set(STRIPS)]
    strip_groups = {n: [m for m in b if b[m] == b[n] and m != n] for n in STRIPS}
    pads = {}
    for s, pre in STRIP_NETS.items():
        lab = sorted(n for n in a if n.startswith(pre))
        pads[s] = dict(labels=len(lab), nets=len({b[n] for n in lab}),
                       shared=[g for g in groups({n: b[n] for n in lab}) if len(g) > 1])
    res = dict(lvs=ok, lvs_log=os.path.relpath(log, ROOT), same_label_nets=ga == gb, strip_net_labels=strip_groups,
               pads=pads)
    res["ok"] = ok and ga == gb and not any(strip_groups.values())
    with open(os.path.join(d, "probe.json"), "w") as f:
        json.dump(res, f, indent=1)
    return res


# LVS names: each joined group of the sheet is one net in the layout, named by its slot port where it has one; vss_3v3
# and vss_5v0 meet in the substrate (the harness joins them outside the slot too)
RN = {"en_3v3": "s16_an_1_en_3v3", "en_3v3_b": "s16_an_1_en_3v3_b", "vcm": "s16_an_0_vcm", "s16_an_1_vref": "s16_an_0_vcm",
      "vref": "s16_an_0_vref", "bg5": "en5", "bg5_b": "en5_b", "vss_3v3": "vss_5v0",
      # the harness pins' names in the wrapper (dig_out[k], dig_in[k]); the sheet writes dig_outk, dig_ink
      **{f"dig_out{k}": f"dig_out[{k}]" for k in range(12)}, **{f"dig_in{k}": f"dig_in[{k}]" for k in range(24)}}
FLAT_PARTS = {"d2s_slot"}     # pad slot parts whose LVS reference is flattened (flat GDS; std cells shared with s16_ctrl)


def flatten_spice(text, top):
    """one flat .subckt `top` of devices from a SPICE hierarchy (case kept; subcircuit calls without parameters):
    instance names and internal nets get the instance path joined by "_" ("#" of Magic names becomes "h")"""
    subs, cur = {}, None
    for line in text.replace("\n+", " ").splitlines():
        t = line.split()
        if not t or t[0].startswith("*"):
            continue
        if t[0].lower() == ".subckt":
            cur = t[1].lower()
            subs[cur] = ([x.lower() for x in t[2:] if "=" not in x], [])
        elif t[0].lower() == ".ends":
            cur = None
        elif cur and not t[0].startswith("."):
            subs[cur][1].append(t)
    out = []

    def walk(c, path, nmap):
        for t in subs[c][1]:
            nodes = [x for x in t[1:] if "=" not in x]
            params = [x for x in t[1:] if "=" in x]
            model, nodes = nodes[-1], nodes[:-1]
            m = lambda n: nmap.get(n.lower(), "_".join(path + [n]).replace("#", "h"))  # noqa: E731
            if t[0][0] in "xX" and model.lower() in subs:
                assert not params, (c, t)
                walk(model.lower(), path + [t[0]], dict(zip(subs[model.lower()][0], (m(n) for n in nodes))))
            else:
                name = t[0] if not path else t[0][0] + "_".join(path + [t[0]])
                out.append(" ".join([name] + [m(n) for n in nodes] + [model] + params))
    ports = subs[top.lower()][0]
    walk(top.lower(), [], {p: p for p in ports})
    return f"* {top}: flattened by p3slotroute.flatten_spice\n.subckt {top} {' '.join(ports)}\n" + "\n".join(out) + \
        f"\n.ends {top}\n"


def rn_for(sheet):
    """RN restricted to the sheet's own joins: an entry applies if its net is on the sheet and its name is a net of the
    sheet too (or a wrapper bus name dig_out[k] / dig_in[k]). The output pad split (XD2S) removed the joins
    en_3v3 = s16_an_1_en_3v3, en_3v3_b = s16_an_1_en_3v3_b, vcm = s16_an_1_vref: en_3v3 / en_3v3_b are internal now"""
    nets = set(sheet["ports"]) | {n for ins in sheet["insts"].values() for n in ins["nodes"]}
    return {k: v for k, v in RN.items() if k in nets and (v in nets or "[" in v)}


BLOCK_CELLS = ["s16_ctrl", "pad_ref_rb", "bias_dist_pd", "oa_core_pd", "bg_core_pd", "s2d_slot"]
CAP_REF = os.path.join(ROOT, "macros", "bypass_cap", "netlist", "lvs")     # bypass_cap.py's references


def subckt_line(f, cell):
    txt = open(f).read().replace("\n+", " ")
    for line in txt.splitlines():
        t = line.split()
        if t and t[0].lower() == ".subckt" and t[1] == cell:
            return [x for x in t[2:] if "=" not in x]
    raise SystemExit(f"no .subckt {cell} in {f}")


def dedupe_subckts(text):
    """keep the first definition of every .subckt; a later different one (another dialect of the same cell: KLayout CDL
    first, then the block's xschem netlist) is dropped and named on stderr"""
    import re
    out, seen, cur, name = [], {}, None, None
    norm = lambda b: re.sub(r"\s+", " ", "\n".join(b).lower()).strip()  # noqa: E731
    for line in text.replace("\n+", " ").splitlines():
        t = line.split()
        if t and t[0].lower() == ".subckt":
            cur, name = [line], t[1]
            continue
        if cur is not None:
            cur.append(line)
            if t and t[0].lower() == ".ends":
                if name in seen:
                    if seen[name] != norm(cur):
                        print(f"refs: second, different definition of {name} dropped", file=sys.stderr)
                else:
                    seen[name] = norm(cur)
                    out += cur
                cur = None
            continue
        out.append(line)
    return "\n".join(out) + "\n"


def refs(sheets, d):
    """slot_16's LVS references: the blocks' own (macros/<block>/netlist/lvs/), s2d_slot's (l2-input-pad), and the
    slot level from the sheet with the joins of RN; CDL (KLayout, through the PDK converter) and SPICE (netgen)"""
    import re
    import subprocess
    sys.path.insert(0, os.path.join(sheets, "scripts", "g2slot"))
    import xs
    subs = xs.read_spice(os.path.join(sheets, SHEET))
    rev = subprocess.run(["git", "-C", sheets, "rev-parse", "--short=8", "HEAD"], capture_output=True,
                         text=True).stdout.strip()
    rnm = rn_for(subs["slot_16"])
    rn = lambda n: rnm.get(n, n)  # noqa: E731
    ports = list(dict.fromkeys(rn(p) for p in subs["slot_16"]["ports"]))
    used = {ins["cell"] for ins in subs["slot_16"]["insts"].values()}
    part_refs = {c: P.path(c, "net") for c in SLOT_PARTS if c in used}      # s2d_slot, and d2s_slot after the split
    part_refs = {c: f for c, f in part_refs.items() if STRIPS_DELIVERED[STRIP_OF[c]] and c not in BLOCK_CELLS}
    if SM and SM_CELL in used:                         # l1-logic-macros' block, with its own reference
        part_refs[SM_CELL] = P.path(SM_CELL, "net")
    blocks = [c for c in BLOCK_CELLS if c in used] if SM else BLOCK_CELLS
    os.makedirs(d, exist_ok=True)
    for c in FLAT_PARTS & set(part_refs):
        flat = os.path.join(d, c + "_flat.spice")
        open(flat, "w").write(flatten_spice(open(part_refs[c]).read(), c))
        part_refs[c] = flat
    lines, glue = [], set()
    if SM and SM_CELL in used:
        blocks = blocks + [RX_CELL]
    for iname, ins in subs["slot_16"]["insts"].items():
        cell = ins["cell"]
        if cell == "vsource" or (cell in SLOT_PARTS and not STRIPS_DELIVERED[STRIP_OF[cell]]):
            continue
        if iname in SL.CAP_CELL:                       # bypass_cap area=... -> the drawn cell of that area
            lines.append(f"{iname} {' '.join(rn(n) for n in ins['nodes'])} {SL.CAP_CELL[iname]}")
            continue
        if SM and cell == SM_CELL:                     # the block as drawn, then the receivers beside it
            smap = dict(zip(sheet_ports(sheets, cell), ins["nodes"]))
            refp = subckt_line(part_refs[cell], cell)
            bn = sm_nets(smap)
            lines.append(f"{iname} {' '.join(rn(bn[p]) for p in refp)} {cell}")
            for rname, rnets in rx_insts(smap).items():
                rp = subckt_line(os.path.join(ROOT, "macros", PB.BLOCKS[RX_CELL]["macro"], "netlist", "lvs",
                                              RX_CELL + ".spice"), RX_CELL)
                lines.append(f"{rname} {' '.join(rn(rnets[p]) for p in rp)} {RX_CELL}")
            continue
        if cell in P.LOCK and P.LOCK[cell] is P.GLUE:  # a standard cell of the sheet (XIS / XID)
            lines.append(f"{iname} {' '.join(rn(n) for n in ins['nodes'])} {cell}")
            glue.add(cell)
            continue
        if cell in BLOCK_CELLS or cell in part_refs or (SM and cell == RX_CELL):
            bmap = dict(zip(sheet_ports(sheets, cell), ins["nodes"]))
            if cell == "bias_dist_pd" and SM:
                bmap = xd_fix(bmap)
            if cell == "s16_ctrl":
                bmap = {p: (RN.get(n) if p in ("bg5", "bg5_b") else n) for p, n in bmap.items()}
            refp = subckt_line(part_refs[cell], cell) if cell in part_refs else \
                subckt_line(os.path.join(ROOT, "macros", PB.BLOCKS[cell]["macro"], "netlist", "lvs", cell + ".spice"), cell)
            lines.append(f"{iname} {' '.join(rn(bmap[p]) for p in refp)} {cell}")
        else:
            ins2 = dict(ins, nodes=[rn(n) for n in ins["nodes"]])
            lines.append(PB.card({"join": {}}, subs, iname, ins2, "X"))
    os.makedirs(d, exist_ok=True)
    top = (f"* slot_16: slot-level LVS reference from g2-slot's sheet ({SHEET} at {rev}), written by "
           f"scripts/l2_slot/p3slotroute.py; joined nets: {rnm}\n.subckt slot_16 {' '.join(ports)}\n"
           + "\n".join(lines) + "\n.ends slot_16\n")
    sp_top = os.path.join(d, "slot_16_top.spice")
    open(sp_top, "w").write(top)
    conv = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"), "libs.tech",
                        "klayout", "tech", "lvs", "gf180_xschem_klayout_spice_convert.py")

    def convert(src, dst, calls):
        subprocess.run([sys.executable, conv, "-o", dst, src], check=True, capture_output=True)
        fixed = []
        for line in open(dst).read().splitlines():
            t = line.split()
            if t and not t[0].startswith(("*", ".", "X", "x")) and t[-1] in calls:
                line = "X" + line
            fixed.append(line)
        return "\n".join(fixed) + "\n"
    caps = sorted(set(SL.CAP_CELL.values()))
    cdl = [convert(sp_top, os.path.join(d, "slot_16_top.cdl"), set(blocks) | set(part_refs) | set(caps) | glue)]
    spice = [top]
    for c, ref in part_refs.items():
        if SM and c == SM_CELL:                        # the block's own KLayout reference (flattened), as its LVS used it
            cdl.append(subprocess.run(["git", "-C", ROOT, "show", f"{SM_CDL[0]}:{SM_CDL[1]}"], capture_output=True,
                                      check=True, text=True).stdout)
            spice.append(open(ref).read())
            continue
        calls = set(re.findall(r"^\.subckt\s+(\S+)", open(ref).read(), re.M | re.I))
        cdl.append(convert(ref, os.path.join(d, c + ".cdl"), calls))
        spice.append(open(ref).read())
    for c in blocks:
        base = os.path.join(ROOT, "macros", PB.BLOCKS[c]["macro"], "netlist", "lvs", c)
        cdl.insert(0, open(base + ".cdl").read())
        spice.insert(0, open(base + ".spice").read())
    for c in caps:
        cdl.insert(0, open(os.path.join(CAP_REF, c + ".cdl")).read())
        spice.insert(0, open(os.path.join(CAP_REF, c + ".spice")).read())
    for c in sorted(glue):                             # slot-level standard cells: netgen (Magic) netlist (KLayout:
        spice.insert(0, open(P.path(c, "mspice")).read())     # flattened into their devices, below)
    out = dict(cdl=os.path.join(d, "slot_16.cdl"), spice=os.path.join(d, "slot_16.spice"), rev=rev, ports=ports)
    if SM:                                             # KLayout: glue cells flattened into their devices (p3block)
        lib = "\n".join(open(P.path(c, "net")).read() for c in sorted(P.LOCK) if P.LOCK[c] is P.GLUE
                        and os.path.exists(P.path(c, "net")))
        cdl = [PB.flatten_glue(t, lib) for t in cdl]
        # and no definition of a glue cell (or of its standard cells) left: KLayout flattens the layout's glue cells
        # only when the reference has no counterpart
        gl = set(re.findall(r"^\.subckt\s+(\S+)", lib, re.M | re.I))
        cdl = [re.sub(r"^\.subckt\s+(\S+)\b.*?^\.ends\b[^\n]*\n?",
                      lambda m: "" if m.group(1) in gl else m.group(0), t, flags=re.M | re.I | re.S) for t in cdl]
    if SM:                                             # one definition per subcircuit (shared glue / std cells)
        cdl, spice = [dedupe_subckts("\n".join(cdl))], [dedupe_subckts("\n".join(spice))]
    open(out["cdl"], "w").write("\n".join(cdl))
    open(out["spice"], "w").write("\n".join(spice))
    txt = open(out["cdl"]).read()
    i = txt.index(".subckt slot_16")                 # negative: the first MOS of the slot level (XPDV) W doubled
    m = re.compile(r"^(\S+ .*fet\S* .*?W=)([0-9.e+-]+)(u|e-6)", re.M | re.I).search(txt, i)
    neg = os.path.join(d, "slot_16_negative.cdl")
    open(neg, "w").write(txt[:m.start(2)] + f"{float(m.group(2)) * 2:g}" + txt[m.end(2):])
    out["neg"], out["neg_dev"] = neg, m.group(1).split()[0]
    return out


def port_check(lvsdb):
    """every top-level port of the reference names a net of the layout's top cell (its labels; case-insensitive); a
    net may carry several names joined by commas (two labels on one net). Without the deck's port check the layout's
    top circuit has no pins, so the labelled nets are used"""
    l = db.LayoutVsSchematic()
    l.read(lvsdb)
    rt = l.reference.circuit_by_name("SLOT_16")
    lt = l.netlist().circuit_by_name("slot_16")
    lay = [n.name for n in lt.each_net() if n.name]
    names = {n.lower() for p in lay for n in p.split(",")}
    missing = [p.name() for p in rt.each_pin() if p.name().lower() not in names]
    return dict(ok=not missing, missing=missing, reference=rt.pin_count(), layout_named_nets=len(lay),
                joined=[p for p in lay if "," in p])


def check(sheets):
    import shutil
    import subprocess
    sys.path.insert(0, PB.CHECKS)
    import l1_checks
    import relayout_prims as RP
    gds = os.path.join(OUT, "slot_16.gds")
    r = refs(sheets, os.path.join(ROOT, "macros", "slot_16", "netlist", "lvs"))
    vd = os.path.join(ROOT, "macros", "slot_16", "verification", "layout")
    shutil.rmtree(vd, ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, "slot_16", os.path.join(vd, "drc"))
    print(f"slot_16: KLayout DRC {n} {per or ''}", flush=True)
    # the deck's own port check (flag_missing_ports) compares names one to one; a layout net that carries two
    # wrapper labels (the sheet's joins: s16_an_0_vcm + s16_an_1_vref, vss_3v3 + vss_5v0) is named "a,b" and fails
    # it although the compare matches. So: the compare without it, then the ports checked here (each reference port
    # is a layout pin name, or one of the names of a joined pin)
    ok, log = l1_checks.lvs(gds, "slot_16", r["cdl"], os.path.join(vd, "lvs"), check_ports=False)
    ports = port_check(os.path.join(vd, "lvs", "slot_16.lvsdb"))
    print(f"slot_16: KLayout LVS {'match' if ok else 'MISMATCH'}; ports {ports['ok']} (joined: {ports['joined']})",
          flush=True)
    nok, nlog = l1_checks.lvs(gds, "slot_16", r["neg"], os.path.join(vd, "lvs_negative"), check_ports=False)
    rc = rail_check(gds)
    neg = rail_check(gds, extra=(0.15, 300.0, 0.55, 301.0))          # negative test: a Metal1 jumper at x 0.15
    rail = dict(rails=RAILS, m1_space=M1_SPACE, check=rc, negative_fails=not neg["ok"], negative=neg)
    print(f"slot_16: pad rails: slot Metal1 within {M1_SPACE} um: {'none' if rc['ok'] else rc}; negative test "
          f"{'fails as expected' if not neg['ok'] else 'DID NOT FAIL'}", flush=True)
    aw = art_window_check(gds) if SM else None
    if aw is not None:
        print(f"slot_16: art window {ART_WINDOW}: {ART_CELL} at {ART_AT} {'placed' if aw['art_placed'] else 'NOT PLACED'}; "
              f"other shapes: {aw['shapes'] or 'none'}", flush=True)
    pc = papst_check(gds) if SM else None
    if pc is not None:
        print(f"slot_16: papst_text at {PAPST_AT} {'placed' if pc['placed'] else 'NOT PLACED'}, vss_5v0 plate "
              f"{PAPST_PLATE} {'with Via4' if pc['shield_v4'] else 'WITHOUT Via4'}; other shapes: {pc['shapes'] or 'none'}; "
              f"plate outside no-fill markers: {pc['nofill_open']}",
              flush=True)
    sc = strip_check(gds)
    print(f"slot_16: harness strips: Metal3 / Via2 within {M3_SPACE} um: {'none' if sc['ok'] else sc}", flush=True)
    sp = strip_probe(gds, r["cdl"], os.path.join(vd, "strip_probe"))
    print(f"slot_16: strip probe: LVS with strips {'match' if sp['lvs'] else 'MISMATCH'}; label nets unchanged "
          f"{sp['same_label_nets']}; strip nets carry {sp['strip_net_labels']}; pads {sp['pads']}", flush=True)
    mn, mok, mrpt, mout = l1_checks.magic_netgen(gds, "slot_16", r["spice"], os.path.join(vd, "magic"))
    lu = subprocess.run([sys.executable, os.path.join(HERE, "lu_check.py"), "--per-well", gds], capture_output=True,
                        text=True).stdout.strip()
    rd = os.path.join(OUT, "render")
    os.makedirs(rd, exist_ok=True)
    RP.draw(gds, os.path.join(rd, "slot_16.png"), top_labels_only=True)
    RP.draw(gds, os.path.join(rd, "slot_16_west.png"), [0.0, 0.0, 380.0, 412.71])
    rel = lambda p: os.path.relpath(p, ROOT)  # noqa: E731
    res = dict(block="slot_16", sheets_commit=r["rev"], drc=n, drc_per=per, drc_report=rel(rep), lvs=ok,
               lvs_log=rel(log), negative=dict(changed=r["neg_dev"], fails=not nok, log=rel(nlog)), magic_drc=mn,
               netgen=mok, magic_report=rel(mrpt), netgen_report=rel(mout), lu_check=lu, pad_stubs="task R: the pads' pins at x = 0 lie inside the strips",
               ports=ports, harness_strips=dict(strips=STRIPS, m3_space=M3_SPACE, check=sc, probe=sp), pad_rails=rail,
               art_window=aw, papst=pc,
               primitives=json.load(open(os.path.join(P.CACHE, "provenance.json"))))
    with open(os.path.join(vd, "RESULTS.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(f"slot_16: KLayout DRC {n} {per or ''}; LVS {'match' if ok else 'MISMATCH'}; negative "
          f"{'fails as expected' if not nok else 'DID NOT FAIL'}; Magic DRC {mn}; netgen {'match' if mok else 'MISMATCH'}",
          flush=True)
    print(lu, flush=True)
    return res


def free_area(gds):
    """free area of the slot: every shape on every layer (not the PR boundary, not labels), grown by 1 um"""
    import free_area as FA
    ly = db.Layout()
    ly.read(gds)
    t = ly.cell("slot_16")
    occ = db.Region()
    for li in ly.layer_indexes():
        inf = ly.get_info(li)
        if (inf.layer, inf.datatype) == (0, 0) or inf.datatype == 10:
            continue
        occ += db.Region(t.begin_shapes_rec(li))
    grown = occ.merged().sized(um(1.0)).merged() & db.Region(db.Box(0, 0, um(W), um(H)))
    used = grown.area() * 1e-6
    rs = FA.rects(~FA.raster(grown, W, H), int(2000 / FA.G ** 2))
    return used, rs


def report():
    base = os.path.join(ROOT, "macros", "slot_16")
    r = json.load(open(os.path.join(base, "verification", "layout", "RESULTS.json")))
    rt = json.load(open(os.path.join(OUT, "slot_16_route.json")))
    mu = rt["metal_um2"]
    tot = {Lr: sum(v.get(Lr, 0) for v in mu.values()) for Lr in ("M1", "M2", "M3")}
    used, rs = free_area(os.path.join(OUT, "slot_16.gds"))
    rows = "\n".join(f"| {n} | `{c}` | {x:g}, {y:g} | {o or 'R0'} |" for n, c, x, y, o in
                     SL.PLACE + [("XS2D", "s2d_slot", SL.S2D[0], SL.S2D[1], None),
                                 ("XD2S", "d2s_slot", SL.D2S[0], SL.D2S[1], None)])
    d2s = P.LOCK["d2s_slot"][0]
    frs = "\n".join(f"| {k + 1} | {x0:.1f}, {y0:.1f} to {x1:.1f}, {y1:.1f} | {x1 - x0:.1f} x {y1 - y0:.1f} | "
                    f"{(x1 - x0) * (y1 - y0):.0f} |" for k, (x0, y0, x1, y1) in enumerate(rs[:6]))
    hs = r["harness_strips"]
    hs_chk = "empty" if hs["check"]["ok"] else f"NOT EMPTY {hs['check']}"
    hs_lvs = "match" if hs["probe"]["lvs"] else "MISMATCH"
    hs_same = "unchanged" if hs["probe"]["same_label_nets"] else "CHANGED"
    hs_lab = "no slot label" if not any(hs["probe"]["strip_net_labels"].values()) else hs["probe"]["strip_net_labels"]
    hs_p0, hs_p1 = (f"{hs['probe']['pads'][k]['labels']} labels on {hs['probe']['pads'][k]['nets']} nets"
                    for k in ("s16_an[0]", "s16_an[1]"))
    md = f"""# slot_16, phase 3 (session l2-slot): assembled, routed, checked

Layout `macros/slot_16/layout/slot_16.gds` (1274.27 x 412.71 um, top cell `slot_16`), built by
`scripts/l2_slot/p3slotroute.py` from the phase 3 blocks (`BLOCKS.md`), the two pads' slot parts s2d_slot
(l2-input-pad e28c3c62) and d2s_slot (l2-output-pad {d2s}, option (c), 155 x 135 at (4.2, 2)), and the slot cells
(`l2s_pd`, `l2s_do`, `l2s_rbus`, b7ad4fa8), against the slot_16 sheet at {r['sheets_commit']} (migration; g2-slot's
XS2D and XD2S, the l2s_rbus dummies). Floorplan and its reasons: `SLOT_PLAN.md`, `p3slot.py`. Pre-checks of d2s_slot:
`p3d2s.py` (cell) and `p3d2s.py --plan` (everything up to routing), both PASS.

| inst | cell | lower left (um) | orientation |
| --- | --- | --- | --- |
{rows}

## Routing

Router of the blocks (`s16_core.py` glue mode, Metal1 to Metal3, 0.7 um grid) over the whole slot, A* limit raised to
{MAX_EXP} expansions (the harness pins' nets detour through the bottom corridor). A keep-out over x 380 .. 1190 above
y 14 keeps the routing in a corridor along the bottom edge. Pad pins: Metal2 stubs x 0 .. 4.2 over the input pad's
seven core-edge pins (`p3_pad0`, abutting s2d_slot's west pins; vref 0 .. 2.8 into the lane) and over the output
pad's seven (`p3_pad1`, abutting d2s_slot's west pins en_hvd vfb vabp a vcn2 b vabn, slot y 136.355 .. 106.355,
named by the sheet nets s16_an_1_*); the east harness pins (0.58 um apart) through a staggered fan-in
(`p3_fane`). Routing metal: Metal1 {tot['M1']:.0f} um2, Metal2 {tot['M2']:.0f} um2, Metal3 {tot['M3']:.0f} um2.

Supplies: every supply port of a block is routed (as its own net, e.g. `vdd_5v0~XR`) to a tap beside it (Metal3 pad,
four Via3, Metal4 pad); Metal4 drops (1 um) join the taps to Metal5 trunks along the top edge (vss_5v0 y 391 .. 399,
vdd_5v0 y 379 .. 387 with a riser to its pin) and the bottom edge (vdd_3v3 y 9 .. 17), and vss_3v3 (XDO's source)
by a short trunk to its pin (y 116 .. 124); Via4 columns where a drop meets its trunk. d2s_slot: vdd / vss taps
0.55 um above its north edge (x 143.15 / 152.05, east of l2s_pd and its drop), vdd3 just east of it under the
vdd_3v3 trunk's west end (159.85, 9.3). Different supplies' Metal4 stay
at least 0.3 um apart (checked when drawn). The owner allows supply routing above Metal3; the blocks use Metal1 to
Metal3 only.

### The harness strips over the west edge

The harness wrapper (`slot16_wrapper`, `chipalooza_frame`) draws one Metal3 strip per analog pin inside the slot's
west edge, each one net in the chip: `s16_an[0]` x 0.24 .. 4.24, y 272.695 .. 317.015 and `s16_an[1]` x 0.24 .. 4.24,
y 102.695 .. 147.015 (slot frame). Until 3 Dec the slot had Metal3 and Via2 there (router accesses to the input pad
stubs, the output pad's six pins on Metal3), so in the chip all seven input pad nets were one net, and all six output
pad nets another (found by h-harness's test build of 912d235b). Now the router treats both strips, from x 0 and
{STRIP_MARGIN} um larger each way, as fixed Metal3 (`s16_core.FIXED_M3`): grid nodes and every pin access keep the
Metal3 space to them, so the pad nets stay on Metal1 / Metal2 there and go up to Metal3 only east of x
{4.24 + M3_SPACE:.2f}. The output pad's stubs and d2s_slot's west pins are Metal2; d2s_slot keeps its own Metal3 /
Via2 out of that zone (cell x < 0.32 above cell y 100.4; `p3d2s.py`).

Checked on every run (`strip_check`, `strip_probe`; `macros/slot_16/verification/layout/strip_probe/`):

- slot Metal3 and Via2 (flat) AND the strips grown by {M3_SPACE} um, and by {M3_SPACE + STRIP_MARGIN:.2f} um: {hs_chk}
- chip-level probe, the strips inserted into a copy of slot_16: KLayout LVS {hs_lvs}; the labels' metal nets
  {hs_same}; the strips' nets carry {hs_lab}; input pad: {hs_p0}; output pad: {hs_p1}

### The pads' Metal1 rails

Both pads carry a Metal1 rail along their core edge (cell `3LM_METAL_RAIL`, pad x -0.16 .. 75.16) that ends at slot
x 0.025 (input pad: slot y 257.195 .. 332.515; output pad: 87.195 .. 162.515). Harness run 11's full-chip DRC found a
slot Metal1 jumper at x 0.15 (router column x 0.35) 0.125 um from the input pad's rail (M1.2a, 0.23 um). The router
now treats both rails as fixed Metal1 (`RAILS` in `KEEPOUT`), so slot Metal1 stays at x >= {RAILS['s16_an[0]'][2] + M1_SPACE:.3f} along them; `rail_check`
(slot Metal1 AND the rails grown by {M1_SPACE} um, and the rails' separation check against the slot Metal1):
{'clean' if r['pad_rails']['check']['ok'] else r['pad_rails']['check']}; negative test (a Metal1 box at x 0.15 added to a copy)
{'fails as expected' if r['pad_rails']['negative_fails'] else 'DID NOT FAIL'}.

## Checks

| check | result |
| --- | --- |
| KLayout DRC (PDK deck, 743 rules) | {r['drc']} |
| KLayout LVS (compare) | {'match' if r['lvs'] else 'MISMATCH'} |
| ports (each reference port a layout pin) | {'ok' if r['ports']['ok'] else 'MISSING ' + str(r['ports']['missing'])} ({r['ports']['reference']} ports; joined pins {', '.join(r['ports']['joined'])}) |
| negative LVS ({r['negative']['changed']} W doubled in the reference) | {'fails as expected' if r['negative']['fails'] else 'DID NOT FAIL'} |
| Magic DRC / netgen | {r['magic_drc']} / {'match' if r['netgen'] else 'MISMATCH'} |
| pads' Metal1 rails: slot Metal1 within {M1_SPACE} um; negative test | {'none' if r['pad_rails']['check']['ok'] else 'PRESENT'}; {'fails as expected' if r['pad_rails']['negative_fails'] else 'DID NOT FAIL'} |
| harness strips: slot Metal3 / Via2 within {M3_SPACE} um; probe with the strips inserted | {'none' if hs['check']['ok'] else 'PRESENT'}; {'ok' if hs['probe']['ok'] else 'FAILS'} |
| pad stubs over the pad pins (x 0 .. 0.24, whole height): input pad; output pad | {', '.join(k.replace('s16_an_0_', '') + (' ok' if v else ' MISSING') for k, v in r['pad_stubs'].items() if k.startswith('s16_an_0_'))}; {', '.join(k.replace('s16_an_1_', '') + (' ok' if v else ' MISSING') for k, v in r['pad_stubs'].items() if k.startswith('s16_an_1_'))} |

### Joined nets

One net each in the layout; the LVS reference (`RN` in `p3slotroute.py`, restricted by `rn_for` to the sheet's own
joins) names each group by its slot port:

| nets | joined by | layout labels on the net |
| --- | --- | --- |
| vcm = s16_an_0_vcm | the sheet's 0 V source Vsv0 | s16_an_0_vcm (input pad stub) |
| vref = s16_an_0_vref | Vsr0 | s16_an_0_vref (input pad stub) |
| bg5 = en5, bg5_b = en5_b | s16_ctrl's 0 V sources Vbg5, Vbg5b | none (inside the slot) |
| vss_3v3 = vss_5v0 | the substrate (XDO's source on vss_3v3 sits in the same p-substrate as every vss_5v0 tap; the harness joins the two grounds outside the slot too) | vss_3v3 **and** vss_5v0 (wrapper, Metal5) |

The output pad split removed the sheet's joins en_3v3 = s16_an_1_en_3v3, en_3v3_b = s16_an_1_en_3v3_b and
vcm = s16_an_1_vref: en_3v3 / en_3v3_b / vcm reach d2s_slot inside the slot, and the output pad's core-edge nets are
the seven s16_an_1_* above. The net in bold carries two wrapper labels, both kept (the harness's pin names). KLayout
names such a net "a,b", and the deck's own port check (`flag_missing_ports`) compares names one to one, so it fails
although the compare matches. The LVS above therefore runs the deck with `check_ports=false`, and `p3slotroute.port_check`
checks that every one of the reference's ports names a labelled net of the layout (either name of a joined net
counts).

d2s_slot's reference: l2-output-pad's own LVS source (`lvs_src/d2s_slot_sch_lvs.spice` at {d2s}, "Circuits match
uniquely" there) flattened to one subcircuit (`FLAT_PARTS`): its GDS is one flat cell, and the std_inv_2 / inv_2 /
tap_2 its hierarchy calls are layout cells in s16_ctrl too, so KLayout would keep them as subcircuits inside d2s_slot.

Port names: the reference uses the wrapper's `dig_out[k]` / `dig_in[k]` where the sheet writes `dig_outk` / `dig_ink`
(with the sheet's names the twelve identical dig_out pull-downs pair up arbitrarily).

Latch-up (`lu_check.py --per-well`, whole slot):

{r['lu_check']}

## Free area

Every shape on every layer grown by 1 um: {used:.0f} um2 used, {W * H - used:.0f} um2 free
({100 * (W * H - used) / (W * H):.1f} %). Largest free rectangles (disjoint):

| # | from, to (um) | size (um) | area (um2) |
| --- | --- | --- | --- |
{frs}

Rectangle 1 is free on every layer, Metal4 and Metal5 included (room for the art with its Metal4 shield).

## Rerun

The slot frame (wrapper pins) is read from tatzelbrumm/gf180_cm_slot16 @ 0033b25: set `SLOT16_GDS` to its
`final/gds/slot_16.gds` (default `/home/user/ext/gf180_cm_slot16/final/gds/slot_16.gds`, `slot_frame.SLOT16`).

    export SLOT16_GDS=<checkout of tatzelbrumm/gf180_cm_slot16 @ 0033b25>/final/gds/slot_16.gds
    python3 scripts/l2_slot/p3prims.py fetch
    python3 scripts/l2_slot/p3d2s.py --plan <sheets> scripts/l2_slot/.cache/p3/d2s_slot.gds scripts/l2_slot/.cache/p3/d2s_slot.net
    python3 scripts/l2_slot/p3slotroute.py <sheets: checkout of migration {r['sheets_commit']}> route
    python3 scripts/l2_slot/p3slotroute.py <same> supplies
    python3 scripts/l2_slot/p3slotroute.py <same> check
    python3 scripts/l2_slot/p3slotroute.py <same> report
"""
    open(os.path.join(ROOT, "docs", "migration", "l2-slot", "SLOT_16.md"), "w").write(md)
    print("written docs/migration/l2-slot/SLOT_16.md")


if __name__ == "__main__":
    sheets = sys.argv[1]
    what = sys.argv[2] if len(sys.argv) > 2 else "route"
    if what == "report":
        report()
    if what == "refs":
        print(refs(sheets, os.path.join(ROOT, "macros", "slot_16", "netlist", "lvs")))
    if what in ("check",):
        check(sheets)
    if what in ("route", "all"):
        route(sheets)
    if what in ("supplies", "all"):
        tr = supplies(os.path.join(OUT, "slot_16_routed.gds"), os.path.join(OUT, "slot_16.gds"))
        print("supply metal (um2):", tr)
