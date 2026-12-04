<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Slot 16 of Chipalooza #3 as delivered: documentation

Slot 16 of Chipalooza #3 (GlobalFoundries GF180MCU, PDK variant gf180mcuD): an input pad that turns a single-ended
pad voltage into a differential pair (gain 2), an output pad that turns a differential pair back into a pad voltage
(gain ½), and in the slot the references, replica bias, amplifier blocks and control that serve them. Delivered on
2026-12-04 as `final/gds/slot_16.gds` (top cell `slot_16`) and `pads/` in `tatzelbrumm/gf180_cm_slot16`.

**No silicon exists.** Every number is a simulation or a layout check, with its source file.

## Key numbers

| Quantity | Value | Conditions, view |
|---|---|---|
| Input pad gain | 1.9977 to 1.9995 | joint corners, 3.0 to 5.5 V, extracted |
| Input pad window (INL ≤ 2 mV) | vref ± 0.35 V; INL up to 4.31 mV at 3.0 V, −40 °C, ss (known deviation) | schematic |
| Input pad bandwidth | 1.67 to 2.60 MHz | joint corners, extracted |
| Output pad gain | 0.4951 to 0.5000 | joint corners, schematic |
| Output pad bandwidth, 1 kΩ ∥ 100 pF | 1.49 to 2.52 MHz, phase margin ≥ 70.4° | joint corners, schematic |
| Output pad offset, mismatch | −24.2 / +21.2 mV in 30 draws (limit ±20 mV, known deviation) | schematic |
| References | Oguey-Aebischer 4.10 to 6.04 µA, bandgap 3.89 to 7.17 µA | 5 MOS corners (resistor corner tied), 3 temperatures, 3.0 to 5.5 V, schematic |
| vcm / vref | 1.088 to 1.149 V / 0.469 to 0.806 V | same corners, schematic |
| Slot current `vdd_5v0`, enabled | 145.2 to 269.7 µA | representative subset, extracted |
| Pad ring current, output pad | 287 to 363 µA | joint corners, 3.0 to 5.5 V, schematic |
| Layout checks of `slot_16` | KLayout DRC 0, LVS match (41 ports), Magic DRC 0, netgen match | delivered GDS |

## Files of this document set

| File | What |
|---|---|
| `DIGEST.md` | the data sheet: conventional form, every row with its source |
| `DIGEST_2page.md`, `DIGEST_3page.md`, `DIGEST_5page.md` | short digests of the data sheet (2, 3, 5 pages); every number taken from `DIGEST.md` |
| `README.md` | this file: key numbers, what is delivered, what was not done |
| `HOW_IT_WORKS.md` | the circuits and the control |
| `datasheets/` | one data sheet per block, with the full deck tables (`datasheets/tools/cace_tables.py`) |
| `ACHIEVED_VS_LIMITS.md` | every limit of `docs/SPEC.md` against the result |
| `TEST_PLAN.md` | bring-up and measurement on silicon |
| `pix/` | figures and the scripts that make them |
| `book/build_book.py` | the build script |
| `pdf/` | the two PDFs (below) |

**Build.** From the repository root, with pandoc 3.1.3 and WeasyPrint (`pip install weasyprint`; tested with 70.0):

```
python3 docs/chipalooza3_as_delivered/pix/make_block_diagram.py   # figures (layout renders also need KLayout and the PDK:
python3 docs/chipalooza3_as_delivered/pix/make_layout_png.py      #  PDK_ROOT=/foss/pdks)
python3 docs/chipalooza3_as_delivered/pix/make_plots.py           # typical curves (matplotlib)
sh docs/chipalooza3_as_delivered/pix/make_schematics.sh           # schematic renders (xschem, xvfb-run, cairosvg)
python3 docs/chipalooza3_as_delivered/book/build_book.py          # both PDFs from HEAD
```

`build_book.py` makes exactly five files, all from the same commit:

| PDF | From | Pages |
|---|---|---|
| `pdf/slot16_datasheet.pdf` | `DIGEST.md` | no page limit |
| `pdf/slot16_digest_2page.pdf` | `DIGEST_2page.md` | at most 2 |
| `pdf/slot16_digest_3page.pdf` | `DIGEST_3page.md` | at most 3 |
| `pdf/slot16_digest_5page.pdf` | `DIGEST_5page.md` | at most 5 |
| `pdf/slot16_databook.pdf` | the data sheet as Part 0, then every file of this folder, then the appendices | |

Each names its source commit on every page. The build fails if a short digest exceeds its page limit or contains a
number that does not appear in `DIGEST.md`, so the digests cannot drift from the data sheet. It also writes
`book/build_report.txt` (link, table, page and number checks) and the intermediate `book/_build/` (not committed).
No other copies or older versions of the PDFs are kept.

## 1. What is delivered

| File (in `tatzelbrumm/gf180_cm_slot16`) | Content | Made from |
|---|---|---|
| `final/gds/slot_16.gds` | slot layout, top cell `slot_16`, 1274.27 × 412.71 µm, md5 `05e0f3ab` | byte copy of `macros/slot_16/layout/slot_16.gds` |
| `pads/gf180mcu_IOPadSingle2Diff/` | input pad part: GDS (gz), LEF, SPICE | `scripts/harness/build_pad_views.py` |
| `pads/gf180mcu_IOPadDiff2Single/` | output pad part: GDS (gz), LEF, SPICE | same |
| `pads/pads.txt`, `README.md`, `PROVENANCE.json`, `LICENSE` | pad list, package description, sha256 and source of every file | `scripts/harness/build_handoff.py` |

The package is prepared in this repository as `handoff/gf180_cm_slot16/`; its README is Appendix B. It was
delivered as `tatzelbrumm/gf180_cm_slot16` `main` @ `25f1f51`; its files are byte-identical to `914eea3`, only the README
changed (a correction of the output pad's view-LVS statement, `docs/migration/coordinator/ACCEPTANCE.md`, h-harness d1313a14).

## 2. What was not done

- No silicon.
- Harness run 12 with the delivered package ran to the final chip GDS and extraction; slot and pads are identical to
  the delivered files there. Its top-level LVS cannot compare slot 16's custom pads at chip level (it needs harness
  changes); the region LVS (slot and both pads as placed, against the schematic top) passes
  (`docs/migration/h-harness/run12/README.md`).
- The delivered output pad (62 cases) and the delivered slot (39 cases, DC only) were simulated on their extracted
  layout for representative subsets (owner 4 Dec), not over the full corner grid. Slot start-up and enable transients
  were not simulated on the delivered slot.
- ESD of the delivered pads: representative subset only (48 cases); the models cannot show snapback, thermal failure
  or oxide breakdown; output pad CDM not shown.
- Firmware for the power sequencing is the harness's; this project specifies it (`docs/OPERATING_LIMITS.md` §1.1)
  but did not write or test it.

## 3. How the design was made

The design is a port of the IHP SG13CMOS5L slot 7 of Chipalooza #2 (`tatzelbrumm/sg13cmos5l_cm_slot7`), made with AI
assistance: coding-agent sessions, each with a task file in `docs/launch/`, wrote schematics, decks, layout
generators and checks; a coordinating session accepted their results (`docs/migration/coordinator/ACCEPTANCE.md`);
the designer (owner) decided the specification changes and deviations (`docs/migration/coordinator/LIMIT_CHANGES.md`).
The same applies to this document set, which was written by such a session from the committed results; it re-ran
no simulation. Each statement is traceable to a file at the commit printed on every page.
