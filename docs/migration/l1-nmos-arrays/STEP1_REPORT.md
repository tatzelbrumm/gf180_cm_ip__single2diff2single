# Task R, step 1: NMOS primitives of l1-nmos-arrays (state and proposals, 2026-12-08)

**Outcome** (owner, 8 Dec 17:20):
- Proposals 1 and 2 are built: e171c992, 0e6bbdd3.
- Proposal 4 is built on l2-input-pad's request (e551c772, 9b06492a): ringless `nsw_s2d_pad` and `nen_s2d_pad`;
  `nmirror_tree_s2d_pad` without its west ring side.
- Proposal 5 (tree / sink shared dummy) is not feasible: different W and rows. Proposal 3 is not in this round.
- Sizes and checks: `SUMMARY.md`. Back-annotation: `BACKANNOTATION.md`.

Brief: `docs/launch/L2_REJOIN_STRETTO_TASK.md` (migration e269f33a), section "Step 1". Nothing is changed until
the coordinator confirms. The sizes of the proposals are computed with a copy of this session's builders
(`scripts/primitives/nmos/`), with the option in question added. They are not yet checked with DRC / LVS; that
happens per changed cell after confirmation.

## State

- **No cell changed since 4 Dec.** The last change is 20604d0c (3 Dec), and the coordinator's acceptances cover
  it. There are no commits since 4 Dec, on this branch or on `migration`, in `macros/nmos_primitives` or
  `scripts/primitives/nmos`. The owner has not written to this session since 3 Dec, when his last word was
  "Yes" to the one-row ring on the other 13 cells.
- Every cell already has a guard ring of **one contact row** (0.38 um, owner 3 Dec).
- Gates are already **connected by abutment** (gate lines) in the nine slot / pad cells of the owner's 3 Dec list
  and in `nmirror_tree_rb`.
- Facing rows already **share one S/D channel**.
- The sink cells have P+ tap strips (LU.3 / LU.7).
- Not used by any block: `nmirror_tree_slot`. `nsink_s2d_narrow` appears only as an alternative in the input pad's
  LVS netlist script.
- Retired: `nmirror_rb_slot`, replaced by `nmirror_tree_rb`, which was accepted at 6a567e6a. Correction (l2-slot,
  via the coordinator, 8 Dec): the delivered `slot_16` does not contain it. It uses `nmirror_tree_rb` (in
  `bias_tree_rb`) and `nmirror_bd_slot` (in `vcm_rb`), and the source follower is l2-slot's single primitive
  `l2s_n_w2l6nf2` (in `vref_s2d_rb`). `s16_core` / `s16_core_route.json`, where I had found it, is the retired
  phase-2 assembly.

## Proposals, in order of preference

1. **Narrow end dummies (1.0 um)** in the gate-line cells.
   - Inside the cell, with no neighbour needed. The outer island still sees an island 0.36 um away (STI).
   - The owner has already accepted the dummy gate as "whatever is more compact".
2. **One island for F** in `nfold_rb_slot` (shared S/D of a single, unmatched device): 4 x 10 um becomes 1 x 40 um,
   1.08 um narrower.
   - Not for matched devices: fewer island edges change the current ratio through the narrow-width effect (cf. BN,
     3 Dec).
3. **Gates connected by abutment** for the L 6 um pad arrays that are still finger rows (the sinks and trees):
   - the gate-line form, one line per former row, with the same pattern;
   - its end dummies cost 1 um instead of a full L 6 um finger;
   - largest gain of all, but these are new layouts of the cells (the owner did not list them on 3 Dec).
4. **Ring supplied by the block** (stretto): each cell drops its own ring.
   - Saves 1.3 to 1.8 um in each direction; less on gate-line cells, whose ring-net terminals then need a `vss` bus.
   - The block must then supply what is in the last column of the tables.
5. **End dummies by a neighbour**, finger-row cells only:
   - a neighbour with the same L, finger pitch and orientation continues the row and serves as the dummy;
   - candidates: tree next to sink in each pad (both L 6 um);
   - saves one L 6 um finger per shared end.
6. Single contact row: done everywhere.

Sizes: W x H um (area um2). Block supply for a dropped ring:
- LU.3 (design manual 14.3.1, MV, outside DNWELL): every NCOMP edge point within 15 um of a Psub tap. The number
  given is the largest distance from a cell's NCOMP edge to its outline or to an inner tap strip. A block tap along
  the outline then meets LU.3 with a margin of 15 um minus that number.
- LU.7 (guideline): tap contact area over gate area > 3 %. The number given is the count of 0.22 um contacts
  needed per cell.

### Slot (l2-slot)

| Cell | Now | Proposal in the cell | Own ring dropped (block ring) | End dummies by a neighbour | Block supply if the ring is dropped (LU.3 max dist / LU.7 contacts) |
| --- | --- | --- | --- | --- | --- |
| `bg_npair_slot` | 36.28 x 17.32 (628) | narrow end dummies: 28.28 x 17.32 (490) | 34.52 x 17.36 (599) | - | 3.68 um / 186 |
| `oa_npair_slot` | 58.25 x 16.10 (938) | narrow end dummies: 56.92 x 16.10 (916) | 56.99 x 16.26 (927) | - | 7.13 um / 180 |
| `oa_triode_slot` | 12.28 x 23.24 (285) | none (dummies already 1 um) | 10.52 x 23.06 (243) | - | 3.68 um / 66 |
| `nmirror_bd_slot` | 22.88 x 11.74 (269) | narrow end dummies: 21.88 x 11.74 (257) | 21.12 x 11.56 (244) | - | 3.68 um / 56 |
| `nfold_rb_slot` | 44.96 x 6.84 (308) | F as one island: 43.88 x 6.84 (300) | 43.60 x 5.68 (248) | - | 2.17 um / 50 |
| `nmirror_tree_rb` | 20.28 x 10.53 (214) | none (MDTN6 / MDTN7 are sheet devices) | 18.92 x 10.34 (196) | - | 2.83 um / 48 |

### Output pad (l2-output-pad)

| Cell | Now | Proposal in the cell | Own ring dropped (block ring) | End dummies by a neighbour | Block supply if the ring is dropped (LU.3 max dist / LU.7 contacts) |
| --- | --- | --- | --- | --- | --- |
| `nmirror_tree_pad` | 59.24 x 27.16 (1609) | gate-line form (estimate): 19.84 x 45.71 (907); LU.7 4.9 % ok | 57.71 x 27.20 (1570) | 46.04 x 27.16 (1250) | 13.58 um / 166 |
| `nsink_d2s_pad` | 58.46 x 24.91 (1456) | gate-line form (estimate): 37.84 x 28.45 (1076); LU.7 2.4 %: needs one tap strip, est. +1 um | 56.93 x 24.05 (1369) | 45.26 x 24.91 (1127) | 7.67 um / 402 |
| `ncasc_d2s_pad` | 44.84 x 15.12 (678) | narrow end dummies: 39.34 x 15.12 (595) | 43.58 x 15.28 (666) | - | 6.31 um / 140 |
| `nab_d2s_pad` | 32.54 x 12.44 (405) | narrow end dummies: 27.29 x 12.44 (340) | 31.18 x 12.60 (393) | - | 4.97 um / 29 |
| `nmisc_d2s_pad` | 58.60 x 24.31 (1425) | none (single strips, no matching) | 57.07 x 23.45 (1338) | - | 10.82 um / 49 |

### Input pad (l2-input-pad)

| Cell | Now | Proposal in the cell | Own ring dropped (block ring) | End dummies by a neighbour | Block supply if the ring is dropped (LU.3 max dist / LU.7 contacts) |
| --- | --- | --- | --- | --- | --- |
| `nsink_s2d_pad` | 62.18 x 35.79 (2225) | gate-line form (estimate): 48.40 x 31.09 (1505); LU.7 2.3 %: needs tap strips, est. +2 um height | 60.65 x 34.93 (2118) | 48.26 x 34.89 (1684) | 6.68 um / 536 |
| `nsink_s2d_el` | 33.86 x 88.45 (2995) | gate-line form (estimate): 22.96 x 82.21 (1888); LU.7 2.6 %: needs tap strips | 32.33 x 87.59 (2832) | 19.94 x 88.45 (1764) | 8.48 um / 804 |
| `ncasc_s2d_pad` | 34.96 x 14.44 (505) | narrow end dummies: 26.96 x 14.44 (389) | 33.60 x 14.60 (491) | - | 5.31 um / 75 |
| `nmirror_tree_s2d_pad` | 30.50 x 22.61 (690) | gate-line form (estimate): 11.62 x 43.73 (508); LU.7 7.5 % ok | 28.97 x 21.75 (630) | 17.30 x 22.61 (391) | 10.83 um / 99 |
| `nsw_s2d_pad` | 28.26 x 13.01 (368) | none (single strips, no matching) | 26.73 x 12.15 (325) | - | 5.13 um / 13 |
| `nen_s2d_pad` | 30.48 x 14.51 (442) | none (single strips, no matching) | 28.95 x 13.65 (395) | - | 2.74 um / 33 |

### Stretto cells (broken up by l2-slot; outline only)

| Cell | Now | Own ring dropped | Block supply (LU.3 max dist / LU.7 contacts) |
| --- | --- | --- | --- |
| `oa_nsmall_slot` | 13.66 x 18.31 (250) | 12.13 x 17.45 (212) | 5.32 um / 14 |
| `nsw_rb_slot` | 10.24 x 9.31 (95) | 8.94 x 8.45 (76) | 3.23 um / 3 |
| `bg_nsmall_slot` | 11.34 x 17.41 (197) | 9.81 x 16.55 (162) | 4.42 um / 8 |

## What the block supplies where a cell drops its ring

- A P+ substrate tap (Psub, outside DNWELL) along the cell edge, shared with the neighbour, close enough to meet LU.3.
  The cells' worst NCOMP point lies 2.2 to 13.6 um from the outline, so a tap along the outline on all four sides
  is enough. For `nmirror_tree_pad` (13.58 um) the tap must lie within 1.4 um of its outline.
- Tap contacts serving the cell: at least the LU.7 count in the table. One row of 0.22 um contacts at 0.47 um pitch
  gives about 2.1 contacts per um of tap.
- **The sink cells keep most of their ring.** With the ring dropped, their inner strips give only part of the LU.7
  count, so the block would have to supply nearly the whole perimeter in tap:

  | Cell | Inner-strip contacts | Needed (3 %) | From the block | Block tap, one row | Perimeter |
  | --- | --- | --- | --- | --- | --- |
  | `nsink_d2s_pad` | 96 | 402 | 306 | 144 um | 162 um |
  | `nsink_s2d_pad` | 215 | 536 | 321 | 151 um | 191 um |
  | `nsink_s2d_el` | 379 | 804 | 425 | 200 um | 240 um |

  For them, drop only a ring side that a neighbour's ring or tap strip replaces (one shared segment instead of two,
  0.78 um each); keep the others.
- The `vss` connection: with the ring gone, the cell's `vss` reaches the block through its Metal2 `vss` buses and
  pins.

## Not proposed

- Merging islands of the same device in matched arrays (`oa_npair_slot`, `ncasc_*`, `nab_d2s_pad`, the trees): it
  changes the island-edge count between the matched devices, and with it their ratio (narrow-width effect).
- Dropping MDTN6 / MDTN7 from `nmirror_tree_rb`: they are devices of the `bias_tree_rb` sheet; that would need a
  sheet change first.
