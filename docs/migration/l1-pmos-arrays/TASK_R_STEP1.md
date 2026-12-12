# Task R, step 1: PMOS primitives, state and proposals (l1-pmos-arrays, 8 Dec 2026)

Brief: `docs/launch/L2_REJOIN_STRETTO_TASK.md` on `migration` (e269f33a), section "Step 1". Report only: no cell in
`macros/` is changed until the coordinator confirms the list. Tags: [V] verified by a trial build (KLayout DRC 0 and
KLayout LVS match, `scripts/primitives/taskR_trials.py`, output outside `macros/`); [I] derived from the cells'
geometry, not built. Sizes are outlines (PR_bndry = Dualgate box) in um.

## 1. PMOS primitives used in the pads and the slot

Delivered package `gf180_cm_slot16` 914eea3 (the slot from `handoff/gf180_cm_slot16/final/gds/slot_16.gds` on
`migration`; the pads' contents from their build scripts, since `s2d_slot`, `d2s_slot` and the pad cells hold them
flattened; the output pad's list as `l2-output-pad` gave it on 4 Dec).

| cell | used in | drawn by (generator) | outline now | changed since 4 Dec |
| --- | --- | --- | --- | --- |
| `pmos_oa_core_mirror` | `oa_core_pd` | this session (`rot_mirror`) | 27.56 x 25.46 | no |
| `pmos_dist_oa_mirror` | `bias_dist_pd` | this session (`rot_mirror`) | 95.46 x 25.46 | no |
| `pmos_oa_cascodes` | `bias_dist_pd` | this session (`gate_stack`) | 11.50 x 19.10 | no |
| `pmos_dist_bg_mirror` | `bias_dist_pd` | this session (`rot_mirror`) | 42.56 x 26.08 | no |
| `pmos_dist_bg_cascodes` | `bias_dist_pd` | this session (`gate_stack`) | 6.94 x 25.10 | no |
| `pmos_bg_mirror` | `bg_core_pd` | this session (`rot_mirror`) | 24.96 x 23.84 | no |
| `pmos_bg_cascodes` | `bg_core_pd` | this session (`gate_stack`) | 6.94 x 18.20 | no |
| `pmos_tree_mirror` | `bias_tree_rb` | this session (`tail_row`) | 13.72 x 22.52 | no |
| `pmos_vcm_tail` | `vcm_rb` | this session (`tail_row`) | 16.72 x 22.52 | no |
| `pmos_rb_tubs` | `vcm_rb` | this session (`tub_row`) | 13.88 x 14.26 | no |
| `l2s_su_bg` | `bg_core_pd` | `l2-slot`'s cell; relaid here (`gate_stack`) | 34.42 x 6.92 (delivered: 67.30 x 6.58) | **yes, 4 Dec, the owner directly** ("relaid out like l2s_su_oa"), 6a3a2a6d; **held by the owner**, not in the delivered slot |
| `l2s_su_oa` | `oa_core_pd` | `l2-slot` (`gate_stack` of this session) | 54.42 x 7.20 | no |
| `pmos_unit_array4_g53` | input pad, pad part | `l2-input-pad` (`unit_array`) | 37.42 x 125.78 (two-row tail rings, af5c76d1) | no; the two-row version (3 Dec, owner rule via the coordinator) is in the delivered pad: `l2-input-pad`'s 6cffbf50 rebuilt the pad part with it, an ancestor of the package source 76aaa1ec (tail rings 0.86 um, measured in the pad cell). Corrected 8 Dec: the first version of this report read a stale JSON in `l2-input-pad`'s prims folder |
| `pmos_unit_array2_g50` | `s2d_slot` | `l2-input-pad` (`unit_array`) | 22.54 x 120.78 | no |
| `pmos_s2d_loads` | `s2d_slot` | this session (`mirror_array`) | 44.02 x 24.12 | no |
| `pmos_s2d_load_cascodes` | `s2d_slot` | this session (`device_row`) | 15.38 x 15.62 | no |
| `pmos_s2d_bias_tails` | `s2d_slot` | this session (`tail_row`) | 26.48 x 22.52 | no |
| `pmos_s2d_pd_switches` | `s2d_slot` | this session (`switch_row`) | 17.38 x 8.60 | no |
| `pmos_s2d_ip` | `s2d_slot` | `l2-input-pad` (`switch_row`) | 55.22 x 5.94 | no |
| `pmos_d2s_loads` | `d2s_slot` | this session (`mirror_array`) | 34.28 x 22.88 | no |
| `pmos_d2s_load_cascodes` | `d2s_slot` | this session (`device_row`) | 20.34 x 20.62 | no |
| `d2s_units4` | output pad | `l2-output-pad` (`unit_array`) | 35.72 x 124.08 | no |
| `d2s_pab_pad`, `d2s_pab_slot` | output pad | `l2-output-pad` (`tub_row`) | 10.14 x 12.76, 4.72 x 12.76 | no |
| `d2s_psw_pad`, `d2s_pbpc` | output pad | `l2-output-pad` (`switch_row`) | 10.78 x 7.47, 8.52 x 6.47 | no |
| `d2s_ptails2` | output pad | `l2-output-pad` (`tail_row`) | 23.84 x 23.27 | no |

Not this session's: `l2s_tgp`, `l2s_p_*` (`l2-slot`'s single transistors), `d2s_pps` (l1-nmos-arrays' `mos_array`).
Changes since 4 Dec on anyone's word: only `l2s_su_bg` (the owner). Every other cell is as accepted on 3 Dec
(af5c76d1, merged into `migration` a96d742c).

## 2. Proposed improvements

Every proposal keeps the cell name and ports. Where a device's finger split, a series split or a dummy changes, the
change is listed for `BACKANNOTATION.md` and the sheet.

| # | cell(s) | change | before | after | saves | sheet change |
| --- | --- | --- | --- | --- | --- | --- |
| P1 | `pmos_oa_core_mirror` + `pmos_dist_oa_mirror` | **one gate line across the two cells**: their rows are already aligned (same height, same row and track y); open the facing sides (no ring side, no end dummy, no gate head there), poly bars continuous across the cell boundary (gates connected by abutment), one 1.60 um column gap at the joint; the core's pin lines move to its west end | 123.02 x 25.46 (3132 um2, side by side) | 113.66 x 25.46 (2894 um2) [I] | 238 um2 | none (the four end dummies at the joint go; the remaining end dummies stay as on the sheets) |
| P2 | `pmos_tree_mirror` + `pmos_vcm_tail` | the same for the replica tails (both gate `vbp`, rows aligned): facing sides open, poly bars continuous, the sheets' dummies MDPBN and MDT0 kept, 1.0 um gaps | 30.44 x 22.52 (686 um2) | 26.72 x 22.52 (602 um2) [I] | 84 um2 | none; option P2b: MDPBN's east half and MDT0 as one shared dummy, 2.0 um more, a dummy change on two sheets |
| P3 | `pmos_s2d_loads` | `rot_mirror` instead of `mirror_array`: horizontal gates, one poly bar per finger through all columns (abutted gates), outer sources on the ring, one drain channel in the middle; D on the centre column, LP / LN point-symmetric | 44.02 x 24.12 (1062 um2) | 33.26 x 24.46 (814 um2) [V] | 248 um2 | dummies: end dummies 2 fingers W 1 L 4 per row end (D = S = B = `vdd`, G = `vcmfb`) instead of today's |
| P3 | `pmos_d2s_loads` | the same, PL / PR cross-coupled (as `pmos_bg_mirror`) | 34.28 x 22.88 (784 um2) | 24.96 x 23.84 (595 um2) [V] | 189 um2 | dummies as P3 (G = `l2`) |
| P4 | `pmos_s2d_load_cascodes` | `gate_stack`: LPC, DC, LNC as rows on 2 common vertical gate fingers (`vbpc`) | 15.38 x 15.62 (240 um2) | 8.94 x 22.10 (198 um2) [V] | 42 um2 | finger split: each W 10 L 2 as nf 2 x 5 um (was 1 x 10) |
| P4 | `pmos_d2s_load_cascodes` | `gate_stack`: PCL, PCR as rows on 3 common gate fingers (`vbpc`) | 20.34 x 20.62 (419 um2) | 14.46 x 26.20 (379 um2) [V] | 40 um2 | finger split: each W 30 L 3 as nf 3 x 10 um (was 2 x 15) |
| P5 | `pmos_s2d_bias_tails` | `tail_row` column gap 1.0 um instead of 1.94 (as `pmos_tree_mirror`) | 26.48 x 22.52 (596 um2) | 22.72 x 22.52 (512 um2) [V] | 84 um2 | none |
| P5 | `d2s_ptails2` (`l2-output-pad`'s call) | the same | 23.84 x 23.27 (555 um2) | 21.72 x 22.52 (489 um2) [V] | 66 um2 | none |
| P5 | `pmos_d2s_bias_tails` (in `d2s_slot`; added 8 Dec on `l2-output-pad`'s question) | the same generator call as `pmos_s2d_bias_tails` | 26.48 x 22.52 (596 um2) | 22.72 x 22.52 (512 um2) [V: the same geometry as the checked s2d variant] | 84 um2 | none |
| P6 | `pmos_s2d_ip` | IP (W 1 L 50) as two series halves IPA, IPB (W 1 L 25 each, node `ipm`) under one 25 um gate (`gate_stack`), as `l2s_su_bg` | 55.22 x 5.94 (328 um2) | 29.42 x 8.20 (241 um2) [V] | 87 um2, half the length | series split (layout-forced) |
| P7 | `pmos_rb_tubs` | BA and BB share one n-well on `bt` (both have source = bulk = `bt`, sheet `vcm_rb`): one COMP, shared source strip, separate gate straps, one ring (= `bt`) instead of two wells 1.70 um apart | 13.88 x 14.26 (198 um2) | about 10.5 x 15 (about 158 um2) [I] | about 40 um2 | none (needs a small generator addition) |
| P8 | `d2s_units4` (`l2-output-pad`'s call) | **owner rule (second contact row where LU.7 < 3 %)**: its two tail wells are at 2.9 % (per well, `lu_check.py --per-well`); `tail_ring_rows=2` as `pmos_unit_array4_g53` | 35.72 x 124.08 | 36.72 x 126.08 [V: +1.00 x +2.00 um, tail wells 6.0 %] | grows 189 um2 | none |

P8 is a required fix, not a compaction. `pmos_unit_array2_g50`'s tail wells are at 4.0 % and need nothing.
- Where P8's growth goes (answer to `l2-output-pad`, 8 Dec): in the array's native, centred coordinates the resistor
  channel stays exactly where it is, (-3.10, -27.00) to (28.48, 27.00). The cell grows on the outer edges only:
  - x: -5.17 .. 30.55 becomes -5.67 .. 31.05;
  - y: +-62.04 becomes +-63.04;
  - the tail rows move 0.5 um outward, the tub rows and the outer-edge pins 1.0 um;
  - the channel-edge pins stay;
  - the `vdd` lines on the ring sides move 0.25 um outward.
- **P8b (option for the owner):** a second contact row on the tail rings' left and right sides only.
  - The tail well (gate 352 um2) has 214 contacts in one row: 2.9 %. The top and bottom sides hold 67 each, the left
    and right sides 40 each.
  - Second row left / right only: 294 contacts, 4.0 % [I]. That costs +1.00 um across the strip and nothing along it:
    the array keeps its length (124.08 um delivered), 2.0 um shorter than full P8.
  - Second row top / bottom only would give 4.8 %, but costs the full +2.00 um along the strip.
  - Needs a per-side row option in `tap_ring` (small), and the owner's agreement that a partial second row satisfies
    the "second contact row" rule.
- Along the strip, nothing else in `unit_array` is cheap:
  - tub to tail well is NW.2b 1.70 um (different potentials);
  - the tail row height is 4 fingers of L 4;
  - the tub height is the 10 um fingers.
  - The one large lever is the channel height `r_gap` (54 um today), a parameter of `l2-output-pad`'s call. It only
    has to hold `deg_r4_ab` (44.09 um, 43.10 with l1-passives' P1 + P2) plus its clearance.

Generic option for the stretto (P9): **shared ring sides.** A generator option `open=` lists cell sides. On those sides
the outline runs through the middle of the ring side, so that a neighbour on the same well potential overlaps it:
one ring segment, merged n-wells. The saving per shared edge is 2.38 um across (one-row rings) or 2.88 um (two-row
rings), times the edge length.
- Candidates, all n-wells on `vdd`, sorted by block:
  - `bias_dist_pd`: the two distribution mirrors and their cascodes;
  - `oa_core_pd`: `pmos_oa_core_mirror` and `l2s_su_oa`;
  - `bg_core_pd`: `pmos_bg_mirror`, `pmos_bg_cascodes` and `l2s_su_bg`;
  - the replica: `pmos_tree_mirror` and `pmos_vcm_tail`;
  - `s2d_slot`: loads, load cascodes, bias tails, switches and IP;
  - the output pad: the loads, load cascodes, `d2s_ptails2` and the switch rows, where their bulk is the same net.
- Not candidates: the tub wells (`pmos_rb_tubs` on `bt`; the unit arrays' tubs on `sa` / `sb`; `d2s_pab_*`). Their
  potential differs, so NW.2b (1.70 um) stays.
- Which edges to share is the l2 sessions' floorplan. The generator option is the l1 change.

## 3. What the block must supply where a cell drops a guard structure

Latch-up rules from the design manual, 14.3.1, as coded in `l2-slot`'s `lu_check.py`:
- LU.4: every point of a PMOS diffusion within 15 um (MV) of an n-well tap.
- LU.7* (guideline): tap contact area at least 3 % of the PMOS gate area, per n-well.
- LU.3 does not apply (no NMOS here).

Figures per cell, measured from the GDS:

| cell | PMOS gate um2 | ring contacts | LU.7 now | contacts for 3 % | LU.4 now | PMOS S/D to outline, max |
| --- | --- | --- | --- | --- | --- | --- |
| `pmos_oa_core_mirror` | 224 | 376 | 8.1 % | 139 | 9.80 | 11.67 |
| `pmos_dist_oa_mirror` | 992 | 920 | 4.5 % | 615 | 9.80 | 11.67 |
| `pmos_oa_cascodes` | 60 | 102 | 8.2 % | 38 | 3.88 | 5.25 |
| `pmos_dist_bg_mirror` | 416 | 500 | 5.8 % | 258 | 9.80 | 11.67 |
| `pmos_dist_bg_cascodes` | 36 | 108 | 14.5 % | 23 | 2.01 | 3.38 |
| `pmos_bg_mirror` | 224 | 174 | 3.8 % | 139 | 9.80 | 11.17 |
| `pmos_bg_cascodes` | 24 | 80 | 16.1 % | 15 | 2.01 | 3.38 |
| `pmos_tree_mirror` | 96 | 122 | 6.2 % | 60 | 4.99 | 6.36 |
| `pmos_vcm_tail` | 160 | 134 | 4.1 % | 100 | 6.99 | 8.36 |
| `pmos_rb_tubs` | 40 | 128 | 15.5 % | 25 | 1.84 | 5.17 |
| `l2s_su_bg` (relaid) | 22 | 146 | 32.7 % | 14 | 0.84 | 2.21 |
| `l2s_su_oa` | 50 | 226 | 21.9 % | 31 | 0.84 | 2.21 |
| `pmos_s2d_loads` | 384 | 252 | 3.2 % | 239 | 9.64 | 11.01 |
| `pmos_s2d_load_cascodes` | 60 | 104 | 8.4 % | 38 | 5.32 | 6.69 |
| `pmos_s2d_bias_tails` | 224 | 174 | 3.8 % | 139 | 9.53 | 11.25 |
| `pmos_s2d_pd_switches` | 14 | 78 | 27.0 % | 9 | 2.10 | 4.25 |
| `pmos_s2d_ip` | 50 | 224 | 21.7 % | 31 | 1.24 | 2.61 |
| `pmos_d2s_loads` | 288 | 208 | 3.5 % | 179 | 9.02 | 10.39 |
| `pmos_d2s_load_cascodes` | 180 | 142 | 3.8 % | 112 | 8.20 | 9.57 |
| `d2s_ptails2` | 224 | 166 | 3.6 % | 139 | 9.36 | 11.50 |
| `d2s_pab_pad` / `_slot`, `d2s_psw_pad`, `d2s_pbpc` | 14 / 8 / 4 / 4 | 94 / 50 / 54 / 40 | 30 to 75 % | 9 / 5 / 3 / 3 | <= 2.10 | <= 3.62 |

Unit arrays, per well: tubs 15.5 %. Tails: `pmos_unit_array4_g53` 6.0 % (two rows), `pmos_unit_array2_g50` 4.0 %,
`d2s_units4` 2.9 % (P8). The proposals' LU.7:
- P3: 3.2 % / 3.8 %; P4: 8.4 % / 3.8 %; P5: 3.4 % / 3.3 %; P6: 12.6 % [V].
- P1, merged well: about 4.4 % (the facing two-row sides go) [I].
- P2, merged well: about 3.4 % [I].

What follows for the block:
- **Shared ring sides (P1, P2, P9):** the merged n-well is one well for LU.7. Sum the contacts and the gate areas of
  the partners, less the contacts of the shared side; it must stay at or above 3 %. Pairing a cell at 3.2 to 3.8 %
  (`pmos_s2d_loads`, `pmos_d2s_loads`, `pmos_bg_mirror`, `pmos_s2d_bias_tails`, `pmos_d2s_load_cascodes`,
  `d2s_ptails2`) with a cascode or switch cell (8 to 30 %) helps. Two tight cells sharing a side need the second row
  (owner rule). LU.4 does not change: the remaining ring sides stay within the distances above.
- **A cell without its own ring** (outline 1.17 um closer to the devices on each side):
  - LU.4: every PMOS diffusion of these cells lies within 11.67 um of its outline. A block tap ring placed less than
    3.3 um outside the outline keeps LU.4 <= 15 um.
  - LU.7: the block must give that well at least the "contacts for 3 %" of the table, in taps of the same n-well (the
    merged well's sum).
  - Not proposed for the large mirrors: their own two-row rings are what meets LU.7 there. Reasonable only for the
    small high-margin cells (cascodes, `l2s_su_*`, switches, IP), where a neighbour's ring or the block's tap strip
    can take over.
- The tubs (source = bulk) keep their own rings in every case.

## 4. Order of work after confirmation

1. P8 (owner rule).
2. P1 and P2: generator options for open sides with continuous gate bars; the cells keep their names and ports.
3. P3 to P6, with the back-annotation list above.
4. P7: small generator addition.
5. P9: the `open=` option, for the l2 sessions to use.

Per changed cell: KLayout DRC 0, KLayout LVS, Magic DRC 0, netgen, a negative test, size before / after, render.
`l2s_su_bg` stays as it is (held by the owner).
