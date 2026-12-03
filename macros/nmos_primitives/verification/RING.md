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
| `nsink_d2s_pad` | 59.38 x 27.83, 1653 | 58.46 x 26.91, 1573 | 79 | 12.63 | 5.3 % | 2.6 % **< 3 %** |
| `oa_nsmall_slot` | 14.58 x 19.23, 280 | 13.66 x 18.31, 250 | 30 | 4.88 | 55.4 % | 26.8 % |
| `nsw_rb_slot` | 11.16 x 10.23, 114 | 10.24 x 9.31, 95 | 19 | 3.33 | 179.1 % | 84.7 % |
| `nsink_s2d_pad` | 63.10 x 39.53, 2494 | 62.18 x 38.61, 2401 | 94 | 18.47 **> 15** | 4.7 % | 2.3 % **< 3 %** |
| `nsink_s2d_narrow` | 42.58 x 65.18, 2775 | 41.66 x 64.26, 2677 | 98 | 19.82 **> 15** | 4.0 % | 1.9 % **< 3 %** |
| `nsink_s2d_el` | 34.78 x 93.53, 3253 | 33.86 x 92.61, 3136 | 117 | 15.00 (at the limit) | 3.9 % | 1.8 % **< 3 %** |
| `nmirror_tree_s2d_pad` | 32.20 x 26.63, 857 | 31.28 x 25.71, 804 | 53 | 12.03 | 14.3 % | 6.7 % |
| `nsw_s2d_pad` | 29.18 x 13.93, 406 | 28.26 x 13.01, 368 | 39 | 5.23 | 80.3 % | 39.2 % |
| `nen_s2d_pad` | 32.18 x 16.53, 532 | 31.26 x 15.61, 488 | 44 | 3.62 | 35.4 % | 16.9 % |
| `nmisc_d2s_pad` | 60.30 x 26.33, 1588 | 59.38 x 25.41, 1509 | 79 | 10.02 | 42.9 % | 21.0 % |
| `bg_nsmall_slot` | 12.26 x 18.33, 225 | 11.34 x 17.41, 197 | 27 | 3.62 | 90.3 % | 43.6 % |

Findings:

- **LU.3, rule: `nsink_s2d_pad` (18.47 um) and `nsink_s2d_narrow` (19.82 um) exceed 15 um.** Both already did
  with the double ring: narrowing the ring does not move its inner edge, so LU.3 is unchanged. The diffusions
  in the middle of these grids are too far from every ring side. Block taps outside the cell cannot fix that; it
  needs a P+ tap strip inside the cell, for example between the grid rows. `nsink_s2d_el` is at exactly 15.00 um.
  Not changed yet: the owner decides, and the input pad (l2-input-pad) places these cells.
- **LU.7, guideline:** one contact row halves the tap contact area. The four sink cells `nsink_d2s_pad`,
  `nsink_s2d_pad`, `nsink_s2d_narrow` and `nsink_s2d_el` drop below 3 % (1.8 to 2.6 %; 3.9 to 5.3 % with two
  rows). Remedies: the double ring back on these four, or a tap strip inside, which would also fix LU.3.
- `bg_nsmall_slot`, `nsw_rb_slot` and `oa_nsmall_slot` are broken up by l2-slot in the block (rule 0). Their
  generator output changes with the ring like the others.

At the stretto stage the owner's rule is that cells sitting together share one ring or tap strip and the block
supplies the tie-down. LU.3 (15 um, MV) then applies to the block's taps.
