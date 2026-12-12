# Guard ring: one contact row (owner, 2026-12-03: "DOUBLE GUARD RING MAY BE EXCESSIVE")

Task: `docs/launch/PRIMITIVE_RELAYOUT_TASK.md` on `migration` (67245e31), last section. The nine gate-line cells now
have a `vss` ring of ONE contact row: P+ COMP and Metal1 0.38 um wide. The contact is 0.22 um with 0.08 um enclosure,
and a Via1 from a `vss` bus still fits (0.26 + 2 x 0.06), with no contact under that via. Before, the ring was
0.84 um with two contact rows. Each ring side gives back 0.46 um.

**Latch-up.** The PDK KLayout deck has no `LU.*` rule; it only checks the latch-up marker for grid and angle.
The rule is in the design manual, section 14.3.1 "Core Latch-up Rules and Guidelines"
(gf180mcu-pdk.readthedocs.io, `physical_verification/design_manual/drm_14_3_1`). **LU.3**, for LV and MV outside
DNWELL: "Max. LVPWELL (Psub) tap outside DNWELL space to every point on the boundary of NCOMP outside
NWELL/DNWELL". For MV it is **15 um** in all three cases a) to c). The rule limits the distance only, not the
tap width. In each cell, the largest distance from any NCOMP edge point to the ring's P tap, sampled every 0.1 um
along every NCOMP edge (`max NCOMP to tap`):

| Cell | Before (um, um2) | After (um, um2) | Saved (um2) | Max NCOMP to tap (um) | LU.3 (MV, 15 um) |
| --- | --- | --- | --- | --- | --- |
| `bg_npair_slot` | 37.20 x 18.24, 679 | 36.28 x 17.32, 628 | 50 | 7.83 | OK |
| `oa_npair_slot` | 59.17 x 17.02, 1007 | 58.25 x 16.10, 938 | 69 | 7.22 | OK |
| `oa_triode_slot` | 13.20 x 24.16, 319 | 12.28 x 23.24, 285 | 34 | 5.16 | OK |
| `nmirror_bd_slot` | 23.80 x 12.66, 301 | 22.88 x 11.74, 269 | 33 | 5.06 | OK |
| `nmirror_rb_slot` | 22.00 x 13.56, 298 | 21.08 x 12.64, 266 | 32 | 5.52 | OK |
| `nfold_rb_slot` | 45.88 x 9.91, 455 | 44.96 x 6.84, 308 | 147 (also without BNC) | 2.61 | OK |
| `ncasc_d2s_pad` | 45.76 x 16.04, 734 | 44.84 x 15.12, 678 | 56 | 5.45 | OK |
| `ncasc_s2d_pad` | 35.88 x 15.36, 551 | 34.96 x 14.44, 505 | 46 | 4.45 | OK |
| `nab_d2s_pad` | 33.46 x 13.36, 447 | 32.54 x 12.44, 405 | 42 | 4.11 | OK |

**Second check, with l2-slot's checker** (`scripts/l2_slot/lu_check.py` on `claude/l2-slot` bf1f9e2e, run unchanged
on the nine GDS files). That script measures only the source / drain diffusion (COMP & Nplus without the gate),
so its LU.3 distances are smaller than those above, which include the channel edges. LU.7 (guideline): the tap
contact area over the gate area should be more than 3 %. LU.8 (butted source-substrate contact) is a guideline
and is not used here.

| cell | LU.3: NMOS diffusion to substrate tap, max (um; MV <= 15) | LU.4: PMOS diffusion to n-well tap, max (um; MV <= 15) | LU.7 NMOS: tap contacts / gate area (>= 3 %) | LU.7 PMOS |
| --- | --- | --- | --- | --- |
| `bg_npair_slot` | 2.88 (ok) | - | 3.5 % (ok) | - |
| `oa_npair_slot` | 6.27 (ok) | - | 4.9 % (ok) | - |
| `oa_triode_slot` | 2.88 (ok) | - | 6.4 % (ok) | - |
| `nmirror_rb_slot` | 3.78 (ok) | - | 8.2 % (ok) | - |
| `nmirror_bd_slot` | 2.88 (ok) | - | 7.2 % (ok) | - |
| `nfold_rb_slot` | 1.97 (ok) | - | 12.6 % (ok) | - |
| `ncasc_d2s_pad` | 5.45 (ok) | - | 5.1 % (ok) | - |
| `ncasc_s2d_pad` | 4.45 (ok) | - | 7.7 % (ok) | - |
| `nab_d2s_pad` | 4.11 (ok) | - | 18.1 % (ok) | - |

Checks of the nine gate-line cells after the change: PDK KLayout DRC, PDK KLayout LVS, Magic DRC, netgen and the negative test
pass (`verification/<cell>/`).

**The other 13 cells, now also with one contact row** (owner, 2026-12-03: "Yes"; row builder
`scripts/primitives/nmos/mos_array.py`, default ring 0.38 um). All 22 cells were rerun with
`python3 scripts/primitives/nmos/run_nmos.py all`: PDK KLayout DRC, PDK KLayout LVS, Magic DRC, netgen and the
negative test pass for every cell (`summary.txt`). The nine gate-line cells above are unchanged (XOR 0). Latch-up was
checked with l2-slot's `lu_check.py`, on the double-ring and on the single-ring GDS files:

| Cell | Before (um, um2) | After (um, um2) | Saved (um2) | LU.3, max (um; MV 15) | LU.7 before | LU.7 after (guideline 3 %) |
| --- | --- | --- | --- | --- | --- | --- |
| `nmirror_tree_slot` | 164.92 x 11.63, 1918 | 164.00 x 10.71, 1756 | 162 | 3.83 | 33.5 % | 16.6 % |
| `nmirror_tree_pad` | 60.16 x 29.18, 1755 | 59.24 x 28.26, 1674 | 81 | 13.28 | 13.2 % | 6.4 % |
| `nsink_d2s_pad` | 59.38 x 27.83, 1653 | 58.46 x 27.89, 1630 (with tap strips) | (see below) | 5.93 | 5.3 % | 3.4 % |
| `oa_nsmall_slot` | 14.58 x 19.23, 280 | 13.66 x 18.31, 250 | 30 | 4.88 | 55.4 % | 26.8 % |
| `nsw_rb_slot` | 11.16 x 10.23, 114 | 10.24 x 9.31, 95 | 19 | 3.33 | 179.1 % | 84.7 % |
| `nsink_s2d_pad` | 63.10 x 39.53, 2494 | 62.18 x 40.57, 2523 (with tap strips) | (see below) | 6.32 | 4.7 % | 3.7 % |
| `nsink_s2d_narrow` | 42.58 x 65.18, 2775 | 41.66 x 68.18, 2840 (with tap strips) | (see below) | 9.52 | 4.0 % | 3.3 % |
| `nsink_s2d_el` | 34.78 x 93.53, 3253 | 33.86 x 98.49, 3335 (with tap strips) | (see below) | 9.52 | 3.9 % | 3.3 % |
| `nmirror_tree_s2d_pad` | 32.20 x 26.63, 857 | 31.28 x 25.71, 804 | 53 | 12.03 | 14.3 % | 6.7 % |
| `nsw_s2d_pad` | 29.18 x 13.93, 406 | 28.26 x 13.01, 368 | 39 | 5.23 | 80.3 % | 39.2 % |
| `nen_s2d_pad` | 32.18 x 16.53, 532 | 31.26 x 15.61, 488 | 44 | 3.62 | 35.4 % | 16.9 % |
| `nmisc_d2s_pad` | 60.30 x 26.33, 1588 | 59.38 x 25.41, 1509 | 79 | 10.02 | 42.9 % | 21.0 % |
| `bg_nsmall_slot` | 12.26 x 18.33, 225 | 11.34 x 17.41, 197 | 27 | 3.62 | 90.3 % | 43.6 % |

Findings with the single ring alone (89ed17e7), and the fix:

- **LU.3 (rule):** `nsink_s2d_pad` (18.47 um) and `nsink_s2d_narrow` (19.82 um) exceeded 15 um, and `nsink_s2d_el`
  was at 15.00 um. All three were the same with the double ring.
- **LU.7 (guideline):** the four sink cells were below 3 % with one contact row.
- **Fix** (owner decision "tap strip", 2026-12-03): P+ substrate tap strips between the grid rows (option
  `taps_after` of `mos_array.py`):
  - each strip is 0.38 um wide with one contact row, 0.6 um from the rows on both sides, so 0.98 um of height;
  - it joins the west ring and ends 0.26 um short of the Metal1 straps;
  - the strips are placed symmetrically about the grid's centre, with the fewest strips that give LU.7 >= 3.25 %.

| Cell | Strips after rows | W x H (um), area (um2) | LU.3, max (um) | LU.7 | Metal2 pins dy vs 89ed17e7 (um) |
| --- | --- | --- | --- | --- | --- |
| `nsink_d2s_pad` | 0 | 58.46 x 27.89, 1630 | 5.93 | 3.4 % | rows 1, 2: +0.98 |
| `nsink_s2d_pad` | 0, 1 | 62.18 x 40.57, 2523 | 6.32 | 3.7 % | row 1: +0.98, row 2: +1.96 |
| `nsink_s2d_narrow` | 0, 1, 3, 4 | 41.66 x 68.18, 2840 | 9.52 | 3.3 % | rows 1 / 2, 3 / 4, 5: +0.98 / +1.96, +1.96 / +2.94, +3.92 |
| `nsink_s2d_el` | 0, 1, 3, 4, 6, 7 | 33.86 x 98.49, 3335 | 9.52 | 3.3 % | rows 1 / 2, 3 / 4, 5 / 6, 7 / 8: +0.98 / +1.96, +1.96 / +2.94, +3.92 / +3.92, +4.90 / +5.88 |

Pins against the double-ring version that the pad blocks place (1a0459ac):
- x: west pins unchanged, east pins -0.92 um (the outline is 0.92 um narrower);
- y: row 0 -0.46 um, then +0.98 um for each strip below the row.
All four pass PDK KLayout DRC, PDK KLayout LVS, Magic DRC, netgen and the negative test.
`bg_nsmall_slot`, `nsw_rb_slot` and `oa_nsmall_slot` are broken up by l2-slot in the block (rule 0). Their generator
output changes with the ring like the others.

At the stretto stage the owner's rule is that cells sitting together share one ring or tap strip and the block
supplies the tie-down. LU.3 (15 um, MV) then applies to the block's taps.

## Merged S/D channels (owner: "the wires between the top rows look redundant", 2026-12-03)

Where two rows face each other with their source/drain sides, they now share ONE Metal2 channel. This is
`share_sd` in `mos_array.py`, on by default; cells without such a pair do not change, XOR 0 on the other 15.

How the channel works:
- **Track order** (bottom to top): where a terminal of the lower row and one of the upper row are closer in x
  than a via land plus the Metal1 space, the lower row's net goes below the upper row's. The lower row's stub
  then ends at its bus before the upper row's begins. Among the orders that satisfy every such pair, the one with
  the shortest stubs is used.
- **Two `vss` tracks:** in `nsink_s2d_pad` (rows 1 / 2) no order exists, so `vss` gets two tracks, the bottom
  one for the lower row and the top one for the upper row. That channel has 6 tracks instead of 10.
- **Tap strip:** a strip after the lower row of a merged pair is that channel's `vss` track (the bottom one when
  split), so it costs no height. Its P+ COMP is continuous. Its Metal1 is broken where other stubs cross it, it
  has no contact under a via, and each Metal1 piece has a via to the `vss` bus above it. Strips between gate
  heads are as before.
- Strip placement was chosen again for the lowest height with LU.7 of about 3.25 % or better.

| Cell | Before (um) | After (um) | Strips after rows | LU.3 (um) | LU.7 | Metal2 pins |
| --- | --- | --- | --- | --- | --- | --- |
| `nsink_d2s_pad` | 58.46 x 27.89 | 58.46 x 24.91 | 1 (in the channel) | 7.12 | 3.2 % | 10 -> 8 per side |
| `nsink_s2d_pad` | 62.18 x 40.57 | 62.18 x 35.79 | 0, 1 (1 in the channel) | 6.32 | 3.4 % | 18 -> 14 per side |
| `nsink_s2d_narrow` | 41.66 x 68.18 | 41.66 x 64.10 | 0, 1, 2, 3, 4 (1, 3 in channels) | 5.43 | 3.5 % | 24 -> 21 per side |
| `nsink_s2d_el` | 33.86 x 98.49 | 33.86 x 88.45 | 0, 1, 3, 4, 5, 6, 7 (1, 3, 5, 7 in channels) | 8.48 | 3.2 % | 33 -> 26 per side |
| `nmirror_tree_pad` | 59.24 x 28.26 | 59.24 x 27.16 | - | 12.78 | 6.4 % | 14 -> 13 per side |
| `nmirror_tree_s2d_pad` | 31.28 x 25.71 | 30.50 x 22.61 | - | 10.43 | 6.3 % | 14 -> 11 per side |
| `nen_s2d_pad` | 31.26 x 15.61 | 30.48 x 14.51 | - | 2.84 | 16.2 % | 8 -> 7 per side |
| `nmisc_d2s_pad` | 59.38 x 25.41 | 58.60 x 24.31 | - | 10.02 | 20.6 % | 20 -> 19 per side |

All eight pass PDK KLayout DRC, PDK KLayout LVS, Magic DRC, netgen and the negative test. The Metal2 pin y
positions before and after, per net, are in `MERGED_PINS.txt`. A bus that served two rows is now one pin. The
widths of `nmirror_tree_s2d_pad`, `nen_s2d_pad` and `nmisc_d2s_pad` shrink because fewer nets need east straps.
