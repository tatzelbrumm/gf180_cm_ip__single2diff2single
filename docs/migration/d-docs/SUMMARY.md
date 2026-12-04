# d-docs: summary

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/d-docs` (from `migration` @ `ae4ace7`).
Task `docs/launch/D_docs_TASK.md`. Written 2026-12-04. Documentation only: no design file, netlist, layout or
hand-off file was changed, and no simulation was rerun.

## Assumptions (read first)

1. **Commit attribution without a model name.** The task file forbids model identifiers in commits; the session's
   default attribution line names one. Commits end with `Co-Authored-By: Claude <noreply@anthropic.com>` and the
   session line.
2. **Harness artifacts not read.** The fork `tatzelbrumm/gf180mcu_ocd_chipalooza` (`chipalooza_artifacts_*`) is
   outside this session's repository scope; chip-level evidence is cited from `docs/migration/coordinator/STATUS.md`
   (4 Dec 12:00).
3. **Newer accepted result wins** where sources disagree (task file); each disagreement is listed in
   `docs/chipalooza3_as_delivered/ACHIEVED_VS_LIMITS.md` and was reported to the coordinator.
4. **Ratings** are cited from `google/gf180mcu-pdk` at `de3240d` (Design Manual 14.1; Electrical Parameters
   Specification revision 10), cloned read-only; the PDK installed in the container ships no manual.

## Products

| Product | Files | Commit |
|---|---|---|
| Data sheet | `docs/chipalooza3_as_delivered/DIGEST.md`, `pdf/slot16_datasheet.pdf` | first build `71dc942` (from `2b3e4e8`) |
| Data book | `README.md`, `HOW_IT_WORKS.md`, `datasheets/` (5 sheets + `tools/cace_tables.py`), `ACHIEVED_VS_LIMITS.md`, `TEST_PLAN.md`, `pdf/slot16_databook.pdf` | `40c2d20` (PDFs from `c1ca11a`) |
| Figures | `pix/make_block_diagram.py` → `slot16_block_diagram.svg`; `pix/make_layout_png.py` → `layout/*.png` | same |
| Build script | `book/build_book.py` (unchanged copy from slot 7 committed first, `b3b45d4`) | same |

## Acceptance checks of the task file

| Check | Command | Output | Result |
|---|---|---|---|
| Data sheet in conventional order (features … files), "no silicon" on page 1 | `build_book.py --digest-only` | `pdf/slot16_datasheet.pdf` | pass |
| Every number with source, view, conditions | review | `DIGEST.md` column "Src" + source table | pass (per row or per table header) |
| Deviations and gaps from STATUS 4 Dec 12:00 stated | review | `DIGEST.md` "Limitations", `README.md` §2 | pass |
| Ratings cited from PDK documents with section | review | `DIGEST.md` "Absolute maximum ratings" | pass |
| Data book and data sheet from one script, one commit; README names the files | `build_book.py` | both PDFs name `c1ca11a`; the book contains the data sheet as Part 0 | pass |
| Deck tables equal the committed CACE summaries | `datasheets/tools/cace_tables.py --check` (run by the builder) | `book/build_report.txt`: 0 problems | pass |
| Links resolve | builder | `book/build_report.txt`: 0 problems | pass |
| Typical curves (plots) as in slot 7 | `pix/make_plots.py` | `pix/plots/*.png` | pass: references, replica bias, both pads (deck values over corners; no waveforms: the decks keep none) |
| Schematic renders as in slot 7 | `sh pix/make_schematics.sh` | `pix/schematics/*.svg` (14 sheets, vector, one per landscape page) | pass |

## Second round (owner, 4 Dec, via the coordinator)

| Item | Commit |
|---|---|
| `docs/OPERATING_LIMITS.md` brought up to the accepted state of `migration` @ `bbf79174`; its section 7 lists each change with its source | `82bf1c4b` |
| Data sheet ramp row corrected (`ramp_glitch_split.txt`: end <= 145.6 nA, peak <= 87.11 uA); gaps of `docs/launch/V_gaps_TASK.md` added | `2e50e4c2` |
| Pad typical curves; schematic renders | see the git log of `docs/chipalooza3_as_delivered/pix/` |

| LU.7 guideline owner-accepted for now; short digests 2 / 3 / 5 pages with page-limit and number checks | see the git log |

## Open problems

- Transient waveforms are not plotted (the decks store measured values only).
- Gaps in the evidence, stated in the documents: no extracted run of the input pad with the current INL / window
  definitions; no transient / enable result on the split input pad; no extracted simulation of the delivered output
  pad or slot; whole-slot current at typical 3.3 V only; LU.7 2.9 % in two n-wells versus "LU ok".

## Rerun

```
pip install --break-system-packages weasyprint          # 70.0; pandoc 3.1.3 from the image
python3 docs/chipalooza3_as_delivered/pix/make_block_diagram.py
python3 docs/chipalooza3_as_delivered/pix/make_plots.py
PDK_ROOT=/foss/pdks python3 docs/chipalooza3_as_delivered/pix/make_layout_png.py
python3 docs/chipalooza3_as_delivered/datasheets/tools/cace_tables.py
python3 docs/chipalooza3_as_delivered/book/build_book.py
```
