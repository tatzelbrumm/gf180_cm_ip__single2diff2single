# Task D: documentation of slot 16 as delivered (data book and data sheet)

Session name `d-docs`. Branch `claude/d-docs`, from `migration`. Read `docs/launch/COMMON_RULES.md` first, then
`CLAUDE.md`. Started 4 Dec 2026 by the coordinator at the owner's request.

## Goal

A document set for slot 16 of Chipalooza #3 (gf180mcuD) and its two custom pads, **as delivered** in
`tatzelbrumm/gf180_cm_slot16` (`final/gds/slot_16.gds`, top cell `slot_16`, and `pads/`). The model is the
document set of the IHP slot 7 (Chipalooza #2). Clone it read only:

- repository `https://github.com/tatzelbrumm/sg13cmos5l_cm_slot7`;
- branch `chipalooza2-documentation`;
- folder `docs/chipalooza2_as_taped_out/`.

It contains:
- `README.md` with key numbers, `HOW_IT_WORKS.md`, `glue_logic.md`;
- `datasheets/` with `tools/make_datasheet.py`;
- `ACHIEVED_VS_LIMITS.md`, `TEST_PLAN.md`;
- `DIGEST.md`;
- `book/build_book.py`, which builds `pdf/slot7_databook.pdf` and `pdf/slot7_digest.pdf`.

Reuse its structure and tools; the content comes from this repository.

## Who reads it (owner, 4 Dec)

There are two products:

| Product | Purpose |
| --- | --- |
| **Data book** | The full documentation: everything that is relevant. |
| **Data sheet (digest)** | For a reviewer who checks rules and regulations, wants specifications in a form he knows, and looks for any reason to declare an AI-assisted slot inadmissible. |

Write for the second reader everywhere, the data book included.

- **Conventional data-sheet form.** In order: features, description, block diagram, pins, absolute maximum ratings,
  recommended operating conditions, electrical characteristics as min / typ / max with conditions, typical curves,
  modes, power sequencing, verification, limitations, files.
- **Every number has a source.** For each number give:
  - simulation or check;
  - schematic, extracted layout or both;
  - corners, temperature, supply;
  - the file it comes from, at the commit of the document set.
- **No silicon exists; say so on page one.**
- **State deviations and gaps openly; never soften them.** Take them from these sections of
  `docs/migration/coordinator/STATUS.md`:
  - "Known deviations (owner-accepted)", 4 Dec 12:00 section;
  - "Open for the owner", 4 Dec 12:00 section;
  - "Chip-level evidence", 4 Dec 12:00 section.

  This includes what was not done:
  - no silicon;
  - no full harness run of the delivered slot;
  - no full-chip LVS in the harness flow.

  If a rule-minded reader can find a gap, he must find it in our text first.
- **Ratings and process limits are cited from the PDK documentation:** document, revision, section. Do not take them
  from memory.
- **No marketing words, no claims beyond the evidence.** Describe the method only where provenance or verification
  needs it, factually.
- **The data book and the data sheet must agree.**
  - Both are built by one script from one commit.
  - No frozen copies of old versions. In slot 7, two kept short digests went stale the same evening; do not repeat
    that.
  - The README states exactly which files the script makes.
- **Reproducible.** The PDFs name the source commit, and the build command is in the README. The tools are pandoc
  (3.1.3 in this image) and WeasyPrint (not installed: `pip install weasyprint`, or report).

## Sources (this repository, branch `migration`)

- `docs/SPEC.md` (acceptance limits), `docs/OPERATING_LIMITS.md`, `docs/migration/coordinator/LIMIT_CHANGES.md`.
- `docs/migration/coordinator/STATUS.md` (4 Dec 12:00 section and later) and `ACCEPTANCE.md`: what was checked, by
  whom, with which result.
- The macros in slot_16 (`macros/slot_16`, `s16_core`, `s16_bg`, `s16_ctrl`, `pad_ref_rb`, the two pad macros), their
  `verification/` and CACE / testbench results.
- `handoff/gf180_cm_slot16/README.md` and `PROVENANCE.json`: what is delivered and where every file comes from.
- Harness run results: fork `tatzelbrumm/gf180mcu_ocd_chipalooza`, branches `chipalooza_artifacts_*` (read only).
- Firmware and power sequencing: `docs/OPERATING_LIMITS.md` section 1.

Where sources disagree, the newer accepted result on `migration` wins. Report each disagreement to the coordinator; do
not resolve it silently.

## Deliver

On `claude/d-docs`, in `docs/chipalooza3_as_delivered/`:

1. **First, the data sheet:** `DIGEST.md` and `pdf/slot16_datasheet.pdf`. Send the coordinator a progress report with
   the PDF when it builds; the owner wants to see it early.
2. **Then the data book:**
   - `README.md` with key numbers, `HOW_IT_WORKS.md`, `datasheets/` for each pad, the replica bias, the enable
     control and the slot system;
   - `ACHIEVED_VS_LIMITS.md` (SPEC.md limit against result, pass / known deviation / not checked);
   - `TEST_PLAN.md` (bring-up and measurement on silicon);
   - `pdf/slot16_databook.pdf`.
3. **Then figures.** Layout images, plots and schematics where the slot 7 set has them, made by scripts that are
   committed beside them.

## Rules

- Do not change design files, netlists, layouts or the hand-off package. Documentation only.
- Push only to `claude/d-docs`. No model identifiers anywhere in the documents or commits.
- Owner's style:
  - short sentences, tables;
  - explicit file paths and branches;
  - no labels like A / B for choices;
  - in prose, name things by role, not by commit hash. Hashes belong in provenance.
- Report to the coordinator at each product: commit, what is in it, what is open.
