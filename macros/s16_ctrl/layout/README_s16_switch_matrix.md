<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `s16_switch_matrix` layout

**One checked block:** `macros/s16_ctrl/layout/s16_switch_matrix.gds`, top cell `s16_switch_matrix`, **578.2 × 210.14 µm**.
- **Schematic:** `macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch` and `.sym`, taken by path from g2-slot's
  `claude/g2-slot` 169c15ca: rev 2 with the per-channel `bias_dist_pd`. Rechecked against g2-slot's later versions at
  7af27bad: the receivers moved into `bias_dist_pd`, and the sheets were redrawn with wires. Ports, instances and
  nets are unchanged, and every check below passes again. Owner, 13 Dec, via the coordinator: "17 gates
  with the new bias_dist_pd". The 14 bias-selection xgates are gone; the 28 one-hot bias select lines and `bus3` are
  ports. Modes: `docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md`.
- **Assigned:** the coordinator, 13 Dec ("go for the new block. cut corners with the layout. you have space on the slot"),
  confirmed by the owner in this session. "Do away with the art" applies to this digital control block.
- **Out of scope:** placement in `slot_16`, slot wiring and PEX stay with l2-slot. The three receivers `s16_bias_rx` and
  `bias_dist_pd` are not part of this block; l2-slot places them above it (slot y 245).

## Contents and floorplan

22 cells, all checked blocks or glue cells, unchanged:
- **`s16_sm_decoder`** (decoder + 37 level shifters, pattern 0xBAD; `README_s16_sm_decoder.md`) at the top, x 39.2, y 89.5;
- **17 `xgate`** in two rows (y 60.8 and 39.8). Each xgate sits under the decoder output pair (`ena` / `ena_b`) that
  drives it. The second xgate of a pair (`ld`, `lx`, `sb`, `bd`) goes one row down and 6.3 µm east, so the two pin columns
  don't overlap;
- **the pull-downs XPDV / XPDR** as `l2s_n_w1l1` (l2-slot's `nfet_06v0` 1 µm / 1 µm), in the upper row under their gate pins;
- **RB0 / RB1** (1 × 5 µm, 5 kΩ) and **RB2 / RB3** (1 × 2 µm, 2 kΩ) as two `ppolyf_u_1k_6p0` cells of l1-passives'
  `bg_res` generator (`cells/sm_rb_sig`, `cells/sm_rb_bias`), R270, in the east channel next to the `analog_bus` pins.

Channels: 39.2 µm on the west (west pins, analog trunks), 70 µm on the east (digital fan-in, resistors), 39.8 µm below the
xgates, 23.8 µm between the xgates and the decoder, 30 µm above the decoder. The decoder's 3.3 V pins turn east in the
band above it.

**Routing.** l2-slot's builder and router (`scripts/l2_slot/s16_core.py`, `router.py`, glue mode), imported unchanged:
Metal1 to Metal3 on a 0.70 µm grid. The routing needs four additions in the driver:
- **Grid phase.** The decoder sits on a multiple of 0.7 µm. Its pins are 0.7 µm apart, so an off-grid decoder leaves the
  middle one of three adjacent pins without access.
- **Pin lanes.** Each pin is one grid node with a 2.6 µm Metal3 lane in front of it, blocked between the pins (rows on
  the east / west edges, columns on the top edge). The router prefers vertical Metal3, so without the lanes the first nets
  run along the edge and cut every later pin off.
- **Empty targets.** A net whose port window has no free node is reported as failed. Without this, the router crashes.
- **Finishing step.** `m2_notch_fill` and `m3_notch_fill` fill gaps narrower than 0.28 µm that lie inside one
  connected shape of one net, where a pin-access jog folds back on its own wire (none in this build; one in the 31-xgate
  build). A fill is drawn only inside one shape; LVS confirms it joins nothing. Then 3.0 × 1.4 µm Metal3 pads are added
  at `vdd3`, `vdd5` and `vss`.

## Pins (all Metal3, one grid node each, labelled at the edge)

96 pins. Edges agreed with l2-slot, 13 Dec. The west and east pins keep the positions sent at ~04:31; the slots of
removed or moved pins stay empty.

**Top edge** (y = 210.14), x in µm, 1.4 µm pitch. These lie under `bias_dist_pd` (block x 8..198) and the receivers
(x 218..356):

irb_oa 8.05, irb_oa_b 9.45, irb_bg 10.85, irb_bg_b 12.25, irb_hb 13.65, irb_hb_b 15.05, irb_ext 16.45, irb_ext_b 17.85,
s2d_oa 19.25, s2d_oa_b 20.65, s2d_bg 22.05, s2d_bg_b 23.45, s2d_hb 24.85, s2d_hb_b 26.25, s2d_ext 27.65, s2d_ext_b 29.05,
d2s_oa 30.45, d2s_oa_b 31.85, d2s_bg 33.25, d2s_bg_b 34.65, d2s_hb 36.05, d2s_hb_b 37.45, d2s_ext 38.85, d2s_ext_b 40.25,
iref_oa 41.65, iref_oa_b 43.05, iref_bg 44.45, iref_bg_b 45.85, en_rb_b 47.25, bch_s2d_b 48.65, bch_d2s_b 50.05,
**vdd5 100.45**, bus3 196.35, **vss 206.15**, en_rxe 218.75, en_rxh0 220.15, en_rxh1 221.55, rx_ext_in 222.95

**West edge** (x = 0), y in µm:

vinp 10.15, vinn 11.55, en_s2d 29.75, en_d2s 31.15, en_oa 32.55, en_oa_b 33.95, en_bg 35.35, en_bg_b 36.75, en_rb 38.15,
outp 43.75, outn 45.15, vcm 46.55, vref 47.95, vcm_rb 49.35, vref_rb 50.75

**East edge** (x = 578.2), y in µm, 1.4 µm pitch:

dig_out[0] 99.75 … dig_out[11] 115.15, dig_in[0] 116.55 … dig_in[23] 148.75, enable 150.15, vbias 155.75,
analog_bus3 159.95, analog_bus2 161.35, analog_bus1 162.75, analog_bus0 164.15

**Supplies:** `vdd3` on the bottom edge at x 60.55; `vdd5` at x 100.45 and `vss` at x 206.15 on the top edge. Each has a
3.0 × 1.4 µm Metal3 pad. l2-slot drops Via3 onto the pads; this block has no Metal4.

**Ports without a pin:** `ibias0`, `ibias1`, `vpg_h0`, `vpg_h1`, `vpg_e`, `vpc_h0`, `vpc_h1`, `vpc_e`. They are sheet ports
that only the receivers touch, and the receivers are not drawn here. The LVS references leave them out. The receiver
nets that do touch this block, `en_rxe`, `en_rxh0`, `en_rxh1` (5 V enables) and `rx_ext_in` (XEXT), are top-edge pins.

`python3 macros/glue/scripts/layout_s16_switch_matrix.py pins` prints the list from the GDS.

## Checks (all pass, 13 Dec 2026)

| Check | Result |
| --- | --- |
| KLayout DRC (PDK deck) | **0** |
| KLayout LVS against the sheet's netlist (cells flattened into devices; netgen counts 1228 devices) | **match** |
| Negative LVS (`MXDEC_XG1_x1__M0` W doubled in the reference) | **fails, as it must** |
| Magic DRC | **0** |
| Magic extraction + netgen LVS | **match** |
| Latch-up (`lu_check.py --per-well`): LU.3 / LU.4 ≤ 15 µm, LU.7 > 3 % | **0 over the limit, 0 without a tap, 0 below 3 %** |
| Rebuild (a second build in another folder, `xor_gds.py`) | **XOR 0** |

A pin no device touches would fail netgen: Magic extracts no pin for it. Hence the ports without a pin above.

**Results:**
- `macros/s16_ctrl/verification/switch_matrix_layout/RESULTS.json`, with the full latch-up table;
- the reports beside it;
- renders in `render/`.

**References:** `macros/s16_ctrl/netlist/lvs/s16_switch_matrix.{cdl,spice}` and `s16_switch_matrix_negative.cdl`.
The build script writes them from the sheet's xschem netlist, with the receivers left out. The KLayout reference has the
decoder, xgate, pull-down and resistor cells flattened into devices.

## Rerun

```
source .designinit; export USER=root
python3 macros/glue/scripts/layout_s16_switch_matrix.py all       # build (place, route, fill, pads) + every check, ~10 min
python3 macros/glue/scripts/layout_s16_switch_matrix.py check     # checks only, on the committed GDS
python3 macros/glue/scripts/layout_s16_switch_matrix.py pins      # pin list per edge
SMX_OUT=/tmp/rb python3 macros/glue/scripts/layout_s16_switch_matrix.py build \
  && python3 scripts/l2_slot/xor_gds.py macros/s16_ctrl/layout/s16_switch_matrix.gds /tmp/rb/s16_switch_matrix.gds s16_switch_matrix
```

`SMX_GEOM="WC,EC,CH0,ROWP,CH1,TOP_M,E_OFF"` and `SMX_LANE` override the floorplan for sweeps. The committed block uses
the defaults `39.2,70,39.8,21,23.8,30,10` and `2.6`. The router reaches a complete result in its third attempt.
