# l1-pmos-arrays rework of 9 Dec: what it means for l2-slot's blocks (data only, no layout)

Owner, 9 Dec, relayed by l1-pmos-arrays: "ok looks good enough. tell the l2 agents and the coordinator to update their
data but not to start their layout quite yet." This note is that data update. **No block has been rebuilt and the lock
table (`scripts/l2_slot/p3prims.py`) is unchanged.** Every delivered block still uses the cells it was checked with.
Companion note: `NMOS_REWORK_9DEC.md`.

Released state: `claude/l1-pmos-arrays` @ `2fb8efe9` (`macros/l1_pmos_primitives/layout/`, pins in `OUTLINES.md`, changes in
`docs/migration/l1-pmos-arrays/PRIMITIVES.md`, "Owner's review of 9 Dec 2026"). Compared with the locked commits by
reading both GDS files (outline: PR boundary 0/0, else the bounding box; pins: Metal1 / Metal2 labels and the polygon
under each) and both `.cdl` netlists. **Ports and device lines are identical in all eleven cells.**

## 1. The cells my blocks use

| Cell | Block | Locked at | Outline locked → released (µm) | Pins |
| --- | --- | --- | --- | --- |
| `pmos_oa_core_mirror` | `oa_core_pd` | `163a80d9` | 23.55 → **22.11** x 25.46 | **moved to Metal1**: c2, c8, vpg_oa are now Metal1 labels on the channel tracks / gate head (were Metal2 pins) |
| `pmos_dist_oa_mirror` | `bias_dist_pd` | `1bdf9f4d` | 89.16 → **87.02** x 25.46 | **moved to Metal1**: co0..co2, vpg_oa |
| `pmos_dist_bg_mirror` | `bias_dist_pd` | `1bdf9f4d` | 41.12 → **38.28** x 26.08 | **moved to Metal1**: cb0..cb2, cbv, vpg_bg |
| `pmos_bg_mirror` | `bg_core_pd` | `f1a75251` | 24.96 → **23.52** x 23.84 | **moved to Metal1**: ca, cb, vpg_bg |
| `pmos_bg_cascodes` | `bg_core_pd` | `f1a75251` | 6.94 x 18.20 → 6.94 x **17.42** | **redrawn**, every pin moved: vpc_bg strap in the vertical middle (y 8.71), ca (y 1.79) and g (x 3.47, y 1.37..4.15) below, cb (y 15.63) and vpg_bg (y 13.27..16.05) above |
| `pmos_oa_cascodes` | `bias_dist_pd` | `1bdf9f4d` | 9.62 x 20.20, unchanged | label points unchanged; the Metal2 stubs widened by the new vias (e.g. co0 x 2.34..4.28, was ..2.72). The owner allows me to remove the vertical Metal2 stubs |
| `pmos_dist_bg_cascodes` | `bias_dist_pd` | `1bdf9f4d` | 5.06 x 26.20, unchanged | as above (cb0 to y 3.61, cb2 to y 18.51, d1 from y 14.40) |
| `pmos_tree_mirror` | `bias_tree_rb` | `163a80d9` | 11.96 x 22.52, unchanged | label points unchanged; vbnc stub widened west to x 8.11 (was 9.67) |
| `pmos_vcm_tail` | `vcm_rb` | `163a80d9` | 14.96 x 22.52, unchanged | label points unchanged; bt stub widened west to x 7.85 (was 9.41) |
| `pmos_rb_tubs` | `vcm_rb` | `163a80d9` | 9.98 x 14.74, unchanged | identical |
| `l2s_su_bg` | `bg_core_pd` | `a5f9c000` | 34.42 x 6.92, unchanged | label points unchanged; en_b, ks stubs widened east to x 3.70, ms1m west to x 30.72 |

Rows built from them:

- **P1 pair** (`pmos_oa_core_mirror` | `pmos_dist_oa_mirror`, the open side kept by the owner): 112.71 → **109.13** x 25.46.
- **P9 row** of `bias_dist_pd` (`pmos_dist_oa_mirror`, `pmos_oa_cascodes`, `pmos_dist_bg_cascodes`, `pmos_dist_bg_mirror`):
  144.96 → **139.98** x 26.20 (l1-pmos-arrays: DRC 0, LVS match, LU.7 4.5 %).

What adoption takes, per block:

- `bias_dist_pd`, `oa_core_pd`, `bg_core_pd`: re-place (narrower mirrors, shorter `pmos_bg_cascodes`) and re-route. My
  Metal2 now lands on the mirrors' Metal1 tracks (the owner lets me contact a net wherever its track is).
- `bias_tree_rb`, `vcm_rb`: same outlines and label points. Still check the widened stubs against my routes (DRC) before
  calling them drop-ins.
- Then the full check set per block (KLayout DRC / LVS, negative test, Magic DRC, netgen, LU, PNG) and the parents
  (`pad_ref_rb`, slot).

## 2. Sheet actions

None from the PMOS rework: device lines are unchanged in every cell I use.

## 3. Cells in the release that do not touch my blocks

My blocks already place these devices as my own single transistors, so the break-ups the owner asked for are done on my side:

- `pmos_slot_switches` (retired, owner: "need[s] to get broken up"): PS0..PS2 (`l2s_p_w4l1`), TSP, SPU (`bias_dist_pd`),
  SPG (`bg_core_pd`), SVPG (`oa_core_pd`) are single `l2s_p_w1l1`.
- `pmos_slot_misc` (now MS1B / MS1A only, 55.58 x 5.50): not used; the start-up pairs are `l2s_su_bg` / `l2s_su_oa`, TGP is
  `l2s_tgp` (`bias_tree_rb`).
- Retired to `layout/retired/`: `pmos_oa_mirror`, `pmos_rb_tails`, `pmos_dist_bgv_cascode`, `pmos_bg_leg_cascodes`. None
  is in my lock table.
