# DDA units split: input pairs and tail sources (owner review, 9 Dec)

Owner, 2026-12-09, on the unit arrays / stacks:
- "for matching, the degraded differential input pairs must be close together and match. the stacks combining input
  transistors and cascoded sources must be broken up into separate primitives."
- `pmos_unit_array6` / `4` / `4_g53`: "the large gap makes absolutely no sense. What are the unit arrays? They should
  probably be as close together as possible. more than just 1 via per connection where possible"
- `pmos_unit_stack2` / `4`: "get rid of the long vertical metal2 lines at the sides of the macro."
- `d2s_units4`: "what is this for?!?"

Generator: `scripts/primitives/pmos_dda.py` (`dda_pairs`, `dda_tails`); entries in `pmos_build.py`. Not reviewed by
the owner yet.

## What the unit arrays were

The PMOS devices of N units `unit_r2` of the pads' DDA (degenerated differential pairs): per unit an input pair
Ma (gate `u<i>_gp`, drain `u<i>_y`, source = bulk = `u<i>_sa`) and Mb (`u<i>_gn`, `u<i>_x`, `u<i>_sb`), W 20 L 1,
each in its own n-well, and two tail current sources Ta (drain `sa`), Tb (drain `sb`), gate `vbp`, W 20 L 4, source
`vdd`. The 150 kOhm degeneration resistor of each unit sits between `sa` and `sb`. Input pad: 6 units (A1, A2, F1,
F2, M1, M2); output pad: 4 units (XA, XB, XC1, XC2).

The old cells put pairs and tails of all units into one cell, with a free channel (46.5 to 54 um) between the two
halves for `l1-passives`' resistor arrays (`unit_array`), or the tails of both halves in one stack between the tub
rows (`unit_stack`). **`d2s_units4`** is `l2-output-pad`'s 4-unit array of the output pad (units XA, XB, XC1, XC2),
the `unit_array` with a 54 um resistor channel, built here on its call with two-row tail ring sides (task R P8b).

All seven (`pmos_unit_array6`, `pmos_unit_array4`, `pmos_unit_array4_g53`, `d2s_units4`, `pmos_unit_stack6` / `4` /
`2`) are **retired** (kept buildable until the l2 sessions have moved). Replacement per pad: input pad
`pmos_dda_pairs6` + `pmos_dda_tails6` (or `4` + `2` of each), output pad `pmos_dda_pairs4` + `pmos_dda_tails4`.

## Placement pattern (both cells)

Units in pairs (u, v) = (2k, 2k+1); each pair is a 2 x 2 quad:

    u.a  v.b      top row (pairs) / upper stack (tails)
    v.a  u.b      bottom row / lower stack

Each unit's a and b sit on a diagonal of its quad: they are nearest neighbours, and their centroid is the quad
centre, so a linear gradient in x or y cancels **per unit** (the old stacks cancelled it only per unit pair). Pair 0
(u0, u1) is the innermost quad (N = 6: quads (u2, u3) | (u0, u1) | (u4, u5)). Both cells use the same columns,
so a unit's tails lie under its input devices when the tail cell is placed under the pair cell.

## `pmos_dda_pairs<N>`: input pairs

One tub per device (2 fingers of 10 um, L 1, its own n-well, the n+ ring = its source), the bottom row mirrored
so that the gate straps face outwards; rows and columns at the n-well spacing (NW.2b_MV 1.70 um), no gap. The
devices share no net, so the cell has no routing. Each terminal has a Metal2 landing pad with **4 vias**, labelled
with its net (36/10): gate (1 x 4 along the strap), drain (4 along the drain strip's outer end), source (2 x 2 on the
source-to-ring Metal1). The pads sit at the outer end of each tub (top row near the N edge, bottom row near the S
edge); the l2 sessions connect there or anywhere on the net. No pin lines.

| cell | size (um) | ports (per unit i, in this order) |
| --- | --- | --- |
| `pmos_dda_pairs6` | 41.64 x 28.52 | `u<i>_gp u<i>_gn u<i>_x u<i>_y u<i>_sa u<i>_sb`, i = 0..5 |
| `pmos_dda_pairs4` | 27.76 x 28.52 | same, i = 0..3 |
| `pmos_dda_pairs2` | 13.88 x 28.52 | same, i = 0, 1 |

Per unit: a and b 6.94 um apart in x and 13.78 um in y (centre to centre). Pin coordinates: `layout/<cell>.json`.
Example `pmos_dda_pairs4` (origin lower left): top row `u0_gp (3.47, 26.65)`, `u0_y (3.47, 25.15)`,
`u0_sa (1.575, 25.65)`, `u1_gn / u1_x / u1_sb` at x 10.41 / 10.41 / 8.515, `u2_*` at x 17.35, `u3_*` at x 24.29;
bottom row mirrored (y 1.87 / 3.37 / 2.87).

## `pmos_dda_tails<N>`: tail sources

One n-well on `vdd`. One column per quad position (N columns, 5 um fingers, 0.40 um apart); each column holds two
stacks of 4 horizontal fingers (L 4): the upper and the lower device of the quad pattern. Every finger is a poly
line through all columns and both end dummies (gates connected by abutment); each line ends in a gate head on the
west side (contacts, Metal1, 7 vias per head), and one vertical Metal2 line inside the guard ring joins the 8 heads
(owner correction, 9 Dec, via the coordinator: "the vertical metal2 connection within the guard ring between two
horizontal abutted gates is okay. DO NOT REPLACE WITH ONLY POLY"; a first version joined them by a poly spine). That
line is the `vbp` pin; nothing runs on to a cell edge. Between the two stacks an n+ tap strip runs from the west to
the east ring side; the two source strips facing it are on one Metal1 plate with it
(R8 of the skill: LU.4 and LU.7). The other source strips are Metal1 bars to the east ring side, the outer ones to
the ring's bottom / top. Each device's two drain strips carry **4 vias each** (8 per device) to a Metal2 spine over
the column centre, labelled with the drain net (the pin). End dummies 1 um wide (8 fingers, D = S = `vdd`, gate
`vbp`), one Metal1 plate over each.

| cell | size (um) | ring | LU.4 / LU.7 (`lu_check.py --per-well`) |
| --- | --- | --- | --- |
| `pmos_dda_tails6` | 40.12 x 42.58 | two contact rows | 9.53 um / 3.2 % |
| `pmos_dda_tails4` | 29.32 x 42.58 | two contact rows | 9.53 um / 3.9 % |
| `pmos_dda_tails2` | 17.52 x 41.58 | one row | 7.32 um / 3.1 % |

Ports: `u<i>_sa u<i>_sb` per unit, then `vbp vdd`. Without the tap strip and with one-row rings the tail wells were
at 1.4 to 2.6 % LU.7, and `pmos_dda_tails6` at LU.4 18.1 um (> 15). Per unit: Ta and Tb 5.40 um apart in x and
19.60 um in y. Example `pmos_dda_tails4`: upper stack drains at y 31.09 (`u0_sa` x 6.83, `u1_sb` 12.23, `u2_sa` 17.63,
`u3_sb` 23.03), lower at y 11.49 (`u1_sa`, `u0_sb`, `u3_sa`, `u2_sb`), `vbp (2.49, 21.29)` on the Metal2 gate line,
`vdd` on the ring (Metal1).

Pairs (input tubs) LU: every tub well LU.4 1.84 um, LU.7 15.5 %.

## Area against the old cells

| units | new (pairs + tails) | `unit_stack` | `unit_array` (with channel) |
| --- | --- | --- | --- |
| 6 | 1188 + 1708 = 2896 um2 | 3450 | 5899 |
| 4 | 792 + 1248 = 2040 um2 | 2498 | 4271 |
| 2 | 396 + 728 = 1124 um2 | 1546 | - |

## Checks

Each of the six cells: KLayout DRC 0, KLayout LVS match, negative test fails (`u0_gp` / `u0_gn` swapped in the
pair cells; `u0_sa` / `vbp` in the tail cells, since equal drains are interchangeable), Magic DRC 0, netgen match;
renders looked at (R9: every gate line shared across the array, no terminal on one via, no doubled route, no pin
line). Built with the finalize of the PMOS branch at 80ac4431, i.e. before the main tree's via-doubling post-pass;
the landing pads here are drawn for 4 vias already.

## Back-annotation (for the g2 sheets)

- Tails: the end dummies are `TD0`, `TD1` (W 8 = 8 x 1 um, L 4, nf 8, D = S = B = `vdd`, G = `vbp`), as in the
  old `unit_stack`.
- No dummies in the pair cell.

## Open points

- The tail cell is taller (42.6 um) than the pair cell (28.5 um); a flatter tail (more columns, fewer fingers per
  stack) is possible if the l2 floorplan needs it.
- A stricter per-unit match would split each input device into two single-finger tubs (a b / b a per unit, the
  a halves joined in the cell): about 60 % more area and six internal nets per unit. Not built; the diagonal quad
  already cancels linear gradients per unit.
- The degeneration resistors are no longer in or next to these cells; the l2 sessions place `l1-passives`' resistor
  arrays and connect `sa` / `sb`.
