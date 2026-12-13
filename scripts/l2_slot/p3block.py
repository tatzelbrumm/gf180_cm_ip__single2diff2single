#!/usr/bin/env python3
"""Phase 3 (session l2-slot): per-sheet layout blocks. The owner (2026-12-03): "layout follows sheets"; every layout
cell above the primitives has a sheet of the same name and lives in macros/<block>/layout/ (pad_ref_rb's sub-blocks
under macros/pad_ref_rb/). Each block is built only from accepted primitives (p3prims.py, pinned by commit) plus
routing, with the router of s16_core.py (scripts/l2_slot/router.py, Metal1 to Metal3 on a 0.70 um grid; glue mode:
cell outlines, pins from each cell's top-level labels, the cells' metal as exact obstacles).

Rules (PRIMITIVE_RELAYOUT.md section 5, stretto rules 1-9): compactness first; blocks in Metal1-Metal3; current bias
and replica bias routed in Metal1 / Metal2, Metal3 only where needed (each Metal3 segment listed in the report).

Reference: the block's sheet netlist at g2-slot's accepted commit (11839d6e, with the dummies), parameters
resolved, written as CDL (M cards, KLayout LVS) and SPICE (X cards, netgen). Checks per block: KLayout DRC (PDK
deck), KLayout LVS (combine, check_ports), negative LVS (one device's W changed in the reference must fail), Magic DRC,
Magic extraction + netgen, latch-up (lu_check.py: LU.3 / LU.4 / LU.7 on the flattened block), renders.

    python3 scripts/l2_slot/p3prims.py fetch
    python3 scripts/l2_slot/p3block.py <sheets checkout at fd5d2c48> <block> [build|check|all]
"""
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3prims as P  # noqa: E402
import s16_core as B  # noqa: E402

ROOT = B.ROOT
SHEETS_COMMIT = "fd5d2c48"   # g2-slot sheets with the NMOS dummies (coordinator 02:50)
CHECKS = os.path.join(HERE, ".cache", "src_pmos_abut", "scripts", "primitives")


# ---- block definitions ---------------------------------------------------------------------------------------------
# place: (instance, cell, x, y, orient, {cell pin: block net}); (x, y) = lower left of the cell's outline after orient
BLOCKS = {}


def block(name, netlist, macro, W, H, place, ports, cost=None, keepout=(), detail=None, join=None, post=None, gen=None,
          port_layer=2, access_m3=True, drop=(), add=None, extra_ports=None, kl_drop=(), kl_ports=True, fixed_m3=()):
    """place may be a function returning (place list, W, H) (blocks built from generated cells, stretto_oa.py); gen:
    a function run before the build that (re)generates such cells; port_layer: router layer of the port stubs; drop:
    instances that the layout does not draw ("inst" of the block's own sheet, "sheet.inst" of a sub-sheet), left out of
    both references and listed in BACKANNOTATION.md; add: {sheet: [SPICE X cards]} devices the layout draws that the
    sheet does not have (the cells' own dummies), written into both references and listed in BACKANNOTATION.md;
    extra_ports: {sheet: [nets]} ports the layout adds (a feed-through without devices); kl_drop: cards ("sheet.inst",
    fnmatch patterns) left out of the KLayout reference only, devices the PDK's KLayout deck does not extract (the pad's
    ESD devices); netgen compares them; kl_ports: True (KLayout's port check, flag_missing_ports, on every port), a
    tuple of top ports left out of the KLayout reference's port list (a port without devices, which KLayout purges:
    the pad's VDD), or False (port check off); netgen checks the whole pin list either way; netlist entries may be
    "<commit>:<path>" (a sheet read at a pinned commit of another branch)"""
    BLOCKS[name] = dict(name=name, netlist=netlist, macro=macro, W=W, H=H, place=place, ports=ports, detail=detail,
                        join=join or {}, post=post, gen=gen, port_layer=port_layer, access_m3=access_m3, drop=list(drop),
                        add=dict(add or {}), extra_ports=dict(extra_ports or {}), kl_drop=list(kl_drop), kl_ports=kl_ports,
                        fixed_m3=list(fixed_m3),
                        cost=cost or {0: (3.0, 3.0), 1: (1.0, 1.6), 2: (4.0, 4.0)}, keepout=list(keepout))


# bias_dist_pd: the slot's reference legs (20 devices + 4 dummies). One row 26.08 um high: OA mirror, OA cascodes, BG
# cascodes, BG mirror (rotated by 180 degrees: its cb pins face the cascodes), then the single transistors in two abutted columns;
# 2.1 um (3 tracks) between cells, 3.5 um margins (ports on the bottom edge).
_Y, _G = 3.5, 2.1
# Task R (P1, l1-pmos-arrays 163a80d9): pmos_dist_oa_mirror 90.60 x 25.46 with its west side open sits on the block's
# west edge (x 0) and continues pmos_oa_core_mirror (east side open, on oa_core_pd's east edge): one gate line, one
# n-well, one ring across the two blocks. The row sits at 3.7 so that the joint keeps both blocks on the 0.7 grid
# (bias_dist_pd y = oa_core_pd y + 31.0 - 3.7 = + 27.3).
_YD = 2.3                        # stretto: 2.3 (was 3.7); P1 offset oa y + 28.9 - 2.3 = + 26.6, on the 0.7 grid
_xa = 0.0
# Stretto P9 (l1-pmos-arrays 1bdf9f4d): A | C | D | Bm abutted with shared ring sides, one n-well; the row is 144.96
# long (was 157.90 with 2.1 um gaps) and 26.20 high (the BG cascodes)
_xc = _xa + 89.16
_xd = _xc + 9.62
_xb = _xd + 5.06
_x1 = round(_xb + 41.12 + _G, 2)
_x2 = _x1 + 6.30 + _G
block("bias_dist_pd", "macros/bias_dist_pd/netlist/source/bias_dist_pd.spice", "bias_dist_pd",
      round(_x2 + 4.78 + _G, 2), round(_YD + 26.20 + 2.8, 2), [      # stretto: 2.8 um on top (co / d nets)
    ("A", "pmos_dist_oa_mirror", _xa, _YD, None, dict(vpg_oa="vpg_oa", co0="co0", co1="co1", co2="co2", vdd="vdd")),
    ("C", "pmos_oa_cascodes", _xc, _YD, None, dict(co0="co0", co1="co1", co2="co2", d0="d0", d1="d1", d2="d2",
                                                   vpc_oa="vpc_oa", vdd="vdd")),
    ("D", "pmos_dist_bg_cascodes", _xd, _YD, None, dict(cb0="cb0", cb1="cb1", cb2="cb2", d0="d0", d1="d1", d2="d2",
                                                        vpcl="vpcl", vdd="vdd")),
    ("Bm", "pmos_dist_bg_mirror", _xb, _YD, "R180", dict(vpg_bg="vpg_bg", cb0="cb0", cb1="cb1", cb2="cb2", cbv="cbv",
                                                       vdd="vdd")),
    ("PBCV", "l2s_p_w12l1nf2", _x1, _YD, None, dict(d="ivcm", g="vpc_bg", s="cbv", vdd="vdd")),
    ("PS0", "l2s_p_w4l1", _x1, _YD + 9.98, None, dict(d="iout0", g="en0_b", s="d0", vdd="vdd")),
    ("PS1", "l2s_p_w4l1", _x1, _YD + 9.98 + 7.48, None, dict(d="iout1", g="en1_b", s="d1", vdd="vdd")),
    ("PS2", "l2s_p_w4l1", _x2, _YD, None, dict(d="iout2", g="en2_b", s="d2", vdd="vdd")),
    ("TSP", "l2s_p_w1l1", _x2, _YD + 7.48, None, dict(d="vpc_bg", g="selbg_b", s="vpcl", vdd="vdd")),
    ("SPU", "l2s_p_w1l1", _x2, _YD + 7.48 + 4.48, None, dict(d="vpcl", g="selbg", s="vdd", vdd="vdd")),
    ("TSN", "l2s_tsn", _x2, _YD + 7.48 + 2 * 4.48, None, dict(vpc_bg="vpc_bg", vpcl="vpcl", selbg="selbg", vss="vss")),
], {
    "vpg_oa": ("bottom", 5, 40), "vdd": ("bottom", 40, 88), "vpc_oa": ("bottom", 86, 100),     # P9 row: windows
    "vpg_bg": ("bottom", 100, 146), "vpc_bg": ("bottom", 130, 161), "ivcm": ("bottom", 130, 161),  # follow the
    "iout0": ("bottom", 130, 161), "iout1": ("bottom", 130, 161), "iout2": ("bottom", 130, 161),   # shorter row
    "en0_b": ("bottom", 130, 161), "en1_b": ("bottom", 130, 161), "en2_b": ("bottom", 130, 161),
    "selbg": ("bottom", 130, 161), "selbg_b": ("bottom", 130, 161), "vss": ("bottom", 130, 161),
}, keepout=[(k, 0.0, 0.0, 1.0, round(_YD - 0.1, 2)) for k in range(3)]       # the P1 joint: the router stays off
    + [(k, 0.0, round(_YD + 25.46 + 0.1, 2), 1.0, round(_YD + 26.20 + 2.8, 2)) for k in range(3)]   # beside A
    # P9: where a shared ring side stands above a shorter neighbour (ring 0.43, n-well 0.59, Dualgate 0.67 past the
    # outline), no router Metal1 (l1-pmos-arrays): above the OA cascodes on both sides, above the BG mirror at D
    + [(0, round(_xc - 0.3, 2), round(_YD + 20.1, 2), round(_xc + 0.8, 2), round(_YD + 26.4, 2)),
       (0, round(_xd - 0.8, 2), round(_YD + 20.1, 2), round(_xd + 0.3, 2), round(_YD + 26.4, 2)),
       (0, round(_xb - 0.3, 2), round(_YD + 25.9, 2), round(_xb + 0.8, 2), round(_YD + 26.4, 2))],
    detail=(80.0, 0.0, 150.0, round(_YD + 26.20 + 2.8, 2)))


# bg_core_pd, stretto (owner 12 Dec, via the coordinator: "Go with bg_core_pd", in the style settled for oa_core_pd):
# built by stretto_bg.py from the revised l1 cells (floorplan in its place()). Bottom row: bg_res (l1-passives
# ecd95c71, 106.60 wide: it sets the block's width). Second row: pnp8 (outside the block's Dualgate, rings of its own),
# bg_npair_slot (closed ring), MS2 / MS3 / SKS on three ringless lines, pmos_bg_mirror | pmos_bg_cascodes | SPG
# (ringless, in the cascodes' n-well): one n-well, the mirror's and the cascodes' rings joined; l2s_su_bg on the pair's
# north ring side, its east end on the mirror's n-well (bridged). bg_res's Metal2 bus (y 12.4, x 5.3 to 104.2) leaves
# Metal2 crossings only at its two ends: eb / vpg (its bottom edge) go east over the resistor bodies and up the free
# east column (x 98.3 to 106.6 in the second row). Ports on the TOP edge (the second row's side), on Metal2; the old
# block had them on the bottom edge, so in the slot XBG goes from MX to R0 to keep them facing the output corridor
# (slot-level work, not done here). The sheet's four dummy resistors XDR0..3: bg_res draws two (one per end), XDR2 /
# XDR3 are left out of the references (BACKANNOTATION.md section 7). Phase-3 block (112.2 x 49.2): git history.
import stretto_bg as SB  # noqa: E402


def _bg_place():
    pl, (W, H) = SB.place()
    nets = {"R": dict(ea="ea", vssr="vss", eb="eb", e2="e2", vpc="vpc", vpg="vpg", sub="vss"),
            "Q": dict(e2="e2", ea="ea", vss="vss"),
            "N": dict(g="g", vpc="vpc", ea="ea", eb="eb", vss="vss"),
            "N3": None, "G": None,
            "M": dict(vpg_bg="vpg", ca="ca", cb="cb", vdd="vdd"),
            "K": dict(cb="cb", ca="ca", vpg_bg="vpg", g="g", vpc_bg="vpc", vdd="_vdd_k"),     # ring joined to M's
            "SU": dict(en_b="en_b", ms1m="_ms1m", ks="ks", vdd="_vdd_su")}                   # bridged to M's ring
    keep = [(0, round(b.left - 0.5, 3), round(b.bottom - 0.5, 3), round(b.right + 0.5, 3), round(b.top + 0.5, 3))
            for b in SB.bridge_boxes()]
    loose = lambda c: {p: p.split("@")[0] for p in P.subckt_ports(c)}  # noqa: E731
    return [(i, c, x, y, None, nets[i] if nets[i] is not None else loose(c)) for i, c, x, y in pl], W, H, keep


block("bg_core_pd", "macros/bg_core_pd/netlist/source/bg_core_pd.spice", "bg_core_pd", None, None, _bg_place,
      {n: ("top", 66.0, 106.0) for n in ("vdd", "vss", "vpg", "vpc", "en", "en_b")},
      cost={0: (1.4, 1.4), 1: (1.0, 1.0), 2: (300.0, 300.0)}, post=SB.join, gen=SB.generate, port_layer=1,
      access_m3=False, drop=("XDR2", "XDR3"), detail=(40.0, 0.0, 106.6, 41.87))


# bias_tree_rb (pad_ref_rb sub-sheet): PMOS mirror on the left; right column: nmirror_tree_rb, BNC above it, then
# TGN, TDN, TGP abutted in a row on top. Ports on the bottom edge.
# Task R (P2, l1-pmos-arrays 163a80d9): the column on the west, the PMOS mirror pmos_tree_mirror (11.96 x 22.52, its
# east side open) on the block's east edge: it continues pmos_vcm_tail (west side open) on vcm_rb's west edge in
# pad_ref_rb (one gate line vbp, one n-well).
_tx = _G
_YT = 2.1                                     # stretto: 2.1 below (the ports), 1.4 on top
_ty1 = _YT + 10.53 + 1.4
_ty2 = _ty1 + 3.68 + 1.4
_tW = round(_G + 20.28 + _G + 11.96, 2)       # 36.44
_tH = round(_YT + 22.52 + 1.4, 2)             # 26.02
block("bias_tree_rb", "macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb/bias_tree_rb",
      _tW, _tH, [
    ("P", "pmos_tree_mirror", round(_tW - 11.96, 2), _YT, None, dict(vbp="vbp", vbnc="vbnc", vdd="vdd")),
    ("N", "nmirror_tree_rb", _tx, _YT, None, dict(ni="ni", vbp="vbp", vss="vss")),
    ("BNC", "l2s_n_w1l15", _tx, _ty1, None, dict(d="vbnc", g="vbnc", s="vss", vss="vss")),
    ("TGN", "l2s_n_w1l1", _tx, _ty2, None, dict(d="iref", g="en", s="ni", vss="vss")),
    ("TDN", "l2s_n_w1l1", _tx + 3.5, _ty2, None, dict(d="ni", g="en_b", s="vss", vss="vss")),
    ("TGP", "l2s_tgp", _tx + 7.0, _ty2, None, dict(en_b="en_b", ni="ni", iref="iref", vdd="vdd")),
], {
    "vdd": ("bottom", 20, 34), "vbp": ("bottom", 2, 34), "vbnc": ("bottom", 2, 34), "vss": ("bottom", 2, 22),
    "ni": ("bottom", 2, 22), "iref": ("bottom", 2, 22), "en": ("bottom", 2, 22), "en_b": ("bottom", 2, 22),
}, keepout=[(k, round(_tW - 1.0, 2), 0.0, _tW, round(_YT - 0.1, 2)) for k in range(3)]       # the P2 joint
    + [(k, round(_tW - 1.0, 2), round(_YT + 22.52 + 0.1, 2), _tW, _tH) for k in range(3)],
    detail=(0.0, 0.0, _tW, _tH))


# vref_s2d_rb (pad_ref_rb sub-sheet): F (nfold_rb_slot) in a row, SF (next to NI at slot level, decision 3) and SPD
# above it. Ports on the bottom edge.
_vy = _Y + 6.84 + 1.4
block("vref_s2d_rb", "macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb/vref_s2d_rb",
      round(1.4 + 43.88 + 1.4, 2), round(_vy + 3.68 + 3.5, 2), [       # stretto: 1.4 um side margins
    ("F", "nfold_rb_slot", 1.4, _Y, None, dict(vdd="vdd", vbnc="vbnc", vref="vref", vss="vss")),
    ("SF", "l2s_n_w2l6nf2", 1.4, _vy, None, dict(d="vref", g="ni", vss="vss")),
    ("SPD", "l2s_n_w1l1", 1.4 + 15.02 + _G, _vy, None, dict(d="vref", g="en_b", s="vss", vss="vss")),
], {
    "vdd": ("bottom", 2, 25), "vbnc": ("bottom", 2, 25), "vref": ("bottom", 20, 45), "vss": ("bottom", 20, 45),
    "ni": ("bottom", 2, 45), "en_b": ("bottom", 20, 45),
}, detail=(0.0, 0.0, 25.0, 18.92))


# bypass_rb (pad_ref_rb sub-sheet): CBR (capb_vref) and CBM (capb_vcm) side by side, mirrored (MX) so that their top
# plate pins face the ports on the bottom edge (rebuilt 2026-12-03 with the true MX; the first build had R0, see
# s16_core.ORIENT).
block("bypass_rb", "macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb/bypass_rb",
      round(1.4 + 40.44 + _G + 28.44 + 1.4, 2), round(2.1 + 39.06 + 1.0, 2), [    # stretto: 2.1 below, 1.4 sides
    ("CBR", "capb_vref", 1.4, 2.1, "MX", dict(vref="vref", vss="vss")),
    ("CBM", "capb_vcm", 1.4 + 40.44 + _G, 2.1, "MX", dict(vcm="vcm", vss="vss")),
], {"vref": ("bottom", 2, 41), "vss": ("bottom", 2, 72), "vcm": ("bottom", 41, 72)},
    detail=(30.0, 0.0, 60.0, 15.0))


# vcm_rb (pad_ref_rb sub-sheet): bottom row RVCM (l2s_rvcm, with the four end stripes), BD / BM / MDM
# (nmirror_bd_slot), SPD; second row the tail (pmos_vcm_tail), the pair (pmos_rb_tubs, its own n-well on bt), CB
# (capb_cb 12 x 12; the stretto stage may change its aspect ratio). Ports on the bottom edge.
# Task R: pmos_vcm_tail (14.96 x 22.52, west side open) on the block's west edge (P2 joint with bias_tree_rb's
# pmos_tree_mirror); pmos_rb_tubs as one n-well on bt (P7: ports BA_g BA_d BB_d bt), 9.98 x 14.74; nmirror_bd_slot 21.88;
# capb_cb 16.44 x 15.06 (bottom tap strip). Stretto (owner 8 Dec 18:20, "compact"): BD / BM / MDM (nmirror_bd_slot) and
# SPD move up into the second row's free width (after the pair and CB; SPD above BD), so the first row holds RVCM
# only: 79.98 -> 71.66 wide.
_vyb = _Y + 13.30 + _G
_vxu = 14.96 + _G
_vxb = round(_vxu + 9.98 + _G + 16.44 + _G, 2)     # BDM
block("vcm_rb", "macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb/vcm_rb",
      round(_vxb + 21.88 + _G, 2), round(_vyb + 22.52 + 1.4, 2), [    # stretto: 1.4 um on top
    ("RV", "l2s_rvcm", _G, _Y, None, dict(ivcm="ivcm", vssv="vss", sub="vss")),
    ("BDM", "nmirror_bd_slot", _vxb, _vyb, None, dict(bd="bd", vcm="vcm", vss="vss")),
    ("SPD", "l2s_n_w1l1", _vxb, round(_vyb + 11.74 + 1.4, 2), None, dict(d="vcm", g="en_b", s="vss", vss="vss")),
    ("BT", "pmos_vcm_tail", 0.0, _vyb, None, dict(bt="bt", vbp="vbp", vdd="vdd")),
    ("BAB", "pmos_rb_tubs", _vxu, _vyb, None, dict(BA_g="ivcm", BA_d="bd", BB_d="vcm", bt="bt")),
    ("CB", "capb_cb", _vxu + 9.98 + _G, _vyb, None, dict(vcm="vcm", vss="vss")),
], {"ivcm": ("bottom", 2, 45), "vss": ("bottom", 2, 70), "vdd": ("bottom", 2, 45), "vbp": ("bottom", 2, 45),
    "vcm": ("bottom", 30, 70), "en_b": ("bottom", 40, 70)},
    keepout=[(k, 0.0, 0.0, 1.0, round(_vyb - 0.1, 2)) for k in range(3)]          # the P2 joint
    + [(k, 0.0, round(_vyb + 22.52 + 0.1, 2), 1.0, round(_vyb + 22.52 + 1.4, 2)) for k in range(3)],
    detail=(0.0, 15.0, 40.0, 44.92))


# oa_core_pd, stretto (owner 12 Dec, via the coordinator: "redesign the block layouts of oa_core_pd and bg_core_pd. No
# particular geometric constraints except compactness. Try not to get above metal2"; then "rework oa_core_pd further
# first, close the empty space"): built by stretto_oa.py from the revised l1 generators (floorplan in its place()).
# Bottom: oa_npair_slot (closed ring; its north side the tap of the NMOS above). Middle: the triode pair (east ring
# side kept), the single devices loose, without rings (owner 12 Dec: "BREAK UP THE MIDDLE CELLS. THE SMALL TRANSISTORS
# DON'T BELONG INTO THE GUARD RING", "move them wherever they fit"): MS2, MC10 (vbr), MS3, SKS on four lines on the
# pair's tap; P8C / P2C / P0C (one vpc line) and SVPG under the start-up row against the mirror, in its n-well;
# pmos_oa_core_mirror (east side open on the block's east edge: P1 joint with bias_dist_pd). Top: the start-up row
# (l2s_su_oa unchanged) on the mirror, its south ring side bridged to the mirror's north side: one NMOS ring, one
# PMOS ring, one n-well. Rings of abutted cells joined by stretto_oa.join
# (post step); vss / vdd pins that the rings join are "_" nets (not routed). Ports on the west edge, on Metal2 (the
# window is clipped to the block).
import stretto_oa as SO  # noqa: E402


def _oa_place():
    pl, (W, H) = SO.place()
    nets = {"NP": dict(vss="vss", d10="d10", vnc="vnc", vres="vres"),
            "TR": dict(vss="_vss_tr", vbr="vbr", vres="vres"),
            # loose single devices (no ring of their own): every pin piece routed, vss / vdd included (net@k: a
            # separate piece of net, stretto_oa.split_pins)
            "NV": None, "PV": None, "PG": None,
            "PM": dict(vpg_oa="vpg", c2="c2", c8="c8", vdd="vdd"),
            "SU": dict(ks="ks", ms1="_ms1", en_b="en_b", vdd="vdd")}
    # the tap bridges that the post step draws (Metal1): blocked for routing on Metal1, with the Metal1 space around
    keep = [(0, round(b.left - 0.5, 3), round(b.bottom - 0.5, 3), round(b.right + 0.5, 3), round(b.top + 0.5, 3))
            for b in SO.bridge_boxes()]
    loose = lambda c: {p: p.split("@")[0] for p in P.subckt_ports(c)}  # noqa: E731
    return [(i, c, x, y, None, nets[i] if nets[i] is not None else loose(c)) for i, c, x, y in pl], W, H, keep


block("oa_core_pd", "macros/oa_core_pd/netlist/source/oa_core_pd.spice", "oa_core_pd", None, None, _oa_place,
      {n: ("left", 15.6, 47.6) for n in ("vdd", "vss", "vpg", "vpc", "en", "en_b")},
      cost={0: (1.4, 1.4), 1: (1.0, 1.0), 2: (300.0, 300.0)}, post=SO.join, gen=SO.generate, port_layer=1, access_m3=False,
      detail=(0.0, 14.0, 24.0, 42.0))


# pad_ref_rb, stretto, second form (owner 13 Dec, via the coordinator: the bypass capacitors split off as slot-level
# macros, scripts/l2_slot/bypass_cap.py; sheets claude/g2-slot 88f27345: bypass_rb removed, XF 120 / 3 um nf 8, XBNC
# 1 / 6 um). One flat block built by stretto_rb.py (floorplan in its place()): l2s_rvcm turned on the west; F over the
# PMOS row (pmos_tree_mirror | pmos_vcm_tail, the P2 joint, | pmos_rb_tubs, TGP above them in the tail's n-well); BD
# and the tree on F's east ring side (one NMOS ring), the switches and BNC under them, capb_cb and SF at the bottom.
# Ports on the bottom edge (Metal2). First stretto form (with capb_vref / capb_vcm, 86.70 x 61.58, 8c9205cc) and the
# phase 3 / task R parent (four sub-blocks, 126.06 x 93.98): git history.
import stretto_rb as SR  # noqa: E402


def _rb_place():
    pl, (W, H) = SR.place()
    nets = {"TM": dict(vbp="vbp", vbnc="vbnc", vdd="vdd"),
            "TL": dict(bt="bt", vbp="vbp", vdd="_vdd_tl"),               # one ring with TM (P2 joint)
            "TU": dict(bt="bt", BA_d="bd", BA_g="ivcm", BB_d="vcm"),
            "RV": dict(ivcm="ivcm", vssv="vss", sub="vss"),
            "FO": dict(vdd="vdd", vbnc="vbnc", vref="vref", vss="vss"),
            "BD": dict(bd="bd", vcm="vcm", vss="_vss_bd"),                 # ring joined to FO's
            "TR": dict(ni="ni", vbp="vbp", vss="_vss_tr"),                 # ring joined to FO's and BD's
            "CC": dict(vcm="vcm", vss="vss"),
            "SF": None, "SW": None, "BN": None, "TG": None}
    keep = [(0, round(b.left - 0.5, 3), round(b.bottom - 0.5, 3), round(b.right + 0.5, 3), round(b.top + 0.5, 3))
            for b in SR.bridge_boxes()]
    loose = lambda c: {p: p.split("@")[0] for p in P.subckt_ports(c)}  # noqa: E731
    return [(i, c, x, y, None, nets[i] if nets[i] is not None else loose(c)) for i, c, x, y in pl], W, H, keep


block("pad_ref_rb", "macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb", None, None, _rb_place,
      {n: ("bottom", 2.0, 69.0) for n in ("vdd", "vss", "iref", "ivcm", "vcm", "vref", "en", "en_b")},
      cost={0: (1.4, 1.4), 1: (1.0, 1.0), 2: (300.0, 300.0)}, post=SR.join, gen=SR.generate, port_layer=1,
      access_m3=False, drop=("bias_tree_rb.XMDTN6",), detail=(36.0, 0.0, 71.1, 46.41))


# s2d_slot, stretto (owner 13 Dec, via the coordinator: input pad floor redesign approved, g2-input-pad 3510adf9 =
# migration 54a0d32e; "Re-lay s2d_slot and pad_ref_rb (with separate bypass capacitors) together"): built by
# stretto_s2d.py (floorplan in its place()). The strip of the task-R interface: 75 um high, abutting the pad cell
# (pad75, below); the west pins at the pad cell's core-edge pins (pin cells), vcm and vref feed-throughs; every
# slot-side pin on the east edge. Sheets: s2d_slot.spice with s2d_pd.spice; M1 / M2 (unit_r2) are drawn in the pad cell
# (owner 13 Dec: "the PAD CELL holds all 6 DDA input pairs"), so they are left out here and xc / yc become ports. The
# previous strip (l2-input-pad 87e73f13, 195 x 75) is that session's file.
import stretto_s2d as S2  # noqa: E402

_S2D_SRC = "macros/gf180mcu_IOPadSingle2Diff/netlist/source/"
# the split sheets of record (coordinator, owner 13 Dec): l2-input-pad's, read at this pinned commit (not merged). All
# six DDA units in the pad part (XM1 / XM2 moved there), xc / yc ports of both parts, vref a port of s2d_slot, no dummy
# resistor instances.
_SPLIT = "5e599e47"


def _s2d_place():
    pl, (W, H) = S2.place()
    nets = {"SK": dict(x="x", y="y", xc="xc", yc="yc", bnx="bnx", vbn="vbn", vss="vss"),
            "CA": dict(x="x", y="y", xc="xc", yc="yc", outp="outp", outn="outn", vcmfb="vcmfb", vdd="vdd", bnx="bnx",
                       vbn="vbn", vbnc="vbnc", vss="vss"),
            "TR": dict(ni="ni", vbp="vbp", vbpc="vbpc", vss="_vss_tr"),           # ring joined to the cascodes'
            "LD": dict(vcmfb="vcmfb", dd="dd", lp="lp", ln="ln", vdd="vdd"),
            "LC": dict(voutp="outp", lp="lp", vcmfb="vcmfb", dd="dd", voutn="outn", ln="ln", vbpc="vbpc", vdd="vdd"),
            "BT": dict(vbn="vbn", vbnc="vbnc", vbp="vbp", vdd="vdd"),
            "CL": dict(voutp="outp", voutn="outn", vss="vss"), "TP": dict(vss="vss"),
            "NS": None, "NE": None, "BN": None, "PS": None, "IP": None}
    nets.update({"P_" + n: dict(p=n) for n in S2.WEST})                    # the pad pins (stretto_s2d)
    nets.update({"PE_" + n: dict(p=n) for n in S2.EAST})                   # the slot-side pins (task R interface)
    nets.update({"PS_" + n: dict(p=n) for n in S2.SUPPLY_E})               # the supply landings
    keep = [(0, round(b.left - 0.5, 3), round(b.bottom - 0.5, 3), round(b.right + 0.5, 3), round(b.top + 0.5, 3))
            for b in S2.bridge_boxes()]
    loose = lambda c: {p: p.split("@")[0] for p in P.subckt_ports(c)}  # noqa: E731
    return [(i, c, x, y, None, nets[i] if nets[i] is not None else loose(c)) for i, c, x, y in pl], W, H, keep


def _west(y0):
    return ("left", round(y0 - 0.35, 3), round(y0 + 0.35, 3))


block("s2d_slot", [f"{_SPLIT}:{_S2D_SRC}{f}" for f in ("s2d_slot.spice", "s2d_units.spice", "s2d_pd.spice")],
      "gf180mcu_IOPadSingle2Diff/s2d_slot", None, None, _s2d_place, {},      # every pin is a pin cell (stretto_s2d)
      # in the slot (strip at slot (0, 257.355)): the harness wrapper's Metal3 strip over s16_an[0] (slot x 0.24 .. 4.24,
      # y 272.695 .. 317.015) is foreign Metal3 (from x 0, 0.02 um larger; the router keeps the Metal3 space), and the
      # pad's Metal1 rail along x <= 0.025 fixed Metal1 (M1.2a), as p3slotroute.STRIPS / RAILS
      fixed_m3=[(0.0, 15.32, 4.26, 59.68)], keepout=[(0, -1.0, -1.0, 0.025, 76.0)],
      cost={0: (1.4, 1.4), 1: (1.0, 1.0), 2: (300.0, 300.0)}, post=S2.join, gen=S2.generate, port_layer=1,
      access_m3=False, drop=("XMDS1", "XMDS2"),
      add={"s2d_slot": [
          "XMDS vss vbn vss vss nfet_06v0 W=21.07u L=6u nf=1",    # sink: 2 x 6.075 (BN column) + 8 x 1.115 um ends
          "XMDC vss vbnc vss vss nfet_06v0 W=6u L=3u nf=1",       # cascodes: 3 lines x 2 x 1 um ends
          "XMDLC vdd vbpc vdd vdd pfet_06v0 W=2u L=2u nf=1",      # pmos_s2d_load_cascodes: narrow end dummies
          "XMDLD vdd vcmfb vdd vdd pfet_06v0 W=4u L=4u nf=1",     # pmos_s2d_loads: narrow end dummies
          "XMDTV vdd vbp vdd vdd pfet_06v0 W=8u L=4u nf=1"],      # pmos_s2d_bias_tails: vbp-gated end dummies
          "s2d_bias_tree": ["XMDT vss ni vss vss nfet_06v0 W=2.4u L=6u nf=1"]},   # tree: 2 x 1.2 um ends
      detail=(0.0, 20.0, 60.0, 75.0))


# gf180mcu_IOPadSingle2Diff, the input pad cell with all six DDA units (owner 13 Dec, via the coordinator: "the PAD
# CELL holds all 6 DDA input pairs (M1 / M2 / A1 / A2 / F1 / F2)"; the pad cell and its pad75 LVS netlist are l2-slot's).
# Built by stretto_pad.py on g1-pad-devices' cdm_right pad: tails6, deg_r6_ab and pairs6 in the left column, rtie_pair
# right of the PAD riser, Via2 taps to the pad's own rails (Metal3 to Metal5 cover y 198 .. 348.4 at full width, so the
# wiring is Metal1 / Metal2). The nine pad-to-strip nets leave at the core edge (y 350) on Metal2. Reference: the
# pad-part sheet (gf180mcu_IOPadSingle2Diff.spice: s2d_pad_in, A1 A2 F1 F2) plus M1 / M2 of s2d_slot.spice (xc, yc
# new ports); Rsub (a simulation element: DVSS - VSS through the substrate) left out, DVSS and VSS one net (the
# substrate joins them in both extractions; Magic names the net VSS, so the reference does too; the add cards name it
# VSS). KLayout's PDK deck does not extract the pad's ESD FETs and n+ diodes: they are left out of its reference only
# (kl_drop); netgen compares the whole pad.
import stretto_pad as SP  # noqa: E402

_UNITS = {0: dict(gp="ana", gn="vref", x="x", y="y"), 1: dict(gp="ana", gn="vref", x="x", y="y"),      # A1 A2
          2: dict(gp="outn", gn="vcm", x="x", y="y"), 3: dict(gp="vcm", gn="outp", x="x", y="y"),      # F2 F1
          4: dict(gp="outp", gn="vcm", x="xc", y="yc"), 5: dict(gp="outn", gn="vcm", x="xc", y="yc")}  # M1 M2


def _pad_place():
    pl, (W, H) = SP.place()
    pa, ta, dg = {}, {"vbp": "vbp", "vdd": "DVDD"}, {"vss": "DVSS"}
    for i, u in _UNITS.items():
        pa.update({f"u{i}_{k}": v for k, v in u.items()})
        pa.update({f"u{i}_sa": f"sa{i}", f"u{i}_sb": f"sb{i}"})
        ta.update({f"u{i}_sa": f"sa{i}", f"u{i}_sb": f"sb{i}"})
        dg.update({f"a{i}": f"sa{i}", f"b{i}": f"sb{i}"})
    nets = {"PW": dict(ana="ana", ng="ng", pg="pg"),
            "TA": ta, "DG": dg, "PA": pa, "RT": dict(ng="ng", pg="pg", dvdd="DVDD", dvss="DVSS", vss="VSS")}
    out = []
    for i, c, x, y in pl:
        n = nets.get(i) or {SP.TAPS[c]: SP.TAPS[c]}
        out.append((i, c, x, y, None, n))
    return out, W, H, []


block("gf180mcu_IOPadSingle2Diff", [f"{_SPLIT}:{_S2D_SRC}{f}" for f in ("gf180mcu_IOPadSingle2Diff.spice",
                                                                         "s2d_pad_in.spice", "s2d_units.spice")]
      + ["macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice"],
      "gf180mcu_IOPadSingle2Diff/pad75", None, None, _pad_place,
      {n: ("top", a, b) for n, (a, b) in SP.CORE.items()},
      cost={0: (1.4, 1.4), 1: (1.0, 1.0), 2: (300.0, 300.0)}, post=SP.labels, gen=SP.generate, port_layer=1,
      access_m3=False, drop=("Rsub",),
      kl_drop=("gf180_cm_io__asig_in.XMN*", "gf180_cm_io__asig_in.XMP*", "gf180_cm_io__asig_in.DN*"),
      kl_ports=("VDD",),     # VDD: a port without devices (KLayout purges it); netgen checks the whole pin list
      add={"gf180mcu_IOPadSingle2Diff": [
          "XMDTV DVDD vbp DVDD DVDD pfet_06v0 W=16u L=4u nf=1"],          # tails6_narrow: 16 x 1 um end dummies
          # deg_r6_slim / rtie_pair from l1-passives b8244125: their dummy stripes are floating thin poly, not devices
          # the pad's CDM diodes (the sheet reader skips D cards; the pad netlist has them)
          "gf180_cm_io__asig_in": [f"D{k}{i} {a} {c} {m} area=20p pj=42u" for i in (1, 2)
                                   for k, a, c, m in (("N", "DVSS", "ana", "diode_nd2ps_06v0"),
                                                      ("P", "ana", "DVDD", "diode_pd2nw_06v0"))]},
      detail=(0.0, 205.0, 75.0, 350.0))


# ---- control (macros/s16_ctrl/, sheets s16_ls5, s16_mode, s16_ctrl): glue cells of migration 2475ada6 ----------
_CTRL = "macros/s16_ctrl/netlist/source/s16_ctrl.spice"
# s16_ls5: input inverter (std_inv_2, vdd3), level_shift_5v, output inverter (hv_inv_1, vdd5), as in the flat
# s16_ctrl before; no keepers (owner, 3 Dec 11:35). Nets from the sheet.
# Task R P1 (owner, 8 Dec 17:20; built by l1-logic-macros): repacked from 27.13 x 23.3 to 18.9 x 17.0, the gaps down to
# the rule distances, the three cells unchanged. XI beside XL's NMOS half: its 3.3 V n-well top 1.735 um below XL's
# vdd5 n-well (NW.2b_MV 1.7 um); XO 0.44 um right of XL (DV.2), its A pin level with XL's out; 0.35 um margins (abutted,
# MY- or MX-mirrored neighbours are DRC-clean); W = 27 grid steps, ports on the 0.7 um grid (x = 0.35 + 0.7 k).
block("s16_ls5", _CTRL, "s16_ctrl/s16_ls5", 18.9, 17.0, [
    ("XI", "std_inv_2", 0.78, 2.35, None, None),
    ("XL", "level_shift_5v", 4.95, 0.35, None, None),
    ("XO", "hv_inv_1", 15.14, 5.55, None, None),
], {"vdd3": ("bottom", 0.7, 4.2), "in": ("bottom", 0.7, 4.9), "vss": ("bottom", 0.7, 18.2),
    "vdd5": ("bottom", 10.0, 18.2), "out_b": ("bottom", 10.0, 18.2), "out": ("bottom", 12.0, 18.2)})



def auto_devices(netlist, cell, drop_dummies=True, covered=()):
    """the sheet's devices of <cell> as generic simple transistors: [(inst, pol, generic cell, {pin: net})]; pure
    dummies (drain, source and bulk on one net) left out when drop_dummies"""
    import relayout_prims as RP
    subs, _ = load_sheet(ROOT, {"netlist": netlist})
    out = []
    for iname, ins in subs[cell]["insts"].items():
        m = ins["cell"]
        if m not in ("nfet_06v0", "pfet_06v0"):
            raise SystemExit(f"auto_devices: {cell}.{iname} is {m}, not a 6 V MOS")
        d, g, sn, b = ins["nodes"][:4]
        if (drop_dummies and d == sn == b) or iname in covered:
            continue
        p = ins["params"]
        w, l, nf = round(p["w"] * 1e6, 3), round(p["l"] * 1e6, 3), int(p.get("nf", 1) or 1)
        pol = "n" if m.startswith("n") else "p"
        out.append((iname, pol, RP.generic_name(pol, w, l, nf), dict(d=d, g=g, s=sn, **{"vss" if pol == "n" else "vdd": b}),
                    (w, l, nf)))
    return out, subs[cell]["ports"]


def auto_block(name, netlist, cell, macro, max_w=200.0, drop_dummies=True, groups=(), **kw):
    """a block from a transistor-level sheet, cutting corners (owner, 13 Dec): one generic simple transistor per device
    (relayout_prims.ensure_generic builds and checks missing sizes; read from the working tree until committed), NMOS
    rows at the bottom, PMOS rows above, devices in sheet order, rows wrapped at max_w, cells on the 0.7 grid 2.1 apart
    (rows 2.8, NMOS to PMOS 3.5), ports on the bottom edge"""
    import math
    # groups (owner 13 Dec, "I want common centroid"): matched array cells (bd_prims.py) placed as they are, in rows
    # above the simple devices: (inst, cell, sheet devices it holds, {cell pin: net} where the pin is not the net)
    covered = {d for g in groups for d in g[2]}
    glock = lambda c: (P.BD if os.path.exists(os.path.join(ROOT, P.BD[1].format(c=c))) else  # noqa: E731
                       P.BDN if os.path.exists(os.path.join(ROOT, P.BDN[1].format(c=c))) else P.WORKTREE)

    def ggds(c):
        import klayout.db as kdb
        lk = P.LOCK.get(c)
        if lk is not None and lk[0] is not None:      # a cell pinned to another session's commit: the fetched copy
            if not os.path.exists(P.path(c)):
                P.fetch([c])
            f = P.path(c)
        else:
            f = os.path.join(ROOT, glock(c)[1].format(c=c))
        ly = kdb.Layout()
        ly.read(f)
        return ly, ly.top_cell()

    def gpins(c):
        ly, t = ggds(c)
        return list(dict.fromkeys(s.text.string for li in ly.layer_indexes() if (ly.get_info(li).datatype == 10)
                                  for s in t.shapes(li).each() if s.is_text()))

    def gsize(c):
        ly, t = ggds(c)
        b = t.dbbox()
        return [round(b.width(), 3), round(b.height(), 3)]

    def gen():
        import relayout_prims as RP
        for g in groups:
            P.LOCK.setdefault(g[1], glock(g[1]))
        if groups:
            P.fetch(list(dict.fromkeys(g[1] for g in groups)))
        devs, _ = auto_devices(netlist, cell, drop_dummies, covered)
        made = []
        for _, pol, gc, _, (w, l, nf) in devs:
            if gc not in made:
                RP.ensure_generic(pol, w, l, nf)
                made.append(gc)
        for gc in made:
            P.LOCK.setdefault(gc, P.WORKTREE)
        P.fetch(made)
        return made

    def place():
        devs, ports = auto_devices(netlist, cell, drop_dummies, covered)
        for _, _, gc, _, _ in devs:
            P.LOCK.setdefault(gc, P.WORKTREE)
        for g in groups:
            P.LOCK.setdefault(g[1], glock(g[1]))
        snap = lambda v: round(math.ceil(v / 0.7 - 1e-6) * 0.7, 2)  # noqa: E731
        size = lambda gc: json.load(open(os.path.join(ROOT, "macros", "l2_slot_primitives", "layout", gc + ".json")))["size"]  # noqa: E731
        out, y, xmax, top = [], 3.5, 0.0, 3.5
        for pol in ("n", "p"):
            row = [d for d in devs if d[1] == pol]
            if not row:
                continue
            x, rh = 2.1, 0.0
            for iname, _, gc, nets, _ in row:
                w, h = size(gc)
                if x + w > max_w and x > 2.1:
                    y, x, rh = snap(y + rh + 2.8), 2.1, 0.0
                out.append((iname, gc, x, y, None, nets))
                xmax, rh, top = max(xmax, x + w), max(rh, h), max(top, y + h)
                x = snap(x + w + 2.1)
            y = snap(y + rh + 3.5)
        x, rh, gx = 2.1, 0.0, {}
        gy, gw, gh = {}, {}, {}
        for g in groups:                               # the matched arrays, rows wrapped at max_w; options (5th item):
            gi, gc, _, gmap = g[:4]                    # "row": start a new row; "at": x of an earlier group;
            opt = g[4] if len(g) > 4 else {}           # "above" / "beside": stacked on / next to an earlier group of
            w, h = gsize(gc)                           # the same row (small cells in a tall row, no row of their own)
            if opt.get("above") or opt.get("beside"):
                ref = opt.get("above") or opt.get("beside")
                if opt.get("above"):
                    gx[gi], gy[gi] = gx[ref], snap(gy[ref] + gh[ref] + 2.8)
                else:
                    gx[gi], gy[gi] = snap(gx[ref] + gw[ref] + 2.1), gy[ref]
                gw[gi], gh[gi] = w, h
                out.append((gi, gc, gx[gi], gy[gi], None, {pn: gmap.get(pn, pn) for pn in gpins(gc)}))
                xmax, top = max(xmax, gx[gi] + w), max(top, gy[gi] + h)
                rh = max(rh, gy[gi] + h - y)
                x = max(x, snap(gx[gi] + w + 2.1))
                continue
            if opt.get("row") or (x + w > max_w and x > 2.1):
                y, x, rh = snap(y + rh + 2.8), 2.1, 0.0
            if opt.get("at"):
                x = max(x, gx[opt["at"]])
            gx[gi], gy[gi], gw[gi], gh[gi] = x, y, w, h
            out.append((gi, gc, x, y, None, {pn: gmap.get(pn, pn) for pn in gpins(gc)}))
            xmax, rh, top = max(xmax, x + w), max(rh, h), max(top, y + h)
            x = snap(x + w + 2.1)
        W, H = snap(xmax + 2.1), snap(top + 2.1)
        BLOCKS[name]["ports"] = {pn: ("bottom", 1.0, round(W - 1.0, 2)) for pn in ports}
        if drop_dummies:                               # the dummies left out: out of both references too
            subs, _ = load_sheet(ROOT, {"netlist": netlist})
            placed = {d[0] for d in devs} | covered
            BLOCKS[name]["drop"] = list(dict.fromkeys(list(BLOCKS[name]["drop"]) +
                                                      [i for i in subs[cell]["insts"] if i not in placed]))
        return out, W, H

    block(name, netlist, macro, None, None, place, {}, gen=gen, **kw)

# s16_bias_rx (g2-slot 899dbfd8; slot pass 13 Dec, owner's option B): the harness / external bias current receiver, three
# per slot beside s16_switch_matrix. Six devices in two rows: NMOS (MN1 / MN2 mirror 6/6, MSN switch 1/1) at the
# bottom, PMOS (MP1 / MP2 mirror 20/4 nf 2, MSP pull-up 1/1) above; cells on the 0.7 grid, 2.0 .. 2.7 um apart; ports on
# the bottom edge.
_RX_SRC = "899dbfd8:macros/s16_ctrl/netlist/source/s16_bias_rx.spice"
_RX2_SRC = "169c15ca:macros/s16_ctrl/netlist/source/s16_bias_rx.spice"     # pins en iin vpg vpc vdd vss
_RXN, _RXP = 3.5, 15.4
block("s16_bias_rx", _RX_SRC, "s16_ctrl/s16_bias_rx", 38.5, 31.5, [
    ("MN1", "l2s_n_w6l6", 2.1, _RXN, None, dict(d="iin", g="iin", s="vss", vss="vss")),
    ("MN2", "l2s_n_w6l6", 13.3, _RXN, None, dict(d="n2", g="iin", s="vss", vss="vss")),
    ("MSN", "l2s_n_w1l1", 24.5, _RXN, None, dict(d="p1", g="en", s="n2", vss="vss")),
    ("MP1", "l2s_p_w20l4nf2", 2.1, _RXP, None, dict(d="p1", g="p1", s="vdd", vdd="vdd")),
    ("MP2", "l2s_p_w20l4nf2", 16.8, _RXP, None, dict(d="iout", g="p1", s="vdd", vdd="vdd")),
    ("MSP", "l2s_p_w1l1", 31.5, _RXP, None, dict(d="p1", g="en", s="vdd", vdd="vdd")),
], {n: ("bottom", 1.0, 37.5) for n in ("en", "iin", "iout", "vdd", "vss")})
# g2-slot 169c15ca: the receiver gives gate lines (vpg, vpc) for bias_dist_pd's legs; automatic placement (supersedes
# the hand placement above)
# owner 13 Dec 04:45 ("I want common centroid"): MPR as a matched 2-slot array with end dummies (rx_mpr, the legs'
# fingers), the rest simple
# MN1 / MN2 on one NMOS gate line iin with 1 um end dummies (rx_mn, l1-nmos-arrays' generator)
_RX_DUM = ["XDUM_MPR_l vdd vpg vdd vdd pfet_06v0 W=4u L=4u nf=4", "XDUM_MPR_r vdd vpg vdd vdd pfet_06v0 W=4u L=4u nf=4",
           "XDUM_MN_l vss iin vss vss nfet_06v0 W=1u L=6u nf=1", "XDUM_MN_r vss iin vss vss nfet_06v0 W=1u L=6u nf=1"]
auto_block("s16_bias_rx", _RX2_SRC, "s16_bias_rx", "s16_ctrl/s16_bias_rx", max_w=40.0,
           groups=[("MN", "rx_mn", ("XMN1", "XMN2"), {}), ("MPR", "rx_mpr", ("XMPR",), {"vpg_d": "vpg"})],
           add={"s16_bias_rx": _RX_DUM})

# bias_dist_pd redesigned (owner 13 Dec, via the coordinator; g2-slot 169c15ca): four cascoded legs per output (OA, BG,
# harness, external), one-hot by cascode gate, 81 devices. Cutting corners (owner): the automatic placer, one generic
# simple transistor per device; supersedes the hand placement above.
_BD2_SRC = "169c15ca:macros/bias_dist_pd/netlist/source/bias_dist_pd.spice"
# owner 13 Dec 04:45 ("I want common centroid"): every source's mirror legs in one matched array on one gate line
# (rot_mirror, point-symmetric, end dummies), the irb / ivcm cascodes of each source on one gate line (gate_stack);
# the other cascodes (one select line each), TN / TP / PU and PS simple (bd_prims.py builds the arrays)
_BD_GROUPS = [("AOA", "bd_oa_mirror", tuple(f"XPM_{c}_oa" for c in ("irb", "ivcm", "s2d_iref", "d2s_iref", "iref")), {}),
              ("COA", "bd_oa_casc", ("XPC_irb_oa", "XPC_ivcm_oa"), {}),
              ("CBG", "bd_bg_casc", ("XPC_irb_bg", "XPC_ivcm_bg"), {}),
              ("CHB", "bd_hb_casc", ("XPC_irb_hb", "XPC_ivcm_hb"), {}),
              ("CEX", "bd_ext_casc", ("XPC_irb_ext", "XPC_ivcm_ext"), {}),
              ("ABG", "bd_bg_mirror", tuple(f"XPM_{c}_bg" for c in ("irb", "ivcm", "s2d_iref", "d2s_iref", "iref")), {}),
              ("AEX", "bd_ext_mirror", tuple(f"XPM_{c}_ext" for c in ("irb", "ivcm", "s2d_iref", "d2s_iref")), {}),
              ("AH1", "bd_h1_mirror", ("XPM_irb_hb", "XPM_ivcm_hb"), {}),
              ("AH0", "bd_h0_mirror", ("XPM_s2d_iref_hb", "XPM_d2s_iref_hb"), {})]
_BD_DUM = [f"XDUM_{g}_{e} vdd {g} vdd vdd pfet_06v0 W=4u L=4u nf=4" for g in ("vpg_oa", "vpg_bg", "vpg_e", "vpg_h1", "vpg_h0")
           for e in ("l", "r")]
# owner 13 Dec 06:15 ("Make the abomination of s16_bias_rx COMPLETELY go away by absorbing the circuit into properly
# stretto laid out bias_dist_pd"): the three receivers inside, interim sheet scripts/l2_slot/sheets/bias_dist_pd_rx.spice
# (bd_rx_sheet.py: 169c15ca + s16_bias_rx flattened, ports iin_* / en_* in place of vpg_* / vpc_* of h0, h1, e) until
# g2-slot's sheet lands. Each receiver's MPR is one more unit in its legs' array (bd_*rx_mirror), its MPRC a gate line
# beside it (rx_mprc_*), MN1 / MN2 one NMOS gate line (rx_mn), MSN / MSP simple. Rows: OA mirror + cascode pairs;
# BG mirror, then EXT, H1, H0 each with its MPRC; the three NMOS lines
_BD3_SRC = os.environ.get("BD_SHEET", "2ccae785:macros/bias_dist_pd/netlist/source/bias_dist_pd.spice")   # g2-slot, = the interim sheet (compared device by device)
# g2-slot 2ccae785 (owner 13 Dec: vcm from the bandgap only): no ivcm leg from OA, H1 or EXT; PC_ivcm_bg on vpc_bg, so
# the OA / BG cascode pair cells (shared select gate) are gone: PC_irb_oa, PC_irb_bg, PC_ivcm_bg are simple cells
# rows (2ccae785, narrower l1 arrays): row 1 the OA mirror, bd_rxh0_pmos and h0's NMOS line with its switches stacked
# on it; row 2 the BG mirror, bd_rxe_pmos, bd_rxh1_pmos, then e's and h1's NMOS lines with their switches stacked: no
# row of NMOS lines of its own (it left ~50 x 13 um empty). The receivers' PMOS are l1 matched arrays (owner 13 Dec
# 07:00; l1-pmos-arrays): MPR + legs (2-D common centroid), MPRC + the legs' cascodes, pins with the sheet's net names.
# Each receiver's NMOS line: interim rx_mn until l1-nmos-arrays' combined array is settled; its switches simple cells
# with a tap strip, no ring (owner: MSN has "ABSOLUTELY NO BUSINESS TO BE IN THE GUARD RING")
_BD3_GROUPS = [("AOA", "bd_oa_mirror", tuple(f"XPM_{c}_oa" for c in ("irb", "s2d_iref", "d2s_iref", "iref"))
                + ("XDOA_l", "XDOA_r"), {}),
               ("RH0", "bd_rxh0_pmos", ("XPM_s2d_iref_hb", "XPM_d2s_iref_hb", "XMPR_h0", "XPC_s2d_iref_hb",
                                        "XPC_d2s_iref_hb", "XMPRC_h0", "XDM_h0", "XDCW_h0", "XDCE_h0"), {}),
               ("N0", "rx_mn", ("XMN1_h0", "XMN2_h0", "XMDA_h0", "XMDB_h0"), {"iin": "iin_h0", "n2": "n2_h0"}),
               ("SN0", "l2s_n_w1l1", ("XMSN_h0",), {"d": "vpc_h0", "g": "en_h0", "s": "n2_h0"}, {"above": "N0"}),
               ("SP0", "l2s_p_w1l1", ("XMSP_h0",), {"d": "vpg_h0", "g": "en_h0", "s": "vdd"}, {"beside": "SN0"}),
               ("ABG", "bd_bg_mirror", tuple(f"XPM_{c}_bg" for c in ("irb", "ivcm", "s2d_iref", "d2s_iref", "iref"))
                + ("XDBG_l", "XDBG_r"), {}, {"row": True}),
               ("RXE", "bd_rxe_pmos", tuple(f"XPM_{c}_ext" for c in ("irb", "s2d_iref", "d2s_iref")) + ("XMPR_e",)
                + tuple(f"XPC_{c}_ext" for c in ("irb", "s2d_iref", "d2s_iref")) + ("XMPRC_e", "XDM_e", "XDCW_e", "XDCE_e"), {}),
               ("RH1", "bd_rxh1_pmos", ("XPM_irb_hb", "XMPR_h1", "XPC_irb_hb", "XMPRC_h1",
                                        "XDM_h1", "XDCW_h1", "XDCE_h1"), {}),
               ("NE", "rx_mn", ("XMN1_e", "XMN2_e", "XMDA_e", "XMDB_e"), {"iin": "iin_e", "n2": "n2_e"}),
               ("SNE", "l2s_n_w1l1", ("XMSN_e",), {"d": "vpc_e", "g": "en_e", "s": "n2_e"}, {"above": "NE"}),
               ("SPE", "l2s_p_w1l1", ("XMSP_e",), {"d": "vpg_e", "g": "en_e", "s": "vdd"}, {"beside": "SNE"}),
               ("N1", "rx_mn", ("XMN1_h1", "XMN2_h1", "XMDA_h1", "XMDB_h1"), {"iin": "iin_h1", "n2": "n2_h1"}),
               ("SN1", "l2s_n_w1l1", ("XMSN_h1",), {"d": "vpc_h1", "g": "en_h1", "s": "n2_h1"}, {"above": "N1"}),
               ("SP1", "l2s_p_w1l1", ("XMSP_h1",), {"d": "vpg_h1", "g": "en_h1", "s": "vdd"}, {"beside": "SN1"})]
# the dummies, now on g2-slot's sheet (d86fbc7b, BACKANNOTATION 11.2: XDOA / XDBG, XDM / XDCW / XDCE, XMDA / XMDB) and
# covered by their groups above; the cards below are kept for reference only (no longer added). Were: the OA / BG mirrors' end dummies; per receiver PMOS array its DM
# (four 1 um islands, G vpg_x, W 4 nf 4), DCW (G the first cascode gate) and DCE (G vpc_x), 1/1 (l1-pmos-arrays
# 3fec6251); the interim NMOS lines' end dummies 1/6
_RX_CW = {"h0": "vpcl_s2d_hb", "h1": "vpcl_irb_hb", "e": "vpcl_irb_ext"}
_BD3_DUM = ([f"XDUM_{g}_{e} vdd {g} vdd vdd pfet_06v0 W=4u L=4u nf=4" for g in ("vpg_oa", "vpg_bg") for e in ("l", "r")]
            + [d for x in ("h0", "h1", "e") for d in (
                f"XDUM_RX_{x}_M vdd vpg_{x} vdd vdd pfet_06v0 W=4u L=4u nf=4",
                f"XDUM_RX_{x}_CW vdd {_RX_CW[x]} vdd vdd pfet_06v0 W=1u L=1u nf=1",
                f"XDUM_RX_{x}_CE vdd vpc_{x} vdd vdd pfet_06v0 W=1u L=1u nf=1")]
            + [f"XDUM_MN_{x}_{e} vss iin_{x} vss vss nfet_06v0 W=1u L=6u nf=1" for x in ("h0", "h1", "e") for e in ("l", "r")])
auto_block("bias_dist_pd", _BD3_SRC, "bias_dist_pd", "bias_dist_pd", max_w=float(os.environ.get("BD_MAX_W", "206")),
           groups=_BD3_GROUPS)

# s16_mode: the mode decoder, 22 standard cells (PR 3.92 um) in four abutted rows, alternately mirrored (MX) so that
# neighbouring rows share a rail: VSS at rows 0 / 1-2 / 3 top, VDD at rows 0-1 / 2-3. Cells abut within a row (rails
# continuous). One supply pin per rail is routed (the row's first cell); the others are joined by abutment ("_" nets,
# not routed). Bottom row the output gates (next to the ports), top row the input decoding. Routing on Metal2 /
# Metal3 over the cells. Ports on the bottom edge.
_MROWS = [["XOLD", "XOLX", "XOSB", "XOBD", "XOOA"],
          ["XORC", "XIE", "XIE2", "XIB", "XT1", "XT2"],
          ["XT3", "XIS", "XIM", "XIX", "XAX", "XAB"],
          ["XI3", "XNV", "XAS", "XAM", "XAF"]]
_MW = {"XI3": 3.36, "XIE": 3.36, "XIE2": 3.36, "XIS": 3.36, "XIM": 3.36, "XIX": 3.36, "XIB": 3.36}
_MY0 = 3.5
_mplace = []
for _r, _row in enumerate(_MROWS):
    _x = _G
    for _k, _n in enumerate(_row):
        _rep = {0: ("VSS", "VDD"), 1: ("VSS",), 2: ("VDD",), 3: ("VSS",)}[_r] if _k == 0 else ()
        _ov = {"*": 1}
        _ov.update({p: ("_" + _n + "_" + p) for p in ("VDD", "VSS") if p not in _rep})
        _mplace.append((_n, {"XI": "std_inv_2", "XN": "std_nor2_2", "XA": "std_nand2_2", "XT": "std_nand2_2",
                             "XO": "std_nor2_2"}[_n[:2]] if _n not in _MW else "std_inv_2",
                        round(_x, 2), round(_MY0 + 3.92 * _r, 2), "MX" if _r % 2 else None, _ov))
        _x += _MW.get(_n, 5.04)
block("s16_mode", _CTRL, "s16_ctrl/s16_mode", round(_G + 25.2 + _G, 2), round(_MY0 + 4 * 3.92 + 1.4, 2), _mplace,
      {n: ("bottom", 1.0, round(_G + 25.2 + _G - 1.0, 2)) for n in
       ("vdd3", "vss", "enable", "d0", "d1", "d2", "d3", "d4", "d5", "d6", "en", "ld", "lx", "sb", "bd", "rc", "oa",
        "bs")})


# s16_ctrl (parent): two rows around one horizontal channel. Top row (ports facing down): the four switch-enable
# shifters XLLD, XLLX, XLSB, XLBD and the decoder XM (east end, next to the digital inputs). Bottom row: the switch
# cluster (west end, pad side), then XLRC, XLE, XLO, XLS mirrored (MX, ports facing up). Every sub-block sits on the
# 0.70 um routing grid (x a multiple of 0.7; y such that its port stubs end on grid nodes), so that adjacent stubs
# (s16_ls5: out, out_b, vdd5 0.3 um apart) are reached on grid. The cluster: ten xgates in four columns, at most
# three high (a fourth one below the channel was not reachable), grouped by shared nets so that one Metal3 vertical
# serves a column: T1..T3 (ld5 / lx5, outp / outn / vinp / vinn), T4..T6 (lx5 / sb5), T7 / T8 (bd5, bus0 / bus1),
# T9 / T10 (rc5, the rb and pad nets); the en_3v3 drivers XH1 / XH2 below the two short columns. The
# xgates' Metal2 bars stand 0.35 to 0.51 um outside their outline: 2.1 um between xgates in a column (one Metal2 track
# between the bars), 4.2 um between columns (six Metal3 tracks). bg5 = en5, bg5_b = en5_b (the sheet's 0 V joins).
# s16_ls5 is placed as built: no keepers (owner, 3 Dec 11:35). Ports (slot floorplan, p3slot.py): the pad nets
# on the west edge (the pads' pins and s2d_slot), everything else on the east edge (pad_ref_rb, the cores, the
# harness pins and the bus resistors).
# Task R (8 Dec): s16_ls5 repacked by l1-logic-macros to 18.9 x 17.0 (abutment-tested r0|r0, r0|MY, MX top to top):
# the shifters abut at an 18.9 um pitch (27 grid steps); the bottom row is 21.0 high so that the en_3v3 drivers fit
# under the two-high xgate columns and vss reaches the cluster from below; width 157.5 -> 121.8, height 62.1 -> 57.98.
_LSW, _LSH = 18.9, 17.0          # s16_ls5 outline
_CCH = 15.4                      # channel height (22 tracks)
_cy0 = 19.6                      # channel bottom (28 grid steps; P2 stacking frees the cluster's bottom)
_cyb = round(_cy0 - _LSH, 2)     # bottom row shifters (MX): stub ends at 19.6 - 0.35 = 19.25 = 0.35 + 0.7 * 27
_cy1 = round(_cy0 + _CCH, 2)     # top row y = 35.0 = 0.7 * 50
_CP = _LSW                       # shifter pitch: abutted
_cplace = []
for _k, _n in enumerate(("XLLD", "XLLX", "XLSB", "XLBD")):
    _cplace.append((_n, "s16_ls5", round(_G + _k * _CP, 2), _cy1, None, None))
_XS = 44.1                       # bottom row shifters from here: 6.44 um of room east of the cluster (was 2.24)
_CW = round(_XS + 4 * _LSW + _G, 2)   # 121.8 = 174 grid steps
_cplace.append(("XM", "s16_mode", round(_CW - _G - 29.4, 2), _cy1, None, None))
_cxc = (_G, 12.04, 21.98, 31.92)  # cluster columns (5.74 wide, 4.2 apart)
_cyt = round(_cy0 - 0.3 - 0.505 - 3.88, 3)   # top xgate of a column (its Metal2 bars 0.3 below the channel edge)
# logic-macros P2 (owner 8 Dec): the xgates of a column stacked mirrored (R0, MX, R0), abutted at their bounding boxes
# (the vdd / vss Metal2 rails merge; outline 3.885 high, bbox 0.51 below / 0.505 above it in R0): pitch 4.905 / 4.895
# instead of 5.98; the n-well and Dualgate seams are filled by seam_fill() after routing
_XG_OFF = (0.0, 4.905, 9.8)
for _col, _names in enumerate((("XT1", "XT2", "XT3"), ("XT4", "XT5", "XT6"), ("XT7", "XT8"), ("XT9", "XT10"))):
    for _r, _n in enumerate(_names):
        _cplace.append((_n, "xgate", _cxc[_col], round(_cyt - _XG_OFF[_r], 3), "MX" if _r % 2 else None, None))
_cplace += [("XH1", "hv_inv_1", 21.98, 0.5, None, None), ("XH2", "hv_inv_1", 31.92, 0.5, None, None)]
for _k, _n in enumerate(("XLRC", "XLE", "XLO", "XLS")):
    _cplace.append((_n, "s16_ls5", round(_XS + _k * _CP, 2), _cyb, "MX", None))
assert _XS + 3 * _CP + _LSW <= _CW - _G + 1e-9
_CH_ = round(_cy1 + max(_LSH, _MY0 + 4 * 3.92 + 1.4) + 1.0, 2)      # the top row: shifters 17.0, s16_mode 20.58
block("s16_ctrl", _CTRL, "s16_ctrl", _CW, _CH_, _cplace, dict(
    {n: ("left", 2.0, round(_CH_ - 2.0, 2)) for n in
     ("outp", "outn", "vinp", "vinn", "vcm_pad", "vref_pad", "en_3v3", "en_3v3_b")},
    **{n: ("right", 2.0, round(_CH_ - 2.0, 2)) for n in
       ("vcm_rb", "vref_rb", "en5", "en5_b", "oa5", "oa5_b", "bs5", "bs5_b", "bus0", "bus1", "vdd5", "vss", "vdd3",
        "enable", "d0", "d1", "d2", "d3", "d4", "d5", "d6")}),
    join={"bg5": "en5", "bg5_b": "en5_b"}, detail=(0.0, 0.0, 40.0, _cy1 + 6.0),
    post=lambda gds, top: seam_fill("xgate")(gds, top))       # seam_fill is defined further down

# ---- reference netlists from the sheet ------------------------------------------------------------------------------
def load_sheet(sheets, blk):
    sys.path.insert(0, os.path.join(sheets, "scripts", "g2slot"))
    import xs
    files = blk["netlist"] if isinstance(blk["netlist"], (list, tuple)) else [blk["netlist"]]
    subs = {}
    for f in files:                       # a sheet whose subcircuits live in several files (s2d_slot)
        m = re.match(r"^([0-9a-f]{7,40}):(.+)$", f)
        if m:                             # "<commit>:<path>": the sheet at a pinned commit of another branch
            os.makedirs(P.CACHE, exist_ok=True)
            tmp = os.path.join(P.CACHE, f"sheet_{m.group(1)}_" + os.path.basename(m.group(2)))
            with open(tmp, "wb") as fh:
                fh.write(subprocess.run(["git", "-C", sheets, "show", f"{m.group(1)}:{m.group(2)}"],
                                        capture_output=True, check=True).stdout)
            path = tmp
        else:
            path = os.path.join(sheets, f)
        for k, v in xs.read_spice(path).items():
            subs.setdefault(k, v)
    rev = subprocess.run(["git", "-C", sheets, "rev-parse", "--short=8", "HEAD"], capture_output=True,
                         text=True).stdout.strip()
    return subs, rev


def fmt_um(v):
    return f"{v * 1e6:.6g}u"


def jn(blk, n):
    return blk.get("join", {}).get(n, n)


def sub_ports(blk, subs, name):
    return list(dict.fromkeys(jn(blk, p) for p in subs[name]["ports"]))


def needed(subs, name, out=None, drop=(), top=None):
    """the sheet subcircuits a block uses, children first; dropped instances ("inst" of the top sheet, "sheet.inst")
    do not count (s2d_slot without M1 / M2 does not need unit_r2)"""
    out = [] if out is None else out
    top = name if top is None else top
    for iname, ins in subs[name]["insts"].items():
        if (name == top and iname in drop) or f"{name}.{iname}" in drop:
            continue
        if ins["cell"] in subs and ins["cell"] not in out:
            needed(subs, ins["cell"], out, drop, top)
    if name not in out:
        out.append(name)
    return out


def leaf_cells(subs, names):
    return sorted({ins["cell"] for n in names for ins in subs[n]["insts"].values()
                   if ins["cell"] not in subs and ins["cell"] in P.LOCK and P.LOCK[ins["cell"]] is P.GLUE})


def card(blk, subs, iname, ins, pre):
    p, model = ins["params"], ins["cell"]
    nodes = [jn(blk, n) for n in ins["nodes"]]
    base = iname[1:] if iname[0] in "Xx" else iname
    if model == "vsource":                   # 0 V joins: one net (blk["join"])
        return None
    if "fet" in model:
        sab = (f" d_sab={fmt_um(p['d_sab'])} s_sab={fmt_um(p['s_sab'])}"      # ESD FETs: netgen compares them
               if model.endswith("_dss") and "d_sab" in p else "")
        m = p.get("m", 1)
        mult = f" m={int(m)}" if isinstance(m, (int, float)) and m != 1 else ""      # XF 30u nf 2 m 4 (pad_ref_rb)
        return (f"{pre}{base} {' '.join(nodes)} {model} W={fmt_um(p['w'])} L={fmt_um(p['l'])} nf={int(p.get('nf', 1))}"
                + mult + sab)
    if "ppolyf" in model:
        return f"X{base} {' '.join(nodes)} {model} r_width={fmt_um(p['r_width'])} r_length={fmt_um(p['r_length'])}"
    if "cap" in model:
        return f"X{base} {' '.join(nodes)} {model} c_width={fmt_um(p['c_width'])} c_length={fmt_um(p['c_length'])}"
    if model in subs:
        # a sub-sheet call: sub_ports() keeps only the first of two ports a join merges (s2d_pad_in's VSS and DVSS),
        # so the call drops the node of the second as well (it would shift every later node by one otherwise)
        seen, keep = set(), []
        for port, node in zip(subs[model]["ports"], nodes):
            if jn(blk, port) not in seen:
                seen.add(jn(blk, port))
                keep.append(node)
        nodes = keep + nodes[len(subs[model]["ports"]):]
    kv = " ".join(f"{k}={int(v) if isinstance(v, float) and v.is_integer() else v}" for k, v in p.items())
    return f"X{base} {' '.join(nodes)} {model}{' ' + kv if kv else ''}"


def flatten_glue(text, lib):
    """expand the X calls of the subcircuits defined in `lib` (glue cells, recursively) into their devices"""
    subs, cur = {}, None
    for line in lib.splitlines():
        t = line.split()
        if not t or t[0].startswith("*"):
            continue
        if t[0].lower() == ".subckt":
            cur = t[1]
            subs[cur] = ([x for x in t[2:] if "=" not in x], [])
        elif t[0].lower().startswith(".ends"):
            cur = None
        elif cur:
            subs[cur][1].append(t)

    def split(t):
        k = next((i for i in range(1, len(t)) if "=" in t[i]), len(t))     # nets + model / subckt, then params
        return t[1:k - 1], t[k - 1], t[k:]

    def expand(t, prefix, nmap):
        nets, model, prm = split(t)
        m = [nmap.get(n, prefix + n) for n in nets]
        if t[0][0] in "Xx" and model in subs:
            pins, body = subs[model]
            res = []
            for u in body:
                res += expand(u, prefix + t[0] + "_", dict(zip(pins, m)))
            return res
        return [" ".join([t[0][0] + prefix + t[0][1:]] + m + [model] + prm)]
    out = []
    for line in text.splitlines():
        t = line.split()
        if t and t[0][0] in "Xx" and len(t) > 2 and split(t)[1] in subs:
            out += expand(t, "", {})
        else:
            out.append(line)
    return "\n".join(out) + "\n"


def write_refs(sheets, blk, d):
    """CDL (KLayout dialect, the PDK converter's output plus the glue cells' KLayout CDL) and SPICE (xschem dialect
    plus the glue cells' Magic netlists, for netgen) of the block and every sub-sheet it instantiates"""
    subs, rev = load_sheet(sheets, blk)
    name = blk["name"]
    names = needed(subs, name, drop=blk.get("drop", ()))
    leaves = leaf_cells(subs, names)
    hdr = (f"* {name}: block reference from its sheet ({blk['netlist']} at {rev}), written by scripts/l2_slot/p3block.py"
           + (f"\n* 0 V joins as one net: {blk['join']}" if blk.get("join") else "")
           + (f"\n* not drawn, left out (BACKANNOTATION.md): {' '.join(blk['drop'])}" if blk.get("drop") else "")
           + (f"\n* drawn, not on the sheet (BACKANNOTATION.md): {sum(len(v) for v in blk['add'].values())} cards"
              if blk.get("add") else "")
           + (f"\n* ports the layout adds: {blk['extra_ports']}" if blk.get("extra_ports") else ""))
    os.makedirs(d, exist_ok=True)
    out = {}
    for kind, pre in (("cdl", "M"), ("spice", "X")):
        f = os.path.join(d, f"{name}.{kind}")
        with open(f, "w") as fh:
            fh.write(hdr + "\n")
            for n in names:
                fh.write(f".subckt {n} {' '.join(sub_ports(blk, subs, n) + blk.get('extra_ports', {}).get(n, []))}\n")
                for iname, ins in subs[n]["insts"].items():
                    if (n == name and iname in blk.get("drop", ())) or f"{n}.{iname}" in blk.get("drop", ()):
                        continue
                    c = card(blk, subs, iname, ins, pre)
                    if c:
                        fh.write(c + "\n")
                for c in blk.get("add", {}).get(n, []):
                    fh.write(c + "\n")
                fh.write(f".ends {n}\n")
        out[kind] = f
    # KLayout's reference: the SPICE (X cards, xschem dialect) through the PDK's converter, as passives' checks do
    # (resistors and PNPs are only read as devices in KLayout's dialect); then the glue cells' KLayout CDL
    conv = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"), "libs.tech",
                        "klayout", "tech", "lvs", "gf180_xschem_klayout_spice_convert.py")
    src = out["spice"]
    if blk.get("kl_drop"):
        import fnmatch
        src, cur, kept = os.path.join(d, f".{name}_klayout_src.spice"), None, []
        for line in open(out["spice"]).read().splitlines():
            t = line.split()
            if t and t[0].lower() == ".subckt":
                cur = t[1]
            elif t and cur and not t[0].startswith(("*", ".")) and any(
                    fnmatch.fnmatchcase(f"{cur}.{t[0]}", pat) for pat in blk["kl_drop"]):
                continue
            kept.append(line)
        with open(src, "w") as fh:
            fh.write("\n".join(kept) + "\n")
    subprocess.run([sys.executable, conv, "-o", out["cdl"], src], check=True, capture_output=True)
    ex = blk.get("kl_ports", True)
    if isinstance(ex, (list, tuple)) and ex:      # top ports left out of KLayout's port list (see block())
        lines = open(out["cdl"]).read().splitlines()
        for k, line in enumerate(lines):
            t = line.split()
            if t and t[0].lower() == ".subckt" and t[1] == name:
                lines[k] = " ".join(t[:2] + [x for x in t[2:] if x not in ex])
        with open(out["cdl"], "w") as fh:
            fh.write(f"* top ports left out of this KLayout reference (no devices; netgen checks them): "
                     f"{' '.join(ex)}\n" + "\n".join(lines) + "\n")
    if src != out["spice"]:
        os.remove(src)
        with open(out["cdl"]) as fh:
            body = fh.read()
        with open(out["cdl"], "w") as fh:
            fh.write(f"* left out of this KLayout reference (the PDK deck does not extract them; netgen compares them): "
                     f"{' '.join(blk['kl_drop'])}\n" + body)
    # the converter drops the X of subcircuit calls (a sub-sheet or a glue cell): put it back
    calls = set(names) | set(leaves)
    fixed = []
    for line in open(out["cdl"]).read().splitlines():
        t = line.split()
        if t and not t[0].startswith(("*", ".", "X", "x")) and t[-1] in calls:
            line = "X" + line
        fixed.append(line)
    with open(out["cdl"], "w") as fh:
        fh.write("\n".join(fixed) + "\n")
    # glue cells: KLayout cannot match a standard cell on its own (its NMOS bulk is the substrate, not its VSS pin), so
    # in the KLayout reference they are flattened into their devices (KLayout then flattens the layout's glue cells,
    # which have no schematic counterpart); the netgen reference keeps them as subcircuits (their Magic netlists)
    if leaves:
        lib = "\n".join(open(P.path(c, "net")).read() for c in leaves)
        flat = flatten_glue(open(out["cdl"]).read(), lib)
        with open(out["cdl"], "w") as fh:
            fh.write(flat)
        with open(out["spice"], "a") as fh:
            for c in leaves:
                fh.write(f"* {c} ({P.LOCK[c][0]})\n" + open(P.path(c, "mspice")).read().rstrip() + "\n")
    # negative: the first MOS device's W doubled must make LVS fail
    neg = os.path.join(d, f"{name}_negative.cdl")
    txt = open(out["cdl"]).read()
    m = (re.search(r"^([MX]\S+ .*fet\S* .*?W=)([0-9.e+-]+)(u|e-6)", txt, re.M | re.I)      # first MOS, else
         or re.search(r"^([A-Z]\S+ .*?\bW=)([0-9.e+-]+)(u|e-6)", txt, re.M | re.I))       # first device with a W
    with open(neg, "w") as fh:
        fh.write(txt[:m.start(2)] + f"{float(m.group(2)) * 2:g}" + txt[m.end(2):])
    out["neg"], out["neg_dev"] = neg, m.group(1).split()[0]
    out["rev"], out["ports"] = rev, sub_ports(blk, subs, name) + blk.get("extra_ports", {}).get(name, [])
    out["subs"] = subs
    return out


# ---- build --------------------------------------------------------------------------------------------------------
def block_gds(c):
    return os.path.join(ROOT, "macros", BLOCKS[c]["macro"], "layout", c + ".gds") if c in BLOCKS else P.path(c)


def cell_ports(c, subs):
    return subs[c]["ports"] if c in subs else P.subckt_ports(c)


def build(blk, out_dir, subs=None):
    B.I.clear()
    for inst, cell, x, y, orient, nets in blk["place"]:
        if nets is None or "*" in nets:   # from the sheet (the instance's nodes on the cell's ports, in order), with
            ins = subs[blk["name"]]["insts"][inst]       # the overrides of a dict holding "*" (e.g. rails joined by abutment)
            over = {k: v for k, v in (nets or {}).items() if k != "*"}
            nets = {p: over.get(p, jn(blk, n)) for p, n in zip(cell_ports(cell, subs), ins["nodes"])}
        B.place(inst, cell, x, y, nets, orient)
    B.BOX_W, B.BOX_H, B.CELL = blk["W"], blk["H"], blk["name"]
    B.PORTS, B.GROUND, B.SHIELD, B.GLUE = blk["ports"], "vss", None, True
    B.GLUE_COST, B.KEEPOUT, B.PORT_EDGE = blk["cost"], blk["keepout"], "bottom"
    B.FIXED_M3 = list(blk.get("fixed_m3", []))     # foreign Metal3 (the harness's strip over the input pad's pin)
    B.PORT_LAYER = blk.get("port_layer", 2)
    B.ACCESS_M3 = blk.get("access_m3", True)
    B.prim_gds = block_gds
    B.prims = P
    B.M2_PIN_JOG = True
    B.WIDTH_FIX = True
    gds = os.path.join(out_dir, blk["name"] + ".gds")
    first = []
    for attempt in range(10):
        r = B.build(gds, os.path.join(out_dir, blk["name"] + "_route.json"), first)
        bad = [f.split(":")[0] for f in r["failed"]]
        print(f"{blk['name']}: attempt {attempt}: failed {r['failed']}", flush=True)
        if not bad:
            break
        first = list(dict.fromkeys(bad + first))
    r["deduped"] = dedupe(gds)
    if r["deduped"]:
        print(f"{blk['name']}: merged identical copies {r['deduped']}", flush=True)
    if blk.get("post"):                  # a block's own finishing step (e.g. well / Dualgate seam fill)
        r["post"] = blk["post"](gds, blk["name"])
        print(f"{blk['name']}: post {r['post']}", flush=True)
    return gds, r


def seam_fill(cell_name, layers=((21, 0, 0.25), (55, 0, 0.15), (32, 0, 0.19), (31, 0, 0.19))):
    """post step: fill the gaps between abutted, mirrored instances of cell_name in a block (layer, datatype, closing
    half-width): per column of instances (same x), the union of their shapes on the layer is closed; what the closing
    adds is drawn in the block's top cell. logic-macros P2: xgate n-wells 0.33 / 0.35 um apart (NW.2a_MV 0.74 merge),
    Dualgates 0.17 / 0.18 um apart (DV.2 0.44 merge) and Nplus / Pplus 0.33 .. 0.35 um apart (NP.2 / PP.2 0.4; mirrored,
    so the same implant faces itself) across each seam; the closing half-widths stay below half of every gap inside a
    cell that the rules already allow (0.4 um implant spaces stay open)"""
    def post(gds, top_name):
        import klayout.db as db
        ly = db.Layout()
        ly.read(gds)
        top = ly.cell(top_name)
        cols = {}
        for inst in top.each_inst():
            if ly.cell(inst.cell_index).name == cell_name:
                cols.setdefault(inst.trans.disp.x, []).append(inst)
        added = {}
        for x, insts in cols.items():
            if len(insts) < 2:
                continue
            for lay, dt, d in layers:
                li = ly.find_layer(lay, dt)
                if li is None:
                    continue
                reg = db.Region()
                for inst in insts:
                    reg += db.Region(ly.cell(inst.cell_index).begin_shapes_rec(li)).transformed(inst.cplx_trans)
                reg.merge()
                dd = int(round(d / ly.dbu))
                fill = (reg.sized(dd).sized(-dd) - reg).merged()
                top.shapes(li).insert(fill)
                added[f"{lay}/{dt}"] = added.get(f"{lay}/{dt}", 0) + fill.count()
        ly.write(gds)
        return added
    return post


def dedupe(gds):
    """A parent block copies each sub-block's tree, so a primitive used in two sub-blocks arrives twice (KLayout names
    the copy `cell$1`). Each copy whose geometry equals the original (XOR of every layer empty, same labels) is
    replaced by the original, so every primitive appears once. Returns the merged names."""
    import klayout.db as db
    ly = db.Layout()
    ly.read(gds)
    merged = []
    for c in list(ly.each_cell()):
        m = re.fullmatch(r"(.+)\$\d+", c.name)
        if not m or not ly.has_cell(m.group(1)):
            continue
        a = ly.cell(m.group(1))
        same = a.bbox() == c.bbox()
        for li in ly.layer_indexes():
            if not same:
                break
            ra, rc = db.Region(a.begin_shapes_rec(li)), db.Region(c.begin_shapes_rec(li))
            ta = sorted((t.string, t.x, t.y) for t in db.Texts(a.begin_shapes_rec(li)).each())
            tc = sorted((t.string, t.x, t.y) for t in db.Texts(c.begin_shapes_rec(li)).each())
            same = (ra ^ rc).is_empty() and ta == tc
        if not same:
            continue
        name = c.name
        for pc in {pi.parent_cell_index() for pi in c.each_parent_inst()}:
            for inst in ly.cell(pc).each_inst():
                if inst.cell_index == c.cell_index():
                    inst.cell_index = a.cell_index()
        c.prune_cell()
        merged.append(name)
    ly.write(gds)
    return merged


def metal3_segments(gds, cell):
    import klayout.db as db
    ly = db.Layout()
    ly.read(gds)
    top = ly.cell(cell)
    reg = db.Region(top.shapes(ly.layer(42, 0))).merged()
    return [(round(p.bbox().left * ly.dbu, 2), round(p.bbox().bottom * ly.dbu, 2), round(p.bbox().right * ly.dbu, 2),
             round(p.bbox().top * ly.dbu, 2)) for p in reg.each()]


def check(blk, gds, refs, vdir, render_dir):
    sys.path.insert(0, CHECKS)
    import l1_checks
    import relayout_prims as RP
    name = blk["name"]
    shutil.rmtree(vdir, ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, name, os.path.join(vdir, "drc"))
    cp = blk.get("kl_ports", True) is not False
    ok, log = l1_checks.lvs(gds, name, refs["cdl"], os.path.join(vdir, "lvs"), check_ports=cp)
    nok, nlog = l1_checks.lvs(gds, name, refs["neg"], os.path.join(vdir, "lvs_negative"), check_ports=cp)
    mn, mok, mrpt, mout = l1_checks.magic_netgen(gds, name, refs["spice"], os.path.join(vdir, "magic"))
    lu = subprocess.run([sys.executable, os.path.join(HERE, "lu_check.py"), "--per-well", gds], capture_output=True,
                        text=True).stdout.strip()
    os.makedirs(render_dir, exist_ok=True)
    RP.draw(gds, os.path.join(render_dir, name + ".png"), top_labels_only=True)
    if blk.get("detail"):
        RP.draw(gds, os.path.join(render_dir, name + "_detail.png"), list(blk["detail"]))
    rel = lambda p: os.path.relpath(p, ROOT)  # noqa: E731
    res = dict(block=name, sheets_commit=refs["rev"], drc=n, drc_per=per, drc_report=rel(rep), lvs=ok, lvs_log=rel(log),
               **({} if blk.get("kl_ports", True) is True else
                  {"lvs_port_check": "off (kl_ports=False; netgen checks the pin list)" if not cp else
                   f"on, without {', '.join(blk['kl_ports'])} (ports without devices; netgen checks them)"}),
               negative=dict(changed=refs["neg_dev"], fails=not nok, log=rel(nlog)), magic_drc=mn, netgen=mok,
               magic_report=rel(mrpt), netgen_report=rel(mout), lu_check=lu, size=[blk["W"], blk["H"]],
               metal3=metal3_segments(gds, name), primitives=json.load(open(os.path.join(P.CACHE, "provenance.json"))))
    with open(os.path.join(vdir, "RESULTS.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(f"{name}: KLayout DRC {n} {per or ''}; LVS {'match' if ok else 'MISMATCH'}{'' if cp else ' (port check off)'}; negative "
          f"{'fails as expected' if not nok else 'DID NOT FAIL'}; Magic DRC {mn}; netgen {'match' if mok else 'MISMATCH'};"
          f" {blk['W']} x {blk['H']} um; Metal3 shapes {len(res['metal3'])}", flush=True)
    print(lu, flush=True)
    return res


def main():
    sheets, name = sys.argv[1], sys.argv[2]
    what = sys.argv[3] if len(sys.argv) > 3 else "all"
    blk = BLOCKS[name]
    if blk.get("gen") and what in ("build", "all"):
        print(f"{name}: generated {blk['gen']()}", flush=True)
    if callable(blk["place"]):
        r = blk["place"]()
        blk["place"], blk["W"], blk["H"] = r[:3]
        blk["keepout"] = list(blk["keepout"]) + list(r[3] if len(r) > 3 else [])
    base = os.path.join(ROOT, "macros", blk["macro"])
    out_dir = os.path.join(base, "layout")
    refs = write_refs(sheets, blk, os.path.join(base, "netlist", "lvs"))
    gds = os.path.join(out_dir, name + ".gds")
    if what in ("build", "all"):
        gds, r = build(blk, out_dir, refs["subs"])
        if r["failed"]:
            raise SystemExit(f"{name}: routing failed: {r['failed']}")
    if what in ("check", "all"):
        check(blk, gds, refs, os.path.join(base, "verification", "layout"), os.path.join(base, "layout", "render"))


if __name__ == "__main__":
    main()
