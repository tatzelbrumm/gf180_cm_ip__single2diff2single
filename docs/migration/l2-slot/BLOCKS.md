# Phase 3 blocks (session l2-slot): layout follows sheets

The owner (2026-12-03): every layout cell above the primitives has a sheet of the same name and lives in
`macros/<block>/layout/`. Blocks are built only from accepted primitives plus routing, by
`scripts/l2_slot/p3block.py` with the router of `s16_core.py` (Metal1 to Metal3, 0.70 um grid; Metal2 preferred
over Metal3 by cost, Metal2 pins reached on Metal2 where the cells' Metal2 leaves room). Rules: `PRIMITIVE_RELAYOUT.md`
section 5. LVS reference: the block's sheet netlist at claude/g2-slot 11839d6e (accepted, with the dummies).

Rerun (repository root, IIC-OSIC-TOOLS, `source .designinit`):

    python3 scripts/l2_slot/p3prims.py fetch                  # primitives at their accepted commits
    python3 scripts/l2_slot/p3block.py <checkout of claude/g2-slot 11839d6e> <block> all
    python3 scripts/l2_slot/p3report.py                       # this file

LU.7 (guideline, not coded) below 3 % appears in the large mirror wells, which have their cells' single-row rings
(owner: "double guard ring may be excessive"); reaching 3 % there needs a second contact row or tap strips inside the
arrays, not added. LU.3 / LU.4 (rules) hold in every block.

## bias_dist_pd

| item | value |
| --- | --- |
| cell | `macros/bias_dist_pd/layout/bias_dist_pd.gds`, 180.24 x 32.1 um (5786 um2) |
| LVS reference | `macros/bias_dist_pd/netlist/lvs/bias_dist_pd.spice` (sheet at 11839d6e), KLayout dialect `bias_dist_pd.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MPO0 W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `l2s_p_w12l1nf2` (b7ad4fa8), `l2s_p_w1l1` (b7ad4fa8), `l2s_p_w4l1` (b7ad4fa8), `l2s_tsn` (b7ad4fa8), `pmos_dist_bg_cascodes` (f1a75251), `pmos_dist_bg_mirror` (f1a75251), `pmos_dist_oa_mirror` (f1a75251), `pmos_oa_cascodes` (f1a75251) |
| routing metal | Metal1 29 um2, Metal2 227 um2, Metal3 53 um2 |
| renders | `macros/bias_dist_pd/layout/render/bias_dist_pd.png` (whole, block ports labelled), `bias_dist_pd_detail.png` |

One row of 25.1 um cells: OA mirror, OA cascodes, BG cascodes, BG mirror (mirrored so that its cb pins face the cascodes), then the single transistors in two abutted columns (PBCV, PS0, PS1 | PS2, TSP, SPU, TSN).

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
vpcl 4.67, d1 3.93, d2 3.28, cbv 3.25, selbg 3.24, d0 3.04, cb1 2.96, vdd 2.85, cb2 2.76, vpc_bg 2.34, co1 2.24, ivcm 1.91, cb0 1.85, iout0 1.83, co2 1.65, en1_b 1.59, en2_b 1.59, selbg_b 1.38, co0 1.26, vpg_bg 1.15, en0_b 0.75, iout1 0.71, vpg_oa 0.71, vpc_oa 0.69, iout2 0.65, vss 0.41.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (174.2, 4.4; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 2 (165.8, 4.4; 4.6 x 7.6 um) | LU.4 | 6.52 (ok) | 2.8 % (< 3 %) |
| n-well 3 (174.2, 11.8; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 4 (174.2, 16.3; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 5 (165.8, 13.8; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 6 (99.5, 4.4; 9.8 x 17.4 um) | LU.4 | 3.88 (ok) | 8.2 % (ok) |
| n-well 7 (165.8, 21.3; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 8 (3.0, 4.4; 92.8 x 22.8 um) | LU.4 | 9.80 (ok) | 2.2 % (< 3 %) |
| n-well 9 (122.2, 4.4; 39.9 x 23.4 um) | LU.4 | 9.80 (ok) | 2.9 % (< 3 %) |
| n-well 10 (113.1, 4.4; 5.2 x 23.4 um) | LU.4 | 2.01 (ok) | 14.5 % (ok) |
| substrate | LU.3 | 1.52 (ok) | 19.4 % (ok) |

## bg_core_pd

| item | value |
| --- | --- |
| cell | `macros/bg_core_pd/layout/bg_core_pd.gds`, 116.2 x 59.7 um (6937 um2) |
| LVS reference | `macros/bg_core_pd/netlist/lvs/bg_core_pd.spice` (sheet at 11839d6e), KLayout dialect `bg_core_pd.cdl` (PDK converter) |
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
| LVS reference | `macros/pad_ref_rb/bias_tree_rb/netlist/lvs/bias_tree_rb.spice` (sheet at 11839d6e), KLayout dialect `bias_tree_rb.cdl` (PDK converter) |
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
| LVS reference | `macros/pad_ref_rb/vref_s2d_rb/netlist/lvs/vref_s2d_rb.spice` (sheet at 11839d6e), KLayout dialect `vref_s2d_rb.cdl` (PDK converter) |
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
| LVS reference | `macros/pad_ref_rb/bypass_rb/netlist/lvs/bypass_rb.spice` (sheet at 11839d6e), KLayout dialect `bypass_rb.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (CCBR W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `capb_vcm` (a242703), `capb_vref` (a242703) |
| routing metal | Metal1 0 um2, Metal2 27 um2, Metal3 3 um2 |
| renders | `macros/pad_ref_rb/bypass_rb/layout/render/bypass_rb.png` (whole, block ports labelled), `bypass_rb_detail.png` |

CBR (capb_vref, 36 x 36 um gate) and CBM (capb_vcm, 24 x 24) side by side, mirrored so that their top plates face the ports on the bottom edge.

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
vref 1.1, vcm 1.09, vss 0.62.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
