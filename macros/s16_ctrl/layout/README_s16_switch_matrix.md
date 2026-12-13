<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `s16_switch_matrix` layout

**One checked block:** `macros/s16_ctrl/layout/s16_switch_matrix.gds`, top cell `s16_switch_matrix`, **578.2 × 210.14 µm**.
- **Schematic:** `macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch` (rev 2; modes in
  `docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md`, sheet notes in
  `docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_SHEET.md`).
- **Assigned:** the coordinator, 13 Dec ("go for the new block. cut corners with the layout. you have space on the slot"),
  confirmed by the owner in this session. "Do away with the art" applies to this digital control block.
- **Out of scope:** placement in `slot_16`, slot wiring and PEX stay with l2-slot. The three receivers `s16_bias_rx` (g2-slot)
  are not part of this block.

## Contents and floorplan

36 cells, all checked blocks or glue cells, unchanged:
- **`s16_sm_decoder`** (decoder + 37 level shifters, pattern 0xBAD; `README_s16_sm_decoder.md`) at the top, x 39.2, y 89.5;
- **31 `xgate`** in two rows (y 60.8 and 39.8). Each xgate sits under the decoder output pair (`ena` / `ena_b`) that
  drives it. The second xgate of a pair (`ld`, `lx`, `sb`, `bd`) goes one row down and 6.3 µm east, so the two pin columns
  don't overlap;
- **the pull-downs XPDV / XPDR** as `l2s_n_w1l1` (l2-slot's `nfet_06v0` 1 µm / 1 µm), in the upper row under their gate pins;
- **RB0 / RB1** (1 × 5 µm, 5 kΩ) and **RB2 / RB3** (1 × 2 µm, 2 kΩ) as two `ppolyf_u_1k_6p0` cells of l1-passives'
  `bg_res` generator (`cells/sm_rb_sig`, `cells/sm_rb_bias`), R270, in the east channel next to the `analog_bus` pins.

Channels: 39.2 µm on the west (west pins, analog trunks), 70 µm on the east (digital fan-in, resistors), 39.8 µm below the
xgates, 23.8 µm between the xgates and the decoder, 30 µm above the decoder. The decoder's 3.3 V pins turn east in the
band above it.

**Routing.** l2-slot's builder and router (`scripts/l2_slot/s16_core.py`, `router.py`, glue mode), imported unchanged:
Metal1 to Metal3 on a 0.70 µm grid. The routing needed four additions in the driver:
- **Grid phase.** The decoder sits on a multiple of 0.7 µm. Its pins are 0.7 µm apart, so an off-grid decoder leaves the
  middle one of three adjacent pins without access.
- **Pin lanes.** Each east / west pin is one grid node with a 2.6 µm Metal3 lane in front of it, blocked between the pins.
  The router prefers vertical Metal3, so without the lanes the first nets run along the edge and cut every later pin off.
- **Empty targets.** A net whose port window has no free node is reported as failed. Without this, the router crashes.
- **Finishing step.** `m2_notch_fill` and `m3_notch_fill` fill gaps narrower than 0.28 µm that lie inside one
  connected shape of one net: one Metal3 notch, where a pin-access jog folds back on its own wire. A fill is drawn only
  inside one shape; LVS confirms it joins nothing. Then 3.0 × 1.4 µm Metal3 pads are added at `vdd3`, `vdd5` and `vss`.

## Pins (all Metal3, one grid node each, labelled at the edge)

**West edge** (x = 0), y in µm, 1.4 µm pitch:

vinp 10.15, vinn 11.55, i_oa 12.95, i_bg 14.35, s2d_iref 15.75, d2s_iref 17.15, irb 18.55, i_ext 19.95, i_hb0 21.35,
i_hb1 22.75, rx_ext_in 24.15, en_rxe 25.55, en_rxh0 26.95, en_rxh1 28.35, en_s2d 29.75, en_d2s 31.15, en_oa 32.55,
en_oa_b 33.95, en_bg 35.35, en_bg_b 36.75, en_rb 38.15, en_rb_b 39.55, bch_s2d_b 40.95, bch_d2s_b 42.35, outp 43.75,
outn 45.15, vcm 46.55, vref 47.95, vcm_rb 49.35, vref_rb 50.75

**East edge** (x = 578.2), y in µm, 1.4 µm pitch:

dig_out[0] 99.75 … dig_out[11] 115.15, dig_in[0] 116.55 … dig_in[23] 148.75, enable 150.15, vbias 155.75,
analog_bus3 159.95, analog_bus2 161.35, analog_bus1 162.75, analog_bus0 164.15

**Supplies:** `vdd3` on the bottom edge at x 60.55; `vdd5` at x 100.45 and `vss` at x 206.15 on the top edge. Each has a
3.0 × 1.4 µm Metal3 pad.

**Ports without a pin.** `ibias0` and `ibias1` have no pin: no device of this block touches them, because they feed only the
receivers. Their east slots (y 157.15, 158.55) are empty, and the LVS references leave them out.

**Receiver nets.** The receivers' nets are west pins: `en_rxe`, `en_rxh0`, `en_rxh1` (5 V enables, outputs), plus
`rx_ext_in`, `i_ext`, `i_hb0` and `i_hb1`.

`python3 macros/glue/scripts/layout_s16_switch_matrix.py pins` prints the list from the GDS.

## Checks (all pass, 13 Dec 2026)

| Check | Result |
| --- | --- |
| KLayout DRC (PDK deck) | **0** |
| KLayout LVS against the sheet's netlist (cells flattened into devices; 1256 devices) | **match** |
| Negative LVS (`MXDEC_XG1_x1__M0` W doubled in the reference) | **fails, as it must** |
| Magic DRC | **0** |
| Magic extraction + netgen LVS | **match** |
| Latch-up (`lu_check.py --per-well`): LU.3 / LU.4 ≤ 15 µm, LU.7 > 3 % | **0 over the limit, 0 without a tap, 0 below 3 %** |
| Rebuild (a second build in another folder, `xor_gds.py`) | **XOR 0** |

An earlier build failed netgen for one reason only: `ibias0` / `ibias1` had no devices, so Magic extracted no pins for
them. They now get no pin (see Pins).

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
