<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `s16_sm_decoder` layout (clean floorplan)

**One checked block:** `macros/s16_ctrl/layout/s16_sm_decoder.gds`, top cell `s16_sm_decoder`, **262.5 × 118.0 µm**.
It is 73 % of the area of the previous 469.0 × 90.64 µm (9f3acbe4), which is the one in `tatzelbrumm/gf180_cm_slot16`
a3e981e.
- **Schematic:** `macros/s16_ctrl/schematic/xschem/s16_sm_decoder.sch` (`docs/migration/l1-logic-macros/S16_SM_DECODER.md`):
  g2-slot's hand redraw, at `claude/g2-slot` 5957df7b: `en_bg` = `valid` (owner, 13 Dec ~07:55: "bandgap on whenever
  the replica runs"); XC4 / XC5 / XC6 removed, so 133 standard cells.
- **Assigned:** the owner, 13 Dec, via the coordinator: "clean up the HORRIFIC switch matrix layout and its
  s16_sm_decoder". Floorplan: `docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_CLEANUP_PLAN.md`; the owner gave
  the GO at about 07:00.
- **Used in:** `s16_switch_matrix` (`README_s16_switch_matrix.md`), where it sits right above the xgates it drives.

## Contents and floorplan

Bottom-up, in signal-flow order:
- **Level-shifter row B:** 20 slices at a 12.6 µm pitch, one per `s16_ls5`: `hv_inv_1` at the bottom,
  `level_shift_5v` R180, `std_inv_2` on top. Their 5 V outputs leave the bottom edge, each straight above the xgate
  it drives. The west end holds the five enable slices: en_oa, en_bg, en_rb, bch_s2d, bch_d2s.
- **Logic:** the 3.3 V logic, 133 standard cells (30 `std_inv_2`, 43 `std_nand2_2`, 46 `std_nor2_2`, 12 `std_mux4_2`,
  2 tie cells) in 4 abutted rows, with 7 µm channels. The rows are filled by an up / down score, and each row is sorted
  by an x target. Both come from a relaxation over the cell's connections, anchored at the slice inputs it drives, the
  east harness pins and the west en_s2d / en_d2s pins. A mux never ends a row (LU.3 / LU.4).
- **Level-shifter row T:** 17 slices, vertically mirrored (`std_inv_2` MX at the bottom, `level_shift_5v` MY,
  `hv_inv_1` MX on top). Their 5 V outputs, the 14 select pairs and en_rxe / en_rxh0 / en_rxh1, leave the top edge
  straight above their pins.

Both slice rows face their 3.3 V side toward the logic, so every gate → level-shifter connection is a short vertical
hop.

**Routing.** l2-slot's builder and router, imported unchanged: Metal1 to Metal3 on a 0.70 µm grid. Every edge pin is one
grid node with a 2.6 µm Metal3 lane in front of it (`edge_keepout`). `m2_notch_fill` fills 17 same-shape Metal2
notches. The router completes in 2 attempts.

## Pins (all Metal3, labelled at the edge; x or y in µm from the lower left corner)

**Top edge (31):** irb_oa_b 5.25, irb_oa 5.95, irb_bg_b 17.85, irb_bg 18.55, irb_hb_b 30.45, irb_hb 31.15, irb_ext_b 43.05, irb_ext 43.75, s2d_oa_b 55.65, s2d_oa 56.35, s2d_bg_b 68.25, s2d_bg 68.95, s2d_hb_b 80.85, s2d_hb 81.55, s2d_ext_b 93.45, s2d_ext 94.15, d2s_oa_b 106.05, d2s_oa 106.75, d2s_bg_b 118.65, d2s_bg 119.35, d2s_hb_b 131.25, d2s_hb 131.95, d2s_ext_b 143.85, d2s_ext 144.55, iref_oa_b 156.45, iref_oa 157.15, iref_bg_b 169.05, iref_bg 169.75, en_rxe 182.35, en_rxh0 194.95, en_rxh1 207.55

**Bottom edge (39):** en_oa_b 5.25, en_oa 5.95, vdd5 11.55, en_bg_b 17.85, en_bg 18.55, vss 24.15, en_rb_b 30.45, en_rb 31.15, vdd3 36.75, bch_s2d_b 43.05, bch_d2s_b 55.65, ld_b 68.25, ld 68.95, lx_b 80.85, lx 81.55, sb_b 93.45, sb 94.15, bd_b 106.05, bd 106.75, vcm_rep_b 118.65, vcm_rep 119.35, vcm_hb_b 131.25, vcm_hb 131.95, vcm_ext_b 143.85, vcm_ext 144.55, vcm_off 157.15, vref_rep_b 169.05, vref_rep 169.75, vref_hb_b 181.65, vref_hb 182.35, vref_ext_b 194.25, vref_ext 194.95, vref_off 207.55, mon_vcm_b 219.45, mon_vcm 220.15, mon_vref_b 232.05, mon_vref 232.75, ext_in_b 244.65, ext_in 245.35

**East edge (37):** dig_out[0] 33.95, dig_out[1] 35.35, dig_out[2] 36.75, dig_out[3] 38.15, dig_out[4] 39.55, dig_out[5] 40.95, dig_out[6] 42.35, dig_out[7] 43.75, dig_out[8] 45.15, dig_out[9] 46.55, dig_out[10] 47.95, dig_out[11] 49.35, dig_in[0] 50.75, dig_in[1] 52.15, dig_in[2] 53.55, dig_in[3] 54.95, dig_in[4] 56.35, dig_in[5] 57.75, dig_in[6] 59.15, dig_in[7] 60.55, dig_in[8] 61.95, dig_in[9] 63.35, dig_in[10] 64.75, dig_in[11] 66.15, dig_in[12] 67.55, dig_in[13] 68.95, dig_in[14] 70.35, dig_in[15] 71.75, dig_in[16] 73.15, dig_in[17] 74.55, dig_in[18] 75.95, dig_in[19] 77.35, dig_in[20] 78.75, dig_in[21] 80.15, dig_in[22] 81.55, dig_in[23] 82.95, enable 84.35

**West edge (2):** en_s2d 59.15, en_d2s 60.55

The supplies are on the bottom edge, in the gaps of the west enable slices: vdd5 11.55, vss 24.15, vdd3 36.75.

## Checks (all pass, 13 Dec 2026)

| Check | Result |
| --- | --- |
| KLayout DRC (PDK deck) | **0** |
| KLayout LVS against the sheet's netlist (glue cells flattened) | **match** |
| Negative LVS (`MXC3_x1__M0` W doubled in the reference) | **fails, as it must** |
| Magic DRC | **0** |
| Magic extraction + netgen LVS | **match** |
| Latch-up (`lu_check.py --per-well`): LU.3 / LU.4 ≤ 15 µm, LU.7 > 3 % | **0 over the limit, 0 without a tap, 0 below 3 %** |
| Rebuild (a second build in another folder, `xor_gds.py`) | **XOR 0** |

**Results:**
- `macros/s16_ctrl/verification/sm_decoder_layout/RESULTS.json`, with the full latch-up table;
- the reports beside it;
- renders: `render/s16_sm_decoder.png`, `render/s16_sm_decoder_detail.png`.

**References:** `macros/s16_ctrl/netlist/lvs/s16_sm_decoder.{cdl,spice}` and `s16_sm_decoder_negative.cdl`.

## Rerun

```
source .designinit; export USER=root
python3 macros/glue/scripts/layout_s16_sm_decoder.py all       # build (place, route, fill) + every check above
python3 macros/glue/scripts/layout_s16_sm_decoder.py check     # checks only, on the committed GDS
python3 macros/glue/scripts/layout_s16_sm_decoder.py pins      # pin list per edge
SMD_OUT=/tmp/rb python3 macros/glue/scripts/layout_s16_sm_decoder.py build \
  && python3 scripts/l2_slot/xor_gds.py macros/s16_ctrl/layout/s16_sm_decoder.gds /tmp/rb/s16_sm_decoder.gds s16_sm_decoder
```
