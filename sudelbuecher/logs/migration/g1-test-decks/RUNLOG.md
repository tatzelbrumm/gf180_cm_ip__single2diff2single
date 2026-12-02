# RUNLOG g1-test-decks

Session `g1-test-decks` of the gf180mcuD migration; design files on branch `claude/g1-test-decks` of
`tatzelbrumm/gf180_cm_ip__single2diff2single`. Task: `docs/launch/G1_test_decks_TASK.md` (branch `migration`).

## 2026-12-01

- 15:00 UTC: branch `claude/g1-test-decks` from `migration` (fa86b72, merged 03254e5). Read COMMON_RULES, the task
  file, CLAUDE.md, handover section 8, the IHP decks of both pads (branch `claude/c4-replica-bias`), g2-slot's
  `INTERFACE.md` (branch `claude/g2-slot`).
- Container fixes (not in the repository): `cace` 2.11 failed to import (no `tkinter`); xschem failed to start
  (`libtcl8.6.so` missing). `apt-get update && apt-get install -y libtcl8.6 libtk8.6 python3-tk tcl8.6` fixed both;
  `scripts/acceptance/tkstub/` stays as the fallback for a container without Tk.
- CACE 2.11 facts found on the way: spice templates are not implemented (`TODO` in parameter_ngspice.py), so the
  templates are xschem sheets of code blocks, generated from plain text by `scripts/acceptance/make_templates.py`;
  CACE needs `<name>.sym` in the schematic folder even when no template uses it; with no `.sch` it accepts the
  `verilog` path as the netlist (that is how the models are substituted); `makeplot` crashes with
  `KeyError: 'simpath'` and ignores `--no-plot` there, so the decks have no plots; CACE expressions `CACE[...]` have no
  comparison operators (ngspice `.param` ternaries are used instead); parallel xschem runs corrupt
  `~/.xschem/recent_files` and every later netlist fails with a Tcl_AppInit "c_toolbar" error (run_deck.py links
  it to /dev/null).
- Placeholder slot reference: `scripts/acceptance/iref_source.spice`, vu = 0.7603 V across 152.05 kOhm of
  ppolyf_u_1k (W 2 um, L 300 um): 4.98 uA at res_typical 27 C before trimming vu; corners: typical -40/27/125 C
  4.64/4.98/5.34 uA, ss 3.87/4.15/4.45, ff 5.80/6.23/6.68 uA (ngspice op, vu = 0.7575 V, scratch run).
- Input pad deck: ideal model 92 checks pass; wrong model (gain 1.96) fails Gain in dc_3v3, dc_5v0, dc_iref.
  Pushed 15:24 (feacdd8).
- Output pad deck: ideal 114 pass; wrong (gain 0.4875) fails Gain (5 parameters) and Acl_dB. Pushed 15:31 (03186fa).
  The first wrong run errored everywhere: the recent_files race above.
- 15:41 to 17:00: stopped by the account's usage limit (coordinator's message).
- Before the stop: replica-bias deck (ideal 45 pass; wrong, vcm / vref 5 % low, 3 fail), enable-control deck (ideal
  15 pass; wrong, fail-safe broken, 3 fail), round-trip deck (ideal 39 pass; wrong input pad, error 10.1 / 15.3 mV,
  2 fail). 2 % on the replica would not fail: every IHP band of that block is wider (narrowest +-4 %); the output
  pad's wrong model is 2.5 % because 2 % = 0.49 sits on the limit.
- ngspice control language: `foreach` with `$&$q` does not work; a ternary on DC vectors is refused ("condition must
  be scalar"); `meas ... when x=<expression>` needs a plain number (set a variable first).
- 17:06: merged `migration` (160eb85); new task item 5. Built the matched-variation exploration
  (`macros/slot_16/verification/acceptance/matched/`): detached reference mode `sel = 3` in iref_source.spice
  (resistor at its own corner / temperature; agrees with the in-netlist one within 0.04 %: 5.00019 / 5.00033 uA
  typical 27 C, 4.46739 / 4.46645 uA ss 125 C), k-dependent behavioural pads (assumptions in the model headers).
  Result 37 s: matched 45/180 runs fail an overall limit, constant 5 uA 80/180, reference ss / pads ff 18/18.
  Report `docs/migration/g1-test-decks/MATCHED_VARIATION*.md`.
- Full rerun `bash scripts/acceptance/run_all_models.sh`: 8 min 25 s, counts as in SUMMARY.md (unchanged).
- docs/SPEC.md generated from the decks (`scripts/acceptance/spec_table.py`), SUMMARY.md written.

## 2026-12-02

- 00:19: g2-input-pad ran the input-pad deck on its design (49 pass, 6 fail, 37 error) and found two bugs, both
  confirmed here: (1) `CACE[CACE{cload}*1e-12]` scaled the load twice: CACE already converts a condition with unit pF
  (fF) to farads, so the netlists had `Cp outp 0 5e-25` (input pad) and `5e-29` F (enable control): those decks ran
  unloaded; the pass / fail counts of the ideal / wrong models did not depend on it. Now `CACE{cload}`; checked in
  the run netlists: `Cp outp 0 5e-13` / `1e-15`, `Cen en_3v3 0 5e-14`. (2) `abstol=1e-15 gmin=1e-15` kept the real
  pad cell (pfet_06v0_dss, junction resistor) from an operating point: every template now uses ngspice's defaults
  for abstol and gmin (reltol 1e-4 kept).
- The merge of `migration` brought g2-output-pad's probes (`@m.xdut.xpad.xmp0.m0[id]`) into the output-pad deck,
  which broke the model runs (63 errors). `run_deck.py` now reads `models/model_conditions.yaml` for model runs.
- Rerun of everything: counts unchanged (input 92/0, 89/3; output 114/0, 108/6; replica 45/0, 42/3; enable 15/0,
  12/3; round trip 39/0, 37/2; exploration 45, 80, 15, 18, 6, 4, 0). Pushed 6b5a4d9.
