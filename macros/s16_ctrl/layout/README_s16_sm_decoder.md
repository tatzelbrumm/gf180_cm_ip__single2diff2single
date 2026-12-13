<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `s16_sm_decoder` layout

**One checked block:** `macros/s16_ctrl/layout/s16_sm_decoder.gds`, top cell `s16_sm_decoder`, **469.0 × 90.64 µm**.
- **Schematic:** `macros/s16_ctrl/schematic/xschem/s16_sm_decoder.sch` (`docs/migration/l1-logic-macros/S16_SM_DECODER.md`).
  Since 13 Dec this is g2-slot's hand redraw of it, with wires, at `claude/g2-slot` 7af27bad: same instances and nets.
  Every check below passes against it.
- **Assigned:** the owner, 13 Dec, through the coordinator, confirmed in this session: "l1-logic-macros lays out decoder and
  level shifters". Time to a finished layout came before compactness (owner, 13 Dec).
- **Out of scope:** placement in `slot_16`, slot wiring and PEX stay with l2-slot.

## Contents and floorplan

**Bottom: the level-shifter row.** 37 slices at a 12.6 µm pitch, one per `s16_ls5` of the sheet:
- `hv_inv_1` (vdd5) at the bottom;
- `level_shift_5v` in R180 above it (its vdd5 n-well facing down, as in R. T. Edwards' arrays), 1.8 µm above the
  inverter's well;
- `std_inv_2` (vdd3) 1.05 µm above the shifter's NMOS half.

The wells keep their rule distances, so no join shapes are needed. The slices are ordered by the x position of the
gate that drives their input.

**Top: the 3.3 V logic.** 136 standard cells (30 `std_inv_2`, 44 `std_nand2_2`, 48 `std_nor2_2`, 12 `std_mux4_2`,
`std_tieh_4`, `std_tiel_4`) in 4 rows of 34 cells:
- cells abut within a row, so the rails join; one VDD / VSS pin per row is routed;
- rows are 7.0 µm apart;
- a 14 µm channel separates them from the level-shifter row.

**Muxes.** The 12 `std_mux4_2` are spread over the rows and never end a row. A mux carries its only tap at its west
end, so the next cell's tap ties down its east end (LU.3 / LU.4).

**Cells.** Only the glue cells of this branch, unchanged.

**Routing.** l2-slot's builder and router (`scripts/l2_slot/s16_core.py`, `router.py`, glue mode), imported
unchanged: Metal1 to Metal3 on a 0.70 µm grid, with the cells' metal as obstacles.

**Finishing step.** `m2_notch_fill` fills 8 Metal2 notches narrower than 0.28 µm. They sit where a pin access meets
its own wire corner to corner, at the slice inverters' A pins. A fill is drawn only inside one connected Metal2
shape; LVS confirms it joins nothing.

## Pins (all Metal3, on the block edges; x from the west edge in µm)

**Top edge, 3.3 V side** (41 pins):

enable 2.45, vss 3.15, vdd3 5.95, dig_in[20] 8.05, dig_in[5] 19.25, dig_in[17] 26.25, dig_in[12] 35.35, dig_in[15] 36.05, dig_out[0] 37.45, dig_out[3] 41.65, dig_out[1] 45.85, dig_out[2] 46.55, dig_in[1] 47.25, dig_in[3] 48.65, dig_in[2] 50.75, en_s2d 51.45, en_d2s 53.55, dig_in[18] 56.35, dig_in[0] 61.95, dig_in[19] 89.25, dig_out[7] 94.85, dig_out[6] 96.25, dig_out[4] 99.75, dig_in[6] 100.45, dig_in[7] 101.85, dig_out[5] 103.25, dig_in[21] 103.95, dig_in[8] 108.85, dig_in[13] 117.25, dig_in[14] 123.55, dig_in[23] 138.95, dig_in[22] 141.75, dig_out[11] 145.25, dig_in[11] 151.55, dig_out[10] 153.65, dig_out[8] 154.35, dig_in[10] 155.05, dig_out[9] 157.15, dig_in[16] 173.95, dig_in[4] 195.65, dig_in[9] 204.05

**Bottom edge, 5 V side** (68 pins), each output below its own slice:

s2d_bg_b 1.75, s2d_bg 3.15, vref_ext 17.15, vref_ext_b 17.85, en_rb_b 26.95, en_rb 28.35, s2d_hb_b 39.55, s2d_hb 40.95, s2d_ext_b 52.15, s2d_ext 53.55, iref_oa_b 64.75, iref_oa 66.15, vref_rep 80.15, vref_rep_b 80.85, iref_bg_b 89.95, iref_bg 91.35, ld_b 102.55, ld 103.95, vdd5 115.15, lx 116.55, lx_b 117.95, en_oa_b 127.75, en_oa 129.15, d2s_oa_b 140.35, d2s_oa 141.75, d2s_bg_b 152.95, d2s_bg 154.35, bch_s2d_b 166.95, mon_vcm_b 178.15, mon_vcm 179.55, d2s_hb_b 190.75, d2s_hb 192.15, en_bg_b 203.35, en_bg 204.75, mon_vref_b 215.95, mon_vref 217.35, d2s_ext_b 228.55, d2s_ext 230.65, bd_b 241.15, bd 243.25, sb_b 253.75, sb 255.85, vcm_rep_b 266.35, vcm_rep 268.45, irb_oa_b 278.95, irb_oa 281.05, vcm_hb_b 291.55, vcm_hb 293.65, irb_bg_b 304.15, irb_bg 306.25, vcm_ext_b 316.75, vcm_ext 318.85, en_rxh1 331.45, irb_hb_b 341.95, irb_hb 344.05, vcm_off 356.65, irb_ext_b 367.15, irb_ext 369.25, bch_d2s_b 379.75, en_rxe 394.45, ext_in_b 404.95, ext_in 407.05, en_rxh0 419.65, vref_hb_b 430.15, vref_hb 432.95, vref_off 445.55, s2d_oa_b 455.35, s2d_oa 457.45

Supplies: `vdd3` and `vss` on the top edge, `vdd5` on the bottom edge. The 109 labels are exactly the sheet's ports.

## Checks (all pass, 13 Dec 2026)

| Check | Result |
| --- | --- |
| KLayout DRC (PDK deck) | **0** |
| KLayout LVS against the sheet's netlist (glue cells flattened) | **match** |
| Negative LVS (`MXG1_x1__M0` W doubled in the reference) | **fails, as it must** |
| Magic DRC | **0** |
| Magic extraction + netgen LVS | **match** |
| Latch-up (`lu_check.py --per-well`): LU.3 / LU.4 ≤ 15 µm, LU.7 > 3 % | **0 over the limit, 0 without a tap, 0 below 3 %** |
| Rebuild (a second build in another folder, `xor_gds.py`) | **XOR 0**; the bytes differ only by the GDS timestamps |

**Results:**
- `macros/s16_ctrl/verification/sm_decoder_layout/RESULTS.json`, with the full latch-up table;
- the reports beside it;
- renders: `render/s16_sm_decoder.png`, `render/s16_sm_decoder_detail.png`.

**References:** `macros/s16_ctrl/netlist/lvs/s16_sm_decoder.{cdl,spice}` and `s16_sm_decoder_negative.cdl`, written
from the sheet's xschem netlist by the build script.

## Rerun

```
source .designinit; export USER=root
python3 macros/glue/scripts/layout_s16_sm_decoder.py all       # build (place, route, fill) + every check above, ~5 min
python3 macros/glue/scripts/layout_s16_sm_decoder.py check     # checks only, on the committed GDS
python3 macros/glue/scripts/layout_s16_sm_decoder.py pins      # pin list per edge
SMD_OUT=/tmp/rb python3 macros/glue/scripts/layout_s16_sm_decoder.py build \
  && python3 scripts/l2_slot/xor_gds.py macros/s16_ctrl/layout/s16_sm_decoder.gds /tmp/rb/s16_sm_decoder.gds s16_sm_decoder
```

The checks use l2-slot's check library: `scripts/l2_slot/p3block.py` → `.cache/src_pmos_abut/.../l1_checks.py`,
plus `lu_check.py`.
