<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Subagent 1 of the session "session_01XU3KH7nU4Eg7tuD35SU8t5": Gather pad differential-range data (agent type general-purpose, background, read-only research). The message shown as "User" is the brief written by the main session's assistant, not a message from the owner; the subagent's final report went back through a hand-back call and is appended verbatim at the end of this file

Session `session_01XU3KH7nU4Eg7tuD35SU8t5, subagent 1`, Claude (model not named: no model identifiers in repository files).
Verbatim export of the displayed conversation: user messages, visible replies and `SendUserMessage` texts as written;
tool calls as `*[ ]*` summaries (actions and observable results only); shell commands verbatim in collapsed blocks, their output omitted.
The internal reasoning trace is not included. Redacted: the owner's e-mail address and model identifiers.
Times are Europe/Berlin. Exported through the record stamped 2026-12-12 23:04; later turns are not in this file.

## Turn 1 — 22:58

**User:**

Research task, read-only (do not modify, commit or push anything; work in the existing checkout /home/user/gf180_cm_ip__single2diff2single and use `git show <ref>:<path>` / `git log` / `git grep` on remote refs; run `git fetch origin` first if a ref seems missing).

Project: GF180MCU (gf180mcuD) analog IP "single-ended -> differential -> single-ended converter" between analog pads. Two pad macros:
- input pad: `macros/gf180mcu_IOPadSingle2Diff` (single-ended input -> differential output into the slot),
- output pad: `macros/gf180mcu_IOPadDiff2Single` (differential input from the slot -> single-ended output).
The owner wants a DATA SHEET of the input and output pads that shows "the problem of insufficient differential voltage range" (the differential signal range the pads can produce / accept is too small, or the two don't match).

Find the evidence and numbers:
1. Simulation / characterization results for both pads: CACE results (`macros/*/verification/cace/results/`, `*.md` summaries, CACE `.yaml`/`.txt` specs), testbench outputs, operating-limit documents (`docs/OPERATING_LIMITS.md`, `docs/*PAD*`, `docs/migration/**` summaries, BACKANNOTATION / SUMMARY / RESULTS files), on branch `migration` and on the session branches: `origin/claude/g2-input-pad`, `origin/claude/g2-output-pad`, `origin/claude/g1-pad-devices`, `origin/claude/g1-test-decks`, `origin/claude/l2-input-pad`, `origin/claude/l2-output-pad`, `origin/claude/g2-slot`, `origin/main` (list `git branch -r` for others with pad / cace / test in the name).
2. For each pad: supplies (3.3 V / 5 V), input range (single-ended and common-mode), differential output range / swing (input pad), accepted differential input range and linear range (output pad), output swing, gain, bandwidth, offset, enable behaviour, and any stated limits or failures (spec min/max vs measured, pass/fail).
3. What exactly is the "insufficient differential voltage range" problem: where is it stated or visible (quotes with file path @ branch and commit), with numbers (e.g. the input pad's differential output range vs the output pad's linear differential input range, clipping, compression, headroom).
4. Any existing plots (PNG/SVG) that show transfer curves, swing or range, with path @ branch.

Report back (this is your whole output, make it self-contained): a structured summary per pad with a table of parameters (value, unit, conditions, pass/fail if known, source path @ branch @ short commit), a short section stating the differential-range problem with the key numbers and quotes, and a list of usable plot files. Say clearly where numbers are missing or conflicting. Keep it under about 1200 words.

**Assistant:**

*[Show status, remote branches, recent commits (in the cloud container; 33 lines of output).]*

<details><summary>command</summary>

```sh
git --no-optional-locks status | head -5 && git branch -r | head -100 && git log --oneline -3
```

</details>

*[Fetch origin and show tips of relevant branches (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
git fetch origin 2>&1 | tail -5; for b in migration main claude/g2-input-pad claude/g2-output-pad claude/g1-pad-devices claude/g1-test-decks claude/l2-input-pad claude/l2-output-pad claude/g2-slot claude/l2-slot pad_esd_exploration custom_pads_exploration claude/d-docs; do echo "== $b $(git log -1 --format='%h %ci %s' origin/$b | cut -c1-120)"; done
```

</details>

*[Search migration branch for differential range mentions (in the cloud container; 56 lines of output).]*

<details><summary>command</summary>

```sh
git grep -n -i -E "differential (voltage )?range|diff(erential)? swing|insufficient|too small|range problem|linear range|Vdiff|vdiff" origin/migration -- '*.md' '*.yaml' '*.txt' | cut -c1-250 | head -80
```

</details>

*[Read migration assessment around output pad linear range (in the cloud container; 59 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/MIGRATION_ASSESSMENT_AND_PLAN.md | sed -n 40,80p; echo ----; git show origin/migration:docs/MIGRATION_ASSESSMENT_AND_PLAN.md | sed -n 280,295p; git log -1 --format=%h origin/migration -- docs/MIGRATION_ASSESSMENT_AND_PLAN.md
```

</details>

*[Commits touching pad summaries on migration (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
git log -3 --format='%h %ci %s' origin/migration -- docs/migration/g2-input-pad/SUMMARY.md docs/migration/g2-output-pad/SUMMARY.md docs/migration/l2-input-pad/SUMMARY.md docs/migration/l2-output-pad macros/gf180mcu_IOPadSingle2Diff macros/gf180mcu_IOPadDiff2Single | cut -c1-150; git show origin/migration:docs/migration/g2-input-pad/SUMMARY.md | wc -l
```

</details>

*[Read g2-input-pad summary part 1 (in the cloud container; 140 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/g2-input-pad/SUMMARY.md | sed -n 1,140p
```

</details>

*[Read g2-input-pad summary part 2 (in the cloud container; 175 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/g2-input-pad/SUMMARY.md | sed -n 140,314p
```

</details>

*[Read g2-output-pad summary part 1 (in the cloud container; 130 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/g2-output-pad/SUMMARY.md | sed -n 1,130p
```

</details>

*[Read g2-output-pad summary part 2 (in the cloud container; 267 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/g2-output-pad/SUMMARY.md | sed -n 130,400p
```

</details>

*[Search branches for differential range / data sheet mentions (in the cloud container; 19 lines of output).]*

<details><summary>command</summary>

```sh
for r in origin/migration origin/claude/l2-slot origin/sudel_buecher origin/claude/g2-slot origin/claude/g1-test-decks origin/claude/l2-input-pad origin/claude/l2-output-pad origin/claude/d-docs; do echo "=== $r"; git grep -n -i -E "differential (voltage |signal |input |output )?(range|swing)|insufficient|not enough (differential|swing|range)|range mismatch|swing mismatch|datasheet|data sheet" $r -- '*.md' '*.txt' '*.yaml' '*.tex' | cut -c1-260 | head -40; done
```

</details>

*[Filter search results for differential/range mentions (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
grep -v -i "PAD_STRUCTURES\|ESD\|cdm" /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/198d6e3a-ca9c-5cbd-98df-76eca62c4ae3/tool-results/bxht4m1qy.txt | grep -i -E "differential|insufficient|range|swing" | cut -c1-260 | head -80
```

</details>

*[Inspect as-delivered data sheet digest (in the cloud container; 54 lines of output).]*

<details><summary>command</summary>

```sh
git log -3 --format='%h %ci %s' origin/migration -- docs/chipalooza3_as_delivered/ | cut -c1-150; git show origin/migration:docs/chipalooza3_as_delivered/DIGEST.md | wc -l; git ls-tree -r --name-only origin/migration docs/chipalooza3_as_delivered | head -50
```

</details>

*[Read input pad datasheet (in the cloud container; 272 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/chipalooza3_as_delivered/datasheets/gf180mcu_IOPadSingle2Diff.md
```

</details>

*[Read output pad datasheet head (in the cloud container; 90 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/chipalooza3_as_delivered/datasheets/gf180mcu_IOPadDiff2Single.md | sed -n 1,90p
```

</details>

*[Read output pad datasheet rest (in the cloud container; 90 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/chipalooza3_as_delivered/datasheets/gf180mcu_IOPadDiff2Single.md | sed -n 90,200p
```

</details>

*[Search for round-trip / chain mentions (in the cloud container; 50 lines of output).]*

<details><summary>command</summary>

```sh
git grep -n -i -E "round.trip|end.to.end|chain|s2d.?->.?d2s|pad.to.pad" origin/migration -- 'docs/chipalooza3_as_delivered/*.md' 'docs/chipalooza3_as_delivered/datasheets/*.md' 'docs/migration/g1-test-decks/*.md' 'docs/migration/g2-slot/*.md' 'docs/migration/coordinator/*.md' | grep -v -i "xschem\|netlist.*round\|sheet" | cut -c1-300 | head -50
```

</details>

*[Read DIGEST data-sheet parameter table (in the cloud container; 100 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/chipalooza3_as_delivered/DIGEST.md | sed -n 200,300p
```

</details>

*[Read DIGEST input pad table and limitations (in the cloud container; 123 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/chipalooza3_as_delivered/DIGEST.md | sed -n 120,200p; echo ======; git show origin/migration:docs/chipalooza3_as_delivered/DIGEST.md | sed -n 440,480p
```

</details>

*[Check sudel_buecher recent commits and chatlog mentions (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
git log -15 --format='%h %ci %s' origin/sudel_buecher | cut -c1-160; git grep -n -i -E "differential (voltage )?range|differenti.{0,20}(range|swing|hub)|insufficient|Differenzspannung|Aussteuer" origin/sudel_buecher -- 'sudelbuecher/chatlog/*' | cut -c1-300 | tail -40
```

</details>

*[Search sudel_buecher for differential range problem (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
git grep -n -i -E "differential (voltage |signal )?range|insufficient|range problem|swing problem|too small a (range|swing)|differential swing|diff.{0,3}range" origin/sudel_buecher | cut -c1-300 | head -40
```

</details>

*[Search SPEC.md for range/swing specs (in the cloud container; 61 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/SPEC.md | grep -n -i -E "range|swing|window|vd|differential|linear|INL" | cut -c1-260 | head -60; git log -1 --format='%h %ci' origin/migration -- docs/SPEC.md
```

</details>

*[More SPEC.md range/swing rows (output pad, round trip) (in the cloud container; 40 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/SPEC.md | sed -n 96,200p | grep -n -i -E "range|swing|window|vd|drive|linear|INL|round|output (high|low)" | cut -c1-280 | head -40
```

</details>

*[SPEC.md headings and round-trip rows (in the cloud container; 22 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/SPEC.md | grep -n -i -E "round|^## |^### |window" | cut -c1-300 | head -40
```

</details>

Now the round-trip delivered results and matched-variation document.

*[Read round-trip delivered results (in the cloud container; 121 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/g1-test-decks/ROUNDTRIP_DELIVERED.md | head -120; git log -1 --format='%h %ci' origin/migration -- docs/migration/g1-test-decks/ROUNDTRIP_DELIVERED.md
```

</details>

*[Read MATCHED_VARIATION.md (in the cloud container; 47 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/g1-test-decks/MATCHED_VARIATION.md | head -60; git log -1 --format='%h %ci' origin/migration -- docs/migration/g1-test-decks/MATCHED_VARIATION.md
```

</details>

*[Read limit changes about window/vcm (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/coordinator/LIMIT_CHANGES.md | grep -n -i -E "window|vcm|keep today|range|swing|0\.35" | cut -c1-400 | head -40; git log -1 --format='%h %ci' origin/migration -- docs/migration/coordinator/LIMIT_CHANGES.md
```

</details>

*[Read full key LIMIT_CHANGES rows (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/coordinator/LIMIT_CHANGES.md | sed -n '8p;10p;11p;15p;16p;27p'
```

</details>

*[Read l2-output-pad stress/linear range result (in the cloud container; 31 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/l2-output-pad/results/sim_stress_tt.txt | head -30; git log -1 --format='%h %ci' origin/migration -- docs/migration/l2-output-pad/results/sim_stress_tt.txt
```

</details>

*[Find usable swing definition in input pad deck (in the cloud container; 60 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml | grep -n -i -B3 -A12 "usable input swing" | head -60
```

</details>

*[Read track_ideal group conditions (in the cloud container; 61 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml | sed -n 1200,1250p; git ls-tree --name-only origin/migration macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/templates/ 2>/dev/null | head; git ls-tree -r --name-only origin/migration scripts/acceptance/templates 2>/dev/null | head -30
```

</details>

*[Inspect tb_track template swing measurement (in the cloud container; 28 lines of output).]*

<details><summary>command</summary>

```sh
git ls-tree -r --name-only origin/migration macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/templates/src; git show origin/migration:macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/templates/src/tb_track.tb 2>/dev/null | grep -n -i -E "swing|meas|v_cm|vcm|vref" | head -30
```

</details>

*[Read tb_track template and defaults (in the cloud container; 73 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/templates/src/tb_track.tb | sed -n 1,60p; git show origin/migration:macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml | grep -n -E "v_cm|v_ref|default" | head -20
```

</details>

*[Read default conditions of input pad deck (in the cloud container; 31 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml | sed -n 95,125p
```

</details>

*[Inspect output pad track swing definition and defaults (in the cloud container; 53 lines of output).]*

<details><summary>command</summary>

```sh
D=macros/gf180mcu_IOPadDiff2Single/verification/acceptance; git ls-tree -r --name-only origin/migration $D/templates/src | head -20; git show origin/migration:$D/templates/src/tb_track.tb | grep -n -i -E "swing|dc V|err|vterm|v_ref" | head -20; git show origin/migration:$D/gf180mcu_IOPadDiff2Single.yaml | grep -n -A4 -E "^  (v_ref|vicm|vterm|vdbig):" | head -30
```

</details>

*[Read output pad swing measurement (in the cloud container; 68 lines of output).]*

<details><summary>command</summary>

```sh
D=macros/gf180mcu_IOPadDiff2Single/verification/acceptance; git show origin/migration:$D/templates/src/tb_track.tb | sed -n 38,110p
```

</details>

*[Recent migration commits since Dec 5 (in the cloud container; 62 lines of output).]*

<details><summary>command</summary>

```sh
git log --since=2026-12-05 --format='%h %ci %s' origin/migration | cut -c1-170 | head -60; echo; git log --since=2026-12-05 --format='%h' origin/migration | wc -l
```

</details>

*[Search coordinator STATUS for range/window (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/coordinator/STATUS.md | grep -n -i -E "window|swing|range|vcm" | cut -c1-300 | head -40
```

</details>

*[Read STATUS lines about input range and owner's rework (in the cloud container; 45 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/migration/coordinator/STATUS.md | sed -n 395,402p; echo ...; git show origin/migration:docs/migration/coordinator/STATUS.md | sed -n 525,560p
```

</details>

*[List candidate plot files across branches (in the cloud container; 335 lines of output).]*

<details><summary>command</summary>

```sh
for r in origin/migration origin/claude/g2-input-pad origin/claude/g2-output-pad origin/claude/l2-input-pad origin/claude/l2-output-pad origin/claude/g1-test-decks origin/claude/g1-pad-devices origin/claude/g2-slot origin/main; do echo "== $r"; git ls-tree -r --name-only $r | grep -E "\.(png|svg|pdf)$" | grep -i -E "IOPad|s2d|d2s|pad|range|swing|transfer|inl|window|roundtrip|plots" | grep -v -i -E "layout/|schematics?/|/png/|xschem|esd|cdm|hbm" | head -40; done
```

</details>

*[Look for range/swing plots in notes branch (in the cloud container; 20 lines of output).]*

<details><summary>command</summary>

```sh
git ls-tree -r --name-only origin/sudel_buecher | grep -E "\.(png|svg)$" | grep -i -E "g2-input|g2-output|range|swing|window|vcm|transfer|drive|roundtrip|inl" | head -30; echo; git ls-tree -r --name-only origin/sudel_buecher sudelbuecher/logs/migration/g2-input-pad/range_vcmlaw | head
```

</details>

*[Read range_vcmlaw README (in the cloud container; 24 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/sudel_buecher:sudelbuecher/logs/migration/g2-input-pad/range_vcmlaw/README.md | head -60; git log -1 --format='%h %ci' origin/sudel_buecher -- sudelbuecher/logs/migration/g2-input-pad/range_vcmlaw/README.md
```

</details>

*[Check OPERATING_LIMITS for pad ranges (in the cloud container; 16 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/OPERATING_LIMITS.md | grep -n -i -E "range|swing|window|vcm|differential" | cut -c1-250 | head -20; git log -1 --format='%h %ci' origin/migration -- docs/OPERATING_LIMITS.md
```

</details>

*[Read signal windows table in OPERATING_LIMITS (in the cloud container; 16 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/OPERATING_LIMITS.md | sed -n 124,140p
```

</details>

*[Get last commits for key cited files (in the cloud container; 9 lines of output).]*

<details><summary>command</summary>

```sh
for f in docs/chipalooza3_as_delivered/datasheets/gf180mcu_IOPadSingle2Diff.md docs/chipalooza3_as_delivered/datasheets/gf180mcu_IOPadDiff2Single.md docs/chipalooza3_as_delivered/DIGEST.md docs/migration/g2-input-pad/SUMMARY.md docs/migration/g2-output-pad/SUMMARY.md docs/MIGRATION_ASSESSMENT_AND_PLAN.md macros/gf180mcu_IOPadDiff2Single/verification/sim/results/summary.md docs/chipalooza3_as_delivered/pix/plots/input_pad_inl_bw.png docs/chipalooza3_as_delivered/pix/plots/vcm_vref_vs_temp.png; do echo "$(git log -1 --format='%h %cs' origin/migration -- $f) $f"; done
```

</details>

*[Extract delivered plots to scratchpad for viewing (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
S=/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/198d6e3a-ca9c-5cbd-98df-76eca62c4ae3/scratchpad/plots; mkdir -p $S && for p in input_pad_inl_bw output_pad_inl_bw_pm_iq vcm_vref_vs_temp; do git show origin/migration:docs/chipalooza3_as_delivered/pix/plots/$p.png > $S/$p.png; done; ls -la $S
```

</details>

*[Read input_pad_inl_bw.png (in the cloud container).  
Read vcm_vref_vs_temp.png (in the cloud container; image shown to the assistant).]*

*[List raw result data usable for transfer-curve plots (in the cloud container; 54 lines of output).]*

<details><summary>command</summary>

```sh
git ls-tree -r --name-only origin/migration macros/gf180mcu_IOPadDiff2Single/verification/sim/results/ | head -40; git show origin/migration:macros/gf180mcu_IOPadDiff2Single/verification/sim/results/drive.csv | head -3 | cut -c1-300; git ls-tree -r --name-only origin/sudel_buecher sudelbuecher/logs/migration/g2-input-pad/v4 | head -20
```

</details>

*[Verify input-pad window scan files on notes branch (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
git ls-tree -r --name-only origin/sudel_buecher sudelbuecher/logs/migration/g2-input-pad/ | grep -E "vcm108|vrefscan_v4|vcmscan" ; git log -1 --format='%h %cs' origin/sudel_buecher -- sudelbuecher/logs/migration/g2-input-pad/vcm108scan_v4.txt
```

</details>

*[Called SubagentHandback (1 lines of output).]*

---

## Hand-back report (verbatim, the text of the SubagentHandback call, 2026-12-12 23:04)

## Pad data sheet evidence: differential range of the input and output pads (read-only research)

Nothing was changed. All sources are in the repository. Most are on `origin/migration` (tip c6b9f34f); the short hash given is the last commit that touched each file. Data sheets for both pads already exist as of 4 Dec: `docs/chipalooza3_as_delivered/datasheets/gf180mcu_IOPadSingle2Diff.md` (8afd25fc) and `…/gf180mcu_IOPadDiff2Single.md` (e07ac7cf), with a digest in `…/DIGEST.md` (d99e4e83). None of them states the range problem as one item. It has to be put together from the files listed below.

### Input pad `gf180mcu_IOPadSingle2Diff`: outp − outn = 2·(pad − vref) = 2u, output common mode vcm

| Parameter | Value | Conditions | Verdict | Source |
|---|---|---|---|---|
| Supplies | pad part on ring DVDD 3.0–5.5 V; `s2d_slot` on `vdd_5v0`; VDD 3.3 V draws 0 | – | – | datasheet 8afd25fc |
| vcm / vref (from the slot) | vcm 1.088–1.149 V (fixed, about 1.12 V); vref 0.469–0.806 V, rising with temperature | slot corners | – | DIGEST d99e4e83; `docs/OPERATING_LIMITS.md` e022fe14 |
| Gain | 1.9977–1.9995 | joint corners, extracted | pass (1.99–2.01) | datasheet |
| **Input window, INL ≤ 2 mV** | u = **−0.37…+0.40 V** at 3.0 V; −0.40…+0.46 V at 3.3 V; −0.45…+0.47 V at 5.0/5.5 V | vcm 1.12–1.15 V, worst of 45 corners | known limit, accepted by the owner | `docs/migration/g2-input-pad/SUMMARY.md` §4 (98cbd21c); `docs/migration/coordinator/LIMIT_CHANGES.md` (a6e8cfc1) |
| Differential output range (2u, derived) | about ±0.74–0.80 V (3.0 V), about ±0.9 V (5 V) | same | – | derived |
| Output-node limits | floor about 0.75 V; ceiling about vdd − 1.55 V | ss, −40/125 °C | – | sudel_buecher `…/g2-input-pad/range_vcmlaw/README.md` (c8703cec) |
| INL over u = ±0.35 V | ≤ **4.31 mV** (rcx 4.38) at 3.0 V, ss/ss/−40 °C; ≤ 0.75 mV at 5 V | vcm 1.12 V | **fail** (limit 2 mV), accepted by the owner | datasheet, DIGEST |
| INL over u = ±0.5 V (old IHP window) | 43.3 mV | vcm 1.2 V, extracted | **fail** | datasheet, pexsplit table |
| Input range, vref 0.5 V | low end 0.122 V / high end 0.922 V | 3.0/3.3 V | pass (≤ 0.15 / ≥ 0.85 V); fails the old 0.1 / 1.0 V | datasheet |
| Input range at 5 V, vref 0.758 V | 0.383 / 1.156 V | – | pass (≤ 0.408 / ≥ 1.108 V); fails the proposed 0.152 / 1.515 V | datasheet |
| Usable input swing (error within 1 mV) | span ≥ 0.536 V (3.x V), ≥ 0.903 V (5.x V) | deck default vcm = vref = 1.2 V | report | datasheet rows 71/83 |
| Output CM error | −17…+15 mV (schematic); **41.5–89.0 mV** with the whole slot extracted | – | rcx **fail** (±30 mV), accepted by the owner | DIGEST |
| Bandwidth / phase margin (diff / CM) | ≥ 1.67 MHz; ≥ 87.5° / ≥ 69.4° | rcx | pass | DIGEST |
| Offset | systematic < 10 µV; mismatch σ 6.5 mV, −20.54 mV | – | mismatch **fail** (±20 mV), accepted | datasheet |
| Noise | 552 / 137 nV/√Hz at 1 k / 100 kHz; 439–474 µV integrated | – | pass | datasheet |
| Ring current | 94–98 µA (3.x V); 99–107 µA (5.x V) | – | pass | datasheet |
| Enable | off while `en_3v3` is low; t_on 1.06–1.60 µs (limit 3 µs); off current ≤ 4.2 nA; pad leakage ≤ 10.2 nA; settling ≤ 438 ns | – | pass | datasheet, g2 SUMMARY |

### Output pad `gf180mcu_IOPadDiff2Single`: pad − vref = vd/2, vd = vinp − vinn, input CM = vref = vcm

| Parameter | Value | Conditions | Verdict | Source |
|---|---|---|---|---|
| Gain | 0.4951–0.5000 | joint corners | pass (0.49–0.51) | datasheet e07ac7cf |
| INL over vd = ±1 V | ≤ 2.58 mV (3.3/5 V); 7.47 mV at 3.0 V (reported only) | vref 1.12 V | pass (limit 10 mV) | datasheet |
| **Input-CM (vref) window**, INL ≤ 10 mV | 0.6–1.1 V (3.0 V), 0.6–1.4 V (3.3 V), 0.7–3.0 V (5.0 V), 0.7–3.5 V (5.5 V); ≤ 2 mV: 0.6–1.0 V at 3.0 V; vcm 1.15 V gives 10.64 mV | – | proposal pending | `docs/migration/g2-output-pad/SUMMARY.md` (01be12c9); LIMIT_CHANGES |
| **Linear output range** (within 10 mV), vref 1.0 V | 0.31–1.69 / 0.05–2.01 / 0.03–2.05 / 0.03–2.09 V at 3.0 / 3.3 / 5.0 / 5.5 V, i.e. vd about ±1.38 / ±1.9 / ±2.0 V | every corner | report | g2-output SUMMARY (drive.csv) |
| Same with vref = DVDD/2 | 1.37–1.63 V (3.0 V), i.e. only ±0.13 V; 1.36–1.94 V (3.3 V) | – | report | same |
| Usable output swing | span ≥ **1.058 V** (3.x V), ≥ **1.849 V** (5.x V), i.e. vd span ≥ 2.1 / 3.7 V | vref = vicm = 1.12 V | report | datasheet rows 89/103 |
| Drive into 1 kΩ | high ≥ 3.234 V / low ≤ 0.783 V (vterm 1.65 V, 3.3 V); 5 V low 1.277–1.350 V (rcx 1.353 V) | – | pass; the 5 V low end has 11 mV margin to the proposed 1.364 V | datasheet, DIGEST |
| Short-circuit current | ≥ 25.0 / 27.7 mA (source / sink) | 3.3 V | pass (≥ 20 mA) | datasheet |
| Bandwidth / phase margin | ≥ 1.49 MHz / 70.4–80.7° | 1 kΩ ∥ 100 pF | pass | datasheet |
| Heavy loads | 1 nF: PM 26–38° (reported); 300 pF: peaking 4.041 dB (rcx) | – | 300 pF **fail**, accepted | datasheet |
| Offset | systematic ≤ 1.82 mV; mismatch −24.2 / +21.1 mV (σ 8.2 mV) | – | mismatch **fail**, accepted | datasheet |
| PSRR | 65.5 dB at 1 kHz; 28.7 dB at 100 kHz | – | pass | datasheet |
| Quiescent / ring current | 191–251 µA / 287–364 µA | – | pass | datasheet |
| Slew / settling / THD (rcx) | ≥ 1.395 V/µs; ≤ 0.877 µs; ≤ −56.2 dB | – | pass | DIGEST |
| Enable | t_on 1.04–1.66 µs (limit 5 µs); glitch −255…+150 mV (−205 mV rcx); off leakage ≤ 19.5 nA | – | pass | datasheet, DIGEST |

### The "insufficient differential range" problem

No file uses that phrase (searched `migration`, every session branch and the `sudel_buecher` chat logs). The problem shows up in these numbers:

1. **The input pad delivers about half of the differential range the output pad can use.**
   - Input pad, linear: vd ≈ ±0.7–0.8 V at 3.0/3.3 V and about ±0.9 V at 5 V.
   - Output pad, linear: vd ≥ ±1.06 V at vicm 1.12 V on 3.x V, and about ±1.85–2.0 V at 5 V.
   - Through both pads, the output pad therefore swings only about vcm ± 0.35–0.4 V. On its own it reaches 0.31–1.69 V at 3.0 V and 0.03–2.05 V at 5 V.
   - The IHP design intent is not met:
     - input window −0.4…+0.5 V at 3.3 V, i.e. vd −0.8…+1.0 V;
     - scaled 5 V window ±0.758 V, i.e. vd ±1.52 V;
     - the output pad's INL is specified over vd ±1 V, which the input pad cannot supply within its INL window.
2. **Cause: the input pad's output nodes are confined between a floor of about 0.75 V and a ceiling of about vdd − 1.55 V around a fixed vcm.**
   - Quote: "3.0 V stays about +-0.4 V in every option (output floor 0.75 V, ceiling vdd - 1.55 V)" (LIMIT_CHANGES a6e8cfc1, row 2026-12-03 12:15).
   - Quote: "u = +-0.35 V at every supply while vcm is constant at 1.12 V (window +-0.37 to +-0.46 V; set by the output swing, not the supply); with vcm 1.6 V the input pad reaches +-0.80 V at 5.0 V" (same file, row 2026-12-01 18:00).
   - Decision: "Owner 2026-12-03 ~12:15 UTC: keep today's design. Known limit for this tape-out: input window INL <= 2 mV over u = +-0.35 V … the IHP 3.3 V window (-0.4..+0.5) and the scaled 5 V window (+-0.758) are not met."
   - Options the owner declined: vcm = 0.35 + 0.25·vdd (3.3 V: −0.48…+0.51 V), or that plus vref from a divider (5 V pad range 0.05–1.58 V).
3. **The common-mode interface between the pads is narrow.**
   - vcm must lie in 1.03–1.15 V at 3.0 V. The lower edge is set by the input pad (it works from about 1.0 V); the upper edge by the output pad's INL at −40 °C.
   - The slot delivers 1.088–1.149 V, so it sits at the upper edge.
   - The output pad's PMOS inputs lose range at a high common mode: only ±0.13 V at vref = 1.5 V on 3.0 V. At vicm 1.65 V the low drive end is "set by the input pairs" (g2-output SUMMARY).
4. **The window is off-centre in the round trip.**
   - The SPEC window pad_in 0…1.0 V (0…1.515 V proposed at 5 V) assumes vref = 0.5 V, but the slot's vref runs from 0.47 to 0.81 V.
   - Result: "Error max over pad_in 0 … 1.0 V: 31 [of 81] fail, 43.8 mV" (limit 6.5 mV) and "0 … 1.515 V: 90 [of 90] fail, 189 mV".
   - Quote: "Hot, its lower end means u = −0.78 V, past the input pad's range" (`docs/migration/g1-test-decks/ROUNDTRIP_DELIVERED.md`, 460b9cea). On extracted layout the error is 32.7 mV at 3.3 V and 244 mV at 5 V (DIGEST).
   - An earlier behavioural study said the same: "Either the input pad's linear range must reach 0.61 V below vref, or the round-trip window should be defined around vref" (`MATCHED_VARIATION.md`, 6b5a4d9e).
   - Still open with the owner, deferred on 4 Dec: "further simulations don't make sense, as the design changes" (`coordinator/STATUS.md`).
5. **IHP background.**
   - The IHP output pad's "linear range at 3.0 V supply is +-0.6 V instead of +-1 V" (`docs/MIGRATION_ASSESSMENT_AND_PLAN.md`, e5416fff). The GF180 output pad reaches ±0.69 V.
   - The IHP input window was 0.087–1.059 V at vref 0.5 V.

**Gaps and conflicts in the numbers:**
- The input-pad "usable swing" rows ran at vcm = vref = 1.2 V (the deck default), not at the 1.12 V operating point.
- The output pad's linear range at vref 1.0 V is not the operating point (1.12 V). An early extracted run at typical corner and 3.0 V gave vd −1.94…+1.92 V (`docs/migration/l2-output-pad/results/sim_stress_tt.txt`, 82d06f94); all corners together give ±1.38 V.
- No input-pad run with the current definitions over the full corner grid on extracted layout: only a 41-case subset.
- The input pad's vcm is "about 1.10 V" in its data sheet and 1.12 V in LIMIT_CHANGES.
- No measured transfer curve vd(pad) exists for either pad, nor one for the whole chain.
- All results are from before the 4 Dec rework. Later commits (to 12 Dec) are layout and schematic-sheet work, with no new range simulations.

### Plots

None of the existing plots shows a transfer curve, swing or window. The usable ones:
- `docs/chipalooza3_as_delivered/pix/plots/input_pad_inl_bw.png` (migration, 4fd716bb): INL over u = ±0.35 V against temperature, showing the 4.31 mV outliers, plus bandwidth.
- `…/pix/plots/output_pad_inl_bw_pm_iq.png` (migration): INL over ±1 V, bandwidth, phase margin, quiescent current.
- `…/pix/plots/vcm_vref_vs_temp.png` (migration, 2d38234e): vcm inside the shaded 1.03–1.15 V window, and vref going from 0.47 to 0.81 V. This one shows the off-centre window.
- Obsolete October proof-of-concept plots, front-end protection only: `macros/gf180mcu_IOPadSingle2Diff/verification/cace/results/input_poc_2026-10-06/{Iin_vs_vin,Vprot_vs_vin}.png` and `macros/gf180mcu_IOPadDiff2Single/verification/cace/results/gf180mcu_IOPadDiff2Single/{iq_p,t_on,idd_off}_vs_temp.png`.

Raw data that new range plots could be drawn from:
- `macros/gf180mcu_IOPadDiff2Single/verification/sim/results/drive.csv` (linear and full range per corner, at vref 1.0 V and DVDD/2), plus `vref.csv`, `track.csv`, `vcm_3v0*.csv` in the same folder.
- On `sudel_buecher` under `sudelbuecher/logs/migration/g2-input-pad/`: `vcm108scan_v4.txt` (310ac514), `vrefscan_v4_vcm1p15.txt`, `range_vcmlaw/rangecheck.txt`.
- The deck tables in each pad's `verification/acceptance/results/*/parameters/*.md`.
