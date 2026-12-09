# PMOS companion to the gate-line skill [gf180mcuD, PMOS]

Written 2026-12-09 by session `l1-pmos-arrays` from the owner's review of the PMOS primitives
(`macros/l1_pmos_primitives/layout`, branch `claude/l1-pmos-arrays`), next to `SKILL.md` of `l1-nmos-arrays` (rules
R1-R9, which apply to the PMOS cells unchanged). This file adds what the PMOS review taught, the candidate generic
rules R10-R14 (proposed to `l1-nmos-arrays` for `SKILL.md`), and the PMOS values and pitfalls.

## The owner's PMOS review (9 Dec), grouped by rule

| owner's words (abridged) | cells | rule |
| --- | --- | --- |
| "more than just 1 via per connection where possible" | nearly every cell | R2 |
| "get rid of vertical vpg_oa, co0..2 / c2, c8 / cb0..2, cbv metal2 lines"; "get rid of the long vertical metal2 lines at the sides of the macro"; "shorten RP2_d metal2 n shape" | rotated mirrors, unit stacks, class-AB tubs | R10 |
| "the pins do not have to be on top"; to the l2 agents: "feel free to move the pins freely, even away from the boundaries" | all | R10 |
| "rotate transistors by 90 degrees, poly by abutment", "narrower dummies at ends of abutted poly" | loads, load cascodes, slot start-up | R1, R7 |
| "vpc_bg in the (vertical) middle, layouts connected to ca/g and cb/vpg_bg mirror symmetric under vertical flip"; "vbpc in vertical center, cascodes mirror symmetric w.r.t. vertical center line" | cascode pairs | R11 |
| "have l2 layout break up this array" (switch rows) | `pmos_s2d_pd_switches`, `pmos_slot_switches`, `pmos_d2s_switches` | R12 |
| "stack horizontally long transistors vertically", "move small transistor out of the array" | `pmos_slot_misc` | R13, R4 |
| "the degraded differential input pairs must be close together and match. the stacks combining input transistors and cascoded sources must be broken up into separate primitives"; "the large gap makes absolutely no sense" | unit arrays / stacks | R14 |
| "get rid of duplicate horizontal metal1 if possible" | `pmos_s2d_loads` | R3 |

## Candidate generic rules (for `SKILL.md`)

R10. **No pin lines.** A pin is a label on a short Metal2 pad (with its via group) or on the bus / strap where the
     net already is, inside the cell. Do not run Metal2 from a bus to a cell edge just to offer a pin: the level-2
     stage moves pins freely and breaks the primitives' boundaries in its compaction. A line that is the net's own
     connection stays: in particular the vertical Metal2 line inside the guard ring that joins the heads of
     horizontal, abutted gate bars (owner, 9 Dec: "the vertical metal2 connection within the guard ring between two
     horizontal abutted gates is okay. DO NOT REPLACE WITH ONLY POLY."). Only its continuation over the ring to the
     cell edge goes.

R11. **Symmetric pairs about their shared gate.** Two devices on one gate net that form a pair (cascodes of a
     mirror's two branches, a differential pair's loads) put the gate line on the axis, and their two halves are
     mirror images about it (devices, terminals, routing), so that the two nets see the same parasitics.

R12. **Switch rows are not primitives.** Unrelated switches (different gates, sizes, nets) are placed by the level-2
     stage as single transistors next to what they switch; an l1 cell that only collects them is removed.

R13. **Fold long devices.** A device that is much longer in one direction than the cell's other devices is folded
     (split into series/parallel fingers or rows stacked) so that the cell keeps a compact aspect ratio; long-L
     devices that share a gate stack on one gate (poly by abutment).

R14. **Matching groups are separate primitives, close together.** A matched input pair (with its degeneration) is
     one primitive, its tail current sources another; never one stack that mixes them, and no empty space inside a
     matched array (passives that belong between them are placed by the level-2 stage). The members of a pair sit
     side by side, common-centroid with their partner pair. A common-well array (the tail sources) is good in itself
     but "COMPLETELY MISPLACED if it adds distance to the input transistors" (owner, 9 Dec): all input transistors of
     one amplifier form ONE block, never split, and the other arrays go beside it, never between its members.

## PMOS values (gf180mcuD, `pfet_06v0` under Dualgate)

| item | value | from |
| --- | --- | --- |
| n-well enclosure of p+ COMP | 0.60 (well edge >= 0.85 inside the outline by convention: NW.2b_MV 1.70 / 2) | NW.4_MV, convention |
| n+ tap ring | COMP 0.36 (one contact row) or 0.86 (two rows, where LU.7 < 3 %), 0.40 from the device COMP | DF.*, LU.7 |
| tap to PMOS COMP | 0.40 (Nplus / Pplus around both) | NP.5a, PP.5a |
| latch-up | LU.4: PMOS diffusion within 15 um of an n-well tap (MV); LU.7 guideline: tap contact area / gate area > 3 % per well | design manual 14.3.1 |
| field poly to COMP | 0.30, also from the ring | PL.5a/b_MV |
| Via1 group | cut 0.26, space 0.26, Metal1 / Metal2 enclosure 0.06: pads 0.38 / 0.90 / 1.42 / 1.94 for 1-4 cuts | V1.1, V1.2a, V1.3, V1.4 |

## Tools in `scripts/primitives/` (branch `claude/l1-pmos-arrays`)

- `multivia.py`, `add_vias(ly, top, outline)`: a post-pass on a flat cell that grows every lone Via1 into a row of up to
  4 cuts or a 2 x 2 block, where the grown Metal1 / Metal2 keep their spaces to every other polygon (only the added
  metal is checked; widths and notches re-checked). Process-neutral apart from the defaults; usable for the NMOS
  cells too. Called by `pmos_build.finalize` for every PMOS cell; `info["vias"]` counts single / grown / left single.
- `row_check.py <outdir> <cell>[:R180] ...`: places cells edge to edge in a row, flattens, KLayout DRC and LVS with
  each cell's nets kept apart (suffix) except `--keep` nets (the well net). For cells that share ring sides or open
  sides (task R P1 / P2 / P9).
- `pair_check.py`: the same for two cells whose nets of equal name are meant to join (P1 / P2 gate lines).
- `pmos_slot.py`: `rot_mirror` (mirrors as gate lines: two rows of horizontal gate bars through all columns, outer
  sources on the ring, drains on Metal1 tracks in the middle channel; the bars' heads joined by a Metal2 line inside
  the ring), `tail_row`, `gate_stack` (rows on common vertical gate fingers; `ns_pins` mode), `pair_tub`, `tub_row`.

## Pitfalls hit (PMOS)

1. **Unequal shared ring sides.** A one-row side (0.36) sharing with a two-row side (0.86) lets the wider ring reach
   0.25 um into the narrower cell's ring gap: give both the same side width (`ring_rows_lr`).
2. **Open sides** (gate lines continued into the next cell): ring COMP 0.18 short of the edge (DF.3a between the two),
   Dualgate 0.40 past it (DV.8 for the poly running to the edge).
3. **Shared sides**: contacts on one partner only (the grids would not coincide: CO.1); Metal2 clipped 0.14 inside the
   shared edge; a pin-joining bar on the outline gave M2.2a with the neighbour (keep metal 0.20 inside N / S).
4. **Equal-device arrays**: a negative LVS test that swaps two equal drains is an equivalent circuit and passes; swap a
   drain with the gate instead.
5. **Do not over-apply R10.** A first attempt replaced the Metal2 gate line over the heads by a poly strip joining the
   bars (DRC / LVS clean); the owner rejected it at once. The Metal2 gate line inside the ring is the gate's
   connection, not a pin line.
