# Task R: re-join the split pads, then a proper stretto round (8 to 12 Dec 2026)

Started 8 Dec 2026 by the coordinator. Read `docs/launch/COMMON_RULES.md`, `docs/launch/L2_integration_TASK.md`,
`docs/launch/PRIMITIVE_RELAYOUT_TASK.md` (rules and the owner's 3 Dec remarks), then this file. This file wins where
they disagree.

## Owner, 8 Dec

"Re-join the layouts of the pads split into pad and slot parts, so that the resulting layouts combine to one
rectangle with the width of a standard pad, but extending in length into the slot as necessary. Before the l2 layout
agents do their stretto job, ask the l1 layout agents for low level improvements, then do a proper stretto job to
simplify the low level layouts for a more compact layout."

Background: Tim Edwards's instruction is to lengthen, not widen, the pads. Tim freezes the design around 13 Dec;
the wafer.space submission deadline is 16 Dec. The owner is reviewing the layout bottom-up; no simulation runs in this
round (owner, 4 Dec: "further simulations don't make sense, as the design changes").

## Order

| Step | Who | What | Due (UTC) |
| --- | --- | --- | --- |
| 1 | l1-pmos-arrays, l1-nmos-arrays, l1-passives, l1-logic-macros | Report the current state of your primitives (including the owner's changes since 4 Dec) and the low-level improvements you propose for compactness (section "Step 1"). Make them once the coordinator confirms. | report 9 Dec 10:00, changes 9 Dec 20:00 |
| 2 | l2-input-pad, l2-output-pad | Floorplan of the re-joined pad (section "Shape") from the step-1 state; proposal only, no layout commits before the coordinator says the l1 state is fixed. | 9 Dec 20:00 |
| 3 | l2-input-pad, l2-output-pad, l2-slot | Stretto and layout of the re-joined pads; l2-slot frees the two pad bands in `slot_16` and re-places the slot circuits. | 11 Dec 18:00 |
| 4 | l2-slot, h-harness | New `slot_16.gds` and pads, package, harness run (chip DRC, region LVS, XOR). | 12 Dec 18:00 |

## Shape

- Today (delivered package, `gf180_cm_slot16` 914eea3): each pad is two parts. The pad part is the pad cell, 75 x 350
  um in the pad frame, placed r270; it abuts slot 16's west edge. The slot part sits inside `slot_16` near x = 0:
  - input pad: `s2d_slot`, 112 x 133 um at (4.2, 225.4);
  - output pad: `d2s_slot`, 155 x 135 um at (4.2, 2.0).
- In `slot_16` coordinates the two pad cells meet the slot's west edge in these bands:
  - input pad, y = 257.35 to 332.35 um;
  - output pad, y = 87.35 to 162.35 um.
  The pad-cell positions in the harness are r270 at (26, 2088) and (26, 1918); `slot_16` sits at (375.76, 1755.65).
- **Target:** for each pad, the pad part and the slot part together form one rectangle, 75 um wide (the pad's width),
  continuing the pad cell straight into the slot along x inside that pad's band, as long as necessary.
  - Estimate from today's areas: input about 200 um, output about 280 um, before the stretto.
  - Nothing else of the slot lies inside a pad's band.
  - The pad-to-slot connections cross the slot's west edge inside the band.
- **Delivery form, decided by the owner (8 Dec, see "Decisions"): pad cell plus strip cell in the slot.**
  - the pad cell keeps its outline (75 x 350 um) and its position in the frame;
  - the slot part becomes a 75 um-wide strip cell placed at slot x = 0 in the same band, so that the two abut into one
    rectangle.
  - If Tim wants a single long pad cell instead, the two cells are merged into one; build them so this is possible:
    same width, abutting edges, no overlap.
- **Conflicts in today's slot floorplan.** The output band y = 87.35 to 162.35 overlaps:
  - `s16_ctrl` (y 150.5 to 212.6, x 8.4 to 165.9);
  - `bias_dist_pd` (y 101.5 to 134.6, from x 179.2);
  - `pad_ref_rb` (from y 151.2, from x 179.2).
  The input band y = 257.35 to 332.35 is clear of the slot circuits except `s2d_slot` itself. l2-slot re-places what
  is in the way.
- The vdd_5v0 path from the slot pins to the pad circuits is re-drawn in this round. Draw it wide enough for the
  input pad's output loads (`TODO.md` item 1: today 41.5 to 89 mV of output common-mode error from IR drop, both in
  `s2d_slot` and on the slot level; target at least 4 times less resistance).

## Decisions, 8 Dec 17:20 UTC

Owner: "For the pad layouts: pad layouts plus strips in the slot. Assume that all other slot content will get moved out
of the way as necessary. Go."

- **Delivery form:** two cells per pad.
  - The pad cell keeps its 75 x 350 um outline and its place in the frame. Its content does not change in this round:
    - output pad: variant A2, not B2;
    - input pad: no `deg_r6_ab` / 6-unit array inside the pad cell.
  - The strip cell is 75 um wide, at slot x = 0 in the pad's band, as long as necessary.
- **Slot:** every other slot block moves out of the two bands as necessary. That covers `s16_ctrl`, `bias_dist_pd`,
  `pad_ref_rb` and anything a longer strip reaches. The strip length is not limited by today's slot floorplan.
- **Step 1, l1 changes confirmed** (build by 9 Dec 20:00 with the checks below):

  | Session | Build | Not in this round |
  | --- | --- | --- |
  | l1-nmos-arrays | 1 narrow end dummies; 2 `nfold_rb_slot` one island for F. Ringless variants (proposal 4) and neighbour end dummies (proposal 5) when an l2 session asks | 3 gate-line form of the 6 um arrays |
  | l1-pmos-arrays | P1, P2 (merged gate lines), P5 (tail gap 1.0), P7 (`pmos_rb_tubs` one well), **P8b** (`d2s_units4`: second contact row on the tail rings' left and right sides only, about 4.0 %; owner 8 Dec, instead of full P8), P9 (`open=` option) | P3, P4, P6 (they change the schematics) |
  | l1-passives | P1 (bottom tap strip), P3 (`pnp8` without the outer ring), P5 (any orientation) | P2 (`bg_res` dummies), P4 (`deg_r6_ab`) |
  | l1-logic-macros | P1: repack `s16_ls5` (assigned to l1-logic-macros; cell names and ports kept; l2-slot places it) | P3 (tapless cells) |
  | l2-slot | logic-macros P2 (xgates stacked mirrored in `s16_ctrl`) in the stretto | |
  | l2-output-pad | logic-macros P4 (the two `std_inv_2` in the strip abutted) | |

  The "not in this round" items change the schematic or the pad cell, or are new layouts close to the freeze. They can
  come back only on the owner's word.
- `l2s_su_bg` is released (34.42 x 6.92 um, `migration` a5f9c000); l2-slot uses it.

**Pace, owner 8 Dec 17:25 UTC:** "Make it faster if you can, in particular for the next 90 minutes."

The dates above are upper limits only. New targets (UTC, 8 Dec):

| What | Target |
| --- | --- |
| l1 confirmed cells, checked and pushed, each one as soon as it is ready | 18:15 |
| final strip lengths, pins and Metal3, agreed between l2-slot and the pad sessions | 18:15 |
| stretto layout of the strips and the slot re-placement | starts as soon as the cells a block needs are pushed |

The coordinator accepts each push as it arrives.

**Owner, 8 Dec 18:20 UTC:** "hold off on the global placement. when you're done with pad layout, do stretto on the
references to compactify layouts. no aspect ratio constraints, just 'compact'."
- l2-slot does not place the strips into `slot_16` and does not route the slot until the owner says so.
- The pad sessions finish their strips (output strip accepted, 0a6e1678; input strip in progress).
- l2-slot then runs stretto on the reference and bias blocks, each as compact as possible with no aspect-ratio or
  outline constraint: `bg_core_pd`, `oa_core_pd` + `bias_dist_pd`, `bias_tree_rb`, `vcm_rb`, `vref_s2d_rb`,
  `bypass_rb`, `pad_ref_rb`. Checks per block as in step 1, plus area before / after.

## Step 1: what the l1 sessions report

Per primitive used in the pads or the slot:
- its current outline;
- whether it changed since 4 Dec, and on whose word;
- the improvements you propose, each with its size before and after. Examples:
  - single contact row instead of double rings;
  - gates connected by abutment;
  - shared source / drain;
  - dropping a ring that the block will supply;
  - dummies the neighbour can provide.
- what the block must supply when your cell drops its own guard structure (ring, taps, latch-up spacing).

Keep cell names and ports. Make the changes after the coordinator confirms, so that nothing the owner is reviewing is
overwritten. Per changed cell: KLayout DRC 0, KLayout LVS match, Magic DRC 0, netgen match, one negative test, size
before / after, a PNG render (`PRIMITIVE_RELAYOUT_TASK.md`, rule 2).

## Stretto rules (unchanged from `L2_integration_TASK.md` and the owner's 3 Dec remarks)

1. Where two primitives meet, their boundary structures overlap instead of standing side by side:
   - one shared guard-ring segment instead of two;
   - one shared row of taps;
   - merged wells of the same potential;
   - dummies that serve both neighbours.
2. Only where the potentials agree and matching is not disturbed.
3. List every merge with the area it saves.
4. Single contact row by default ("double guard ring may be excessive"). Cells that sit together share one ring or
   tap strip; the block supplies the tie-down.
   - List each double ring you drop and the area it saves.
   - Check and quote the latch-up rules where a ring is dropped: LU.* and the LU.7* tap guideline, more than 3 % tap
     contact area per PMOS gate area.
5. Gates connected by abutment where devices share a gate net.
6. The "stretto" cells are broken up or rearranged in the block, not by their generators:
   - `bg_nsmall_slot`;
   - `nsw_rb_slot`;
   - `oa_nsmall_slot`;
   - `pmos_slot_switches`.
7. Layout decides. A layout-forced change goes into `docs/migration/<session>/BACKANNOTATION.md` at once, and into the
   block's xschem sheet:
   - a finger split;
   - a series device;
   - a merged dummy;
   - a size.
8. Pads: the kept ESD blocks keep their contacts on the same nets as in the gutted pad (`scripts/pad_gut/gut_pad.py`
   check). Metal3 to Metal5 in the pad cell stay the supply rails.
9. Slot circuits under the art: as before (`L2_integration_TASK.md`, `l2-slot` paragraph).
10. Before any re-layout, ask the l1 layout sessions for the current state of their primitives (`TODO.md`).

## Acceptance

- Per block: DRC with the PDK deck shows nothing beyond the die coverage rules.
- LVS matches: Magic and netgen for the pads, KLayout LVS where it applies.
- One negative test.
- Outline and area before / after, the merge list, a render.
- No simulation in this round unless the owner asks.
- Report to the coordinator, who accepts by clean rerun and merges into `migration` with a merge commit.

## Git

Push only to your own branch `claude/<session>`. No model identifiers in files or commits. Keep cell names and
ports where the rules say so.
