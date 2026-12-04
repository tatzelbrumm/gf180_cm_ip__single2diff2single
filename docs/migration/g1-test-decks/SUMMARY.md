# g1-test-decks: summary

Session `g1-test-decks`, branch `claude/g1-test-decks` of `tatzelbrumm/gf180_cm_ip__single2diff2single` (from
`migration`, merged up to 160eb85). Task `docs/launch/G1_test_decks_TASK.md`. Running log:
`sudelbuecher/logs/migration/g1-test-decks/RUNLOG.md` on `sudel_buecher`.

**Departure from the shared unit cell: none (no circuit designed here).**

## Assumptions (made to keep moving; each can change)

1. **Decks live beside the design, not in its CACE folder:** `macros/<pad>/verification/acceptance/` for the two
   pads; `macros/slot_16/verification/acceptance/{pad_ref_rb,en_ctrl,roundtrip,matched}/` for the slot blocks,
   so that no file of the design sessions is touched.
2. **Names and pins of the slot blocks are mine** until g2-slot names its blocks: `pad_ref_rb vdd vss iref vcm vref
   en_3v3 en_3v3_b` (IHP order), `en_ctrl vdd3 vdd5 vss enable refsel en_3v3 en_3v3_b sel_bg`. Pads: the pin lists of
   the task files. The enable rule and supplies follow g2-slot's `INTERFACE.md` (branch `claude/g2-slot`).
3. **5.0 V group:** supply-referred ranges and supply currents x 5.0/3.3 (PROPOSED). The replica's `vcm` / `vref`
   keep their IHP bands at every supply (device-referred, scaling them would contradict the replica principle).
   The output pad's drive test at 5.0 V uses vref = vterm = 2.5 V and vd = +-4.55 V (scaled).
4. **Wrong models:** pads 2 % gain error where it can fail: input pad gain 1.96 (2 %); output pad **0.4875 (2.5 %)**,
   because 2 % = 0.49 lies exactly on the IHP limit and would pass or fail on rounding. Replica bias: `vcm` / `vref`
   **5 % low** (2 % is inside every IHP band of that block; the narrowest is +-4 %). Enable control: **fail-safe
   broken** (en_3v3 ignores vdd_5v0); a gain has no meaning there. Round trip: the wrong input pad.
5. **Slot reference placeholder** (until g2-slot delivers): 0.7603 V across 150 kOhm of ppolyf_u_1k (W 2 um,
   L 300 um, 152.05 kOhm) at the same corner and temperature: 3.88 ... 6.70 uA over the joint corners.
6. **Phase margin** is the margin of the single loop that reproduces the closed-loop response (`PM_eq`); exact for one
   loop with an ideal feedback network, an estimate otherwise. Output-stage currents are read through deck conditions
   `probe_ip` / `probe_in` (ngspice vectors), which the output-pad session sets to its devices.
7. **Round-trip limits** (derived): gain 0.975 ... 1.025 (products of the pad limits), error <= 6.5 mV over pad_in
   0 ... 1 V (IHP tier-1 worst case 6.49 mV), offset +-6 mV, bandwidth >= 0.64 MHz (two 1 MHz stages), settling
   <= 2 us, ring current <= 535 uA (sum).

## Acceptance (task file): pass / fail

Command for all rows: `bash scripts/acceptance/run_all_models.sh` (8 min 25 s, 4 cores); counts read from the
summary files (verified).

| Deck | Model | Summary file | Pass | Fail | Result |
| --- | --- | --- | ---: | ---: | --- |
| input pad | ideal | `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/ideal/summary.md` | 92 | 0 | **pass** |
| input pad | wrong | `.../results/wrong/summary.md` | 89 | 3 (Gain 1.960 in dc_3v3, dc_5v0, dc_iref) | **fails as required** |
| output pad | ideal | `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/ideal/summary.md` | 114 | 0 | **pass** |
| output pad | wrong | `.../results/wrong/summary.md` | 108 | 6 (Gain 0.487 x5, Acl -6.249 dB) | **fails as required** |
| replica bias | ideal | `macros/slot_16/verification/acceptance/pad_ref_rb/results/ideal/summary.md` | 45 | 0 | **pass** |
| replica bias | wrong | `.../results/wrong/summary.md` | 42 | 3 (Vref 0.466 V at 27 C, mismatch Vcm / Vref) | **fails as required** |
| enable control | ideal | `macros/slot_16/verification/acceptance/en_ctrl/results/ideal/summary.md` | 15 | 0 | **pass** |
| enable control | wrong | `.../results/wrong/summary.md` | 12 | 3 (en_3v3 3.3 / 3.6 V with a slot supply off) | **fails as required** |
| round trip | ideal | `macros/slot_16/verification/acceptance/roundtrip/results/ideal/summary.md` | 39 | 0 | **pass** |
| round trip | wrong | `.../results/wrong/summary.md` | 37 | 2 (error 10.1 / 15.3 mV > 6.5 mV) | **fails as required** |

Other deliverables: `docs/SPEC.md` (item 1, generated from the decks), tracking tables
`docs/migration/g1-test-decks/TRACKING_ideal.md` (item 3), the matched-variation exploration
`docs/migration/g1-test-decks/MATCHED_VARIATION.md` and `MATCHED_VARIATION_behav.md` (item 5).

## The three first criteria

The decks measure them; there is no design here to report them for.

1. **Headroom at 3.0 V:** `dc_3v3`, `window_3v3`, `dc_3v0` (output pad), `vcm_3v0` (replica), the 3.0 V runs of
   `ac`, `tran`, `enable`, `matched_3v0` (exploration: black-box headroom `Hdrm_s2d`). Device-level saturation margins
   are not reachable from a black-box deck: the design sessions report them (open problem 3).
2. **Device voltages at 5.5 V:** not measured by these decks (black box); open problem 3.
3. **Pad driven outside the rails / ring unpowered:** `fault_params` in both pad decks (pad at -0.5 V and vdd + 0.5 V
   with the ring on; ring at 0 V; ring floating: pad current, ring current, back-powered DVDD, outputs). Reported
   without limits. On the ideal models the largest pad currents in those runs are 41 mA (input pad, 110 Ohm + diode) and 926 mA
   (output pad, diodes only): the models have no series limit; the real pads must state theirs.

## Tracking comparison (item 3), behavioural models

From `TRACKING_ideal.md`: with the constant ideal 5 uA every quantity of the ideal models has 0 % spread; with the
placeholder reference (unit resistor of the same corner) the reference current spreads 56 % (3.88 ... 6.70 uA) and so
do everything the models tie to it (bandwidth, ring and quiescent currents); gain, swing and phase margin do not move.
This proves the decks, not a design: the ideal models have no process dependence of their own. The meaningful
comparison comes with the real netlists (same decks, `--model design`).

## Matched-variation exploration (item 5)

See `MATCHED_VARIATION.md`. With k-dependent behavioural pads: matched reference keeps I x R_unit at 0.760 V with
0.0 % spread over 180 joint corners while the current spreads 56 %; failures 45/180 matched, 80/180 constant 5 uA,
18/18 with the reference at res-ss and the pads at res-ff. Two findings for the owner: (a) the IHP round-trip window
0 ... 1 V is not centred on the replica's hot vref (0.61 V at 125 C); (b) at 3.0 V / -40 C / res ff the assumed
headroom is used up. Both need the real netlists to be quantified.

## Task V (verification gaps), row 7: round trip on the delivered circuit

Report: `ROUNDTRIP_DELIVERED.md`. Deck `macros/gf180_cm_ip__single2diff2single/verification/cace/` (xschem testbench
sheets `templates/tb_dc.sch`, `tb_ac.sch`), results `results/design/` (+ `WORST_CASES.md`). Rerun:
`python3 scripts/acceptance/run_deck.py macros/gf180_cm_ip__single2diff2single/verification/cace/gf180_cm_ip__single2diff2single.yaml`
(15 min, 4 cores), then `python3 macros/gf180_cm_ip__single2diff2single/verification/cace/worst_cases.py`.

| Deck | View | Cases | Pass | Fail | Not run (no op) | Zero-current state | Worst case |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| round trip, dc_3v3 | schematic | 90 | 50 | 31 (error max) | 2 | 7 | error max 43.8 mV (3.3 V, ff, R ss, 125 C) against 6.5 mV; gain 0.996 ... 0.999, offset <= 2.5 mV pass |
| round trip, dc_5v0 | schematic | 90 | 0 | 90 (error max, PROPOSED window) | 0 | 0 | error max 189 mV (5.0 V, sf, R ff, -40 C); gain, offset, ring current pass |
| round trip, ac | schematic | 180 | 169 | 0 | 0 | 11 | bandwidth 1.37 MHz (3.3 V, ss, R ss, -40 C) against 0.64 MHz; no peaking |
| round trip, subset (owner 4 Dec) | schematic | 24 | 11 | 10 (error max) | 1 | 2 | error max 189 mV (c12, 5.0 V sf R ff -40 C); f3dB min 1.37 MHz |
| round trip, subset (owner 4 Dec) | rcx | 24 | 14 | 10 (error max) | 0 | 0 | error max 244 mV (c12); 3.3 V group 32.7 mV (c03); f3dB min 1.14 MHz (c19) |

Representative subset: `subset.yaml` in the deck folder (24 cases with reasons, the same on both views); the 360-case
full grid above ran before the owner's subset instruction. rcx = slot_16 rcx (l2-slot) + both pad-part extractions.

Pass / fail counts are per run over the working operating point, all quantities of the run together. The failures
are of the SPEC window, not of gain or offset: the slot's vref (0.47 ... 0.81 V over the corners) is not centred in
the IHP window 0 ... 1.0 V or the PROPOSED 5 V window 0 ... 1.515 V. Zero-current state: at cold, slow-NMOS, 3.0 V
corners the DC solution is the slot reference's zero-current state (start-up needs a transient: row 6).

## Open problems

1. **No real netlist has run yet.** Each design session: `python3 scripts/acceptance/run_deck.py <deck> --model
   design` (needs `schematic/xschem/<name>.sch` and `.sym` in the macro) and commit `results/design/summary.md`.
   Output pad: set `probe_ip` / `probe_in` in its `gen_deck.py`. Round trip with the pads' netlists: `--model
   netlists` after both pad decks have run.
2. **Slot blocks' names and pins** (assumption 2): adapt when g2-slot publishes; the real slot reference replaces
   the placeholder through `sel = 2` in `scripts/acceptance/iref_source.spice` (to be wired).
3. **Device-level checks** (first criteria 1 and 2: saturation margin at 3.0 V, |Vgs| / |Vgd| / |Vds| at 5.5 V) need
   the device names; a generic ngspice script over `show m` is the proposed next step.
4. **CACE 2.11 quirks** worked around (RUNLOG): no plots (makeplot crash), xschem `recent_files` race, Tk stub,
   `.sym` required. Templates are generated from `templates/src/*.tb` by `scripts/acceptance/make_templates.py`.
5. Mismatch parameters run but are vacuous on the behavioural models; `.param sw_stat_mismatch` after
   `design.ngspice` has not been verified to switch the PDK's mismatch on (check on the first real netlist).
6. Not ported: the IHP slot-7 mode matrix (swap / mon / feed / ext) of tier 1: belongs to g2-slot's slot deck.

## Rerun everything

```
cd <repository root>; source .designinit; export USER=root
# once per container, if cace / xschem fail to start:
apt-get update && apt-get install -y libtcl8.6 libtk8.6 python3-tk tcl8.6
bash scripts/acceptance/run_all_models.sh            # five decks x (ideal, wrong), tracking table
python3 scripts/acceptance/run_deck.py macros/slot_16/verification/acceptance/matched/matched_slot.yaml --model behav
python3 scripts/acceptance/matched_report.py
python3 scripts/acceptance/spec_table.py             # docs/SPEC.md
# on a design: python3 scripts/acceptance/run_deck.py <deck.yaml> --model design
```
