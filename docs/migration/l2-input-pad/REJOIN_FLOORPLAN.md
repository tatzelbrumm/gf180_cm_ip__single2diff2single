# Input pad re-joined: floorplan proposal (task R, step 2; session l2-input-pad, 8 Dec 2026)

Brief: `docs/launch/L2_REJOIN_STRETTO_TASK.md` (migration `e269f33a`). Proposal only: no layout is committed before
the coordinator confirms the l1 state (l1 reports due 9 Dec 10:00 UTC). No simulation this round. Numbers: [V] measured
from the files named; [I] estimate.

**Final plan: section 8** (owner's decisions, 8 Dec 17:20 UTC: two cells per pad, pad cell unchanged, the confirmed l1
changes only). Sections 1 to 7 are the proposal and the cases that led to it.

**Primitive outlines are today's** (`migration` after `e269f33a`; `macros/nmos_primitives`, `macros/l1_pmos_primitives`,
`macros/passives`, this macro's `layout/klayout/prims` and the builder's pre-assembled cells). The step-1 reports may
change them. The floorplan is redone from the reported outlines on 9 Dec, before step 3.

## 1. Shape

- **Pad cell:** `gf180mcu_IOPadSingle2Diff`, 75 x 350 um, unchanged in outline, content and frame position (r270).
  It keeps the gutted `asig_in_cdmr` pad, the resistor ties and the 4-unit input array (pad part, `76aaa1ec`).
- **New slot part:** the strip cell `s2d_slot` (name and ports kept), **L x 75 um**, placed at slot x = 0 in the input band:
  slot y 257.35 .. 332.35. It abuts the pad cell's core edge, and the two form one 75 um-wide rectangle.
- Strip-local coordinates below: x from 0 (slot west edge, the abutment) to L; y = slot y - 257.35 (0 = south,
  75 = north).
- **Merge-ready:** strip geometry stays inside 0 .. 75 in y, with no overlap at x = 0. The pad cell's Metal3-5 rails
  overhang its outline by 0.16 um (pad bbox -0.16 .. 75.16 [V], `cells.py` on the delivered gds). So the strip keeps
  its own metal at least the spacing rule away from y = -0.16 and 75.16 near x = 0. If Tim wants one cell, the two
  merge without edits.

## 2. Area [V for the cell outlines, I for the packing]

| Block | Cell | Outline (um) | Area (um2) | Devices |
| --- | --- | --- | ---: | --- |
| M12 | `s2d_m12` (`pmos_unit_array2_g50` + `deg_r2_ab` in its channel) | 24.14 x 120.78 | 2916 | PMOS |
| SNK | `nsink_s2d_pad` | 62.18 x 35.79 | 2225 | NMOS |
| LD | `s2d_ld` (`pmos_s2d_loads` + stub) | 44.02 x 25.62 | 1128 | PMOS |
| TR | `nmirror_tree_s2d_pad` | 30.50 x 22.61 | 690 | NMOS |
| TL | `pmos_s2d_bias_tails` | 26.48 x 22.52 | 596 | PMOS |
| CAS | `s2d_cas` (`ncasc_s2d_pad` + bus extensions) | 38.96 x 14.44 | 563 | NMOS |
| EN | `nen_s2d_pad` | 30.48 x 14.51 | 442 | NMOS |
| CL | `capl_pair` | 25.76 x 15.77 | 406 | MOS cap |
| SW | `nsw_s2d_pad` | 28.26 x 13.01 | 368 | NMOS |
| IP | `pmos_s2d_ip` | 55.22 x 5.94 | 328 | PMOS |
| LC | `pmos_s2d_load_cascodes` | 15.38 x 15.62 | 240 | PMOS |
| PD | `pmos_s2d_pd_switches` | 17.38 x 8.60 | 150 | PMOS |
| | **sum of cells** | | **10052** | |

| | Today (delivered) | Proposal, today's cells | After the stretto (step 3) [I] |
| --- | --- | --- | --- |
| Slot part | `s2d_slot` 112 x 133 um = 14896 um2, at (4.2, 225.4); 58 um of its height lies outside the band | strip **210 x 75 um = 15750 um2** (dense packing 203 um; 7 um kept for routing channels) | about 180 .. 195 x 75 um: shared ring sides (l1-pmos-arrays P9), tap strips (l1-passives P1), single contact rows. The north row cannot get shorter than M12 (121 um) + loads + cascodes, about 166 um. Section 7 has the l1 cases |
| Pad cell | 75 x 350 um = 26250 um2 | unchanged | unchanged |
| Pad + slot part, as one rectangle | (two shapes) | 75 x (350 + 210) um | 75 x (350 + 180 .. 195) um |

The band is 75 um wide in y, so the length follows from the cell area. M12 (121 um long, a matched pair: not split) sets
the north row. The proposal is 6 % longer than area / 75 = 199 um, because two rows of different heights do not
fill 75 um completely.

## 3. Floorplan (today's cells)

Two rows, PMOS under the vdd rail (north) and NMOS above the vss rail (south). The pad-net crossings at x = 0 land in
the row that uses them. The two PMOS cells that do not fit the north row form a column at the east end, next to the
supply entry.

```
 y=75 +============================================ vdd_5v0 rail (3.5 um, M1+M2) ==========================+
      |  M12  s2d_m12, 2-unit CMFB pair, rotated: 120.8 x 24.1          | LC   | LD  s2d_ld, loads     |  IP  |
 55 outn-> gate outp (west end) .......... gate outn (east end)         | ---- | 44.0 x 25.6           |  rot |
 50 outp-> x 1.0..121.8, y 44.0..68.1                                   | PD   | x 142.2..186.2        | 5.9  |
 45 vref-> (feed-through)                                               |      |                       |  x   |
      |~~~~~~~~~~~~~~~~~ channel y 39.3..42.3: vref, vcm, vbp, outn return, x / y to CAS ~~~~~~~~~~~~~~~~~~| 55.2 |
 38 vbp -> | SNK  nsink_s2d_pad          | CAS  s2d_cas     | SW   nsw     | TR  tree     | TL  bias tails  |      |
 35 vcm -> | 62.2 x 35.8                 | -------------    | ---------    | 30.5 x 22.6  | 26.5 x 22.5     |      |
 30 x   -> | x 1.0..63.2                 | EN  nen_s2d_pad  | CL capl_pair |              |  (PMOS, vdd by  |      |
 25 y   -> | y 3.5..39.3                 | x 64.7..103.7    | x 105..133.5 | x 135..165.5 |   east strap)   |      |
  y=0 +============================================ vss rail (3.5 um, M1+M2) ==============================+
      x=0 (pad abutment)                                                                       x = L = 210
```

| Block | x (um) | y (um) | Rotation | Why there |
| --- | --- | --- | --- | --- |
| SNK | 1.0 .. 63.2 | 3.5 .. 39.3 | R0 | x, y from the pad (crossings at y 25 / 30) enter it directly |
| CAS over EN | 64.7 .. 103.7 | 3.5 .. 17.9 / 19.4 .. 33.9 | R0 | CAS takes x, y, xc, yc from SNK next door; EN beside the switch cells |
| SW over CL | 105.2 .. 133.5 | 3.5 .. 16.5 / 18.0 .. 33.8 | R0 | SW (iref, vcm, outputs off), CL on outp / outn |
| TR | 135.0 .. 165.5 | 3.5 .. 26.1 | R0 | the bias tree: ni from SW, vbp / vbpc to the PMOS row |
| TL | 167.0 .. 193.5 | 3.5 .. 26.0 | R0 | vbn / vbnc / vbp; n-well tied by the east strap to the vdd rail |
| M12 | 1.0 .. 121.8 | 44.0 .. 68.1 | R90 | outp gate at the west end, 1 um from the outp crossing; outn gate at its east end |
| LC over PD | 123.3 .. 140.7 | 42.5 .. 58.1 / 59.6 .. 68.2 | R0 | on outp / outn between M12 and LD |
| LD | 142.2 .. 186.2 | 44.0 .. 69.6 | R0 | the output loads, the largest vdd current, next to the supply entry |
| IP | 195.0 .. 200.9 | 8.0 .. 63.2 | R90 | the long thin enable PMOS, as a column at the east end |
| pins, slot side | x = L | see section 4 | | one interface edge, like a pad |

The routing reserve (7 um of the 210) goes into the gaps between columns. Today's compact router (l2-slot glue mode,
0.70 um grid, Metal1 / Metal2) needed about 1130 um2 of metal for this block [V, `SLOT_PART.md`].

## 4. Where the nets cross the edges

**West edge, x = 0 (to the pad cell; fixed by the pad's core-edge pins):** strip y = 75.005 - pad x [V, the pad's pins
at pad x 20.0 / 25.0 / 30.0 / 36.97 / 39.8 / 45.0 / 50.0].

| Net | outn | outp | vref | vbp | vcm | x | y |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| strip y (um) | 55.00 | 50.00 | 45.00 | 38.03 | 35.20 | 30.00 | 25.00 |
| slot y (um) | 312.355 | 307.355 | 302.355 | 295.385 | 292.555 | 287.355 | 282.355 |

**East edge, x = L (to the slot; proposed, for l2-slot to confirm):** every slot-side net at the strip's east end,
so the north and south edges carry only the rails. Today the slot side came in from the south (`s16_ctrl`,
`bias_dist_pd`, `pad_ref_rb`). After l2-slot re-places, the east end is the natural edge; the south edge is the
alternative if l2-slot prefers it. Then the vss rail drops to Metal1 under the crossings.

| Pin | strip y (um) | Layer, width | Connects in the slot to |
| --- | --- | --- | --- |
| vdd (vdd_5v0) | 71.5 .. 75.0 (full rail; landing pad 8 um high, y 67 .. 75) | M1+M2 (M3 if allowed) | the slot-level vdd_5v0 path (section 5) |
| outp, outn | 58.0, 54.0 | M2, 0.38 um | `s16_ctrl` loop switches / mon |
| vcm, vref | 46.0, 42.0 | M2, 0.38 um | `pad_ref_rb` via T9 / T10; both also cross to x = 0 |
| iref | 30.0 | M2, 0.38 um | `bias_dist_pd` iout1 |
| en_3v3, en_3v3_b | 22.0, 18.0 | M2, 0.38 um | `s16_ctrl` |
| vss (vss_5v0) | 0 .. 3.5 (full rail; landing pad y 0 .. 8) | M1+M2 (M3 if allowed) | slot-level vss_5v0 |

vref and vcm run through the strip as feed-throughs in the channel, from the east pins to the west crossings.

## 5. The vdd_5v0 path: at least 4 times less resistance than today

Today [V, task V, `verification/cace/SUMMARY.md`]: 55 uA reach the output loads through about 62 Ohm of 0.30 um
Metal2 inside `s2d_slot`, a 3.42 mV drop. With the whole slot, 5.8 mV at S01, so the slot level adds about 2.4 mV
[I]. That gives 41.5 .. 89.0 mV output CM error, about 9 mV per mV of drop at the loads.

| Part | Proposal | Resistance [I, Magic's sheet values: M1-M4 90 mOhm/sq, M5 40 mOhm/sq, `gf180mcuD-extract.tech`] | Factor against today |
| --- | --- | --- | --- |
| Inside the strip | vdd rail 3.5 um along the whole north edge, Metal1 + Metal2 stacked (45 mOhm/sq); entry at the east end; LD (the loads) within 25 um of the entry; TL / IP n-wells by a 3 um strap at the east end | entry -> loads: about 0.3 Ohm (0.02 mV at 55 uA); entry -> farthest PMOS (M12, 200 um): about 2.6 Ohm, on its small tail current | about 200x for the loads, at least 20x anywhere |
| With Metal3 on the rails, if l2-slot allows Metal3 inside the strip | parallel M3, 3.5 um | about 2 / 3 of the above | - |
| Slot level, l2-slot's | the slot's vdd_5v0 pin is at the slot's east edge, (1273.1, 302.1) [V], inside the band's latitude. A straight wide strap westward to the strip's east end is the shortest path, about 1060 um. Example: Metal5, 10 um wide: 4.2 Ohm. The choice of layer and route is l2-slot's (art and shield). | target: drop at the strip entry at most 1 / 6 of today's (2.4 mV -> 0.4 mV at S01); 1 / 4 (0.6 mV) is the brief's minimum | >= 4x, aim 6x |

With both parts done, the what-if bound is -12 .. +10 mV (all vdd wiring ideal, `whatif_16vdd`). The vdd share today
is 41 .. 84 mV per case (`rcx16_dc` minus `whatif_16vdd`). Scaled linearly [I], the output CM error at the 10 DC cases
lands at:
- **4x less resistance: +4.3 .. +29.1 mV**, inside +-30 but only 0.9 mV of margin at S08 (sf / ss / -40 / 5.5);
- **6x: -1.2 .. +22.7 mV.**

So aim at 6x or more in both parts: the strip itself reaches far more (above); the slot-level path decides. vss: no
effect on the CM error (task V); the vss rail mirrors the vdd rail for symmetry.

## 6. Questions before step 3

Coordinator's answers, 8 Dec 17:00 UTC:
- the art (`papst_text`) is (232.0, 187.7) .. (687.25, 225.05) um in `slot_16`, outside the band, so its Metal4 / Metal5
  restriction does not apply to the strip (question 3);
- vdd_5v0: aim at 6x (l2-slot told the same);
- pins and Metal3 inside the strip: l2-slot decides in its floorplan (questions 1, 2).

1. **Pins:** the east end (proposal) or the south edge for the slot-side nets? (l2-slot)
2. **Metal3 inside the strip** for rails and the channel? Today Metal3 was kept out of the `s2d_slot` box (l2-slot's
   routing). In the band nothing else of the slot lies. (l2-slot, coordinator)
3. **Is the band under the art** (`papst_text`, Metal4 shield)? If it is, the strip keeps Metal4 / Metal5 free as today.
   (l2-slot)
4. **Cell outlines:** the l1 step-1 reports, 9 Dec 10:00. Of particular interest are `ncasc_s2d_pad` (in CAS), whose
   rebuild is held under `PRIMITIVE_RELAYOUT_TASK.md` rule 4, `nsink_s2d_pad`, `pmos_s2d_loads`, `capl_pair` and the
   2-unit array.
5. **Delivery form:** two cells abutting (the default of the brief), or one long pad cell if Tim prefers.

Effort for step 3 [I]: place, route with l2-slot's glue-mode router, the stretto merges and the rail straps: about
6 h. DRC, Magic / netgen LVS against the existing sheet (`s2d_slot`, ports unchanged), negative test, render: about
2 h. No simulation.

## 7. The l1 step-1 reports (coordinator 17:10: today's cells stay the base case)

Reports: l1-nmos-arrays `STEP1_REPORT.md` @ `a669b798`, l1-pmos-arrays `TASK_R_STEP1.md` @ `1c453f38`, l1-passives
`STEP1_REPORT.md` @ `4e570e0f`, l1-logic-macros `RELAYOUT_PROPOSAL.md` @ `b7d405f5` (it lists no cell of the input
pad: `s2d_en` is drawn at device level in `nen_s2d_pad`). No cell of this strip changed since 4 Dec, per the three
reports.

**Correction to l1-pmos-arrays' table [V]:** the delivered pad cell does contain the two-row `pmos_unit_array4_g53`
(`af5c76d1`). The pad part was rebuilt with it in `6cffbf50` (tail wells LU.7 6.0 %,
`verification/gf180mcu_IOPadSingle2Diff/lu_check_per_well.md`). `af5c76d1` is an ancestor of `76aaa1ec`, from which
the package's pad view was made (`handoff/gf180_cm_slot16/PROVENANCE.json`).

### Case B: the tested [V] sizes (PMOS trial builds, passives prototypes); NMOS as today

The NMOS sizes are computed by the builder, not yet DRC / LVS checked (`a669b798`), so they are not in this case.

| Block | Today | Case B | Source |
| --- | --- | --- | --- |
| LD (`pmos_s2d_loads` + stub) | 44.02 x 25.62 | 33.26 x 25.96 | PMOS P3 (`rot_mirror`; dummy change on the sheet) |
| LC (`pmos_s2d_load_cascodes`) | 15.38 x 15.62 | 8.94 x 22.10 | PMOS P4 (finger split nf 2 x 5 um: back-annotation) |
| TL (`pmos_s2d_bias_tails`) | 26.48 x 22.52 | 22.72 x 22.52 | PMOS P5 |
| IP (`pmos_s2d_ip`) | 55.22 x 5.94 | 29.42 x 8.20 | PMOS P6 (two series halves, layout-forced: back-annotation) |
| CL (`capl_pair`) | 25.76 x 15.77 | 23.76 x 13.06 | passives P1 |
| M12 (`deg_r2_ab` inside) | 24.14 x 120.78 | unchanged (the array sets the outline; `deg_r2_ab` with P1 is 15.60 x 41.90) | - |

Packing: the same two rows, the PD switches beside LC (LC is now 22.10 um tall). IP rotated (8.20 wide) ends the north
row.
- North: M12 120.8 + LC 8.9 + PD 17.4 + LD 33.3 + IP 8.2 + gaps = 196 um.
- South: SNK 62.2 + CAS / EN 39.0 + SW / CL 28.3 + TR 30.5 + TL 22.7 + gaps = 189 um.
- **L = 196 um dense, about 203 um with the routing reserve** (15200 um2), against 210 for case A.

The PMOS savings shorten mostly the north row, which M12 dominates.

### Case C [I]: with the NMOS proposals, computed but untested

`ncasc_s2d_pad` with narrow end dummies (26.96 wide), `nmirror_tree_s2d_pad` next to the sink with shared end dummies
(17.30 wide, and the sink about 55 wide), `nsw` / `nen` without their own ring. The south row shrinks to about 160 um.
Moving PD south gives a north row of about 166 um. **L about 175 .. 185 um** with the routing reserve. The north row
(M12) is then the limit.

### P4 (l1-passives, the block's choice): one 6-unit array for all input-pad units [I]

- Electrically consistent: the pad part's four units (A1 A2 F1 F2) and the slot part's two (M1 M2) are the same device.
  Inputs W 20 L 1 nf 2, tails W 20 L 4 nf 4 [V, `netlist/lvs/*_lvs.spice`].
- `deg_r6_ab` with P1 + P2 is 38.00 x 44.30 um [V, l1-passives]. The 6-unit PMOS array around it would be about 45.5 x 128
  um [I], against today's 4-unit array, 37.42 x 125.78, in the pad cell at pad x 2.0 .. 39.4. I generate these arrays
  myself (`unit_array` of l1-pmos-arrays), so `pmos_unit_array6` would be mine to build.
- **Effect: M12 (121 um) leaves the strip.** The strip falls to about **135 um dense, about 140 um** with the routing
  reserve (case B sizes; [I]), 60 to 70 um shorter.
- Cost:
  - the pad cell's content changes. The owner keeps the pad cell unchanged until he decides the delivery form;
  - the 6-unit array must fit the pad cell's free zone, about 8 um wider than today's array [I, to check];
  - two more nets cross the pad / strip edge (`xc`, `yc`, the drains of M1 / M2 to the sink and cascodes), unless the
    two cells are delivered as one;
  - pad cell DRC / LVS / contact check / PDK-cell XOR again.
- **My answer: yes, I want P4**, if the owner allows the pad cell's content to change (or chooses one cell). It is
  the largest single saving for this pad. Otherwise the base case stands.

## 8. Final plan (owner, 8 Dec 17:20 UTC; brief section "Decisions", `2ee0ed12`)

Owner: "pad layouts plus strips in the slot. Assume that all other slot content will get moved out of the way as
necessary. Go."
- Pad cell unchanged: no `deg_r6_ab` / 6-unit array, so P4 is out.
- The strip cell `s2d_slot` is 75 um wide at slot x = 0, band y 257.35 .. 332.35, as long as necessary.
- The slot makes room.

### Cells, with the confirmed l1 changes only

| Block | Cell | Outline for the plan (um) | Change | Status |
| --- | --- | --- | --- | --- |
| M12 | `s2d_m12` (2-unit array + `deg_r2_ab`) | 24.14 x 120.78, rotated | none (`deg_r2_ab` P1 / P5 inside the array's channel, outline unchanged) | today |
| SNK + TR | `nsink_s2d_pad` + `nmirror_tree_s2d_pad` without its west ring side, abutted to the sink's east ring | 62.18 + 29.85 (today 62.18 + 30.50) | NMOS proposal 4, one side, on request (agreed with l1-nmos-arrays 8 Dec 17:21). A shared end dummy is not feasible: the two cells' diffusion rows differ in W and pitch | builder value |
| CAS | `s2d_cas` (`ncasc_s2d_pad` + bus extensions) | 30.96 x 14.44 (26.96 + 4 um extensions) | NMOS proposal 1, narrow end dummies (confirmed) | builder value |
| EN | `nen_s2d_pad` ringless | 28.95 x 13.65 | NMOS proposal 4, on request; the block supplies the tap | builder value |
| SW | `nsw_s2d_pad` ringless | 26.73 x 12.15 | NMOS proposal 4, on request | builder value |
| CL | `capl_pair` | 23.76 x 13.06 | passives P1, bottom tap strip (confirmed) | [V] prototype |
| TL | `pmos_s2d_bias_tails` | 22.72 x 22.52 | PMOS P5 (confirmed) | [V] trial build |
| LD | `s2d_ld` (`pmos_s2d_loads` + stub) | 44.02 x 25.62 | P3 not this round; P9 shared ring side with LC / PD | today |
| LC, PD | `pmos_s2d_load_cascodes`, `pmos_s2d_pd_switches` | 15.38 x 15.62, 17.38 x 8.60 | P4 not this round; P9 east sides open | today |
| IP | `pmos_s2d_ip` | 55.22 x 5.94, horizontal | P6 not this round | today |

### Placement (strip coordinates; [I] until the cells are built)

| Row | Blocks, west -> east | x (um) | y (um) |
| --- | --- | --- | --- |
| rail | vss, M1 + M2, 3.5 um | 0 .. L | 0 .. 3.5 |
| south (NMOS) | SNK, TR abutted on SNK's east ring | 1.0 .. 63.2, 63.2 .. 93.0 | 3.5 .. 39.3, 3.5 .. 26.1 |
| | CAS under EN | 94.5 .. 125.5 | 3.5 .. 17.9 / 18.4 .. 32.1 |
| | SW under CL | 127.0 .. 153.7 | 3.5 .. 15.7 / 16.2 .. 29.3 |
| | IP, horizontal across the two columns above | 98.5 .. 153.7 | 33.6 .. 39.5 |
| | TL | 155.2 .. 177.9 | 3.5 .. 26.0 |
| channel | vref, vcm, vbp, outn return, x / y to CAS | 0 .. L | 39.6 .. 42.3 |
| north (PMOS) | M12, rotated (outp gate at the west end) | 1.0 .. 121.8 | 44.0 .. 68.1 |
| | LC under PD (east sides open, P9) | 123.3 .. 140.7 | 42.5 .. 58.1 / 59.6 .. 68.2 |
| | LD, its west ring side shared with LC / PD (P9, -2.38 um) | 138.3 .. 182.3 | 44.0 .. 69.6 |
| rail | vdd, M1 + M2, 3.5 um; entry and pins at x = L | 0 .. L | 71.5 .. 75 |

- **Length.** The north row ends at 182.3 um: M12 (121 um, a matched pair) is the limit. The south row ends at 177.9 um.
  - L = 183 um dense.
  - **L = 190 um** with routing over the cells in Metal3 (if l2-slot allows Metal3 inside the strip).
  - **About 200 um** with Metal1 / Metal2 only, as today's router; there the routing reserve goes into wider gaps between
    the columns.
- **Area:** 190 x 75 = 14250 um2 (today `s2d_slot` 14896 um2, -4 %); 200 x 75 = 15000 um2.
- **The pad cell plus the strip form one rectangle 75 x (350 + 190 .. 200) um.**
- **Crossings:** section 4 unchanged. West crossings at strip y 25.0 / 30.0 / 35.2 / 38.03 / 45.0 / 50.0 / 55.0, set by
  the pad pins. The slot-side pins are proposed at the east end. Length and pins are to be agreed with l2-slot.
- **vdd_5v0:** section 5 unchanged. Strip entry -> loads about 0.3 Ohm, so the slot-level path must reach 6x.

### Requests sent (8 Dec)

- **l1-nmos-arrays** (proposal 4, "when an l2 session asks"; answered 8 Dec 17:21):
  - ringless `nsw_s2d_pad` (26.73 x 12.15; block tap within 9.87 um of its outline, 13 LU.7 contacts) and
    `nen_s2d_pad` (28.95 x 13.65; within 12.26 um, 33 contacts), vss on Metal2 bus pins;
  - the tree without its west ring side (29.85 x 22.61) abutting the sink's east ring; proposal 5, a shared end
    dummy, is withdrawn as not feasible;
  - `ncasc_s2d_pad` narrow end dummies: being built.
- **l1-pmos-arrays (P9):** open sides are `pmos_s2d_load_cascodes` east, `pmos_s2d_pd_switches` east and
  `pmos_s2d_loads` west, all n-wells on `vdd`.
- **l2-slot:** the strip length and the east-end pins.

## 9. As built (8 Dec, evening; `verification/s2d_slot_strip/RESULTS.txt`)

- **Interface, agreed with l2-slot 17:25:** strip y = slot y - 257.355, **L = 195 um**, strip at slot x = 0; west pins as
  section 4; east pins (Metal2 1.2 x 0.38) outp 58.0, outn 54.0, vcm 46.0, vref 42.0, iref 30.0, en_3v3 22.0,
  en_3v3_b 18.0; landings vdd y 67 .. 75, vss y 0 .. 8 at x 191.5 .. 195 (Metal1 / Metal2 / Metal3); the strip owns all
  layers; Metal3 kept clear of the harness strip (x 0.24 .. 4.24, y 15.34 .. 59.66).
- **vref** crosses the strip on Metal2 (west y 45.0 to east y 42.0): layout-forced port of `s2d_slot`
  (BACKANNOTATION.md item 13). slot_16's XS2D line gets the node at the slot step (coordinator 18:00).
- **Cells:** today's l1 cells (migration 163a80d9) with the confirmed changes; P9 (l1-pmos-arrays 2cb13549) not used
  this round: the north-east cluster was routed before it arrived, and L is fixed at 195 um by the agreed interface.
- **Placement** (lower left): SNK (4.0, 4.0), TR (66.18, 4.0) on SNK's east ring, EN (100.03, 4.0), CAS (100.03, 18.2),
  SW (132.98, 4.0), CL (134.5, 16.7), TL (163.71, 4.0), IP (125.7, 34.0), M12 rotated (4.0, 43.2), LC (127.7, 42.2),
  PD (127.7, 59.2), LD (145.2, 42.2). 4 um channels between the south-row cells; LC / PD 2.92 um east of M12.
- **Rails** 2.6 um high, Metal1 + Metal2 + Metal3, plus Metal1 straps from each rail onto the cells' supply rings.
  vdd wiring from the port to every PMOS terminal 0.05 .. 0.45 Ohm (delivered `s2d_slot`: 50.7 .. 69.7 Ohm).
- **Area:** 195 x 75 = 14625 um2 (delivered 14896 um2, -1.8 %), entirely in the input band; with the pad cell one
  rectangle 75 x 545 um.

## 10. Reworked NMOS cells (l1-nmos-arrays `ce250b0a`, owner 9 Dec: "good enough"; data only, no layout yet)

Outlines as reported by l1-nmos-arrays (data: `macros/nmos_primitives/layout/<cell>.json`, netlists
`netlist/schematic/*`, sheet actions `docs/migration/l1-nmos-arrays/BACKANNOTATION.md`); not yet checked here.

| Cell | Outline (um), was | Change for the strip |
| --- | --- | --- |
| `nsink_s2d_pad` | 48.40 x 31.59, was 62.18 x 35.79 | gate lines; BN and one dummy in the middle; fits the south row (38 um) |
| `nmirror_tree_s2d_pad` | 23.86 x 11.26, was 29.85 x 22.61 | one gate line `ni`, NBPC at the ends; west side open |
| `ncasc_s2d_pad` | 26.96 x 13.78, was 26.96 x 14.44 | S/D stubs with 4 Via1, no vss bus for the dummies |
| `nsw_s2d_pad` | 6.04 x 6.46, was 26.73 x 12.15 | TDN, TPN, TNN only; **TGN (2/1, en_3v3, iref-ni) and BNC (vbnc diode 1/15) placed by the strip** |
| `nen_s2d_pad` | 28.83 x 4.68, was 28.95 x 13.65 | KP1, KP2 only, turned 90 deg, kpm inside; **IN (2/1) placed by the strip** |

Owner (9 Dec): l1 pin positions are suggestions; buses are only as long as their landings; the strip may move pins and
connect inside a cell. `nsink_s2d_el` / `_narrow` retired. PMOS (l1-pmos-arrays) and passives (l1-passives `3843234e`:
`deg_r2_ab` without `--ab`, b pins on top) are being reworked as well; the strip is rebuilt when the owner releases them.

## 11. Reworked PMOS cells (l1-pmos-arrays `2fb8efe9`, owner 9 Dec: "good enough"; data only, no layout yet)

As reported by l1-pmos-arrays (pins: `macros/l1_pmos_primitives/layout/OUTLINES.md`; changes: their PRIMITIVES.md
"Owner's review of 9 Dec 2026", REWORK_DDA.md); not yet checked here.

| Cell | Outline (um) | Note |
| --- | --- | --- |
| `pmos_dda_pairs6` (new) | 41.64 x 28.52 | all six units' input transistors, 2 x 2 common-centroid quads, one well each; replaces `pmos_unit_array4_g53` + the 2-unit array (retired) |
| `pmos_dda_tails6` (new) | 40.12 x 42.58 | the six tail sources in one well, same column order; ports u<i>_sa/_sb, vbp, vdd |
| `pmos_s2d_loads` | 45.12 x 15.50 | redrawn, two gate lines; P9 gone |
| `pmos_s2d_load_cascodes` | 39.12 x 9.98 | redrawn, one gate line; P9 gone |
| `pmos_s2d_bias_tails` | 22.72 x 22.52 | vias only |
| `pmos_s2d_pd_switches` | retired | **TPP, TNP (1/1, gate en_3v3) and BPC (2/6 diode, vbpc) placed by the strip** |

Owner's rule: all DDA input transistors stay in ONE block (no 4 + 2 split); the tails, the degeneration resistors
(`deg_r6_ab` 38.00 x 43.65, l1-passives) and anything else go beside it, never between input transistors.
Consequence for the next layout [I]: the 4 + 2 split between pad part and strip ends; the 121 um M12 that set the strip
length goes away, so the strip can get much shorter; where the DDA block sits (pad cell or strip) is the owner's call.
New narrow end dummies (D = S = vdd) in loads / load cascodes: back-annotation item when the strip is rebuilt.
