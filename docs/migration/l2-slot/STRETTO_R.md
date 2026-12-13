<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Stretto of the reference blocks (task R, l2-slot, 8 Dec 2026)

Owner, 8 Dec 18:20 UTC (via the coordinator): "hold off on the global placement. when you're done with pad layout, do
stretto on the references to compactify layouts. no aspect ratio constraints, just 'compact'."

Blocks: `bg_core_pd`; `oa_core_pd` + `bias_dist_pd` (P1 joint); `pad_ref_rb` with `bias_tree_rb`, `vcm_rb`,
`vref_s2d_rb`, `bypass_rb` (P2 joint). Built with the confirmed step-1 cells (migration 163a80d9) and the
back-annotated sheets (ff9ae96d). Flow: `python3 scripts/l2_slot/p3block.py <repo> <block> build|check`; the block
definitions are in `scripts/l2_slot/p3block.py`.

## Area

| Block | Delivered (914eea3) | Step 3 (fed6a5fe) | Stretto | vs delivered |
| --- | --- | --- | --- | --- |
| `bg_core_pd` | 116.2 x 59.7 = 6937 | 113.6 x 58.55 = 6651 | **112.2 x 49.23 = 5524** | -20.4 % |
| `oa_core_pd` | 66.74 x 59.96 = 4002 | 61.6 x 59.96 = 3694 | **61.6 x 56.46 = 3478** | -13.1 % |
| `bias_dist_pd` | 182.24 x 33.08 = 6029 | 175.28 x 33.08 = 5798 | **162.34 x 31.3 = 5081** | -15.7 % |
| `pad_ref_rb` | 136.44 x 98.79 = 13479 | 248.08 x 55.32 = 13724 (one row) | **126.06 x 93.98 = 11847** | -12.1 % |
| (in it) `bias_tree_rb` | 40.3 x 29.52 = 1190 | 36.44 x 29.52 = 1076 | **36.44 x 26.02 = 948** | -20.3 % |
| (in it) `vcm_rb` | 80.98 x 44.92 = 3638 | 79.98 x 44.92 = 3593 | **71.66 x 42.82 = 3069** | -15.6 % |
| (in it) `vref_s2d_rb` | 49.16 x 18.92 = 930 | 48.08 x 18.92 = 910 | **46.68 x 18.92 = 883** | -5.0 % |
| (in it) `bypass_rb` | 79.18 x 46.27 = 3664 | 75.18 x 43.56 = 3275 | **73.78 x 42.16 = 3111** | -15.1 % |
| **top-level reference blocks** (`bg` + `oa` + `bias_dist` + `pad_ref_rb`) | 30446 | 29867 | **25930** | **-14.8 %** |

## What changed (stretto, on top of the l1 cells)

| Block | Change | Saves |
| --- | --- | --- |
| `bg_core_pd` | `l2s_su_bg` (the owner's relaid cell, 34.42 x 6.92) moves into the second row, above `bg_npair_slot` (28.28 x 17.32; `pnp8`, 26.04, sets the row height). The mirror, cascodes and singles move 6.14 um right, which the row has room for. The third row goes; top margin 2.1; bottom (port) margin 3.5 -> 2.1; side margins 2.1 -> 1.4. | 9.32 um of height, 1.4 um of width |
| `oa_core_pd` | Bottom margin 3.5 -> 1.4; top (port) margin 3.5 -> 2.1. With bias_dist_pd's row at 2.3, the P1 joint puts bias_dist_pd at oa y + 26.6, on the 0.7 grid. | 2.1 um of height |
| `bias_dist_pd` | P9 (l1-pmos-arrays 1bdf9f4d, on my request): `pmos_dist_oa_mirror` \| `pmos_oa_cascodes` \| `pmos_dist_bg_cascodes` \| `pmos_dist_bg_mirror` (R180) abutted with shared ring sides, one n-well (LU.7 4.6 %, LU.4 9.80 um). The cascodes' pins move to their N / S edges (sources north, drains south). Metal1 keep-outs where a shared ring side stands above a shorter neighbour. Row 157.90 -> 144.96 um. Row (port side) 3.7 -> 2.3, so the P1 joint puts it at oa y + 26.6, on the 0.7 grid; top margin 2.8. | 12.94 um of width |
| `vcm_rb` | BD / BM / MDM (`nmirror_bd_slot`) and SPD move up into the second row's free width (SPD above BD), so the first row holds RVCM only; top margin 3.5 -> 1.4. | 8.32 um of width, 2.1 um of height |
| `bias_tree_rb` | Top margin 3.5 -> 1.4; bottom (port) margin 3.5 -> 2.1. | 3.5 um of height |
| `pad_ref_rb` | 2 x 2 around one channel again. Bottom row: `bias_tree_rb` and `vcm_rb`, both mirrored (MX, ports up), abutted for the P2 joint (the pair mirrored as a whole; both mirror rows sit 1.4 above their blocks' bottoms, so the two blocks share one y). Top row: `vref_s2d_rb` over `bias_tree_rb`, `bypass_rb` over `vcm_rb`. Ports on the west edge of the channel; channel 8.4 -> 7.0 um (10 tracks); `vref_s2d_rb` and `bypass_rb` with 1.4 um side margins, `bypass_rb` 2.1 below. | 1877 um2 against the row |

From the l1 cells (already in step 3): P1 (one gate line `pmos_oa_core_mirror` | `pmos_dist_oa_mirror` across
`oa_core_pd` | `bias_dist_pd`), P2 (`pmos_tree_mirror` | `pmos_vcm_tail` across `bias_tree_rb` | `vcm_rb`), P7
(`pmos_rb_tubs` one n-well), narrow NMOS end dummies, `nfold_rb_slot` one island, passives with a bottom tap strip,
`pnp8` without its outer ring.

## Checks (every block above)

- KLayout DRC 0, KLayout LVS match, negative test fails as expected, Magic DRC 0, netgen match. Results:
  `macros/<block>/verification/layout/RESULTS.json`; renders `macros/<block>/layout/render/<block>.png`.
- LU (`lu_check.py --per-well`): LU.3 / LU.4 0 over the limit, 0 without a tap.
  - LU.7 is above 3 % in every well of every block, with one exception: `vcm_rb` checked alone has n-well 3
    (`pmos_vcm_tail`, its west ring side open for the P2 joint) at 2.78 %.
  - In `pad_ref_rb`, where the joint closes that well with `pmos_tree_mirror`, no well is below 3 %.

## Not a reference block: `s16_ctrl` (owner's 8 Dec 17:20 list: logic-macros P1 and P2)

| | Delivered | Now |
| --- | --- | --- |
| `s16_ctrl` | 157.5 x 62.1 = 9781 | **121.8 x 56.58 = 6891 (-29.5 %)** |

- l1-logic-macros' repacked `s16_ls5` (18.9 x 17.0), eight of them abutted at an 18.9 um pitch.
- P2 (mine): the ten xgates stacked mirrored (R0 / MX / R0 per column), abutted at their bounding boxes (pitch 4.90
  instead of 5.98), so the bottom row shrinks from 21.0 to 19.6.
  - The seams get n-well, Dualgate, Nplus and Pplus fill: `seam_fill()` in `p3block.py`, run after routing. It closes
    each column's shapes on those layers: 6 seam fills per layer.
  - Without the implant fill, KLayout DRC showed NP.2 / PP.2 at every seam.
- Checks: KLayout DRC 0, KLayout LVS match, negative test fails, Magic DRC 0, netgen match, LU ok, PNG.

## Open

- P9 is in (`bias_dist_pd`). The four P9 cells are on claude/l1-pmos-arrays 1bdf9f4d (lock `PMOS_P9`), not yet on
  `migration`: merge it with this branch.
- NMOS ringless variants (l1-nmos-arrays proposal 4) save 1.3 to 1.8 um per side. They pay only where a block's
  width or height is set by that cell (`bg_core_pd` and `bias_dist_pd`: no; `vcm_rb`: RVCM, my own cell).
- `slot_16` is not updated (global placement on hold); it still holds the step 3 blocks.
