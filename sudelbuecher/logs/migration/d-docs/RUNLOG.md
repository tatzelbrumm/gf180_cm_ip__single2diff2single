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
