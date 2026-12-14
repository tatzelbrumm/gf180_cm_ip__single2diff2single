# d-docs run log

Session `d-docs` of the gf180mcuD migration. Design-repository branch `claude/d-docs` (from `migration` @ `ae4ace7`).

## 2026-12-04

- Read `docs/launch/COMMON_RULES.md`, `docs/launch/D_docs_TASK.md`, `CLAUDE.md`; created `claude/d-docs`.
- Installed WeasyPrint 70.0 (`pip install --break-system-packages weasyprint docopt-ng`); pandoc 3.1.3 from the image.
- Cloned read-only: `tatzelbrumm/sg13cmos5l_cm_slot7` (`chipalooza2-documentation`, model document set);
  `google/gf180mcu-pdk` @ `de3240d` sparse (`docs/physical_verification/design_manual`,
  `docs/analog/spice/elec_specs`) for the ratings: DM 14.1.1 to 14.1.4.2; EPS 2.0, 5.4, 5.5, revision table
  `9_Appendix.csv` (last revision 10).
- Committed `build_book.py` unchanged from slot 7 (`b3b45d4`), then adapted it (`f68a987`).
- Three read-only sub-agents collected the numbers with their source files (input pad, output pad, slot); spot checks
  against the files: pexsplit gain 1.99902 / 1.99934 / 1.99949, INL 43.333 mV fail, 76 pass; d2s_sys Vos_out 0.018 /
  1.378 mV; slot_modes_3v3_d2s I5 184.09 uA; SLOT_16.md n-well 50 LU.7 2.9 %. All matched.
- Data sheet `DIGEST.md` + `pdf/slot16_datasheet.pdf` (`71dc942`, built from `2b3e4e8`); progress report 1 sent to the
  coordinator with the gaps and disagreements.
- Failure fixed: `cace_tables.py` first counted 97 pass in `design_d2ssys` (98 in the file) because a parameter name
  contains `|` ("-20 log |pad / DVDD|"); parser now joins the extra cells.
- Data book sources (`47ff3e5`), cover fix (`c1ca11a`), both PDFs (`40c2d20`), `docs/migration/d-docs/SUMMARY.md`
  (`cc2f21a`). Builder report: 0 problems.
- Not done: typical-curve plots, schematic renders.
- Plots `pix/make_plots.py` (references, vcm / vref vs temperature). Found while plotting: the slot benches tie the
  resistor corner to the MOS corner (`scripts/g2slot/simlib.py` `RES_FOR`, 60 runs); the documents called these
  joint corners. Corrected to "slot corners" (`2d38234e`), PDFs rebuilt (`911a6d05`), coordinator told (report 3).
- Owner's answer (via the coordinator): update OPERATING_LIMITS, pad curves, schematic renders; gaps closed by the V
  task. Merged `migration` @ `bbf79174` (`5427d561`).
- `docs/OPERATING_LIMITS.md` brought up to date (`82bf1c4b`), section 7 with every change and source. Found: the data
  sheet's ramp row came from a sub-agent digest and was wrong (said <= 56 nA / 82.6 uA; file: <= 145.6 nA / 87.11 uA);
  fixed (`2e50e4c2`). Lesson: spot-check every digest number used, not a sample.
- Pad curves from the CACE per-run tables (`make_plots.py`); first output pad plot was empty for 3.0 / 3.3 V because
  those tables have no `vdd` column (fixed supply per group): `runs()` now takes the group's supply.
- Schematic renders, 14 sheets (`make_schematics.sh`, 17 s). PDFs from `c4daa8af` (`89656e45`).
- Short digests 2 / 3 / 5 pages with build checks: page limits, and every number of a digest must appear in DIGEST.md
  (caught two deck counts missing from DIGEST.md; added there). LU.7 owner-accepted; view-LVS correction per pad;
  enable-control case 2 label fixed ("slot enabled, bandgap selected", checked in tb_dc.tb).
- Gap results folded in as each was accepted: output pad subset (row 3), slot subset (row 6, mixed MOS x R), input pad
  subset (rows 1 / 2) and the whole-slot rerun of its output CM error (41.5..89.0 mV, open fail), ESD (row 8).
  Schematic appendix redone as vector SVG, one sheet per landscape page.
- Build 47e92b16 accepted, merged into migration as 31516aae; preview copied to gf180_cm_slot16
  chipalooza3-documentation. Waiting for rows 7 and 9 and the owner's decision on the output CM error.

## 2026-12-04, report 21: final DRC of run 12

- Merged migration 0bd31f1d. DIGEST.md and the three digests: harness run 12 row now says final DRC complete, 19 of 19 groups,
  7599 items in 28 rules elsewhere in the chip, none in slot 16 or the pads, M1.2a 0, density clean (source H2,
  run12/README.md "drc-final (19 deck groups): complete").
- Text 18b9d8c2, PDFs abcb6a24 (0 problems; 14 / 2 / 3 / 4 pages). Reported to the coordinator.

## 2026-12-04, report 22: row 7 round trip (schematic)

- Merged migration b2e84943. New source R1 (docs/migration/g1-test-decks/ROUNDTRIP_DELIVERED.md). DIGEST.md: four
  round-trip rows + footnote 5, verification subsection, open fail (error max vs SPEC window, owner's decision), gap
  items (rcx running; reference start-up). Digests, ACHIEVED_VS_LIMITS, HOW_IT_WORKS updated.
- Text 849e3707, PDFs ad57f75d (0 problems; 15 / 2 / 3 / 5 pages). Reported to the coordinator.

## 2026-12-04, report 23: row 7 rcx, gap lists closed

- Merged migration 5e89747c. DIGEST.md: rcx rows, footnote 5 (rcx model, 24-case subset), subset table in the round-trip
  verification subsection, solver note, open-fail rcx numbers, gap list header "all nine rows closed".
  Digests: verification row, Not-done header and items; fixed a stray "no" in the Not-done line of all three digests.
- Text d99e4e83, PDFs 1d80ccf6 (0 problems; 15 / 2 / 3 / 5 pages). Reported to the coordinator.

## 2026-12-04, after report 23

- Coordinator accepted report 23 (merged into migration as 5ada7fa5, preview cbfd804); task V closed. Stood by for
  the owner's decisions on the round-trip input window and the slot reference start-up. No further changes to the
  document set after 1d80ccf6.

## 2026-12-14, handover

- Owner request via the coordinator: tag the state of every session at gf180_cm_slot16 d5da800 and log / chat-log
  each session's activities. No design work, no new runs.
- Chat log re-exported in full (34 turns, 2026-12-04 16:06 to 2026-12-14) with the house exporter, model identifiers
  and search patterns redacted as before: `sudelbuecher/chatlog/2026-12-04_opus_migration_d-docs.md`. The three
  background sub-agents of 4 Dec (number collection with sources: input pad, output pad, slot system) exported beside
  it as `..._subagent_1_input_pad_numbers_with_sources.md`, `_2_output_pad_...`, `_3_slot_system_...`.
- Open at handover (owner's decisions): round-trip input window (SPEC window against the slot's vref); slot reference
  start-up (zero-current DC solution, no power-up transient).
- Frozen at handover/slot16-d5da800/d-docs (1d80ccf6).
