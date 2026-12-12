<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Task R step 1: glue macros, their state and proposals for compactness (l1-logic-macros)

Report for the coordinator, 8 Dec 2026. Brief: `docs/launch/L2_REJOIN_STRETTO_TASK.md`, section "Step 1".
Layouts read from `migration` at e269f33a.

**No cell has been changed.** Cells will change only after the coordinator confirms which of the proposals below to
make. Cell names and ports stay as they are.

Labels:
- [V]: measured today; the command is in section 7.
- [I]: an estimate from the design rules, not yet laid out.
- [Q]: quoted from another project file, not checked again here.

## 1. Glue cells used in the pads or the slot

Only six glue cells appear in a netlist of the pads or the slot.

| cell | used in (instances) | outline, bbox (um) | area (um2) | abutment pitch (um) | changed since 4 Dec? |
| --- | --- | --- | --- | --- | --- |
| `xgate` | `s16_ctrl` (10) | 6.67 x 4.90 | 32.7 | none sideways (see P2) | no; last change eb83fc11, 1 Dec (taken from the harness unchanged) |
| `level_shift_5v` | `s16_ls5` (8) | 9.75 x 16.30 | 159.0 | none | no; eb83fc11, 1 Dec (harness, unchanged) |
| `hv_inv_1` | `s16_ls5` (8), `s16_ctrl` (2) | 3.18 x 7.09 | 22.5 | none | no; eb83fc11, 1 Dec (harness, unchanged) |
| `std_inv_2` | `s16_ls5` (8), `s16_mode` (7), `d2s_slot` (2: XI1, XI2) | 4.22 x 4.78 | 20.2 | 3.36 x 3.92 | no; ff0984a9, 1 Dec |
| `std_nand2_2` | `s16_mode` (8) | 5.90 x 4.78 | 28.2 | 5.04 x 3.92 | no; ff0984a9, 1 Dec |
| `std_nor2_2` | `s16_mode` (7) | 5.90 x 4.78 | 28.2 | 5.04 x 3.92 | no; ff0984a9, 1 Dec |

Notes on the table:
- **The bbox of the `std_*` cells is larger than their pitch.** Each `std_*` macro is an Avalon 3.3 V cell plus one
  `tap_2`, on the 0.56 um site grid. The bbox includes 0.43 um of well and implant overhang on each side.
  `std_inv_2` is `tap_2` (1.12 um wide) plus `inv_2` (2.24 um).
- **No glue cell has changed since 4 Dec.** The last commit under `macros/glue` is 20a4367b (2 Dec), and it only
  added simulation results. It was made for the coordinator's ls_up_fs / lvlshift_up task.
- **Decisions since then:**
  - Owner, 2 Dec: `ls_up_fs` and `lvlshift_up` are not used.
  - Owner, 3 Dec: no keepers on the `level_shift_5v` shifters; a rule for the order of supply power-up protects them
    instead.

  Neither decision changed a cell.
- **Glue cells not used in any pad or slot netlist:**
  - `sw_lvl_shift`, `analog_switch_small`, `analog_switch_med`, `analog_pswitch_small`, `gate_drive_3v3`;
  - `std_tiel_4`, `std_tieh_4`;
  - `ls_up_fs`, `lvlshift_up`.

  The slot netlists mention some of them only in comments.

### Cells that are not glue cells, listed for completeness

The brief names "enable cells, en_delay, the s16_ctrl parts". Several of these belong to other sessions. I propose
nothing for them in this report, except P1 and P3, which are offers to their owner.

| cell | owner | outline (um) | last change |
| --- | --- | --- | --- |
| `s16_ctrl` (parent block) | l2-slot | 157.5 x 62.1 | 3 Dec, l2-slot (1e76e21b; 1da17851 "no keepers (owner, 3 Dec 11:35)") |
| `s16_ls5` (std_inv_2, level_shift_5v, hv_inv_1) | l2-slot | 27.13 x 23.30 | 3 Dec, l2-slot (969cce3a) |
| `s16_mode` (22 std cells in 4 rows) | l2-slot | 29.40 x 20.58 | 3 Dec, l2-slot (8019c41a) |
| `en_delay` (output pad): `d2s_edc`, `d2s_edn3`, `d2s_edp` | l2-output-pad | 13.72 x 13.81, 9.50 x 9.31, 11.50 x 14.86 | 3 Dec, l2-output-pad (d4d46e2b) |
| `s2d_en` (input pad): its keeper is drawn in `nen_s2d_pad` | l2-input-pad, l1-nmos-arrays | `nen_s2d_pad` 30.48 x 14.51 | 3 Dec, l1-nmos-arrays (20604d0c) |

## 2. Guard structures and latch-up, per glue cell [V]

| cell | guard structure | LU.3: NMOS diffusion to substrate tap, max (um; MV limit 15) | LU.4: PMOS diffusion to n-well tap, max (um; MV limit 15) | LU.7 NMOS: tap contact / gate area | LU.7 PMOS |
| --- | --- | --- | --- | --- | --- |
| `xgate` | one closed n-tap ring around the PMOS, one closed p-tap ring around the NMOS | 0.80 | 0.80 | 88.7 % | 106.5 % |
| `level_shift_5v` | one closed n-tap ring (PMOS half), one closed p-tap ring (NMOS half) | 3.12 | 3.01 | 22.0 % | 32.7 % |
| `hv_inv_1` | one n-tap row at the top, one p-tap row at the bottom | 1.57 | 2.62 | 40.3 % | 24.2 % |
| `std_inv_2` | one `tap_2`: 3 n-tap contacts, 2 p-tap contacts | 2.38 | 2.46 | 17.3 % | 18.8 % |
| `std_nand2_2` | one `tap_2` | 4.06 | 4.14 | 8.6 % | 9.4 % |
| `std_nor2_2` | one `tap_2` | 4.06 | 4.14 | 8.6 % | 9.4 % |

- **No glue cell has a double ring.** Each device type has at most one tap ring or tap row. So stretto rule 4
  ("double guard ring may be excessive") finds nothing to drop in the glue library.
- **The 3 % guideline sets the limit.** It is what bounds how far the taps can be shared (P3); the distance rules
  allow far more.

## 3. Where the area of `s16_ctrl` goes [V]

`s16_ctrl` measures 157.5 x 62.1 um = 9781 um2. It overlaps the output pad's band
(y 150.5 to 162.35 in `slot_16`), so l2-slot has to re-place it.

| part | instances | outline area (um2) | share of s16_ctrl |
| --- | --- | --- | --- |
| `s16_ls5` | 8 x 632 | 5056 | 52 % |
| `s16_mode` | 1 | 605 | 6 % |
| `xgate` | 10 x 32.7 (in a 36.5 x 16.9 um group) | 327 (group 615) | 3 % (6 %) |
| `hv_inv_1` at the top level | 2 x 22.5 | 45 | 0.5 % |
| channels and empty space | | about 3750 | 38 % |

**Most of `s16_ls5` is empty.** Its three cells occupy 201.6 um2 of the 632 um2 outline (32 %). The gaps:
- std_inv_2 to level_shift_5v: 3.21 um;
- level_shift_5v to hv_inv_1: 3.00 um;
- margins: 3.5 um at the top and at the bottom, 1.67 um on the left, 2.1 um on the right.

The largest saving in the glue logic is in how `s16_ls5` is arranged, not inside the cells.

## 4. Proposals, ranked by area saved

### P1. Repack `s16_ls5` (l2-slot's cell; I can build it if the coordinator assigns it) [I]

The three cells keep their order: `std_inv_2` → `level_shift_5v` → `hv_inv_1`. This follows the signal flow: the
inputs of `level_shift_5v` are at its left edge (Metal3) and its output at the right.

**Placement:**
- **`std_inv_2`** goes beside the NMOS (lower) half of `level_shift_5v`, 0.5 um from its Dualgate edge.
  - The cell's 3.3 V n-well then stays 1.7 um from the vdd_5v0 n-well of `level_shift_5v` (NW.2b_MV, different
    potential).
  - Its LV diffusion stays outside the Dualgate (DV.3, 0.24 um).
  - This puts the top of the cell about 1.35 um below the bottom of that n-well, measured corner to corner.
- **`hv_inv_1`** goes 0.44 um from `level_shift_5v` (DV.2), with its n-well on the same vdd_5v0 potential.
  - Spacing needed: 0.74 um (NW.2a_MV), or merge the wells with a fill.
- **Margins:** 0.5 um on the left, right and top. The bottom keeps 2.5 um for the port stubs.

| | before | after |
| --- | --- | --- |
| `s16_ls5` outline | 27.13 x 23.30 um = 632 um2 | about 19.1 x 19.3 um = about 370 um2 (routing may add 1 to 2 um) |
| 8 instances | 5056 um2 | about 2950 um2: **about 2100 um2 saved, 21 % of s16_ctrl** |
| row of 4 (pitch) | 4 x 29.4 = 117.6 um | about 4 x 19.1 = 76 um, outlines abutting |

- **Cells:** no change. All three keep their own taps.
- **The block must supply:** nothing new for latch-up.
  - It must keep 1.7 um between the vdd_3v3 and vdd_5v0 n-wells (NW.2b_MV).
  - It must merge the Dualgate where two Dualgate shapes come closer than 0.44 um (DV.2).
  - It must merge the vdd_5v0 n-wells or keep them 0.74 um apart (NW.2a_MV).
  - Between neighbouring `s16_ls5` instances, one instance's `hv_inv_1` well (top) and the next one's `std_inv_2`
    well (bottom) sit at different heights. The 0.5 um margins are enough there. If l2-slot aligns them at the same
    height, it needs 1.7 um instead.
- **Alternative (stretto rule 6, the block decides):** break up the eight `s16_ls5` instances:
  - one 3.3 V row of 8 `std_inv_2` with a shared n-well;
  - rows of `level_shift_5v` + `hv_inv_1` with merged vdd_5v0 wells.

  This saves about as much and needs more wiring. I recommend the per-instance repack, because it keeps the
  `s16_ls5` hierarchy and its LVS.

### P2. Stack the `xgate` instances mirrored in `s16_ctrl` (a block change; the cell stays as it is) [V geometry, I area]

Every Metal2 line of `xgate` runs across the full cell width: vdd, ena_b, in, ena, out, vss.
- **Sideways, two xgates cannot abut:** their in and out lines would short.
- **Vertically, two mirrored xgates can abut at the bbox edge.**
  - The vdd lines (top, 0.565 um wide) merge with each other; at the other edge the vss lines merge the same way.
  - The tap rings come 0.65 um apart; COMP spacing allows that.
  - The n-wells come 0.33 um apart and the Dualgates 0.17 um apart. Both are below the limits (NW.2a_MV 0.74 um,
    DV.2 0.44 um), so the block fills both seams.

| | before | after |
| --- | --- | --- |
| row pitch | 5.98 um | 4.90 um |
| xgate group (4 columns, up to 3 high) | 36.5 x 16.86 um = 615 um2 | 36.5 x 14.70 um = 537 um2 (**78 um2 saved**) |

- **The block must supply:** n-well fill and Dualgate fill across each seam between the rows. Nothing else; both
  rings stay.
- This applies only where l2-slot does not need the 1.08 um gaps between the rows for routing.

### P3. Rows of `std_*` cells without a tap in every cell, in `s16_mode` (new cells; the existing cells stay) [V counts, I area]

`d2s_slot` and `s16_ls5` place their `std_inv_2` alone, on a 3.3 V n-well island, so those cells need their own
`tap_2`. The existing `std_inv_2`, `std_nand2_2` and `std_nor2_2` therefore stay unchanged.

For rows, I propose four new library cells, with the same ports as their counterparts:
- `std_inv_2_nt`, `std_nand2_2_nt`, `std_nor2_2_nt`: the Avalon cell without the `tap_2`;
- `std_tap_2`: the tap alone, with ports vdd and vss.

| | before | after |
| --- | --- | --- |
| pitch: inv / nand2, nor2 | 3.36 / 5.04 um | 2.24 / 3.92 um |
| bbox: inv / nand2, nor2 | 4.22 x 4.78 / 5.90 x 4.78 um | 3.10 x 4.78 / 4.78 x 4.78 um |
| taps in `s16_mode` (22 cells) | 22 | 8 (2 per row) |
| longest row in `s16_mode` | 25.20 um | 21.84 um with the rows as they are; about 20.9 um if l2-slot rebalances them |
| `s16_mode` outline | 29.40 x 20.58 um = 605 um2 | 26.04 x 20.58 um = 536 um2 (**69 um2 saved**; about 88 um2 if rebalanced) |

**What sets the number of taps is LU.7, not the distance rules.** I computed it per merged n-well, the strictest
reading, as `lu_check.py --per-well` does:
- **Rows 1 + 2** share an n-well with 14.69 um2 of PMOS gate area.
  - 3 taps: 2.96 %, which falls short of 3 %.
  - 4 taps: 3.95 %.
- **Rows 3 + 4:** 13.91 um2 of PMOS gate area; 4 taps give 4.18 %.
- **Substrate:** 20.72 um2 of NMOS gate area; 8 taps give 3.74 %.

With two taps per row (about 21 um long), no diffusion is more than about 6 um from a tap. The limits are 15 um
(LU.3, LU.4) and 20 um (DF.13_LV, DF.14_LV).

- **The block must supply:**
  - one `std_tap_2` per 2 two-input cells or per 5 inverters, at least 2 per row;
  - the vdd_3v3 and vss rails, by abutment, as today.
- **No new cells, as an alternative:** `s16_mode` instantiates the Avalon cells and `tap_2` directly. That changes
  l2-slot's netlist and leaves the glue library alone.
- **Ranking:** this one is small. It is worth doing only if `s16_ctrl` still has to shrink after P1.

### P4. Pads: nothing to change

**Output pad.** The only glue cells in a pad are the two `std_inv_2` in `d2s_slot` (XI1, XI2). They are the input
inverters of the pad's own shifter.
- Each is 4.22 x 4.78 um. It fits a 75 um-wide strip in any orientation, so no narrower variant is needed.
- I suggest that l2-output-pad abuts the two cells:
  - together they measure 7.58 x 4.78 um, on one shared vdd_3v3 n-well;
  - LU.7 is then 18.8 % for the PMOS and 17.3 % for the NMOS.
- The strip must bring vdd_3v3 to them.
- Any other glue cell would also fit the strip without a change; the largest, `level_shift_5v`, is 9.75 x 16.30 um.

**Input pad.** It uses no glue cell. `s2d_en` is drawn at device level.

### Considered, not proposed

**Ringless variants of the harness cells.** These would be `xgate`, `level_shift_5v` and `hv_inv_1` without their
side tap segments, with the taps supplied by the block.
- **Not proposed because:**
  - the L1 brief takes these layouts from Tim Edwards's harness unchanged;
  - their rings are single, not double;
  - the gain is small.
- **Estimated gain [I]:**
  - `level_shift_5v`: about 9.75 → 8.8 um wide, about −15 um2 per cell, about −120 um2 for the eight (1.2 % of
    `s16_ctrl`);
  - `xgate`: at most about 30 % of 327 um2, about −100 um2 (1 %).

  Both need the owner's OK to depart from the harness layouts.

## 5. What the block must supply, by proposal

| proposal | taps | wells, Dualgate | rails |
| --- | --- | --- | --- |
| P1 `s16_ls5` repack | none new: every cell keeps its taps | 1.7 um between the vdd_3v3 and vdd_5v0 n-wells (NW.2b_MV); merge vdd_5v0 wells or keep 0.74 um (NW.2a_MV); merge Dualgate under 0.44 um (DV.2) | as today |
| P2 xgate stacking | none: both rings stay | n-well fill and Dualgate fill across each 0.33 / 0.17 um seam | vdd and vss lines merge by abutment |
| P3 rows without per-cell taps | 2 `std_tap_2` per row; LU.7 above 3 % per merged n-well and in the substrate; at most about 6 um to a tap | as today (rows share their n-wells, mirrored) | by abutment |
| P4 pads | none | none | vdd_3v3 into the strip |

## 6. Latch-up and spacing rules quoted

**The PDK's KLayout DRC deck** (`$PDK_ROOT/gf180mcuD/libs.tech/klayout`, open_pdks e7a6777), checked in the deck
today:
- DF.13_MV: "Max distance of Nwell tap (NCOMP inside Nwell) from (PCOMP inside Nwell) is 15um."
  DF.13_LV: the same, 20 um.
- DF.14_MV: "Max distance of substrate tap (PCOMP outside Nwell) from (NCOMP outside Nwell) is 15um."
  DF.14_LV: the same, 20 um.
- NW.2a: minimum n-well space, equal potential ("merge if the space is less than"): LV 0.6 um, MV 0.74 um.
  NW.2b: different potential: LV 1.4 um, MV 1.7 um.
- DV.2: "Min. Dualgate Space. Merge if Space is less than this design rule. is 0.44µm".
  DV.3: "Min. Dualgate to COMP space [unrelated]. is 0.24µm".
  DV.9: "3.3V and 5V/6V PMOS cannot be sitting inside same NWELL."

**The GF180MCU Design Manual, section 14.3.1 (not coded in the deck)** [Q]. Quoted from
`scripts/l2_slot/lu_check.py` and `macros/slot_16/verification/lu7/README.md`; I did not read the manual itself:
- **LU.3:** maximum space from an LVPWELL (Psub) tap outside DNWELL to every point on the boundary of NCOMP outside
  NWELL / DNWELL: 15 um for MV (LV: 15, 30 or 50 um, depending on the space from NWELL to NCOMP).
- **LU.4:** maximum space from an n-well tap to every point on the boundary of PCOMP inside the n-well: 15 um for MV.
- **LU.7\*:** "Maximize the number of contacts in the substrate and well taps. Total equivalent contact area to the
  channel area generating substrate current (Poly2 intersecting COMP) should be more than 3%. This is a guideline
  only."

## 7. Commands and what follows a confirmation

**The measurements in sections 2 and 4 come from these commands:**
- `python3 scripts/l2_slot/lu_check.py macros/glue/<cell>/layout/<cell>.gds`, for each of the six cells. Verdict:
  - 0 diffusions over the LU.3 / LU.4 limit;
  - 0 cells without a tap;
  - 0 LU.7 ratios below 3 %.
- Tap contact counts and gate areas per `std_*` cell: a KLayout script, which counts the CONTACT shapes on the tap
  COMP and computes Poly2 AND COMP inside and outside the n-well.
- Instance positions in `s16_ctrl`, `s16_ls5` and `s16_mode`: the instance transforms read with KLayout, from the GDS
  files on `migration`.

**What each proposal needs before it is done.** For each cell the coordinator confirms, I will run the full set by
9 Dec 20:00:
- KLayout DRC 0, KLayout LVS match, Magic DRC 0, netgen match;
- one negative test;
- size before and after;
- a PNG render.

| proposal | changes | checks |
| --- | --- | --- |
| P1 | `s16_ls5`, if it is assigned to me | the full set on the cell |
| P2 | l2-slot's block only | l2-slot's checks |
| P3 | four new glue cells, plus a demo row of `s16_mode`'s first row with 2 `std_tap_2` | the full set on the cells, and `lu_check.py --per-well` on the demo row |
| P4 | nothing | none |

## 8. Outcome: P1 built (owner, 8 Dec 17:20 UTC; s16_ls5 assigned to l1-logic-macros)

The owner confirmed P1 and assigned `s16_ls5` to this session. P3 is not in this round; l2-slot does P2 and
l2-output-pad does P4.

**What was built.** `s16_ls5` was rebuilt with l2-slot's block flow. Only its `block()` entry in
`scripts/l2_slot/p3block.py` changed: the outline, the three placements and the port ranges.
- The router, the reference netlists (sheet at fd5d2c48) and the checks are l2-slot's.
- The flow first reproduced the old cell exactly (XOR 0).
- Cell name and ports are unchanged: `vdd3 vdd5 vss in out out_b`, on Metal3 at the bottom edge.
- The three glue cells inside are unchanged (`std_inv_2`, `level_shift_5v`, `hv_inv_1`, migration 2475ada6).

| | before | after |
| --- | --- | --- |
| outline | 27.13 x 23.30 um = 632.1 um2 | **18.90 x 17.00 um = 321.3 um2 (−49 %)** |
| eight instances | 5057 um2 | 2570 um2 (2487 um2 saved, 25 % of today's `s16_ctrl`) |
| placements (lower left) | XI (2.1, 9.5), XL (9.1, 3.5), XO (21.85, 7.5) | XI (0.78, 2.35), XL (4.95, 0.35), XO (15.14, 5.55) |
| port x on the bottom edge | vdd3 2.45, in 4.55, vss 21.35, out 24.15, out_b 24.85, vdd5 25.55 | vdd3 1.05, in 1.75, vss 7.35, out_b 16.45, out 17.15, vdd5 17.85 |

**Grid alignment.** The width is 27 grid steps. The ports lie on the 0.7 um grid (x = 0.35 + 0.7 k), so a cell
placed at a multiple of 0.7 keeps its ports on the router's grid.

**Spacing chosen** (rule distances; section 6):
- **XI:** its 3.3 V n-well top is 1.735 um below the vdd5 n-well of XL (NW.2b_MV 1.7 um).
- **XO:** 0.44 um right of XL's Dualgate (DV.2). The n-wells are then 0.775 um apart (NW.2a_MV 0.74 um). XO's A pin
  is level with XL's out.
- **Margins:** 0.35 um. The bbox equals the boundary: no shape lies outside it.

**Checks, all passed** (`python3 scripts/l2_slot/p3block.py <sheets at fd5d2c48> s16_ls5 all`; results in
`macros/s16_ctrl/s16_ls5/verification/layout/RESULTS.json`):
- KLayout DRC: 0.
- KLayout LVS: match.
- Negative test: `MXI_x1__M0` with W doubled fails, as it should.
- Magic DRC: 0.
- netgen: match.
- lu_check: LU.3 / LU.4 at most 3.12 um; LU.7 at least 18.8 %.
- PNG: `macros/s16_ctrl/s16_ls5/layout/render/s16_ls5.png`.

**Abutment test** (`python3 macros/glue/scripts/s16_ls5_abut.py`, KLayout DRC with the PDK deck): two instances,
outlines touching. KLayout DRC is 0 in all four cases:
- side by side, r0 next to r0;
- side by side, r0 next to MY (XO faces XO);
- side by side, MY next to r0 (XI faces XI);
- top edge to top edge, r0 under MX.

**For l2-slot.** `s16_ctrl` still uses the old outline:
- `_CP = 29.4` and the row heights of 23.3 in `p3block.py`;
- `macros/s16_ctrl/layout/s16_ctrl.gds`.

l2-slot re-places and re-routes the block in its stretto with the new outline (18.9 x 17.0) and the new port
positions. This session did not touch the `s16_ctrl` entry.

## 9. `s16_ls5` retired as a layout primitive (owner, 12 Dec)

The owner is redesigning the switch matrix and the control logic, and there may be more level shifters and
transmission gates. `s16_ls5` is therefore retired as a layout primitive. The l2 layouters build arrays of
`std_inv_2`, `level_shift_5v` and `hv_inv_1` after Tim Edwards's bias generator.

**Measured array pitches for them:** `macros/glue/README.md`, section 7.
- A 4-bit array at Tim's pitches is 36.48 x 29.2 um unrouted, 266 um2 per bit.
- KLayout DRC is 0 once the parent joins the vdd5 Metal2 plates between neighbouring shifters and merges the vdd5
  n-wells.

The repacked `s16_ls5` (section 8, 2117c819) stays in the repository until the new `s16_ctrl` sheet replaces it.
