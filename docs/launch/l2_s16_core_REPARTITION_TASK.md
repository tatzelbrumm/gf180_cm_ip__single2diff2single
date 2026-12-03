# l2-slot: s16_core re-partition and layout from the drawn schematics

Owner, 2026-12-03: the `s16_core` layout is a mess. First partition it and correlate it to the existing schematic
macros, then lay it out. Schematic is master (COMMON_RULES section 2).

## State found by the coordinator

`macros/s16_core/layout/klayout/s16_core.gds` is one flat cell built by `scripts/l2_slot/s16_core.py` from
`macros/s16_core/netlist/source/s16_core.spice`, a flat netlist older than the drawn sheets.

| Drawn macro (sheet) | Devices in s16_core | Only in the sheet |
| --- | --- | --- |
| `oa_core_pd` | all 17 | none |
| `bias_dist_pd` | PO0..2, POC0..2, PS0..2, SPU, TSN, TSP | PB0..2, PBC0..2, PBV, PBCV; sheet has en0_b, en1_b, en2_b, layout one en5_b |
| `pad_ref_rb` (bias_tree_rb, vcm_rb, vref_s2d_rb, bypass_rb) | BA BB BD BM BNC BP BT CB NBP NI PBNC SF TDN TGN TGP F | CBM CBR MDM MDPBN MDT MDTN6 MDTN7 SPD |
| none of the three | DFLD DNBD DNPR DNRB DOAE DOAP0 DTL DTRI SPDC SPDR SPG (SPG is in `bg_core_pd`) | |

## Phase 1: partition (report, no layout)

1. One table per drawn macro: sheet instance, its device in s16_core (or "missing"), W/L/nf in both, nets in both.
2. List every s16_core device not in a sheet (dummies, renamed switches) and every port difference.
3. Proposed cell hierarchy: one layout cell per drawn macro (sub-sheets of `pad_ref_rb` as cells where useful),
   placement inside the current s16_core footprint under the art (FLOORPLAN.md section 2).
4. Push `docs/migration/l2-slot/S16_CORE_PARTITION.md` on `claude/l2-slot`, report to the coordinator.

Dummies or devices the layout needs that are not in a sheet: list them for the owner; do not edit the sheets.

## Phase 2: layout (after the coordinator accepts phase 1)

1. One cell per drawn macro; reference netlist exported from its xschem sheet; KLayout DRC 0, LVS match, Magic DRC
   0, netgen match, negative test (one device changed must fail).
2. Assemble them as the s16_core block in `slot_16`; slot-level LVS against the slot_16 sheet's netlist; box check.
3. The old flat cell stays in git history; replace it on the branch, do not delete the builder outputs others use
   until the new block is accepted.

s16_bg stays on hold (owner's l1 array review). No harness changes.
