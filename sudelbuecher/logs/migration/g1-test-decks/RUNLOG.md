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
- 06:14 (coordinator): iref compliance clamp and fault source resistance. `scripts/acceptance/iref_source.spice`:
  `Dclamp out vsup dclamp_iref` (IS 1e-15, N 1); fault states 2 and 3 of both pad decks drive the pad through
  1 kOhm. Input pad design fault group: max 4.9 mA (was kA). Pushed 1d52617.
- 06:20 (coordinator): took g2-output-pad's generic template changes: probe multipliers `probe_kp` / `probe_kn`
  (deck 10 / 6, models 1 via models/model_conditions.yaml), tb_drive outward sweeps with itl1/itl2 500, tb_track AC
  first and outward half sweeps, rshunt 1e12 in tb_pd / tb_fault of both pads. Not taken: their abstol/gmin lines
  (the shared templates already use the ngspice defaults). Pushed ede7dcd. 06:34 to 08:00 stopped by the usage limit.
- 08:05: merged `migration` (conflicts in the output-pad templates resolved to the shared set). Kept g2-output-pad's
  operating point vref = vicm = vterm = 1.12 V; the drive group keeps IHP's 1.65 V (at 1.12 V the ideal model
  reaches only 2.617 V against the 3.0 V limit, which assumes a mid-supply reference). Output pad ideal 114/0,
  wrong 108/6. Output pad design fault group (results/design_g1check): pad current -138 ... +120 mA in faults 0 / 1
  (pad forced beyond the rails with the output stage enabled), DVDD back-powering as reported. The design drive
  group did not finish here (run interrupted by a worker restart). Pushed a535e18.
- 08:35-10:00 (coordinator): fallback fix (4e2bdc1: a failed measure never reads as the best case; models unchanged,
  a40da65); edge in the first / last sweep interval interpolated (59dc855). pad_ref_rb vcm window = coordinator
  interface value 1.03-1.15 V (3.0 V) / 1.03-1.25 V (3.3-5.5 V, incl. mismatch); ideal model vcm 1.12 V; ideal 45/0,
  wrong 43/2, g2slot 39/6 (Ib 31.8-32.0 uA > 25; vref 27 C 0.562-0.655, 125 C 0.688-0.803, -40 C 0.470-0.548,
  mismatch 0.584-0.607 V against the IHP bands). Round trip on the designs (models designsrc / designlinc: pads'
  netlists + s16_analog, slot_bias = 1): ac 3/3 pass (gain -0.108..-0.012 dB, f3dB 1.38-2.53 MHz, peaking 0),
  tran (linear caps) 2/2 pass (settling 0.34-0.44 us, overshoot <= 0.04 %), tracking 10/10 (gain 0.985-0.999,
  swing 0.82-1.27 V at 3.0/3.3 V, ring 333-521 uA). tb_track of the round trip now centres on the actual vref
  (the first design run gave swing -1.368 V: the edge search was not anchored). Commits 4f39862 ... latest.
- 10:00-11:10: designsrc ac + tracking rerun (the committed summary still had the first run's swing -1.368 V; a first attempt at the rerun never started: wrong working directory). Now 23/0, swing 0.822-1.269 V (3.0/3.3 V), 0.868-1.272 V (5.0/5.5 V).
- CORRECTION to the line above: that rerun did not run. The migration merge had moved s16_analog.spice from
  macros/slot_16/netlist/source/ to netlist/lvs/ (l2-slot), so run_deck.py failed in the model expansion before
  CACE started, and the committed designsrc summary is still the 08:59 one. Both round-trip design models now
  include netlist/lvs/s16_analog.spice; the rerun follows.
- 09:32-10:05: designsrc rerun done (COMMAND.txt: started 09:32): 23/0, swing 0.822-1.269 V (3.0/3.3 V), 0.868-1.272 V
  (5.0/5.5 V). pad_ref_rb vref bands = coordinator interface value (-40 C 0.10-1.15, 27 C 0.13-1.20, 125 C 0.37-1.28 V,
  mismatch on the 27 C band); wrong model 10 % low; ideal 45/0, wrong 41/4, g2slot 43/2 (Ib only).

## 2026-12-03, s2d_sys DUT switch and slot_modes patch

- 04:12 UTC task: switch the input-pad deck's `--model design` DUT to `s2d_sys` (split 98cbd21c), rerun, compare with the
  pre-split 77/6. `run_deck.py --design-top` (a2e958fc). xschem exits non-zero on pin-direction mismatches but writes
  the netlist: tolerated like CACE.
- First design run killed at the 30 min background limit; second one ran 2 h with 0 data files: op singular
  (`xdut.xp.xpad.net1`). Cause: R1..R4 bodies in `gf180_cm_io__asig_in.sch` float since the hand edit e218eb73; the
  unsplit sheet at 98cbd21c^ hangs too. Not edited (owner's sheet); coordinator confirmed and asked the owner.
- Workaround models `sysbodytie` / `presplitbodytie` (bodies tied to DVDD): both 72/6/5. Sorted netlists of b3fa81da and
  98cbd21c^ are identical except the bodies: d2d92dce / e218eb73 only reordered lines. Split changes only the 6 mismatch
  MC rows. Report `docs/migration/g1-test-decks/S2D_SYS_DECK.md` (f719affa). Lesson: a CACE run with 0 data files after
  minutes is a hang; check `_work/<model>/runs/*/parameters/*/*.data` early.
- Coordinator 05:17 / 05:20: slot_modes etc. are g2-slot's files (rule 0): delivered as a patch only,
  `docs/migration/g1-test-decks/slot_modes_split/` (3802dea2). Before 14/14 cases fail at 0c4561a9; after 14/14 run, signal
  numbers unchanged, I5 +54.4 uA, I3 -0.33 uA. ~10 min per case (real loop now).
- 07:07-07:16: tb_pd op aid. Unconditional `.options itl1=1000` (60aa58e0) moved 58 of 94 converged points; replaced by
  a retry only after a failed op (`if length(v(outp)) > 0`; `$curplot` is `op1` even after a failure). Converged
  points bit-identical, failing ones converge, both tie models 77/6/0 (a2f967c2).
- 11:06: owner fixed the sheet (5d7b49dd, migration dba1ba5d). `--model design` 77/6/0; netlist equals sysbodytie; all 17
  parameter tables byte-identical. Removed the *bodytie models and my four results folders (0fd0d8cb). l2-input-pad's
  sysbodytie_mc / _typ17 still cite `--model sysbodytie`: reported to the coordinator, not edited.
- 12:15..12:31: owner's input-range limit u = +-0.35 V (412fea35), dc/window rows at v_cm 1.12 V (427359e4): design
  77/6 -> 82/1 (eec84be4); remaining INL fail 3.0 V / -40 C (ss all R, fs / res ss) recorded as known limit.
- Output pad split: design_top d2s_sys with probes one level deeper (pre-run probe / pin check in run_deck, 2a1a92c3,
  0dd8feb3); unsplit reference model (82865bfc, 98/1/0). d2s_sys XPS 8u: 97/2/0, new Zout_1k fail 10.305 Ohm
  (9a1f520c); XPS 40u nf 5: 98/1/0 (d5973f80). Accepted. Lessons: never write into another session's results folder
  (use --tag); kill patterns must not match waiting jobs (two unsplit runs collided once).

## 2026-12-04

- 15:09 UTC (owner via coordinator): running log and chat log exported through now. Chat log re-exported with
  export_chatlog.py (all turns from 2026-12-01; reasoning trace excluded by the script), then post-processed: header
  names no model; model identifiers redacted (8 model ids, 53 model names, mostly commit trailers); no personal address
  found (only noreply@anthropic.com in commit trailers). No deck work since a8d24dcc (3 Dec): the last accepted result
  is d5973f80 (output pad on d2s_sys with XPS 40u nf 5, 98 / 1 / 0, same counts as unsplit).
- 15:43 UTC task V (coordinator; owner: "close the verification gaps. All of them. With CACE testbench schematics."),
  row 7: round trip on the delivered top, schematic view. Deck macros/gf180_cm_ip__single2diff2single/verification/cace/
  (DUT = schematic/xschem/gf180_cm_ip__single2diff2single.sch via the deck's own xschemrc: the project rc has a UTF-8
  BOM; xschem sheets tb_dc / tb_ac from gen_templates.py). Op convergence was the main work:
  - reltol 1e-4 hangs at ss/sf -40 C.
  - A sweep from pad_in = 0 lands on another solution at the window edge, so the sweeps now go outward from vref.
  - KLU + rshunt 1e12 + nodeset on top-level nets, with the transient-op fallback off. With that, cold slow-NMOS
    corners converge to the slot reference's zero-current state (flagged OPok -1 / -2).
  - CACE errors a whole parameter when one run exits non-zero or misses a token. Fixes: placeholders for every
    failed measure, and run_deck's ngspice wrapper (300 s timeout, exit 0 for finished runs).
  Six full runs until clean. Result 70fafef4 (360 runs, 15 min): dc_3v3 50/31/2 no op/7 zero-current;
  dc_5v0 0/90; ac 169/0/11. All failures are error max over the SPEC window: vref 0.47...0.81 V vs the window
  0...1.0 V (IHP) and 0...1.515 V (PROPOSED). Gain, offset, ring current, bandwidth and peaking pass. Reported to
  the coordinator with the BOM proposal and the rcx inputs needed (rows 1, 5).
- 19:17 UTC: the coordinator's messages from 15:51–19:10 reached me only then: the subset instruction (owner: "a few
  dozen cases"), the interim requests, the extracted netlists and the finding-3 correction (06v0 corner parameters do
  vary; fixed in 4d722198). The 360-case full grid had already finished; it stays committed.
- Representative subset, 24 cases (`subset.yaml`), the same on both views. `run_deck.py --cases` turns each case into
  its own CACE parameter. rcx model: slot_16 rcx (l2-slot) + both pad-part extractions. With KLU and the fallback off
  the extracted top finds no op; with Sparse and the fallback on, all 24 converge. The deck conditions `solver` and
  `optran` set this; the schematic subset tables are byte-identical after the change. The schematic with the rcx
  settings also finds working ops at c08, c10 and c23, so the zero-current results are solver-path dependent.
  Result 460b9cea: rcx 14 pass / 10 fail (all error max, window) / 0 no op; rcx bandwidth about 16 % lower (worst
  1.14 MHz).
- 20:15 UTC: row 7 accepted by the coordinator (clean rerun identical apart from COMMAND.txt; merged into migration).
  Chat log re-exported through 21:15 Berlin (67 turns): model ids redacted (8 ids, 53 names), no personal address
  found, reasoning trace excluded by the script.
- 21:16 UTC: chat-log export commit reported to the coordinator (first with a wrong id, 6ab44a64, corrected to
  3bcbd9b4 from git log). No further work after that: no runs, no commits on claude/g1-test-decks after 460b9cea.

## 2026-12-14

- 17:42 UTC (owner via coordinator): handover to Tim done, harness frozen. This session's state is frozen as
  `handover/slot16-d5da800/g1-test-decks` = 460b9cea (`claude/g1-test-decks`, unchanged since 4 Dec; manifest
  `sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md`). Chat log re-exported in full; no subagent
  transcripts (none were used).
- frozen at handover/slot16-d5da800/g1-test-decks
