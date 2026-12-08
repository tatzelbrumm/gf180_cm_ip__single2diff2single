<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# s16_core: retired (note only; nothing deleted)

`s16_core` was the phase 1 / 2 assembly of the slot circuits under the `papst_text` art box (455.25 x 37.35 um, 1 to 2
Dec 2026). Phase 3 (2 Dec) replaced it with per-sheet blocks: `oa_core_pd`, `bg_core_pd`, `bias_dist_pd`,
`pad_ref_rb` and `s16_ctrl`, built by `scripts/l2_slot/p3block.py` and placed by `scripts/l2_slot/p3slot.py` /
`p3slotroute.py`.

- The delivered `slot_16.gds` (`tatzelbrumm/gf180_cm_slot16` 914eea3) contains no `s16_core` cell, and none of the
  cells only it used. One example is `nmirror_rb_slot`, which l1-nmos-arrays retired; `bias_tree_rb` uses
  `nmirror_tree_rb`, and SF is `l2s_n_w2l6nf2`.
- `layout/klayout/s16_core.gds`, `s16_core_route.json` and the netlist stay as the record of phase 1 / 2. Do not place
  them.
- `scripts/l2_slot/s16_core.py` stays in use as a library: it holds the grid router's glue mode, which the phase 3
  and task R builds call (`B.build`, `B.place`, `KEEPOUT`, `FIXED_M3`). Its `place(...)` calls at module level
  describe the retired cell only.

Coordinator, 8 Dec 2026: "mark s16_core as retired in step 3 the way slot16_top was: a note only, delete nothing."
