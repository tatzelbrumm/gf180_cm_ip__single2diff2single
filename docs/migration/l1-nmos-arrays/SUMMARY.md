# Summary of session `l1-nmos-arrays`

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l1-nmos-arrays` (from `migration`, merged
again at 160eb85). Running log: branch `sudel_buecher`, `sudelbuecher/logs/migration/l1-nmos-arrays/RUNLOG.md`.

## Receiver NMOS of bias_dist_pd (13 Dec)

Owner, 13 Dec (relayed by the coordinator): "The s16_bias_rx must get absorbed into matched transistor arrays on l1
level"; spec from l2-slot ("MN1 / MN2 (+ MSN if it fits)"). Sheet: `claude/g2-slot` 1c3f2489,
`macros/bias_dist_pd/netlist/source/bias_dist_pd.spice`, receivers h0, h1, e: MN1_x (diode on `iin_x`, 6/6), MN2_x
(drain `n2_x`, 6/6), MSN_x (`vpc_x` / `en_x` / `n2_x`, 1/1).

| Cell | Content | W x H um | Pins |
| --- | --- | --- | --- |
| `bd_rx_nmos` | ONE receiver: gate line `iin`, L 6: dummy MN1 MN2 MN2 MN1 dummy (3 um islands, nf 2 each, common centroid), end dummies 1 / 6 um | 19.68 x 10.60 | `iin` (Metal2, bus x 1.17 .. 18.51, y 8.67), `n2` (Metal2, x 6.67 .. 13.01, y 9.33), `vss` (ring) |
| `bd_rx_nmos_sw` | the same plus MSN on its own gate line `en`, L 1, at the east end; `n2` internal | 19.68 x 14.04 | `iin` (as above), `en` (x 15.97 .. 18.51, y 12.77), `vpc` (x 16.75 .. 17.73, y 12.11), `vss` (ring) |

- One receiver per cell (R14: the three receivers do not match each other), placed three times by l2-slot; generic
  net names. MSN fits only by adding 3.44 um of height, most of it an empty band west of it, so both variants exist;
  l2-slot (or the owner) picks one.
- **Owner, same day:** "the switch transistor in bd_rx_nmos_sw has ABSOLUTELY NO BUSINESS TO BE IN THE GUARD RING";
  "bd_rx_nmos MUST NOT BE A SEPARATE MACRO"; "absorb into an existing matched nmos array of bias_dist_pd". Both cells
  retired (RETIRED.md). `bias_dist_pd` has no other matched NMOS (its other NMOS are 14 unrelated 1 / 1 switches), so
  the array is the three receivers' mirrors together; the owner OK'd that (relayed by the coordinator):
  **`bd_nmos`**, 19.68 x 28.50 um: three gate lines `iin_h0`, `iin_h1`, `iin_e`, L 6, each dummy MN1 MN2 MN2 MN1 dummy
  (3 um islands), h0 / h1 drains facing (one channel), h1 / e sources facing (P+ tap strip). Pins: `iin_x` (Metal2,
  bus x 1.17 .. 18.51; y 8.67 h0, 10.65 h1, 26.57 e), `n2_x` (Metal2, x 6.67 .. 13.01; y 9.33 h0, 9.99 h1, 27.23 e),
  `vss` (ring). All checks PASS; LU.3 7.48 um, LU.7 4.4 %. MSN_x stay single transistors outside any ring (l2-slot).
- Checks: KLayout DRC / LVS, Magic DRC, netgen LVS and the negative LVS test PASS for both; LU.3 2.04 / 5.48 um,
  LU.7 6.7 / 7.4 %.
- Builder options added for this (off by default, the 18 released cells rebuild XOR 0): per line `align` (west / east),
  `internal` nets (bus, no pin).

## Second review of 9 Dec ("reviewing in detail")

Builder (all gate-line cells): via strips over the full contact line (no cap of 4 vias); same-net neighbours on one
contact line with one via strip (array width where the pattern allows it); gate connections 2-3 vias where there is
room; buses only from their first to their last landing (no full-width Metal2; pins are labels on the bus, l2 may
move them); end dummies strapped by one Metal1 plate everywhere (no drain-side `vss` bus for them); shared buses
ordered for the least crossing, crossing stubs share the overlap.

| Cell | Owner | Now | W x H um |
| --- | --- | --- | --- |
| `nfold_rb_slot` | via strips over the full contact line; >1 via on the `vbnc` gate connections | 77 vias per side; 3 per gate end | 43.88 x 6.84 |
| `nmirror_rb_slot` (back from RETIRED) | >1 via, full-width contacts; SF at the ends inside the dummies, dummies as narrow as SF | `* F IIPIPII F *`, dummies 1.0 um | 19.88 x 11.19 |
| `nmirror_tree_rb` | one dummy per side, the one with matching width | MDTN7 (1.2 um) at each end, MDTN6 not drawn | 17.56 x 10.53 |
| `nmirror_tree_s2d_pad` | NBPC at the array ends inside the dummies | `* C IIPPPPII C *` | 23.86 x 11.26 |
| `nmirror_tree_slot` | NBPC symmetric inside the dummies; break up into upper and lower row | one `ni` line `* C AAIIPPAAAAPPIIAA C *`; BN (the upper row) out | 39.52 x 11.92 |
| `nmirror_tree_pad` | explain; break up; review the dummies | ni mirror only: 2 x 4 legs `NI NABP NBP NABP` / `NABP NBP NABP NI`, NBPC at the ends, no inner dummy; BN out | 23.38 x 19.32 |
| `nsink_d2s_pad` | why dummies in the middle? | two lines `SX SY SY SX` / `SY SX SX SY`, no inner dummy; ring with two contact rows (LU.7 5.6 %, 2.7 % with one) | 46.04 x 19.58 |
| `nsink_s2d_pad`, `_narrow`, `_el` | full-size dummy at a row edge?; full-width contacts | BN and the dummy together in the middle; full-width via strips | 48.40 x 31.59, 29.32 x 56.44, 22.96 x 82.20 |
| `oa_nsmall_slot` | different widths in one array make no sense | MC10 + MS2 (10 / 1, `vbr`) on one line; SKS, MS3 out | 24.24 x 6.64 |
| `bg_nsmall_slot` | the same | retired (three single transistors for l2) | - |
| `nsw_rb_slot` | l2 breaks it up | staging cell, unchanged apart from the builder | 7.60 x 10.36 |
| `ncasc_d2s_pad`, `ncasc_s2d_pad`, `oa_npair_slot` | (builder) | strapped dummies: the `vss` bus in the centre channel is gone | 39.34 x 14.46, 26.96 x 13.78, 56.92 x 15.44 |

Answers to the owner's questions:
- `nmirror_tree_pad`, rationale: sizes from the sheet `bias_tree_pd` (branch `claude/g2-output-pad`,
  `macros/gf180mcu_IOPadDiff2Single/netlist/source/bias_tree_pd.spice`: NI 6/6, NBP 6/6, NABP 12/6 nf 2, NBPC 2.4/6,
  BN 6/6). The layout decisions were in `PRIMITIVES.md` ("Sizes and where they come from") and in the docstring of
  `nmirror_tree_pad` in `scripts/primitives/nmos/nmos_arrays.py` (branch `claude/l1-nmos-arrays`); BN as one 6 um
  finger: `claude/l2-output-pad`, `docs/migration/l2-output-pad/BACKANNOTATION.md` item 10. The cell held the `ni`
  mirror in legs of 2 x 1.5 um (8 legs on a 3 x 3 grid placed for common centroids, the ninth position a dummy leg),
  plus BN (the `vbn` diode, another gate) and NBPC (cascode bias, 1.2 um fingers) in extra rows. It is now the `ni`
  mirror only (see the table); BN goes to the l2 stage.
- `nsink_s2d_el`, `_narrow`: not ESD transistors; the same 17 sink fingers 6 / 6 um (`nfet_06v0`) as
  `nsink_s2d_pad`. The row counts come from the strip widths of the input pad (l2-input-pad): EL at most 35.0 um
  wide (2 per row: 22.96 um), the narrow strip 37 um (3 per row: 29.32 um). Four rows would take 5 per row: about
  38 um with ring, just over both strips; two rows of 9 about 61 um. The one full-size dummy completes the 18-position
  grid for 17 fingers; it now sits next to BN in the middle.
  **Correction (l2-input-pad, 9 Dec, later):** the 35 / 37 um strips belonged to the old wide-pad build and are gone.
  The current input design (75 um strip `s2d_slot`) uses only `nsink_s2d_pad`; `_el` and `_narrow` have no width
  limit any more and are not instantiated. The south row there leaves about 38 um of height for the sink. So the row
  counts of `_el` / `_narrow` have no reason left. **Owner: "retire nsink_s2d_el and nsink_s2d_narrow"** (done,
  `macros/nmos_primitives/RETIRED.md`).
- `oa_nsmall_slot`, `nsw_rb_slot`: l2-slot places MC10, MS2, SKS, MS3, TGN, TDN and SPD as its own single
  transistors (l2-slot, 9 Dec). **Owner: "retire oa_nsmall_slot and nsw_rb_slot"** (done, `RETIRED.md`).

## Rework after the owner's corrections of 9 Dec

The owner: "accepting your step-1 work was completely premature", with a list of corrections per cell. Template now
followed: the IHP primitive skills of the predecessor project (`sg13cmos5l_cm_ip__single2diff2single`, branch
`sudel_buecher`, `agents/A3_oa_nmos_primitives/out/skill`, `agents/A4_oa_pmos_primitives/out/skill`). Lessons as
a project skill: `.claude/skills/gate-line-mos-primitives/` (rules R1-R9, gf180mcuD values and pitfalls). Device
changes for the sheets: `BACKANNOTATION.md`, first section. **None of this has been reviewed by the owner yet.**

| Cell | Owner's correction | Now | W x H um before -> after | Vias per S/D stub |
| --- | --- | --- | --- | --- |
| `bg_npair_slot` | widen S/D for 3 or 4 vias | wide stubs | 28.28 x 17.32 (same) | 4 (dummies 2) |
| `ncasc_d2s_pad`, `ncasc_s2d_pad` | the same | wide stubs | 39.34 x 15.12, 26.96 x 14.44 (same) | 4 (dummies 2) |
| `nfold_rb_slot` | the same | wide stubs | 43.88 x 6.84 (same) | 4 |
| `nab_d2s_pad` | widen if possible | wide stubs | 27.29 x 12.44 (same) | 4; seven stubs in the crossing centre channel 1 to 3 |
| `nmirror_bd_slot` | widen if possible | wide stubs | 21.88 x 11.74 (same) | 3 (1.5 um islands) |
| `nmirror_tree_rb` | widen if possible | wide stubs | 20.28 x 10.53 (same) | 2 (1.2 um islands) |
| `oa_npair_slot` | widen if possible | wide stubs | 56.92 x 16.10 (same) | 4 (dummies 2) |
| `oa_triode_slot` | widen if possible | wide stubs | 12.28 x 23.24 (same) | 2 (1 um islands) |
| `nmirror_rb_slot` | widen if possible | retired since 3 Dec (`RETIRED.md`); not reworked | - | - |
| `nmirror_tree_pad` | rotate 90 deg, poly by abutment | gate lines `ni` x 3 (same leg pattern) + `vbn` (BN); NBPC coda | 59.24 x 27.16 -> 22.96 x 37.22 (1609 -> 855 um2) | 2 to 4 |
| `nmirror_tree_slot` | the same | gate lines `ni` (NBPC coda) and `vbn` (BN), drain sides facing | 164.00 x 10.71 -> 39.12 x 19.98 (1756 -> 782 um2) | 3 (NBPC 2) |
| `nmirror_tree_s2d_pad` | the same | ONE gate line `ni` (I P P I in legs), NBPC coda; west side open as before | 29.85 x 22.61 -> 23.46 x 11.26 (675 -> 264 um2) | 3 (NBPC 2) |
| `nsink_d2s_pad` | the same | three gate lines `vbn` (same leg pattern), P+ tap strip in the `vss` channel | 58.46 x 24.91 -> 37.84 x 28.50 (1456 -> 1078 um2) | 4 |
| `nsink_s2d_pad` | the same | three gate lines (same cc_grid), tap strip with two contact rows (LU.7) | 62.18 x 35.79 -> 48.40 x 31.59 (2225 -> 1529 um2) | 3 to 4 |
| `nsink_s2d_narrow` | the same | six gate lines, two tap strips | 41.66 x 64.10 -> 29.32 x 56.44 (2670 -> 1655 um2) | 4 |
| `nsink_s2d_el` | the same | nine gate lines, four tap strips | 33.86 x 88.45 -> 22.96 x 82.20 (2995 -> 1887 um2) | 4 |
| `nsw_rb_slot` | rotate, abutment, widen | gate lines `en_b` (TDN, SPD, SPD) and `en` (TGN), `ni` shared | 10.24 x 9.31 -> 7.60 x 10.36 | 2 (1 um islands) |
| `nsw_s2d_pad` | rotate same-size devices, no duplicate M2, widen, break up | TDN, TPN, TNN on ONE line `en_3v3_b`, one bus per net; TGN, BNC out (l2) | 26.73 x 12.15 -> 6.04 x 6.46 | 2 |
| `nen_s2d_pad` | gates by abutment, reverse one, short `kpm`, IN out | KP1, KP2 on ONE line `en_b`, `kpm` bridged (no pin); IN out (l2); turned 90 deg | 28.95 x 13.65 -> 28.83 x 4.68 | 2 |
| `nmisc_d2s_pad` | the same, short ones out, no redundant M2 | PDE1, PDE2 on ONE line `en_3v3`, `pde` bridged (no pin); DC1-3, IEN, TGN, TDN, SABN, BNC out (l2); turned 90 deg | 58.60 x 24.31 -> 53.87 x 5.24 | 1 (0.5 um islands) |
| `oa_nsmall_slot` | l2 breaks it up; no over-wide poly | gate heads per device (short devices' poly ends above their own COMP) | 13.66 x 18.31 (same) | - |
| `bg_nsmall_slot` | (not listed; same builder) | the same | 11.34 x 17.41 (same) | - |

Pins: same nets everywhere, except `nsw_s2d_pad` (no `en_3v3`, `iref`, `vbnc`), `nen_s2d_pad` (no `kpm`; pins now
on S / N, turned) and `nmisc_d2s_pad` (only `en_3v3`, `vss` left). Latch-up (l2-slot's `lu_check.py`): LU.3 at most
7.48 um in all cells, LU.7 3.0 % to 75 % (nsink_s2d_pad 3.6 % with the two-row strip, 2.9 % with one).

## At the top: assumptions and departures

1. **Own array generator, not `gf180prim.mos`.** This session's generator,
   `scripts/primitives/nmos/mos_array.py`, was written before `g1-klayout-flow` published `gf180prim`. Its
   polarity is a parameter, but only the N branch is verified. It is now in this session's own folder
   `scripts/primitives/nmos/`, so it collides neither with `gf180prim` nor with an `l1-pmos-arrays` file of the
   same name. The checks do use the shared library: `gf180prim.checks.run_all` and `gf180prim.netlist.Netlist`.
   Moving the geometry onto `gf180prim.mos` is open; I asked the coordinator whether that is wanted, since the
   cells already pass the PDK decks.
2. **Finger counts are layout decisions where they differ from the schematics.** Total W and L follow the
   schematics; how they are split into fingers does not always:
   - `oa_triode_slot`: nf 2 instead of 1.
   - `nsink_d2s_pad`: nf 8 instead of 6.
   - `ncasc_d2s_pad`: nf 4 instead of 2.
   - NBPC of the tree: its own strip of 2 x 1.2 um, outside the common centroid.
   - KP of the input pad's enable: two fingers of 1 / 25 um in series instead of one of 1 / 50 um, so that the
     cell fits the input pad's 37 um strip.

   Details are in `PRIMITIVES.md`, "Sizes and where they come from". The schematic sessions should back-annotate.
3. **Gate lines** (owner re-layout task, `docs/launch/PRIMITIVE_RELAYOUT_TASK.md`, 2026-12-03).
   - Nine cells are now built by `scripts/primitives/nmos/line_array.py`: devices that share a gate net sit on one
     poly line through their COMP islands.
   - Five cells that grew in the first re-layout take the **compact form**: one set of centre buses between facing
     lines (owner: "unnecessary duplication of center routes") and narrower buses.
     Those five are `oa_npair_slot`, `nfold_rb_slot`, `ncasc_d2s_pad`, `ncasc_s2d_pad` and `nab_d2s_pad`.

   Devices, W, L and total nf are unchanged, apart from two owner decisions (2026-12-03, relayed by the coordinator):
   - **End dummies:** a dummy on a gate line takes that line's gate net, D = S on a quiet net, "whatever is more
     compact", for all cells.
   - **DFLD removed:** the end dummies DFLD of `nfold_rb_slot` were on no sheet.
   - **BNC out of `nfold_rb_slot`** (owner: "maybe the long narrow transistor on top should be taken out of the
     array structure"): the cell is F on one gate line; l2-slot places BNC as a single transistor. The port names
     stay (`vbnc` is F's gate, `vss` the ring).
   - **One contact row in the guard ring** (owner: "DOUBLE GUARD RING MAY BE EXCESSIVE"; for the other 13
     cells: "Yes"): 0.38 um instead of 0.84 um on all 22 cells. Latch-up rules of the design manual 14.3.1 (not in
     the KLayout deck) are checked per cell in `macros/nmos_primitives/verification/RING.md`. LU.3 (MV: NCOMP
     within 15 um of a Psub tap) and LU.7 (tap contacts / gate area > 3 %, guideline) hold in all 22 cells; the
     four sink cells needed P+ tap strips between their grid rows (owner: "tap strip").

   Before / after per cell: `macros/nmos_primitives/verification/RELAYOUT.md`; the compact alternatives as
   proposed: `COMPACT.md`.
4. **Tools.** Until 17:10 UTC the container could not run the PDK decks, because its setup had lost its apt step.
   The checks of that period are Python ports, kept in `scripts/primitives/nmos/ports/`. Since
   `scripts/env/repair_setup.sh` (from `migration`) ran, every primitive is checked with the PDK decks and with
   Magic and netgen.

## Acceptance checks (task file `docs/launch/L1_primitives_TASK.md`)

One command for all of it (the negative LVS test per cell, `verification/<name>/negative/result.txt`, is part of
it since the re-layout):
`export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD; python3 scripts/primitives/nmos/run_nmos.py all`.
Table: `macros/nmos_primitives/verification/summary.txt`; logs: `macros/nmos_primitives/verification/<name>/`.

| Primitive | W x H (um) | PDK KLayout DRC | PDK KLayout LVS | Magic DRC | Magic + netgen | Doc + picture |
| --- | --- | --- | --- | --- | --- | --- |
| `nmirror_tree_slot` | 164.00 x 10.71 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nmirror_tree_pad` | 59.24 x 27.16 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `oa_npair_slot` (gate lines, compact) | 56.92 x 16.10 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `oa_triode_slot` (gate lines) | 12.28 x 23.24 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nsink_d2s_pad` | 58.46 x 24.91 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `ncasc_d2s_pad` (gate lines, compact) | 39.34 x 15.12 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nmirror_rb_slot` (retired 2026-12-03) | 21.08 x 12.64 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nmirror_tree_rb` (gate lines, compact; new) | 20.28 x 10.53 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nmirror_bd_slot` (gate lines) | 21.88 x 11.74 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nfold_rb_slot` (gate lines, compact) | 43.88 x 6.84 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `oa_nsmall_slot` | 13.66 x 18.31 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nsw_rb_slot` | 10.24 x 9.31 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nsink_s2d_pad` | 62.18 x 35.79 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nsink_s2d_narrow` | 41.66 x 64.10 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nsink_s2d_el` | 33.86 x 88.45 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `ncasc_s2d_pad` (gate lines, compact) | 26.96 x 14.44 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nmirror_tree_s2d_pad` | 29.85 x 22.61 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nsw_s2d_pad` | 26.73 x 12.15 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nen_s2d_pad` | 28.95 x 13.65 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nab_d2s_pad` (gate lines, compact) | 27.29 x 12.44 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `nmisc_d2s_pad` | 58.60 x 24.31 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `bg_npair_slot` (gate lines) | 28.28 x 17.32 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |
| `bg_nsmall_slot` | 11.34 x 17.41 | 743 rules, 0 violations | match | COUNT 0 | match uniquely | yes |

All of these are verified: they are read from the logs (`DRC RESULT: SUCCESS (0 violations)`,
`Congratulations! Netlists match.`, `COUNT: 0`, and `Circuits match uniquely` in
`verification/<name>/magic/<name>.magic.lvs/<name>.lvs.out`), not from exit codes. The LVS deck
also rejects broken versions of `oa_npair_slot`: a Metal2 short, a cut gate and a missing via
(`macros/nmos_primitives/verification/negative_pdk_lvs.txt`).

## Task R step 1 (owner decisions 8 Dec; `docs/launch/L2_REJOIN_STRETTO_TASK.md`, "Decisions")

- **Narrow end dummies (1 um)** in the gate-line cells:
  - `bg_npair_slot` 28.28 x 17.32 um;
  - `oa_npair_slot` 56.92 x 16.10;
  - `nmirror_bd_slot` 21.88 x 11.74;
  - `ncasc_d2s_pad` 39.34 x 15.12;
  - `ncasc_s2d_pad` 26.96 x 14.44;
  - `nab_d2s_pad` 27.29 x 12.44.
- **`nfold_rb_slot`:** F as one 40 um island, 43.88 x 6.84.
- **Ringless `nsw_s2d_pad` and `nen_s2d_pad`** (l2-input-pad request): the block supplies the substrate tap.
  - The bare cells show only `DF.14_MV`: the deck's coded 15 um tap distance, the same limit as LU.3.
  - All checks run on a test fixture: the cell plus a one-row P+ ring tied to its `vss` pins,
    `layout/gds/<cell>_fixture.gds`.
- **`nmirror_tree_s2d_pad` without its west ring side**, abutting `nsink_s2d_pad`'s east ring.
- The report with all proposals and the block's latch-up figures: `STEP1_REPORT.md`. Back-annotation:
  `BACKANNOTATION.md`.

## The three first criteria

These are layout primitives; headroom at 3.0 V, device voltages at 5.5 V and pad-pin behaviour belong to the
schematic sessions. What the layout contributes:

- Every device is `nfet_06v0`, and Dualgate covers each whole cell.
- The bulk of every device is the ring net `vss`. No deep n-well is used.
- Gate lengths are as in the schematics, all at least 2 um, above the 0.7 um minimum (`PL.2_MV`).

## Open problems

- **Pad zones** (`macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md`: D0 70 x 54.75, D1 70 x 35, D2 / D3 17.75 x 47.25 um).
  Every output-pad primitive is narrower than 70 um. For the input pad, `nsink_s2d_pad` (62.2 x 35.8 um) fits D0,
  and `nsink_s2d_el` (33.86 x 88.5 um, nine rows of two fingers) fits the 35 um side strip EL of the wide input
  pad (request of `l2-input-pad`).
  The narrow form `nsink_s2d_narrow` (41.7 x 64.1 um) is still wider than the 37 um strip of the moved-block
  variant: 17 fingers of 6 / 6 um with end dummies do not fit there at L 6 um. Opening the west and east ring
  sides would bring it to 40.1 um, but its tap strips (latch-up) join the west ring, so that needs another tie.
- **Replica bias at `g2-slot` `DEVICES.md` v3** (c3268af): `nmirror_rb_slot` (NI, NBP, SF) and `nfold_rb_slot`
  (F, BNC) are redrawn (and again as gate lines, 2026-12-03); the switches and SKS are at L 1 um. The OTA mirror `nmirror_bd_slot` is unchanged in v3.
- **`nmirror_tree_rb`** (new, owner decision 3): the `bias_tree_rb` tree without SF (SF is l2-slot's single
  transistor). Accepted (6a567e6a); `nmirror_rb_slot` is retired (`macros/nmos_primitives/RETIRED.md`). MDTN6 and MDTN7 have the same terminals (D = S = `vss`,
  G = `ni`), so LVS merges them into one device of W 4.4 um.
- **Slot height.** All slot primitives are at most 23.2 um high (`oa_triode_slot`), inside the 33 um target. The
  longest is `nmirror_tree_slot` (164.9 um); the gate-line cells are 12 to 58 um long.
- **Not yet drawn:**
  - SB of the output pad: its bulk is `vsso`, so it belongs with the pad's output block, not in a `vss` ring;
- **Input pad sinks.** In `nsink_s2d_pad` all five devices have odd finger counts, so no symmetric pattern centres
  them. A grid search does (`cc_grid`). The centroid offsets of SX and SY are listed in `PRIMITIVES.md`.
- **Merged S/D channels** (owner: "the wires between the top rows look redundant"): rows that face each other with
  their S/D sides share ONE bus channel (`share_sd`). Eight cells get 1.1 to 10.0 um lower: the four sinks,
  `nmirror_tree_pad`, `nmirror_tree_s2d_pad`, `nen_s2d_pad` and `nmisc_d2s_pad`. Tap strips there are the channel's
  `vss` track. Pin y positions change, see `macros/nmos_primitives/verification/RING.md` and `MERGED_PINS.txt`.
- **Latch-up in the sink cells, solved:** `nsink_s2d_pad` and `nsink_s2d_narrow` broke LU.3 (more than 15 um
  from a tap, with the double ring too), and the four sink cells missed the LU.7 guideline with one contact row.
  The owner chose tap strips. P+ tap strips between the grid rows (`taps_after`) bring LU.3 to at most 8.48 um
  and LU.7 to at least 3.2 % (after the channel merge). The pin shifts for l2-input-pad and l2-output-pad are in `RING.md`.
- **Antenna and density** rule decks are excluded, as in `FLOW.md`.

## Rerun

```
cd <repository root>
bash scripts/env/repair_setup.sh                 # only if klayout / magic are missing (FLOW.md, section 0)
export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
python3 scripts/primitives/nmos/run_nmos.py all  # generate, PDK DRC + LVS, Magic DRC, netgen LVS, pictures
python3 scripts/primitives/nmos/run_nmos.py all --ports   # also this session's Python ports and their tests
python3 scripts/primitives/nmos/doc_nmos.py      # docs/migration/l1-nmos-arrays/PRIMITIVES.md
python3 scripts/primitives/nmos/nmos_arrays.py oa_npair_slot --out /tmp/x w=4 l=2 reps=2   # other sizes
```
