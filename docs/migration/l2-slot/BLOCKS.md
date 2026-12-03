# Phase 3 blocks (session l2-slot): layout follows sheets

The owner (2026-12-03): every layout cell above the primitives has a sheet of the same name and lives in
`macros/<block>/layout/`. Blocks are built only from accepted primitives plus routing, by
`scripts/l2_slot/p3block.py` with the router of `s16_core.py` (Metal1 to Metal3, 0.70 um grid; Metal2 preferred
over Metal3 by cost, Metal2 pins reached on Metal2 where the cells' Metal2 leaves room). Rules: `PRIMITIVE_RELAYOUT.md`
section 5. LVS reference: the block's sheet netlist at claude/g2-slot fd5d2c48 (accepted; the NMOS dummies as the accepted cells draw them).

Rerun (repository root, IIC-OSIC-TOOLS, `source .designinit`):

    python3 scripts/l2_slot/p3prims.py fetch                  # primitives at their accepted commits
    python3 scripts/l2_slot/p3block.py <checkout of claude/g2-slot fd5d2c48> <block> all
    python3 scripts/l2_slot/p3report.py                       # this file

LU.3 / LU.4 (rules) and LU.7 (guideline, >= 3 % tap contact per gate area) hold in every well of every block. The
large mirror wells reach LU.7 with a second contact row in their rings (owner: "Second contact row"; l1-pmos-arrays
fddad169, l2s_p_w12l1nf2 797633ce). Wells without gates (the PNP wells of bg_core_pd) show "-" for LU.7.

Width patch (2026-12-03, `s16_core.WIDTH_FIX`, set by `p3block.py`): a via pad overlapping a wire end at one
corner leaves an S-step whose concave corners are closer than the Metal width rule (Euclidean, as the deck measures);
the router now puts a square of the minimum width on each such pair. Found in s16_mode (M2.1 x 2); a no-op for the
blocks built before (all nine rebuild with an empty flat XOR against their committed GDS).

Orientation (fixed 2026-12-03): `s16_core.ORIENT` passed KLayout fixpoint codes as a rotation, so "MX" placed a cell
R0 and "MY" placed it R180. Blocks built before the fix are labelled with the orientation they got (bias_dist_pd's
BG mirror R180, bypass_rb's capacitors R0) and rebuild bit for bit; pad_ref_rb is the first block with a true MX.

## bias_dist_pd

| item | value |
| --- | --- |
| cell | `macros/bias_dist_pd/layout/bias_dist_pd.gds`, 182.24 x 33.08 um (6028 um2) |
| LVS reference | `macros/bias_dist_pd/netlist/lvs/bias_dist_pd.spice` (sheet at fd5d2c48), KLayout dialect `bias_dist_pd.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MPO0 W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `l2s_p_w12l1nf2` (797633ce), `l2s_p_w1l1` (b7ad4fa8), `l2s_p_w4l1` (b7ad4fa8), `l2s_tsn` (b7ad4fa8), `pmos_dist_bg_cascodes` (f1a75251), `pmos_dist_bg_mirror` (fddad169), `pmos_dist_oa_mirror` (fddad169), `pmos_oa_cascodes` (f1a75251) |
| routing metal | Metal1 29 um2, Metal2 245 um2, Metal3 50 um2 |
| renders | `macros/bias_dist_pd/layout/render/bias_dist_pd.png` (whole, block ports labelled), `bias_dist_pd_detail.png` |

One row of 26 um cells: OA mirror, OA cascodes, BG cascodes, BG mirror (rotated by 180 degrees so that its cb pins face the cascodes), then the single transistors in two abutted columns (PBCV, PS0, PS1 | PS2, TSP, SPU, TSN).

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
vpcl 3.66, selbg 3.57, cbv 3.5, vpc_bg 3.21, cb1 2.93, cb2 2.93, co1 2.92, vdd 2.82, d2 2.43, en2_b 2.22, ivcm 2.2, co2 2.08, selbg_b 1.84, cb0 1.81, d1 1.77, co0 1.73, d0 1.36, en1_b 0.96, vpc_oa 0.94, iout2 0.86, vpg_bg 0.77, en0_b 0.75, iout0 0.72, iout1 0.63, vpg_oa 0.63, vss 0.41.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (176.2, 4.4; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 2 (167.8, 4.4; 4.6 x 8.1 um) | LU.4 | 6.52 (ok) | 5.6 % (ok) |
| n-well 3 (176.2, 11.8; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 4 (176.2, 16.3; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 5 (167.8, 14.3; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 6 (100.5, 4.4; 9.8 x 17.4 um) | LU.4 | 3.88 (ok) | 8.2 % (ok) |
| n-well 7 (167.8, 21.8; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 8 (114.1, 4.4; 5.2 x 23.4 um) | LU.4 | 2.01 (ok) | 14.5 % (ok) |
| n-well 9 (3.0, 4.4; 93.8 x 23.8 um) | LU.4 | 9.80 (ok) | 4.5 % (ok) |
| n-well 10 (123.2, 4.4; 40.9 x 24.4 um) | LU.4 | 9.80 (ok) | 5.8 % (ok) |
| substrate | LU.3 | 1.52 (ok) | 19.4 % (ok) |

## bg_core_pd

| item | value |
| --- | --- |
| cell | `macros/bg_core_pd/layout/bg_core_pd.gds`, 116.2 x 59.7 um (6937 um2) |
| LVS reference | `macros/bg_core_pd/netlist/lvs/bg_core_pd.spice` (sheet at fd5d2c48), KLayout dialect `bg_core_pd.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MPB W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `bg_npair_slot` (89ed17e7), `bg_res` (a242703), `l2s_n_w0p5l2` (b7ad4fa8), `l2s_n_w10l1` (b7ad4fa8), `l2s_n_w1l1` (b7ad4fa8), `l2s_p_w1l1` (b7ad4fa8), `l2s_su_bg` (b7ad4fa8), `pmos_bg_cascodes` (f1a75251), `pmos_bg_mirror` (f1a75251), `pnp8` (a242703) |
| routing metal | Metal1 5 um2, Metal2 251 um2, Metal3 41 um2 |
| renders | `macros/bg_core_pd/layout/render/bg_core_pd.png` (whole, block ports labelled), `bg_core_pd_detail.png` |

Bottom row bg_res (its vpg / eb pins on the bottom edge, the others facing up); second row pnp8, bg_npair_slot, pmos_bg_mirror, pmos_bg_cascodes and a column MS2 / SKS / MS3 / SPG; l2s_su_bg in a third row. Nets cross bg_res on Metal2 (the resistor uses Metal1 only).

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
vpg 7.43, vss 5.36, g 5.35, ea 4.04, eb 3.4, vpc 2.81, ks 2.76, cb 2.05, ca 1.98, vdd 1.78, e2 1.69, en 1.32, en_b 1.12, ms1m 0.18.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (4.9, 26.5; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 2 (13.6, 26.5; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 3 (22.3, 26.5; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 4 (100.3, 24.5; 5.2 x 16.5 um) | LU.4 | 2.01 (ok) | 16.1 % (ok) |
| n-well 5 (4.9, 35.2; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 6 (13.6, 35.2; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 7 (22.3, 35.2; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 8 (73.3, 24.5; 23.3 x 22.1 um) | LU.4 | 9.80 (ok) | 3.8 % (ok) |
| n-well 9 (109.4, 44.1; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 10 (4.9, 43.9; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 11 (13.6, 43.9; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 12 (22.3, 43.9; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 13 (34.9, 50.5; 65.6 x 3.6 um) | LU.4 | 1.28 (ok) | 60.1 % (ok) |
| substrate | LU.3 | 6.05 (ok) | 24.2 % (ok) |

## bias_tree_rb

| item | value |
| --- | --- |
| cell | `macros/pad_ref_rb/bias_tree_rb/layout/bias_tree_rb.gds`, 40.3 x 29.52 um (1190 um2) |
| LVS reference | `macros/pad_ref_rb/bias_tree_rb/netlist/lvs/bias_tree_rb.spice` (sheet at fd5d2c48), KLayout dialect `bias_tree_rb.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MTGN W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `l2s_n_w1l1` (b7ad4fa8), `l2s_n_w1l15` (b7ad4fa8), `l2s_tgp` (b7ad4fa8), `nmirror_tree_rb` (6a567e6a), `pmos_tree_mirror` (f1a75251) |
| routing metal | Metal1 5 um2, Metal2 74 um2, Metal3 24 um2 |
| renders | `macros/pad_ref_rb/bias_tree_rb/layout/render/bias_tree_rb.png` (whole, block ports labelled), `bias_tree_rb_detail.png` |

PMOS mirror (pmos_tree_mirror) on the left; right column nmirror_tree_rb, BNC above it, then TGN, TDN, TGP abutted in a row on top.

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
ni 5.07, vss 3.99, vbp 3.76, iref 2.7, vbnc 2.42, en 2.29, vdd 2.27, en_b 1.59.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (25.8, 21.4; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 2 (3.0, 4.9; 12.0 x 20.3 um) | LU.4 | 4.99 (ok) | 6.2 % (ok) |
| substrate | LU.3 | 1.97 (ok) | 8.2 % (ok) |

## vref_s2d_rb

| item | value |
| --- | --- |
| cell | `macros/pad_ref_rb/vref_s2d_rb/layout/vref_s2d_rb.gds`, 49.16 x 18.92 um (930 um2) |
| LVS reference | `macros/pad_ref_rb/vref_s2d_rb/netlist/lvs/vref_s2d_rb.spice` (sheet at fd5d2c48), KLayout dialect `vref_s2d_rb.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MF W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `l2s_n_w1l1` (b7ad4fa8), `l2s_n_w2l6nf2` (75230c7b), `nfold_rb_slot` (89ed17e7) |
| routing metal | Metal1 0 um2, Metal2 24 um2, Metal3 19 um2 |
| renders | `macros/pad_ref_rb/vref_s2d_rb/layout/render/vref_s2d_rb.png` (whole, block ports labelled), `vref_s2d_rb_detail.png` |

F (nfold_rb_slot, no end dummies: DFLD removed by the owner) in a row; SF (l2s_n_w2l6nf2) and SPD (l2s_n_w1l1) above it. At slot level SF sits next to NI (decision 3).

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
vref 4.66, en_b 4.2, vss 3.62, vdd 3.32, vbnc 2.31, ni 0.69.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| substrate | LU.3 | 1.97 (ok) | 12.4 % (ok) |

## bypass_rb

| item | value |
| --- | --- |
| cell | `macros/pad_ref_rb/bypass_rb/layout/bypass_rb.gds`, 79.18 x 46.27 um (3664 um2) |
| LVS reference | `macros/pad_ref_rb/bypass_rb/netlist/lvs/bypass_rb.spice` (sheet at fd5d2c48), KLayout dialect `bypass_rb.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (CCBR W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `capb_vcm` (a242703), `capb_vref` (a242703) |
| routing metal | Metal1 0 um2, Metal2 27 um2, Metal3 3 um2 |
| renders | `macros/pad_ref_rb/bypass_rb/layout/render/bypass_rb.png` (whole, block ports labelled), `bypass_rb_detail.png` |

CBR (capb_vref, 36 x 36 um gate) and CBM (capb_vcm, 24 x 24) side by side, as drawn (R0). The MX asked for at build time was a no-op (orientation bug in s16_core.ORIENT, fixed on 2026-12-03); the router reaches the top plates around the cells. The corrected script rebuilds the committed GDS bit for bit.

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
vref 1.1, vcm 1.09, vss 0.62.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |

## vcm_rb

| item | value |
| --- | --- |
| cell | `macros/pad_ref_rb/vcm_rb/layout/vcm_rb.gds`, 80.98 x 44.92 um (3638 um2) |
| LVS reference | `macros/pad_ref_rb/vcm_rb/netlist/lvs/vcm_rb.spice` (sheet at fd5d2c48), KLayout dialect `vcm_rb.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MBT W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `capb_cb` (a242703), `l2s_n_w1l1` (b7ad4fa8), `l2s_rvcm` (b7ad4fa8), `nmirror_bd_slot` (89ed17e7), `pmos_rb_tubs` (f1a75251), `pmos_vcm_tail` (f1a75251) |
| routing metal | Metal1 1 um2, Metal2 94 um2, Metal3 13 um2 |
| renders | `macros/pad_ref_rb/vcm_rb/layout/render/vcm_rb.png` (whole, block ports labelled), `vcm_rb_detail.png` |

Bottom row RVCM (l2s_rvcm with its four end stripes), BD / BM / MDM (nmirror_bd_slot), SPD; second row the tail (pmos_vcm_tail), the pair (pmos_rb_tubs, n-well on bt) and CB (capb_cb, 12 x 12).

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
vcm 2.32, vss 2.3, bd 2.06, bt 1.76, vdd 1.51, ivcm 1.25, en_b 1.14, vbp 0.71.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (21.8, 19.8; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 2 (28.7, 19.8; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 4 (3.0, 20.3; 15.0 x 20.3 um) | LU.4 | 6.99 (ok) | 4.1 % (ok) |
| substrate | LU.3 | 2.88 (ok) | 27.1 % (ok) |

## oa_core_pd

| item | value |
| --- | --- |
| cell | `macros/oa_core_pd/layout/oa_core_pd.gds`, 66.74 x 59.96 um (4002 um2) |
| LVS reference | `macros/oa_core_pd/netlist/lvs/oa_core_pd.spice` (sheet at fd5d2c48), KLayout dialect `oa_core_pd.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MP0 W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `l2s_n_w0p5l2` (b7ad4fa8), `l2s_n_w10l1` (b7ad4fa8), `l2s_n_w1l1` (b7ad4fa8), `l2s_p_w1l1` (b7ad4fa8), `l2s_p_w2l1` (b7ad4fa8), `l2s_p_w8l1nf2` (b7ad4fa8), `l2s_su_oa` (b7ad4fa8), `oa_npair_slot` (89ed17e7), `oa_triode_slot` (89ed17e7), `pmos_oa_core_mirror` (fddad169) |
| routing metal | Metal1 6 um2, Metal2 163 um2, Metal3 34 um2 |
| renders | `macros/oa_core_pd/layout/render/oa_core_pd.png` (whole, block ports labelled), `oa_core_pd_detail.png` |

Bottom row the NMOS pair (oa_npair_slot) with the start-up (l2s_su_oa) above it; upper row the PMOS mirror, a column of PMOS single transistors (P8C, P2C, P0C, SVPG), two columns of NMOS ones (MC10 / MS2; SKS / MS3) and the triode pair. Ports on the top edge.

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
vpc 6.27, ks 4.53, vss 3.84, vpg 3.34, vbr 3.02, c2 2.36, vdd 2.23, c8 1.85, vnc 1.6, en_b 1.46, d10 1.33, vres 1.04, en 0.65, ms1 0.19.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (3.0, 22.6; 52.7 x 5.5 um) | LU.4 | 0.84 (ok) | 21.9 % (ok) |
| n-well 2 (32.6, 31.9; 4.6 x 5.6 um) | LU.4 | 4.52 (ok) | 4.2 % (ok) |
| n-well 3 (32.6, 39.3; 3.1 x 3.6 um) | LU.4 | 2.52 (ok) | 9.7 % (ok) |
| n-well 4 (32.6, 44.8; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 5 (32.6, 49.3; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 6 (3.0, 31.9; 25.9 x 23.8 um) | LU.4 | 9.80 (ok) | 8.1 % (ok) |
| substrate | LU.3 | 10.52 (ok) | 5.2 % (ok) |

## pad_ref_rb

| item | value |
| --- | --- |
| cell | `macros/pad_ref_rb/layout/pad_ref_rb.gds`, 136.44 x 98.79 um (13479 um2) |
| LVS reference | `macros/pad_ref_rb/netlist/lvs/pad_ref_rb.spice` (sheet at fd5d2c48), KLayout dialect `pad_ref_rb.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MTGN W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| sub-blocks / primitives | `bias_tree_rb` (block, own section), `bypass_rb` (block, own section), `vcm_rb` (block, own section), `vref_s2d_rb` (block, own section) |
| routing metal | Metal1 18 um2, Metal2 212 um2, Metal3 23 um2 |
| renders | `macros/pad_ref_rb/layout/render/pad_ref_rb.png` (whole, block ports labelled), `pad_ref_rb_detail.png` |

Parent of the four sub-blocks, 2 x 2 around one 5.6 um channel: bias_tree_rb and vcm_rb on top (ports facing down), vref_s2d_rb (under bias_tree_rb: ni / vbnc short) and bypass_rb (under vcm_rb: vcm short) mirrored (MX) below, ports facing up. The block's ports leave on the left edge. Sub-blocks are the committed, checked GDS of each; the three copies of l2s_n_w1l1 (one per sub-block) are merged into one cell after routing (identical geometry).

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
vbnc 3.32, vcm 2.6, vdd 2.58, vss 2.57, ni 2.4, en_b 2.16, vref 2.05, en 1.91, vbp 1.44, ivcm 1.27, iref 0.78.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 3 (27.9, 74.2; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 4 (5.0, 57.8; 12.0 x 20.3 um) | LU.4 | 4.99 (ok) | 6.2 % (ok) |
| n-well 5 (75.1, 72.6; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 6 (82.1, 72.6; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 8 (56.3, 73.2; 15.0 x 20.3 um) | LU.4 | 6.99 (ok) | 4.1 % (ok) |
| substrate | LU.3 | 2.88 (ok) | 25.9 % (ok) |

## s16_ls5

| item | value |
| --- | --- |
| cell | `macros/s16_ctrl/s16_ls5/layout/s16_ls5.gds`, 27.13 x 23.3 um (632 um2) |
| LVS reference | `macros/s16_ctrl/s16_ls5/netlist/lvs/s16_ls5.spice` (sheet at fd5d2c48), KLayout dialect `s16_ls5.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MXI_x1__M0 W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `hv_inv_1` (2475ada6), `level_shift_5v` (2475ada6), `std_inv_2` (2475ada6) |
| routing metal | Metal1 0 um2, Metal2 39 um2, Metal3 12 um2 |
| renders | `macros/s16_ctrl/s16_ls5/layout/render/s16_ls5.png` (whole, block ports labelled), `s16_ls5_detail.png` |

Input inverter (std_inv_2, vdd3), level_shift_5v, output inverter (hv_inv_1, vdd5), as in the flat s16_ctrl before. No keeper room (owner's open decision; compactness first). Moved to macros/s16_ctrl/s16_ls5/ on 2026-12-03 (s16_mode and s16_ctrl have their own directories); re-checked against fd5d2c48.

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
in 3.54, out_b 2.43, in_b 2.08, vdd5 1.35, vss 1.22, out 0.46, vdd3 0.46.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (1.7, 11.3; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 2 (21.9, 10.4; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 3 (9.6, 11.6; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| substrate | LU.3 | 3.12 (ok) | 22.6 % (ok) |

## s16_mode

| item | value |
| --- | --- |
| cell | `macros/s16_ctrl/s16_mode/layout/s16_mode.gds`, 29.4 x 20.58 um (605 um2) |
| LVS reference | `macros/s16_ctrl/s16_mode/netlist/lvs/s16_mode.spice` (sheet at fd5d2c48), KLayout dialect `s16_mode.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MXI3_x1__M0 W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `std_inv_2` (2475ada6), `std_nand2_2` (2475ada6), `std_nor2_2` (2475ada6) |
| routing metal | Metal1 3 um2, Metal2 159 um2, Metal3 55 um2 |
| renders | `macros/s16_ctrl/s16_mode/layout/render/s16_mode.png` (whole, block ports labelled), `s16_mode_detail.png` |

The decoder's 22 standard cells in four abutted rows, alternately mirrored (MX) so that neighbouring rows share a rail; cells abut within a row. One supply pin per rail is routed, the others are joined by abutment. Bottom row the output gates (next to the ports), top row the input decoding; routing on Metal2 / Metal3 over the cells. The cells' common tap subcell is merged into one.

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
t1 4.33, t3 3.98, x_b 3.4, d2 3.01, s 2.91, m 2.86, t2 2.64, b_b 2.4, f_b 2.28, d6 2.26, d4 2.1, s_b 1.88, en_b 1.77, vdd3 1.74, d5 1.7, valid 1.45, bs 1.41, d1 1.38, d3 1.37, d3_b 1.12, m_b 1.02, bd 0.96, sb 0.94, vss 0.89, lx 0.88, enable 0.85, en 0.84, rc 0.84, x 0.72, d0 0.46, ld 0.39, oa 0.22.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (1.7, 5.3; 26.1 x 4.3 um) | LU.4 | 4.14 (ok) | 10.9 % (ok) |
| n-well 2 (1.7, 13.1; 26.1 x 4.3 um) | LU.4 | 4.14 (ok) | 11.5 % (ok) |
| substrate | LU.3 | 4.06 (ok) | 10.3 % (ok) |

## s16_ctrl

| item | value |
| --- | --- |
| cell | `macros/s16_ctrl/layout/s16_ctrl.gds`, 157.5 x 62.1 um (9781 um2) |
| LVS reference | `macros/s16_ctrl/netlist/lvs/s16_ctrl.spice` (sheet at fd5d2c48), KLayout dialect `s16_ctrl.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MXI3_x1__M0 W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| sub-blocks / primitives | `hv_inv_1` (2475ada6), `s16_ls5` (block, own section), `s16_mode` (block, own section), `xgate` (2475ada6) |
| routing metal | Metal1 115 um2, Metal2 964 um2, Metal3 174 um2 |
| renders | `macros/s16_ctrl/layout/render/s16_ctrl.png` (whole, block ports labelled), `s16_ctrl_detail.png` |

Parent of s16_mode and the eight s16_ls5, plus the switch matrix (ten xgate) and the en_3v3 drivers (two hv_inv_1); two rows around one 14 um channel. Top row: XLLD, XLLX, XLSB, XLBD and s16_mode (east end); bottom row: the xgate cluster (west end, four columns at most three high, grouped by shared nets; XH1 / XH2 under the short columns), then XLRC, XLE, XLO, XLS mirrored. Every sub-block on the 0.7 um grid (off-grid placement left s16_ls5's adjacent out / out_b / vdd5 stubs unreachable). bg5 = en5, bg5_b = en5_b (the sheet's 0 V joins). Ports: pad nets on the west edge, the rest on the east edge (slot floorplan, SLOT_PLAN.md). No keeper room (owner's open decision). Routed on the eighth attempt.

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
vss 29.22, vdd5 23.73, vdd3 8.77, outn 8.74, outp 8.13, vinp 7.12, lx5 5.91, bd5_b 5.52, bd5 3.7, vinn 3.69, rc5 3.58, bus1 3.55, en5 2.99, sb5_b 2.91, ld5_b 2.88, vcm_pad 2.87, oa 2.83, rc5_b 2.67, bus0 2.61, lx5_b 2.5, en_3v3 2.33, oa5_b 2.33, en 1.99, vcm_rb 1.98, bs 1.9, ld5 1.81, sb5 1.79, en5_b 1.78, rc 1.78, vref_rb 1.72, bs5_b 1.7, en_3v3_b 1.59, d0 1.53, d5 1.49, enable 1.49, bs5 1.36, oa5 1.36, d4 1.28, vref_pad 1.26, d2 1.15, d6 1.15, ld 1.1, lx 0.94, sb 0.94, bd 0.9, d3 0.85, d1 0.69.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (22.0, 3.9; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 2 (31.9, 3.9; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 3 (1.8, 6.8; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 4 (11.7, 6.8; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 5 (49.5, 4.3; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 6 (78.9, 4.3; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 7 (108.3, 4.3; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 8 (137.7, 4.3; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 9 (41.6, 10.0; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 10 (71.0, 10.0; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 11 (100.4, 10.0; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 12 (129.8, 10.0; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 13 (61.8, 9.2; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 14 (91.2, 9.2; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 15 (120.6, 9.2; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 16 (150.0, 9.2; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 17 (1.8, 12.8; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 18 (11.7, 12.8; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 19 (21.6, 12.8; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 20 (31.6, 12.8; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 21 (1.8, 18.8; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 22 (11.7, 18.8; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 23 (21.6, 18.8; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 24 (31.6, 18.8; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 25 (127.7, 43.1; 26.1 x 4.3 um) | LU.4 | 4.14 (ok) | 10.9 % (ok) |
| n-well 26 (3.8, 49.1; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 27 (33.2, 49.1; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 28 (62.6, 49.1; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 29 (92.0, 49.1; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 30 (24.0, 48.2; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 31 (53.4, 48.2; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 32 (82.8, 48.2; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 33 (112.2, 48.2; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 34 (127.7, 50.9; 26.1 x 4.3 um) | LU.4 | 4.14 (ok) | 11.5 % (ok) |
| n-well 35 (11.7, 49.4; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 36 (41.1, 49.4; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 37 (70.5, 49.4; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 38 (99.9, 49.4; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| substrate | LU.3 | 4.06 (ok) | 26.3 % (ok) |
