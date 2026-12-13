<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `s16_switch_matrix` clean-up: block floorplan (proposal)

**Render:** `render/s16_switch_matrix_cleanup_plan.png`, drawn to scale by `render/plan_s16_switch_matrix_cleanup.py`.
- **Asked for by:** the owner, 13 Dec, via the coordinator: "clean up the HORRIFIC switch matrix layout and its
  s16_sm_decoder".
- **Scope:** this block and its sub-blocks only. Owner: "You just worry about s16_switch_matrix and its submacros.
  Global slot layout is for l2-slot."
- **Status:** drawn and checked on 13 Dec: `macros/s16_ctrl/layout/README_s16_switch_matrix.md` (272.3 × 162.8 µm) and
  `README_s16_sm_decoder.md` (262.5 × 118 µm). As drawn, the decoder holds 20 slices in row B and 17 in row T: en_rb and
  bch_* moved to row B, because l2-slot wants them on the west edge.

**Size:** about 263 × 149 µm, 32 % of today's 578.2 × 210.14 µm (dba6c16b).
**Netlist:** unchanged: g2-slot's sheet, the same 17 xgates and the same 0xBAD decoder.

## Rows, bottom-up, in signal-flow order

| Row | Contents | Height (µm) |
| --- | --- | --- |
| analog channel | 14 trunks (vinp, vinn, outp, outn, bus0..3, vcm, vcm_rb, vref, vref_rb, vbias, rx_ext_in); RB0..RB3 at its east end | 16 |
| xgate rows | 17 xgates, each under the level shifter that drives it; pair partners (ld, lx, sb, bd) one row down; XPDV / XPDR | 13 |
| level-shifter row B | 17 slices, 5 V outputs **down** to the xgates: en_oa, en_bg, ld, lx, sb, bd, vcm_rep / hb / ext / off, vref_rep / hb / ext / off, mon_vcm, mon_vref, ext_in | 31 |
| logic | 136 standard cells (0xBAD) in 4 abutted rows, routing channels between them; each gate that drives a level shifter sits above or below its slice | 37 + 2 × 7 channels |
| level-shifter row T | 20 slices, 5 V outputs **up**: en_rb, the 14 select pairs (irb, s2d, d2s, iref), bch_s2d, bch_d2s, en_rxe, en_rxh0, en_rxh1 | 31 |

**What gets cleaner:**
- **Select lines.** The 34 top outputs rise straight from their slices to the top edge, with no jog. Slice pitch 12.6 µm;
  the order matches whatever bottom-port order `bias_dist_pd` gets.
- **Enable lines.** They drop straight to the xgates directly below.
- **Level-shifter inputs.** The logic sits between the two level-shifter rows, so every input is a short vertical hop.
- **The decoder** (row T + logic + row B) stays a sub-block, checked on its own.
- **Drawing.** Placement and the straight local wiring (select lines, enable drops, supply rails) are drawn by the
  script, not maze-routed. Only the gate-to-gate wiring inside the logic rows is routed, in the channels between them.

**Pin edges:** the drawing follows the signal flow:
- top: select lines;
- east: harness (`dig_in`, `enable`, `dig_out`) at the logic, and `analog_bus`, `vbias` at the resistors;
- west: analog pins and the enables.

Which edges they end up on in the slot is l2-slot's choice. Moving a group to another edge changes only the end of its
wiring.

**Checks after drawing:** KLayout DRC / LVS / negative, Magic DRC, netgen, latch-up, rebuild XOR, as for dba6c16b.
