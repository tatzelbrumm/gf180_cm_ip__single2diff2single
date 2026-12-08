# Input pad re-joined: floorplan proposal (task R, step 2; session l2-input-pad, 8 Dec 2026)

Brief: `docs/launch/L2_REJOIN_STRETTO_TASK.md` (migration `e269f33a`). Proposal only: no layout is committed before
the coordinator confirms the l1 state (l1 reports due 9 Dec 10:00 UTC). No simulation this round. Numbers: [V] measured
from the files named; [I] estimate.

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
| Slot part | `s2d_slot` 112 x 133 um = 14896 um2, at (4.2, 225.4); 58 um of its height lies outside the band | strip **210 x 75 um = 15750 um2** (dense packing 203 um; 7 um kept for routing channels) | about 175 .. 190 x 75 um (13100 .. 14300 um2): shared guard rings / tap rows between abutting cells, single contact rows (owner 3 Dec); the l1 step-1 savings not counted |
| Pad cell | 75 x 350 um = 26250 um2 | unchanged | unchanged |
| Pad + slot part, as one rectangle | (two shapes) | 75 x (350 + 210) um | 75 x (350 + 175 .. 190) um |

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
