# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Build and check every PMOS primitive of session l1-pmos-arrays with one command.

    python3 -I scripts/primitives/pmos_build.py [name ...]      (from the repository root; USER must be set)
    python3 -I scripts/primitives/pmos_build.py --magic [name ...]   (cross-check: Magic DRC, Magic + netgen LVS)

For each primitive: generate (pmos_arrays.py), KLayout DRC with the PDK deck, KLayout LVS against the generated
reference netlist (check_ports and combine on), a negative LVS test (two pin labels swapped must fail), pictures.
Outputs under macros/l1_pmos_primitives/: layout/<cell>.gds, netlist/schematic/<cell>.cdl|.spice,
layout/<cell>.json (outline, pins), verification/drc/, verification/lvs/, render/img/<cell>*.png and
verification/RESULTS.md (the table cited in docs/migration/l1-pmos-arrays/).
"""
import datetime
import functools
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import l1_checks  # noqa: E402
from multivia import add_vias  # noqa: E402
import pmos_arrays  # noqa: E402
import pmos_dda  # noqa: E402
import pmos_slot  # noqa: E402
import pmos_rework  # noqa: E402
import pmos_rx  # noqa: E402
import render  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "macros", "l1_pmos_primitives")

# name: (generator, kwargs, negative-test label pair)
PRIMITIVES = {
    # RETIRED (owner review, 2026-12-09: "the stacks combining input transistors and cascoded sources must be broken
    # up into separate primitives", "the large gap makes absolutely no sense"): the unit arrays / stacks below
    # (pmos_unit_array6 / 4 / 4_g53, d2s_units4, pmos_unit_stack6 / 4 / 2) are replaced by pmos_dda_pairs<N> (input
    # pairs) + pmos_dda_tails<N> (tail sources), further down; kept buildable until the l2 sessions have moved.
    # unit arrays with the resistor channel inside; tails L 4 in both pads (coordinator, 2026-12-01 17:12); no outer
    # substrate ring (the pad's guard structures and the integration's shared rings take its place)
    "pmos_unit_array6": (pmos_arrays.unit_array, dict(n_units=6, l_tail=4.0, sub_ring=False,
                                                      cell_name="pmos_unit_array6"), ("u0_gp", "u0_gn")),
    "pmos_unit_array4": (pmos_arrays.unit_array, dict(n_units=4, l_tail=4.0, sub_ring=False,
                                                      cell_name="pmos_unit_array4"), ("u1_x", "u1_y")),
    # input pad, l2-input-pad's integration form (its gen_prims.py, pinned 616fa52a: 53 um resistor channel for
    # deg_r4_ab), built here with two contact rows on the tail wells' rings (owner, migration 1e1e840c: LU.7 of the
    # two tail wells was 2.9 % < 3 %); the tub rings keep one row
    # output pad, l2-output-pad's d2s_units4 (unit_array 4 units, r_gap 54, no substrate ring): its tail wells were at
    # LU.7 2.9 %; owner (8 Dec 17:25, task R P8b): second contact row on the tail rings' left / right sides only
    # (4.0 %, no growth along the array)
    "d2s_units4": (pmos_arrays.unit_array, dict(n_units=4, l_tail=4.0, r_gap=54.0, sub_ring=False, tail_ring_rows_lr=2,
                                                cell_name="d2s_units4"), ("u1_x", "u1_y")),
    "pmos_unit_array4_g53": (pmos_arrays.unit_array, dict(n_units=4, l_tail=4.0, r_gap=53.0, sub_ring=False,
                                                          tail_ring_rows=2, cell_name="pmos_unit_array4_g53"),
                             ("u1_x", "u1_y")),
    # compact unit arrays: no channel, tails of both halves in one 8-finger stack, all pins on the outer edges,
    # a unit's a and b in the same half (one-sided resistor arrays above and below)
    "pmos_unit_stack6": (pmos_arrays.unit_stack, dict(n_units=6, cell_name="pmos_unit_stack6"), ("u0_gp", "u0_gn")),
    "pmos_unit_stack4": (pmos_arrays.unit_stack, dict(n_units=4, cell_name="pmos_unit_stack4"), ("u0_gp", "u0_gn")),
    "pmos_unit_stack2": (pmos_arrays.unit_stack, dict(n_units=2, cell_name="pmos_unit_stack2"), ("u1_x", "u1_y")),
    # owner review 2026-12-09: the DDA units split into input pairs and tail sources (pmos_dda.py). Pairs: one tub
    # per device (W 20 L 1, 2 x 10 um, own n-well, ring = source), 2 rows; per unit pair (u, v) a 2 x 2 quad with each
    # unit's a and b on a diagonal (nearest neighbours, per-unit common centroid). Tails: W 20 L 4 (4 x 5 um), one
    # n-well, 8-finger column stacks in the same quad pattern, gate lines into a west poly spine (Metal1 contact
    # strip), drains on Metal2 spines (4 vias per drain strip). Input pad 6 units (or 4 + 2), output pad 4 units.
    "pmos_dda_pairs6": (pmos_dda.dda_pairs, dict(n_units=6, cell_name="pmos_dda_pairs6"), ("u0_gp", "u0_gn")),
    "pmos_dda_pairs4": (pmos_dda.dda_pairs, dict(n_units=4, cell_name="pmos_dda_pairs4"), ("u0_gp", "u0_gn")),
    "pmos_dda_pairs2": (pmos_dda.dda_pairs, dict(n_units=2, cell_name="pmos_dda_pairs2"), ("u0_gp", "u0_gn")),
    "pmos_dda_tails6": (pmos_dda.dda_tails, dict(n_units=6, ring_rows=2, cell_name="pmos_dda_tails6"),
                        ("u0_sa", "vbp")),
    # narrow variants for the input pad's free left column (coordinator, owner's decision 13 Dec: all six DDA units in
    # the pad, x 2.5..39.75 = 37.25 um device keep-out; outline <= 37.0 um, pairs + tails <= about 85 um high): the
    # same circuits and quad grid; tubs with one tap strip on their inner side instead of a closed ring, tails without
    # ring sides on W / E (taps: N / S ring sides and the middle strip), column gap 0.36, W / E margin 0.45 um
    # receiver PMOS arrays of bias_dist_pd (owner, 13 Dec 07:00: "The s16_bias_rx must get absorbed into matched
    # transistor arrays on l1 level"; specs from l2-slot): legs + reference MPR common centroid on two mirror gate
    # lines, the cascodes + MPRC on one segmented cascode line below, c_* inside the cell (pmos_rx.py)
    "bd_rxh0_pmos": (pmos_rx.bd_rxh0_pmos, dict(cell_name="bd_rxh0_pmos"), ("d_s2d_iref", "vpcl_s2d_hb")),
    "bd_rxh1_pmos": (pmos_rx.bd_rxh1_pmos, dict(cell_name="bd_rxh1_pmos"), ("d_irb", "vpcl_irb_hb")),
    "bd_rxe_pmos": (pmos_rx.bd_rxe_pmos, dict(cell_name="bd_rxe_pmos"), ("d_irb", "vpcl_irb_ext")),
    "pmos_dda_pairs6_narrow": (pmos_dda.dda_pairs, dict(n_units=6, tap="side", margin_we=0.45,
                                                        cell_name="pmos_dda_pairs6_narrow"), ("u0_gp", "u0_gn")),
    # tails: W / E margin 0.50, so that the Dualgate (= outline) keeps 0.40 beyond the gate heads (DV.8)
    "pmos_dda_tails6_narrow": (pmos_dda.dda_tails, dict(n_units=6, ring_rows=3, strip_rows=4, gap=0.36, ring_we=False,
                                                        margin_we=0.50, cell_name="pmos_dda_tails6_narrow"),
                               ("u0_sa", "vbp")),
    "pmos_dda_tails4": (pmos_dda.dda_tails, dict(n_units=4, ring_rows=2, cell_name="pmos_dda_tails4"),
                        ("u0_sa", "vbp")),
    "pmos_dda_tails2": (pmos_dda.dda_tails, dict(n_units=2, cell_name="pmos_dda_tails2"), ("u0_sa", "vbp")),
    # RETIRED by the repartition (2026-12-03, owner: "split with the two arrays abutted"): replaced by
    # pmos_oa_core_mirror + pmos_dist_oa_mirror; kept buildable until l2-slot's blocks are accepted.
    # slot: Oguey-Aebischer PMOS mirror P0 / P2 / P8 and the three distribution legs PO0..PO2
    # re-layout 2026-12-03 (owner: "rotate transistors so gates are connected by abutment", then "source contacts
    # on the outside, if connected to well tap, and wiring in the middle of the array"): rot_mirror, 19 columns,
    # two rows of 2 horizontal gate fingers, each finger one poly bar through all columns, outer sources on the
    # ring, one drain channel between the rows; was mirror_array(rows=3), then 4 fingers with channels outside
    "pmos_oa_mirror": (pmos_slot.oa_mirror_rot, dict(cell_name="pmos_oa_mirror"), ("c2", "c8")),
    # repartition 2026-12-03 (migration 717ddc1a, S16_CORE_PARTITION.md section 4): one cell per sheet, style of the
    # accepted pmos_oa_mirror v2 (rot_mirror), column gap 1.60 (drain lines at +-0.34 um in the gap). The two OA
    # arrays have the same row heights (3 channel tracks each), so they abut with their rows aligned. Owner (migration
    # 1e1e840c): "second contact row" where LU.7 < 3 %: pmos_dist_oa_mirror (2.2 %) and pmos_dist_bg_mirror (2.9 %);
    # pmos_oa_core_mirror gets the same ring so that the two OA arrays stay aligned for abutment. Task R P1 (owner,
    # 8 Dec): one gate line across the two cells: the core's E side and the distribution's W side are open (no ring
    # side, no end dummy, no gate head), placed side by side (core west, distribution east, rows at the same y) their
    # gate bars, n-wells, source buses and ring continue across the common edge. Negative
    # tests of arrays of equal devices swap a drain with the gate (two equal drains swapped are an equivalent circuit).
    # oa_core_pd: P0 (diode) / P2 / P8 on vpg_oa; 3 columns, centre P2 / P0 + partner, P8 in the side columns
    "pmos_oa_core_mirror": (functools.partial(pmos_slot.rot_mirror, [("P0", "vpg_oa", 1), ("P2", "c2", 2),
                                                                     ("P8", "c8", 8)]),
                            dict(gate="vpg_oa", ncols=3, gap=1.60, ring_rows=2, open_=("E",),
                                 cell_name="pmos_oa_core_mirror"),
                            ("c2", "c8")),
    # bias_dist_pd: OA legs PO0..2, 80/4/20 each, 15 columns x 2 rows, point-symmetric
    "pmos_dist_oa_mirror": (functools.partial(pmos_slot.rot_mirror, [("PO0", "co0", 20), ("PO1", "co1", 20),
                                                                     ("PO2", "co2", 20)]),
                            dict(gate="vpg_oa", ncols=15, gap=1.60, ring_rows=2, open_=("W",), shared=("E",),
                                 cell_name="pmos_dist_oa_mirror"),   # task R P9 (l2-slot, 8 Dec): E shared, keeps contacts
                            ("co0", "vpg_oa")),
    # bias_dist_pd: cascodes POC0..2 only (gate_stack, 3 rows on 5 common vertical gate fingers); P8C, P0C, P2C are
    # single transistors (l2-slot). Was device_row, then rot_row, then gate_stack with P8C.
    # task R P9 (l2-slot, 8 Dec): W and E ring sides shared (two rows, as the mirrors'); pins on N / S (sources co0..2
    # and the gate N, next to the OA mirror's co pins; drains S); the W side drops its contacts, the E side keeps them
    "pmos_oa_cascodes": (pmos_slot.oa_cascodes_stack, dict(cell_name="pmos_oa_cascodes", ns_pins=True, src_edge="N",
                                                           ring_rows_lr=2, shared=("W", "E")), ("d0", "d1")),
    # bias_dist_pd: BG legs PB0..2 and PBV (decision 1 a, "move the legs"), 24/4/4 each as 6 um fingers, 4 x 2
    "pmos_dist_bg_mirror": (functools.partial(pmos_slot.rot_mirror, [("PB0", "cb0", 4), ("PB1", "cb1", 4),
                                                                     ("PB2", "cb2", 4), ("PBV", "cbv", 4)]),
                            dict(w=6.0, gate="vpg_bg", ncols=4, gap=1.60, ring_rows=2, shared=("E",),
                                 cell_name="pmos_dist_bg_mirror"),   # task R P9: E shared (placed R180), keeps contacts
                            ("cb0", "vpg_bg")),
    # bias_dist_pd: the BG legs' cascodes PBC0..2 on vpcl (12/1/2, 6 um fingers), rows on 2 common gate fingers
    "pmos_dist_bg_cascodes": (functools.partial(pmos_slot.gate_stack, [
        ("PBC0", 6.0, "cb0", "d0"), ("PBC1", 6.0, "cb1", "d1"), ("PBC2", 6.0, "cb2", "d2")]),
        # task R P9: W and E shared (two-row sides), both without contacts (the partners keep theirs: the OA
        # cascodes' E side, the BG mirror's E side, which faces west at R180); sources cb0..2 S, drains and gate N
        dict(nf=2, l=1.0, gate="vpcl", ns_pins=True, src_edge="S", ring_rows_lr=2, shared=("W", "E"),
             nocontact=("E",), cell_name="pmos_dist_bg_cascodes"), ("d0", "vpcl")),
    # RETIRED (coordinator, 2026-12-03): PBCV is a single transistor of l2-slot (l2s_p_w12l1nf2); kept buildable.
    # bias_dist_pd: PBCV (12/1/2) alone, gate vpc_bg (no gate shared with PBC0..2)
    "pmos_dist_bgv_cascode": (functools.partial(pmos_slot.gate_stack, [("PBCV", 6.0, "cbv", "ivcm")]),
                              dict(nf=2, l=1.0, gate="vpc_bg", cell_name="pmos_dist_bgv_cascode"), ("ivcm", "vpc_bg")),
    # input pad (g2-input-pad DEVICES.md v1): loads LP, LN and the CMFB diode D, W 24 L 4 as 4 fingers of 6 um,
    # gate vcmfb, 2 x 3 slots, D in the middle pair, LP / LN on the diagonals
    # owner's review (9 Dec): "rotate transistors by 90 degrees, poly by abutment", no vertical vcmfb / dd / lp / ln
    # Metal2 wires, narrow end dummies, no duplicate horizontal Metal1, >= 2 vias: two gate lines (pmos_rework); the
    # task R P9 shared W side (8 Dec, not used by l2-input-pad) is dropped
    "pmos_s2d_loads": (pmos_rework.s2d_loads, dict(cell_name="pmos_s2d_loads"), ("lp", "vcmfb")),
    # input pad: cascodes LPC, DC, LNC, W 10 L 2, gate vbpc (DC drain = vcmfb, the loads' gate)
    # owner's review (9 Dec): "rotate transistors for gate abutment", >= 2 vias: one gate line (pmos_rework); the
    # task R P9 shared E side is dropped (was device_row)
    "pmos_s2d_load_cascodes": (pmos_rework.s2d_load_cascodes, dict(cell_name="pmos_s2d_load_cascodes"),
                               ("voutp", "vbpc")),
    # output pad (g2-output-pad DEVICES.md): loads PL, PR, W 24 L 4 as 4 fingers of 6 um, gate l2, cross-coupled quad
    # owner's review (9 Dec): "rotate transistors by 90 degrees, poly by abutment", >= 2 vias (was mirror_array / device_row)
    "pmos_d2s_loads": (pmos_rework.d2s_loads, dict(cell_name="pmos_d2s_loads"), ("pl", "l2")),
    # output pad: cascodes PCL (drain l2, low-voltage cascode diode of the loads), PCR (drain a), W 30 L 3, 2 x 15 um
    # owner's review (9 Dec): "rotate transistors by 90 degrees, vbpc in vertical center, cascodes mirror symmetric
    # w.r.t. vertical center line", >= 2 vias (was mirror_array / device_row)
    "pmos_d2s_load_cascodes": (pmos_rework.d2s_load_cascodes, dict(cell_name="pmos_d2s_load_cascodes"), ("l2", "a")),
    # task R P5 (owner, 8 Dec): column gap 1.0 um instead of 1.94 (fingers unchanged)
    # bias trees of the pads: BP (diode), PBN, PBNC on vbp, drawn as tails (match group T of the pad tables:
    # same 5 um horizontal fingers and orientation as the unit tails); PBNC W 8 = 4 fingers of 2 um
    "pmos_s2d_bias_tails": (functools.partial(pmos_slot.tail_row, [("BP", 5.0, "vbp"), ("PBN", 5.0, "vbn"),
                                                                   ("PBNC", 2.0, "vbnc")]),
                            dict(l=4.0, nf=4, gap=1.0, cell_name="pmos_s2d_bias_tails"), ("vbn", "vbnc")),
    "pmos_d2s_bias_tails": (functools.partial(pmos_slot.tail_row, [("BP", 5.0, "vbp"), ("PBN", 5.0, "vbn"),
                                                                   ("PBNC", 2.0, "vbnc")]),
                            dict(l=4.0, nf=4, gap=1.0, cell_name="pmos_d2s_bias_tails"), ("vbn", "vbnc")),
    # output pad, l2-output-pad's d2s_ptails2 (PABN W 40 = 4 x 10 um, PCN2 W 8 = 4 x 2 um, L 4, gate vbp), built here
    # with the task R gap (P5)
    "d2s_ptails2": (functools.partial(pmos_slot.tail_row, [("PABN", 10.0, "vabn"), ("PCN2", 2.0, "vcn2")]),
                    dict(l=4.0, nf=4, gate="vbp", src="vdd", gap=1.0, cell_name="d2s_ptails2"), ("vabn", "vcn2")),
    # RETIRED by the repartition (2026-12-03, owner decision 3 "separate cells side by side"): replaced by
    # pmos_tree_mirror (bias_tree_rb) + pmos_vcm_tail (vcm_rb); kept buildable until l2-slot's blocks are accepted.
    # slot, replica bias (g2-slot DEVICES.md v3, pad_ref_rb.spice): BP, PBNC (W 8) and the replica tail BT (W 20, the
    # pad's unit tail); TR dropped in v3
    "pmos_rb_tails": (functools.partial(pmos_slot.tail_row, [("BP", 2.0, "vbp"), ("BT", 5.0, "bt"),
                                                             ("PBNC", 2.0, "vbnc")]),
                      dict(l=4.0, nf=4, cell_name="pmos_rb_tails"), ("bt", "vbnc")),
    # repartition 2026-12-03: the two halves of pmos_rb_tails, drawn to sit side by side (same height, gate bars at
    # the same y; task R P2, owner 8 Dec: the tree's E side and the tail's W side open, so that abutted their gate bars,
    # n-wells, source buses and ring continue across the common edge). tail_row (horizontal gates, 4 fingers stacked in y, one poly bar per finger across the row, outer
    # sources on the ring), column gap 1.0. The end dummies are the sheets' dummies.
    # bias_tree_rb: BP (diode) and PBNC, W 8 L 4 as 4 x 2 um; MDPBN (W 8 L 4, D = S = vdd) = the two end dummies of
    # 4 x 1 um
    "pmos_tree_mirror": (functools.partial(pmos_slot.tail_row, [("BP", 2.0, "vbp"), ("PBNC", 2.0, "vbnc")]),
                         dict(l=4.0, nf=4, gap=1.0, w_dum=1.0, dummy_names=("MDPBN_0", "MDPBN_1"), open_=("E",),
                              cell_name="pmos_tree_mirror"), ("vbnc", "vbp")),
    # vcm_rb: BT W 20 L 4 as 4 x 5 um (the fingers of the pads' unit tails); MDT0 / MDT1 (W 10 L 4 each) = the end
    # dummies, 4 x 2.5 um
    "pmos_vcm_tail": (functools.partial(pmos_slot.tail_row, [("BT", 5.0, "bt")]),
                      dict(l=4.0, nf=4, gap=1.0, w_dum=2.5, dummy_names=("MDT0", "MDT1"), open_=("W",),
                           cell_name="pmos_vcm_tail"),
                      ("bt", "vbp")),
    # slot, replica OTA pair BA, BB (v3; the unit's input device), each in its own n-well
    # task R P7 (owner, 8 Dec): BA and BB in ONE n-well on bt (both have source = bulk = bt on the vcm_rb sheet),
    # fingers A B B A (common centroid) on one COMP; was tub_row, a well each. The ports BA_s and BB_s are one node
    # now and become one port, bt.
    "pmos_rb_tubs": (pmos_slot.pair_tub, dict(cell_name="pmos_rb_tubs"), ("BA_d", "BB_d")),
    # s16_bg, bg_core_pd (repartition 2026-12-03; the hold is lifted): core mirror PA, PB only, 24/4/4 each as 6 um
    # fingers, gate vpg_bg; rot_mirror, 2 columns x 2 rows, cross-coupled. The legs PB0..2 / PBV moved to
    # pmos_dist_bg_mirror; pmos_bg_leg_cascodes (PBC0..2) retired (-> pmos_dist_bg_cascodes); pmos_bg_startup dropped
    "pmos_bg_mirror": (functools.partial(pmos_slot.rot_mirror, [("PA", "ca", 4), ("PB", "cb", 4)]),
                       dict(w=6.0, gate="vpg_bg", ncols=2, gap=1.60, cell_name="pmos_bg_mirror"), ("ca", "vpg_bg")),
    # bg_core_pd: the bandgap start-up MS1A (vdd - ms1m), MS1B (ms1m - ks), W 0.36 L 30 each, gate en_b. Owner
    # (2026-12-04): "l2s_su_bg needs to be relaid out like l2s_su_oa": the two devices as rows under ONE 30 um gate
    # (gates connected by abutment), as l2-slot's l2s_su_oa (gate_stack, 1e83197d); was switch_row, two 30 um gates end
    # to end, 67.30 x 6.58 um. Cell name and ports (en_b, ms1m, ks, vdd) kept for l2-slot's block (l2-slot's cell).
    "l2s_su_bg": (functools.partial(pmos_slot.gate_stack, [("MS1A", 0.36, "vdd", "ms1m"), ("MS1B", 0.36, "ks", "ms1m")]),
                  dict(nf=1, l=30.0, gate="en_b", cell_name="l2s_su_bg"), ("ks", "ms1m")),
    # bg_core_pd: cascodes on vpc_bg, PBC (drain vpg_bg, closes the diode), PAC (drain g), 12/1/2 as 2 fingers of
    # 6 um, rows on common gate fingers (PBCV moved to pmos_dist_bgv_cascode)
    # owner's review (9 Dec): "vpc_bg in the (vertical) middle, layouts connected to ca/g and cb/vpg_bg mirror
    # symmetric under vertical flip", >= 2 vias: strap between the rows (pmos_rework.mid_strap_pair); was gate_stack
    "pmos_bg_cascodes": (pmos_rework.bg_cascodes, dict(cell_name="pmos_bg_cascodes"), ("g", "vpc_bg")),
    # input pad power-down (g2-input-pad s2d_pd): TPP, TNP tie the outputs to vcm while disabled, W 1 L 1
    # + BPC, the cascode bias diode of the bias tree (W 2 L 6, gate = drain = vbpc, source vdd)
    "pmos_s2d_pd_switches": (functools.partial(pmos_slot.switch_row, [
        ("TPP", 1.0, 1.0, "vcm", "voutp", "en_3v3"), ("TNP", 1.0, 1.0, "vcm", "voutn", "en_3v3"),
        ("BPC", 2.0, 6.0, "vdd", "vbpc", "vbpc")]),
        dict(shared=("E",), pad_ns=0.20, cell_name="pmos_s2d_pd_switches"), ("voutp", "en_3v3")),  # task R P9: E shared
    # output pad (g2-output-pad DEVICES.md): XIEP, XSA, XSABP (gate en_hv, sources on DVDD = vdd = vddo, W 2 / 2 / 1,
    # L 0.7 as the table) and XBPC (diode on vbpc, W 1 L 4)
    "pmos_d2s_switches": (functools.partial(pmos_slot.switch_row, [
        ("XIEP", 2.0, 0.7, "vdd", "en_b", "en_hv"), ("XSA", 2.0, 0.7, "vdd", "a", "en_hv"),
        ("XSABP", 1.0, 0.7, "vdd", "vabp", "en_hv"), ("XBPC", 1.0, 4.0, "vdd", "vbpc", "vbpc")]),
        dict(cell_name="pmos_d2s_switches"), ("en_b", "vbpc")),
    # output pad class-AB devices (match group G8: ABP ~ RP2, FPL a copy), bulk = source, own n-wells
    "pmos_d2s_classab_tubs": (functools.partial(pmos_slot.tub_row, [
        ("FPL", 8.0, 1.0, 1, False), ("ABP", 8.0, 1.0, 1, False), ("RP2", 6.5, 1.0, 1, True)]),
        dict(cell_name="pmos_d2s_classab_tubs"), ("ABP_g", "RP2_d")),
    # slot distribution: output switches PS0..2 (W 4 L 1, gate en<j>_b), OA core SVPG and BG core SPG (pull vpg to vdd)
    "pmos_slot_switches": (functools.partial(pmos_slot.switch_row, [
        ("PS0", 4.0, 1.0, "d0", "iout0", "en0_b"), ("PS1", 4.0, 1.0, "d1", "iout1", "en1_b"),
        ("PS2", 4.0, 1.0, "d2", "iout2", "en2_b"), ("SVPG", 1.0, 1.0, "vdd", "vpg", "en"),
        ("SPG", 1.0, 1.0, "vdd", "vpg_bg", "en_bg"), ("TSP", 1.0, 1.0, "vpc_bg", "vpcl", "selbg_b"),
        ("SPU", 1.0, 1.0, "vdd", "vpcl", "selbg")]),
        dict(cell_name="pmos_slot_switches"), ("iout0", "vpg")),
    # slot start-up and misc (g2-slot v3): OA core MS1A / MS1B (W 0.5 L 50, in series vdd - ms1 - ks), BG core MS1
    # (table W 0.3 L 50: drawn W 0.36 L 60, the same W/L, because a 0.3 um COMP takes no contact without a dogbone);
    # was switch_row with the replica's TGP
    # owner's review (9 Dec): "stack horizontally long transistors vertically, gate abutment where possible", >= 2 vias,
    # "move small transistor out of the array": MS1 / MS1B + MS1A stacked (pmos_rework.long_stack), TGP out (l2 places
    # it); ports iref, ni, en_b_rb dropped.
    # Owner, second pass: "series connected transistors are good, l2 needs to break off the long single transistor":
    # MS1 out too; ports en_b_bg, ks_bg dropped (now en_b ms1 ks vdd)
    "pmos_slot_misc": (pmos_rework.slot_misc, dict(cell_name="pmos_slot_misc"), ("ms1", "en_b")),
}

# Cells no longer delivered (their sheets use the cells that replaced them); still buildable by name, written to
# layout/retired/ and render/img/retired/ so that layout/ holds only the delivered set (owner's review, 9 Dec)
RETIRED = {"pmos_unit_array6", "pmos_unit_array4", "pmos_unit_array4_g53", "d2s_units4", "pmos_unit_stack6",
           "pmos_unit_stack4", "pmos_unit_stack2", "pmos_oa_mirror", "pmos_rb_tails", "pmos_dist_bgv_cascode",
           # owner (9 Dec): the common-well array is "COMPLETELY MISPLACED if it adds distance to the input transistors
           # of the DDA": one pair block per DDA (input pad 6 units, output pad 4), never split 4 + 2
           "pmos_dda_pairs2", "pmos_dda_tails2",
           # owner (9 Dec): "pmos_d2s_switches, pmos_s2d_pd_switches pmos_slot_switches need to get broken up": the l2
           # agents place their devices as single transistors (device lists in PRIMITIVES.md)
           "pmos_d2s_switches", "pmos_s2d_pd_switches", "pmos_slot_switches"}


def lay_dir(name):
    return os.path.join(OUT, "layout", "retired") if name in RETIRED else os.path.join(OUT, "layout")

VIEW_LAYERS = "--layers=21/0,22/0,30/0,33/0,34/0,35/0,36/0,34/10,36/10"


def finalize(ly, top, info, margin=0.85, pin_in=0.14, shared=(), pad_ns=0.0, nocontact=(), multivia=True, margin_we=None):
    """Flat cell; common outline convention (shared with l1-nmos-arrays): outline = PR_bndry (0/0) and Dualgate over the whole
    outline, origin at its lower-left corner. Here the outline is the n-well bounding box grown by `margin` (half of
    NW.2b_MV 1.70 um, so that any two of these cells can abut without a well-spacing violation), and at least the
    bounding box of all shapes. Pin lines (Metal2, 0.38 wide) within 1.5 um of the top or bottom edge are extended to
    `pin_in` inside that edge; pins further inside are left where they are.

    Task R (owner, 8 Dec):
    - info["outline_fix"] = {side: coordinate}: an open side of the generator (no ring side there; the gate bars and
      the n-well run to that edge, for a neighbour that continues them): the outline edge is exactly there.
    - shared = ("N", "S", "W", "E" ...), option P9: on these sides the outline runs through the middle of the n+ ring
      side, so that a neighbour on the same well potential overlaps it (one ring segment, merged n-wells). The n-well
      then reaches past the outline by half the ring width plus 0.16 um.
    - nocontact: shared N / E sides that drop their contacts as well (the S / W ones always do): for two cells whose
      facing sides are both N or both E in their own frames (one of them placed rotated, bias_dist_pd's BG mirror)."""
    import klayout.db as kdb
    # one flat cell: Magic extracts each cell on its own, and a subcell without its own Dualgate (the tubs, the
    # halves) came out as pfet_03v3 there; KLayout's deep extraction saw the parent's Dualgate
    top.flatten(True)
    dg = ly.layer(55, 0)
    top.shapes(dg).clear()
    for ci in top.called_cells():
        ly.cell(ci).shapes(dg).clear()
    nw = kdb.Region(top.begin_shapes_rec(ly.layer(21, 0)))
    # margin_we: a smaller margin on the W / E sides for cells sized to a given slot (pad free zone, 13 Dec): the
    # n-well is then margin_we inside the outline there, and the integration keeps the well spacing to neighbours
    wb = nw.bbox().to_dtype(ly.dbu).enlarged(margin if margin_we is None else margin_we, margin)
    # pad_ns: switch_row joins two pin lines of one net beyond the ring by a Metal1 bar with Via1, which then sets the
    # bounding box, so they sat on the outline itself; pad_ns keeps them that far inside the N / S edges (found 8 Dec:
    # a cell abutting pmos_s2d_pd_switches' S edge gave M2.2a at the corners)
    ob = top.dbbox().enlarged(0, pad_ns) + wb
    if "outline_min" in info:                     # room a generator reserves (tail_row: the diode jumper level)
        ob = ob + kdb.DBox(*info["outline_min"])
    ob = kdb.DBox(round(ob.left - 0.0, 3), round(ob.bottom, 3), round(ob.right, 3), round(ob.top, 3))
    edges = {"W": ob.left, "S": ob.bottom, "E": ob.right, "N": ob.top}
    edges.update(info.get("outline_fix", {}))
    dg_ext = {sd: 0.40 for sd in info.get("outline_fix", {})}     # Dualgate past the outline on open / shared sides
    if shared:                                    # P9: outline through the middle of the outermost n+ ring side
        tap = (kdb.Region(top.begin_shapes_rec(ly.layer(22, 0))) & kdb.Region(top.begin_shapes_rec(ly.layer(32, 0)))
               & nw).merged()
        tb = tap.bbox()
        for sd in shared:
            c = tb.center()
            cut = {"W": kdb.Box(tb.left, c.y - 5, c.x, c.y + 5), "E": kdb.Box(c.x, c.y - 5, tb.right, c.y + 5),
                   "S": kdb.Box(c.x - 5, tb.bottom, c.x + 5, c.y), "N": kdb.Box(c.x - 5, c.y, c.x + 5, tb.top)}[sd]
            part = (tap & kdb.Region(cut)).merged()
            outer = [p.bbox() for p in part.each()]
            if sd in "WE":
                o = min(outer, key=lambda b: b.left) if sd == "W" else max(outer, key=lambda b: b.right)
                rwid = o.width()
                edges[sd] = round((o.left + rwid / 2) * ly.dbu, 3)
                side_box = kdb.Box(o.left, tb.bottom, o.right, tb.top)
            else:
                o = min(outer, key=lambda b: b.bottom) if sd == "S" else max(outer, key=lambda b: b.top)
                rwid = o.height()
                edges[sd] = round((o.bottom + rwid / 2) * ly.dbu, 3)
                side_box = kdb.Box(tb.left, o.bottom, tb.right, o.top)
            # Dualgate past the outline: half the ring plus DV.6 (0.24) around its COMP
            dg_ext[sd] = round(rwid * ly.dbu / 2 + 0.24, 3)
            if sd in "SW" or sd in nocontact:
                # of two cells sharing a ring side, only the one with the side on its N / E keeps the contacts there
                # (their contact grids would not coincide); this cell's S / W side keeps COMP and Metal1 only
                cl = ly.layer(33, 0)
                for sh in list(top.shapes(cl).each()):
                    if side_box.contains(sh.bbox().p1) and side_box.contains(sh.bbox().p2):
                        top.shapes(cl).erase(sh)
        # the generators draw pin lines to the standard outline: on a shared side, clip Metal2 to pin_in inside the
        # new edge and move the labels / pin coordinates with it, so that nothing reaches into the neighbour
        m2l, m2t = ly.layer(36, 0), ly.layer(36, 10)
        lim = {sd: edges[sd] - pin_in if sd in "NE" else edges[sd] + pin_in for sd in shared}
        keep = kdb.DBox(lim.get("W", -1e6), lim.get("S", -1e6), lim.get("E", 1e6), lim.get("N", 1e6))
        clipped = kdb.Region(top.shapes(m2l)) & kdb.Region(keep.to_itype(ly.dbu))
        top.shapes(m2l).clear()
        top.shapes(m2l).insert(clipped)
        for sh in list(top.shapes(m2t).each()):
            t_ = sh.dtext
            nx = min(max(t_.x, keep.left + 0.06), keep.right - 0.06)
            ny = min(max(t_.y, keep.bottom + 0.06), keep.top - 0.06)
            if (nx, ny) != (t_.x, t_.y):
                sh.dtext = kdb.DText(t_.string, kdb.DTrans(nx, ny))
        for p_ in info["pins"]:
            if p_["layer"] == "m2":
                p_["x"] = round(min(max(p_["x"], keep.left + 0.06), keep.right - 0.06), 3)
                p_["y"] = round(min(max(p_["y"], keep.bottom + 0.06), keep.top - 0.06), 3)
        info["shared"] = list(shared)
    ob = kdb.DBox(edges["W"], edges["S"], edges["E"], edges["N"])
    m2 = ly.layer(36, 0)
    for p in info["pins"]:
        if p["layer"] != "m2":
            continue
        x, y = p["x"], p["y"]
        d = {"n": ob.top - y, "s": y - ob.bottom}
        side = min(d, key=d.get)
        if d[side] > 1.5:                 # an inside pin (e.g. on a line across the channel): leave it
            dw = {"w": x - ob.left, "e": ob.right - x}           # pins drawn to the W / E edge by the generator
            sw = min(dw, key=dw.get)
            if dw[sw] <= 0.5:
                p["edge"] = sw.upper()
            continue
        if side == "n":
            top.shapes(m2).insert(kdb.DBox(x - 0.19, y, x + 0.19, ob.top - pin_in))
        elif side == "s":
            top.shapes(m2).insert(kdb.DBox(x - 0.19, ob.bottom + pin_in, x + 0.19, y))
        elif side == "w":
            top.shapes(m2).insert(kdb.DBox(ob.left + pin_in, y - 0.19, x, y + 0.19))
        else:
            top.shapes(m2).insert(kdb.DBox(x, y - 0.19, ob.right - pin_in, y + 0.19))
        p["edge"] = side.upper()
    # Dualgate: the outline, except on an open side (task R): there it reaches 0.40 um past the outline so that the
    # gate bars running to the edge keep DV.8 (0.40) in the cell alone; the neighbour's Dualgate overlaps it
    top.shapes(dg).insert(kdb.DBox(ob.left - dg_ext.get("W", 0), ob.bottom - dg_ext.get("S", 0),
                                   ob.right + dg_ext.get("E", 0), ob.top + dg_ext.get("N", 0)))
    top.shapes(ly.layer(0, 0)).insert(ob)
    # owner's review (9 Dec): more than one via per connection where possible; on shared sides keep the grown pads
    # inside the outline as well (keep_in 0.30 um)
    if multivia:
        info["vias"] = add_vias(ly, top, ob)
    dx, dy = -ob.left, -ob.bottom
    top.transform(kdb.DTrans(dx, dy))
    for p in info["pins"]:
        p["x"], p["y"] = round(p["x"] + dx, 3), round(p["y"] + dy, 3)
    for key in ("channel", "detail"):
        if info.get(key):
            b = info[key]
            info[key] = [round(b[0] + dx, 3), round(b[1] + dy, 3), round(b[2] + dx, 3), round(b[3] + dy, 3)]
    info["bbox"] = [0.0, 0.0, round(ob.width(), 3), round(ob.height(), 3)]
    info["size"] = [round(ob.width(), 3), round(ob.height(), 3)]
    info["outline"] = "PR_bndry 0/0 = Dualgate box, origin lower left, n-wells >= 0.85 um inside"


def build(name):
    gen, kw, neg = PRIMITIVES[name]
    kw = dict(kw)
    shared = kw.pop("shared", ())                 # task R P9: ring sides shared with a neighbour (outline option)
    pad_ns = kw.pop("pad_ns", 0.0)
    nocontact = kw.pop("nocontact", ())
    margin_we = kw.pop("margin_we", None)
    ly, top, info, ports = gen(**kw)
    finalize(ly, top, info, shared=shared, pad_ns=pad_ns, nocontact=nocontact, margin_we=margin_we)
    if margin_we is not None:
        info["margin_we"] = margin_we
    cell = info["cell"]
    lay = lay_dir(cell)
    net = os.path.join(OUT, "netlist", "schematic")
    img = os.path.join(OUT, "render", "img", "retired") if cell in RETIRED else os.path.join(OUT, "render", "img")
    for d in (lay, net, img):
        os.makedirs(d, exist_ok=True)
    gds = os.path.join(lay, cell + ".gds")
    ly.write(gds)
    pmos_arrays.write_netlists(info, ports, os.path.join(net, cell))
    with open(os.path.join(lay, cell + ".json"), "w") as f:
        json.dump(info, f, indent=1)
    vd = os.path.join(OUT, "verification", "drc")
    vl = os.path.join(OUT, "verification", "lvs", cell)
    vn = os.path.join(OUT, "verification", "lvs", cell + "_negative")
    shutil.rmtree(os.path.join(vd, cell + ".klayout.drc"), ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, cell, vd)
    ok, log = l1_checks.lvs(gds, cell, os.path.join(net, cell + ".cdl"), vl)
    neg_ok, nlog = l1_checks.lvs_negative(gds, cell, os.path.join(net, cell + ".cdl"), vn, *neg)
    os.remove(os.path.join(vn, cell + ".gds"))           # the deliberately wrong copy is not kept
    lays = VIEW_LAYERS.split("=", 1)[1].split(",")
    render.render(gds, os.path.join(img, cell + ".png"), 1600, lays)
    if "detail" in info:                                  # close-up (for the abutted gates: the left end)
        render.render(gds, os.path.join(img, cell + "_detail.png"), 1200, lays, info["detail"])
    line = l1_checks.summary_line(cell, n, per, ok, neg_ok)
    print(line, flush=True)
    rel = lambda p: os.path.relpath(p, ROOT)  # noqa: E731
    return dict(cell=cell, size=info["size"], drc=n, drc_per=per, drc_report=rel(rep), lvs=ok, lvs_log=rel(log),
                neg=neg_ok, neg_pair=neg, neg_log=rel(nlog), line=line)


def write_outlines():
    """macros/l1_pmos_primitives/layout/OUTLINES.md: outline and pins of every cell, from the .json files."""
    lay = os.path.join(OUT, "layout")
    out = ["# Outlines and pins of the PMOS primitives (written by scripts/primitives/pmos_build.py)", "",
           "Origin at the lower-left corner of the outline (PR_bndry 0/0 = Dualgate box). Coordinates in um. A pin is a",
           "label (Metal2 36/10, Metal1 34/10) on the pad, bus or line where the net is; edge N / S / W / E when that",
           "shape ends 0.14 um inside the edge, `-` inside the cell. Owner (9 Dec): the pins are suggestions; the l2",
           "agents move them freely, also away from the edges. Retired cells: layout/retired/.", ""]
    for name in PRIMITIVES:
        f = os.path.join(lay, name + ".json")
        if not os.path.exists(f):
            continue
        d = json.load(open(f))
        w, h = d["size"]
        out += [f"## `{name}`: {w} x {h} um, {round(w * h)} um2", ""]
        if d.get("channel"):
            c = d["channel"]
            out += [f"Free resistor channel: x {c[0]} to {c[2]}, y {c[1]} to {c[3]}.", ""]
        out += ["| Pin | Layer | Edge | x | y |", "| --- | --- | --- | --- | --- |"]
        for p in d["pins"]:
            out.append(f"| `{p['name']}` | {p['layer']} | {p.get('edge', '-')} | {p['x']} | {p['y']} |")
        out.append("")
    with open(os.path.join(lay, "OUTLINES.md"), "w") as fo:
        fo.write("\n".join(out))


def main(names):
    names = names or [n for n in PRIMITIVES if n not in RETIRED]
    res = [build(n) for n in names]
    write_outlines()
    path = os.path.join(OUT, "verification", "RESULTS.md")
    old = {}
    if os.path.exists(path):
        for ln in open(path):
            if ln.startswith("| `"):
                old[ln.split("`")[1]] = ln
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    for r in res:
        old[r["cell"]] = (f"| `{r['cell']}` | {r['size'][0]} x {r['size'][1]} | "
                          f"{'clean' if r['drc'] == 0 else r['drc']} (`{r['drc_report']}`) | "
                          f"{'match' if r['lvs'] else 'MISMATCH'} (`{r['lvs_log']}`) | "
                          f"{'fails as expected' if r['neg'] else 'DID NOT FAIL'}, labels {r['neg_pair'][0]} <-> "
                          f"{r['neg_pair'][1]} (`{r['neg_log']}`) | {stamp} |\n")
    with open(path, "w") as f:
        f.write("# Check results of the PMOS primitives (written by scripts/primitives/pmos_build.py)\n\n")
        f.write("| Cell | Size um | KLayout DRC, PDK deck, level macro | KLayout LVS, check_ports, combine | "
                "Negative LVS test | Run |\n| --- | --- | --- | --- | --- | --- |\n")
        for k in sorted(old):
            f.write(old[k])
    return all(r["drc"] == 0 and r["lvs"] and r["neg"] for r in res)


def magic_all(names):
    """Secondary path on the built cells: Magic DRC and Magic + netgen LVS (FLOW.md section 4), results in
    verification/RESULTS_MAGIC.md, reports in verification/magic/<cell>/."""
    names = names or [n for n in PRIMITIVES if n not in RETIRED]
    rel = lambda p: os.path.relpath(p, ROOT)  # noqa: E731
    rows, good = [], True
    for name in names:
        gds = os.path.join(lay_dir(name), name + ".gds")
        sp = os.path.join(OUT, "netlist", "schematic", name + ".spice")
        wd = os.path.join(OUT, "verification", "magic", name)
        shutil.rmtree(wd, ignore_errors=True)
        n, ok, rpt, out = l1_checks.magic_netgen(gds, name, sp, wd)
        print(f"{name}: Magic DRC {n}; netgen {'match' if ok else 'MISMATCH'}", flush=True)
        good &= (n == 0 and ok)
        rows.append(f"| `{name}` | {n} (`{rel(rpt)}`) | {'Circuits match uniquely' if ok else 'MISMATCH'} (`{rel(out)}`) |")
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    path = os.path.join(OUT, "verification", "RESULTS_MAGIC.md")
    old = {}
    if os.path.exists(path):                       # keep the rows of cells not rerun now
        for ln in open(path):
            if ln.startswith("| `"):
                old[ln.split("`")[1]] = ln.rstrip("\n")
    for r in rows:
        old[r.split("`")[1]] = r + f" {stamp} |"
    with open(path, "w") as f:
        f.write("# Magic DRC and Magic + netgen LVS of the PMOS primitives (pmos_build.py --magic)\n\n")
        f.write("| Cell | Magic DRC count (sak-drc.sh -m) | netgen (sak-lvs.sh) | Run |\n| --- | --- | --- | --- |\n")
        for k in PRIMITIVES:
            if k in old:
                ln = old[k]
                f.write((ln if ln.count("|") >= 5 else ln + " (before 2026-12-03) |") + "\n")
    return good


if __name__ == "__main__":
    if sys.argv[1:2] == ["--magic"]:
        sys.exit(0 if magic_all(sys.argv[2:]) else 1)
    sys.exit(0 if main(sys.argv[1:]) else 1)
