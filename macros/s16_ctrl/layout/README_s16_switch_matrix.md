<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `s16_switch_matrix` layout (clean floorplan)

**One checked block:** `macros/s16_ctrl/layout/s16_switch_matrix.gds`, top cell `s16_switch_matrix`, **272.3 × 162.8 µm**.
It is 36 % of the area of the previous version: dba6c16b, 578.2 × 210.14 µm, which is the one in
`tatzelbrumm/gf180_cm_slot16` a3e981e.
- **Schematic:** `macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch` and `.sym`. These are g2-slot's, taken from
  `claude/g2-slot` 7af27bad: 17 xgates, the per-channel `bias_dist_pd`, the receivers inside `bias_dist_pd`, redrawn with
  wires. The decoder's sheet is from 5957df7b (`en_bg` = `valid`).
- **Assigned:** the owner, 13 Dec, via the coordinator: "clean up the HORRIFIC switch matrix layout and its
  s16_sm_decoder". He gave the GO for the floorplan sketch c48a9289 at about 07:00 ("isn't bullshit but looks very
  promising. Try it!").
- **Floorplan:** `docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_CLEANUP_PLAN.md`.
- **Out of scope:** placement in `slot_16`, slot wiring and PEX stay with l2-slot.

## Contents and floorplan

22 cells, bottom-up in signal-flow order:
- **Analog channel** (y 0..21): the analog trunks. **RB0 / RB1** (`cells/sm_rb_sig`, 1 × 5 µm) and **RB2 / RB3**
  (`cells/sm_rb_bias`, 1 × 2 µm) sit at its west end, turned R90: the `analog_bus` pins face west toward their block
  pins, the `bus` pins face east.
- **Xgate band** (y 23.7..36): each of the **17 `xgate`** sits under the decoder output pair (`ena_b` / `ena`) that
  drives it. Its pin column is aligned with the `ena_b` line, and `ena` comes down one track east. The partners of the
  pairs (`ld`, `lx`, `sb`, `bd`) sit one row lower, 6.3 µm east. The pull-downs **XPDV / XPDR** (`l2s_n_w1l1`) sit under
  their gate line.
- **`s16_sm_decoder`** (y 42..160, `README_s16_sm_decoder.md`): its row B outputs drop straight into the xgate band,
  and its row T outputs (select lines, en_rx*) rise straight to the top edge. Its harness pins and `en_s2d` / `en_d2s`
  continue straight to the east and west edges.

**Routing.** l2-slot's builder and router (`scripts/l2_slot/s16_core.py`, `router.py`, glue mode), imported unchanged:
Metal1 to Metal3 on a 0.70 µm grid. The driver adds:
- **Pins:** each is one grid node, with a 2.6 µm Metal3 lane in front of it, blocked between the pins.
- **Grid phase:** the decoder sits at (7.0, 42.0), multiples of 0.7, so its pins stay on the grid. The xgate rows keep
  the pin phase y = 0.6 mod 0.7.
- **Finishing step:** `m2_notch_fill` / `m3_notch_fill` (none needed in this build), then 3.0 × 1.4 µm Metal3 pads at
  `vdd3`, `vdd5` and `vss`.

The router needs 7 attempts. The pair partners' shared enable nets are the last to route.

## Pins (all Metal3, one grid node each, labelled at the edge)

The edges follow l2-slot's request (13 Dec, about 07:08). The west-edge order is my proposal (1) to l2-slot, still to
be confirmed by l2-slot: enables above the analog pins, `analog_bus` / `vbias` at the bottom next to RB0..RB3. With
this order nothing crosses.

**Top edge** (y 162.8), x in µm, straight above the decoder's row T:

vdd5 3.15, vss 6.65, irb_oa_b 12.25, irb_oa 12.95, irb_bg_b 24.85, irb_bg 25.55, irb_hb_b 37.45, irb_hb 38.15,
irb_ext_b 50.05, irb_ext 50.75, s2d_oa_b 62.65, s2d_oa 63.35, s2d_bg_b 75.25, s2d_bg 75.95, s2d_hb_b 87.85, s2d_hb 88.55,
s2d_ext_b 100.45, s2d_ext 101.15, d2s_oa_b 113.05, d2s_oa 113.75, d2s_bg_b 125.65, d2s_bg 126.35, d2s_hb_b 138.25,
d2s_hb 138.95, d2s_ext_b 150.85, d2s_ext 151.55, iref_oa_b 163.45, iref_oa 164.15, iref_bg_b 176.05, iref_bg 176.75,
en_rxe 189.35, en_rxh0 201.95, en_rxh1 214.55

**West edge** (x 0), y in µm, bottom to top:

vbias 3.85, analog_bus0 5.25, analog_bus1 6.65, analog_bus2 8.05, analog_bus3 9.45, vinp 10.85, vinn 12.25, outp 13.65,
outn 15.05, vcm 16.45, vcm_rb 17.85, vref 19.25, vref_rb 20.65, rx_ext_in 22.05, bus3 23.45, bch_d2s_b 29.75,
bch_s2d_b 31.15, en_rb 32.55, en_rb_b 33.95, en_bg 35.35, en_bg_b 36.75, en_oa 38.15, en_oa_b 39.55, en_s2d 101.15,
en_d2s 102.55

**East edge** (x 272.3), y in µm, 1.4 µm pitch:

dig_out[0] 75.95 … dig_out[11] 91.35, dig_in[0] 92.75 … dig_in[23] 124.95, enable 126.35

**Bottom edge:** vdd3 at x 43.75.

**Supplies:** each supply pin has a 3.0 × 1.4 µm Metal3 pad, and the block has no Metal4 or Metal5.

**Ports without a pin:** none. The sheet's ports are exactly the 96 pins.

`python3 macros/glue/scripts/layout_s16_switch_matrix.py pins` prints the list from the GDS.

## Checks (all pass, 13 Dec 2026)

| Check | Result |
| --- | --- |
| KLayout DRC (PDK deck) | **0** |
| KLayout LVS against the sheet's netlist (cells flattened into devices) | **match** |
| Negative LVS (`MXDEC_XG1_x1__M0` W doubled in the reference) | **fails, as it must** |
| Magic DRC | **0** |
| Magic extraction + netgen LVS | **match** |
| Latch-up (`lu_check.py --per-well`): LU.3 / LU.4 ≤ 15 µm, LU.7 > 3 % | **0 over the limit, 0 without a tap, 0 below 3 %** |
| Rebuild (a second build in another folder, `xor_gds.py`) | **XOR 0** |

**Results:**
- `macros/s16_ctrl/verification/switch_matrix_layout/RESULTS.json` and the reports beside it;
- renders in `render/`.

**References:** `macros/s16_ctrl/netlist/lvs/s16_switch_matrix.{cdl,spice}` and `s16_switch_matrix_negative.cdl`,
written from the sheet's xschem netlist by the build script.

## Rerun

```
source .designinit; export USER=root
python3 macros/glue/scripts/layout_s16_sm_decoder.py all          # the decoder first (its GDS is a sub-block here)
python3 macros/glue/scripts/layout_s16_switch_matrix.py all       # build (place, route, fill, pads) + every check
python3 macros/glue/scripts/layout_s16_switch_matrix.py check     # checks only, on the committed GDS
python3 macros/glue/scripts/layout_s16_switch_matrix.py pins      # pin list per edge
SMX_OUT=/tmp/rb python3 macros/glue/scripts/layout_s16_switch_matrix.py build \
  && python3 scripts/l2_slot/xor_gds.py macros/s16_ctrl/layout/s16_switch_matrix.gds /tmp/rb/s16_switch_matrix.gds s16_switch_matrix
```

`SMX_DEC=<path>` builds against a trial decoder GDS instead of the committed one.
