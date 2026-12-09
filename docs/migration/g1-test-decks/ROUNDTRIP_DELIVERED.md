# Task V, row 7: round trip on the delivered circuit (schematic view)

Session `g1-test-decks`, 4 Dec 2026. Brief: `docs/launch/V_gaps_TASK.md` (migration @ bbf79174), row 7.

## What runs

| Item | Where |
| --- | --- |
| Deck | `macros/gf180_cm_ip__single2diff2single/verification/cace/gf180_cm_ip__single2diff2single.yaml` |
| Testbench schematics | `templates/tb_dc.sch`, `templates/tb_ac.sch` (xschem sheets drawn by `gen_templates.py`: the top symbol `x1`, supplies, source, load and analog-bus terminations as xschem symbols, model and control text as code blocks) |
| DUT, schematic view | `schematic/xschem/gf180_cm_ip__single2diff2single.sch` = `slot_16` + the pad parts of `gf180mcu_IOPadSingle2Diff` and `gf180mcu_IOPadDiff2Single`, netlisted by `run_deck.py` with the deck's own `xschemrc` (`design_top.txt`) |
| Results | `results/design/` (`summary.md`, `parameters/*.md`, `COMMAND.txt`, `WORST_CASES.md` from `worst_cases.py`) |
| Rerun | `cd <repo>; source .designinit; python3 scripts/acceptance/run_deck.py macros/gf180_cm_ip__single2diff2single/verification/cace/gf180_cm_ip__single2diff2single.yaml` then `python3 macros/gf180_cm_ip__single2diff2single/verification/cace/worst_cases.py` |
| Runtime | 360 runs (dc_3v3 90, dc_5v0 90, ac 180), 15 min on 4 cores |

The path is s16_an_0 → input pad → slot_16 (default mode: dig_in0..6 = 0, enable = vddio) → output pad →
s16_an_1. The slot makes vcm and vref itself; no ideal bias source is in the bench. The source sits at the slot's own
vref and the load returns to the slot's own vcm (the control block reads both from an op and moves the sources).

Conditions: corner_mos typical/ff/ss/sf/fs × corner_r typical/ff/ss × −40/27/125 °C, joint. Supplies: vdd (pad ring
vdd5v0 = slot vdd_5v0) per SPEC group: dc 3.0/3.3 and 5.0/5.5, ac 3.0/3.3/5.0/5.5. vddio (vddd = vdd_3v3 = enable) is
3.3 V: SPEC gives the supply for these parameters as vdd only. Source 50 Ω. dc is unloaded; ac has 1 kΩ to vcm ‖ 100 pF.

Limits come from `docs/SPEC.md`, "Round trip". SPEC has no limit for INL, the vddd and slot currents, vcm, vref or the
1 kHz gain. These are reported without limits.

## Results, schematic view

Counts are from `results/design/WORST_CASES.md`, which splits the runs by the operating-point flag OPok (see below).
"Working" = runs on the working operating point.

| Group | Quantity | Limit | Working runs | Fail | Not run (no op) | Zero-current state | Worst case (conditions) |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| dc_3v3 | Gain | 0.975 … 1.025 | 81 | 0 | 2 | 7 | 0.996 (3.0 V, fs, R ss, −40 °C) |
| dc_3v3 | Offset at pad_in = vref | ±6 mV | 81 | 0 | 2 | 7 | 2.52 mV (3.3 V, ff, R ss, 125 °C) |
| dc_3v3 | Error max over pad_in 0 … 1.0 V | 6.5 mV | 81 | **31** | 2 | 7 | **43.8 mV** (3.3 V, ff, R ss, 125 °C) |
| dc_3v3 | INL, u = ±0.35 V | none | 81 | – | 2 | 7 | 0.71 mV (3.3 V, ss, R ss, 125 °C) |
| dc_3v3 | Ring current | 535 µA | 81 | 0 | 2 | 7 | 320 µA (3.3 V, ff, R typ, 125 °C) |
| dc_5v0 | Gain | 0.975 … 1.025 | 90 | 0 | 0 | 0 | 0.997 (5.5 V, ff, R ss, 125 °C) |
| dc_5v0 | Offset at pad_in = vref | ±6 mV | 90 | 0 | 0 | 0 | 3.21 mV (5.5 V, ff, R ss, 125 °C) |
| dc_5v0 | Error max over pad_in 0 … 1.515 V (PROPOSED window) | 6.5 mV | 90 | **90** | 0 | 0 | **189 mV** (5.0 V, sf, R ff, −40 °C); best 34 mV |
| dc_5v0 | INL, u = ±0.35 V | none | 90 | – | 0 | 0 | 0.58 mV (5.0 V, ss, R ss, 125 °C) |
| dc_5v0 | Ring current (PROPOSED) | 811 µA | 90 | 0 | 0 | 0 | 359 µA (5.5 V, ff, R ff, 125 °C) |
| ac | Bandwidth | ≥ 0.64 MHz | 169 | 0 | 0 | 11 | 1.37 MHz (3.3 V, ss, R ss, −40 °C) |
| ac | Peaking | ≤ 1 dB | 169 | 0 | 0 | 11 | 2.3e-6 dB (none) |

Typical (typical/typical/27 °C, 3.3 V): gain 0.998, offset +0.034 mV, error max 2.86 mV, INL 0.071 mV, ring current
249 µA, slot 5 V current 184 µA, vcm 1.104 V, vref 0.591 V, f3dB 1.79 MHz, no peaking. The earlier typical bench
reported gain 0.997 and offset −0.35 mV.

Also reported, without limits (from `WORST_CASES.md`): vcm 1.088 … 1.149 V, vref 0.469 … 0.806 V, slot vdd_5v0 current
159 … 248 µA, slot vdd_3v3 current 0.72 … 2.18 µA. The vddd current is 3.3 pA: that is the rshunt of the bench
(3.3 V / 1 TΩ), so the pads draw nothing measurable from vddd.

## Findings

1. **Error max fails at 125 °C (30 of 30 working runs at 3.3 V), and at −40 °C 3.0 V fs/R ss (6.7 mV).** This is
   not a gain or offset problem: gain stays within 0.996 … 0.999 and offset within 2.6 mV. The cause is that the slot's
   vref is not centred in the SPEC window. vref moves from 0.47 V (−40 °C) to 0.78 V (125 °C). The SPEC window
   pad_in 0 … 1.0 V is the IHP one, centred on vref = 0.5 V. Hot, its lower end means u = −0.78 V, past the input pad's
   range, so the error at pad_in = 0 reaches 35 … 44 mV. This matches the earlier owner finding (a) in
   `MATCHED_VARIATION.md`: the IHP window is not centred on the hot vref.
2. **Error max fails in all 90 working runs at 5.0/5.5 V (34 … 189 mV).** The 5 V window 0 … 1.515 V is PROPOSED
   (× 5.0/3.3) and assumes vref = 0.758 V. The delivered vref is 0.49 … 0.81 V. At the cold end u reaches +1.0 V,
   past the input pad's range. Within ±0.35 V of vref, the INL stays at or below 0.58 mV in every 5 V run. A window
   defined around vref (u = ±0.35 V, the input pad's own range) would be the consistent limit, but that is a SPEC
   decision and I have not changed it.
3. **The slot reference has a zero-current state, and DC analysis lands on it at cold, slow-NMOS, low-supply
   corners.** With the stepping aids off, even typical converges to vref ≈ 0.03 V and vcm ≈ 0.16 V. With them on, the
   following cases land there:
   - dc_3v3, 5 runs: −40 °C, ss or sf, mostly 3.0 V.
   - ac, 10 runs: same conditions, plus ss/sf at 27 °C and 3.0 V.
   - 3 more runs: the first op is on the working point, but the analysis itself drops into the zero-current state
     (dc sweep at sf 27 °C 3.0 V R typ/ff; the ac's own op at sf 27 °C 3.0 V R ff).

   Two cases (ss, R ss, −40 °C, 3.0 and 3.3 V) give no operating point at all. A DC deck cannot tell whether the real
   circuit starts up at these corners. Settling that needs a power-up transient of the slot reference, which is
   row 6 (g2-slot: slot references at joint corners).

   Further signs that this node is weakly defined at cold:
   - At sf/R typ/−40 °C/3.0 V the two ngspice solvers give different working points (vref 0.479 V with KLU, 0.491 V
     with Sparse).
   - At ss/−40 °C, adding 1 TΩ from every node to ground moves vref by 4 mV.
4. **PDK note (corrected):** the 5/6 V devices do vary with corner_mos. Each corner section of `sm141064.ngspice`
   loads the `nfet_06v0_t` / `pfet_06v0_t` model sections but sets their corner parameters first (ff:
   `nfet_06v0_vth0` −0.1298, `vsat` 1.0846, `tox` −1e-9; ss: `vth0` +0.1193, `vsat` 0.899; likewise for pfet_06v0).
   The deck passes corner_mos to `.lib sm141064.ngspice <corner>`, so its runs include those variations. An earlier
   version of this note said the opposite; that was wrong.

## How the bench gets its operating point (stated so that nothing is hidden)

- ngspice KLU, reltol 3e-4, rshunt 1e12. A nodeset on five top-level nets of the loop (vcm 1.1, vref 0.59, input-pad
  outp 1.02 / outn 1.2, output-pad vfb 1.01 V). The nets are top-level, so the same nodeset applies to the extracted
  view.
- ngspice's transient-op fallback is off (`optran 0 1 1`). Where gmin and source stepping fail, the fallback ran for
  minutes per case (over 15 minutes in the worst case) and then ended without a point.
- The dc sweeps run outward from the op at vref (down to 0, up to win_hi). A sweep that starts at pad_in = 0 solves
  that point from scratch. At ss/27 °C it landed on another solution, giving 3.55 mV error instead of 3.05 mV.
- Each run writes OPok: 1 working; −1 the op is in the zero-current state; −2 the analysis left the working state;
  0 no op.
- Every result that the measurement could not produce is written as the failing placeholder 9.99e9 (bandwidth 0), so
  no case can pass by default. `worst_cases.py` counts these separately. In this run there are none on the working
  point.
- `run_deck.py` limits each ngspice run to 300 s (`sim_timeout.txt`); none hit the limit in this run. It passes the
  exit code of a finished ngspice to CACE as 0. CACE 2.11 marks a whole parameter "Error" when any run exits non-zero,
  and ngspice exits 1 after any failed `meas`. Each run is judged by its data line instead.

## Netlisting

`schematic/xschem/xschemrc` starts with a UTF-8 byte-order mark, so xschem stops on it
(`invalid command name "ï»¿#"`); so does `testbenches/xschem/xschemrc`. CACE's own netlisting of the top therefore
cannot work. The deck uses its own `xschemrc`, which chains the slot_16 rc (PDK, glue, slot macros, the pad slot
parts) and adds `gf180_cm_io`, `ClassABDriver`, `ClassABBias`, `PadEnable` and `schematic/xschem`. The top then
netlists with 34 subckts and nothing missing. `run_deck.py` takes it from `design_top.txt`
(`gf180_cm_ip__single2diff2single rcfile=xschemrc`). Removing the BOM from the project rc is a one-line fix in a file
that is not mine, so it is proposed rather than done.

## Extracted view and representative subset (owner, 4 Dec)

The owner asked for representative subsets rather than full grids ("a few dozen cases, not 6000+"). The full-grid
schematic run above (360 cases) had already finished and stays as it is. Both views then ran the same **24-case
representative subset** (`subset.yaml` in the deck folder, with the reason for each case):
- typical at the nominal supplies;
- the worst corner of each figure in the full grid;
- ss MOS / ff R and ff MOS / ss R;
- sf and fs;
- the input pad's INL corner (3.0 V, −40 °C, ss, R ss);
- the corners where the schematic met the zero-current state.

**rcx model** (`models/gf180_cm_ip__single2diff2single_rcx.spice`, the coordinator's choice): the top cell with
- the delivered slot_16 rcx of l2-slot (md5 5761e5a0…), which holds s2d_slot, d2s_slot and the real top-level
  wiring;
- the input pad part rcx of l2-input-pad (d710758b…);
- the output pad part full-RC pex of l2-output-pad (804dd0f7…).

s2d_slot and d2s_slot are not added a second time, and no wiring is estimated. The output pad pex joins DVSS and VSS
(Magic ignores ISOSUB); that is harmless here because the bench ties both to 0 V.

**Solver settings:** with the schematic's settings (KLU, transient-op fallback off) the extracted top mostly finds no
operating point. With Sparse and the fallback on, all 24 rcx cases converge on the working point. The deck therefore
has two conditions, `solver` and `optran`, and the rcx model's conditions file sets them. The schematic subset gives
byte-identical tables before and after this change.

| Group | View | Cases | Pass | Fail | No op | Zero-current | Gain | Offset max | Error max worst | INL max | f3dB min |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| dc 3.0/3.3 | schematic | 10 | 4 | 4 | 1 (c08) | 1 (c10) | 0.996 … 0.999 | 2.52 mV | 43.8 mV (c03) | 0.71 mV | |
| dc 3.0/3.3 | rcx | 10 | 6 | 4 | 0 | 0 | 0.996 … 0.999 | 2.56 mV | 32.7 mV (c03) | 0.65 mV | |
| dc 5.0/5.5 | schematic | 6 | 0 | 6 | 0 | 0 | 0.997 … 0.998 | 3.21 mV | 189 mV (c12) | 0.45 mV | |
| dc 5.0/5.5 | rcx | 6 | 0 | 6 | 0 | 0 | 0.997 … 0.998 | 3.32 mV | 244 mV (c12) | 0.28 mV | |
| ac | schematic | 8 | 7 | 0 | 0 | 1 (c23) | | | | | 1.37 MHz (c19) |
| ac | rcx | 8 | 8 | 0 | 0 | 0 | | | | | 1.14 MHz (c19) |

Fails are all error max over the SPEC window (findings 1 and 2), on both views. The rcx dc fails are c03, c04
(7.5 mV) and c05/c06 at 125 °C. Case by case (`results/COMPARE_design_subset_vs_rcx_subset.md`):
- Extraction lowers the bandwidth by about 16 % (typical 1.79 → 1.50 MHz; worst 1.14 MHz, still above 0.64 MHz).
- Offset rises by about 0.04 mV; gain is unchanged to 0.001.
- The hot error max is 8 … 15 mV lower; c12 (sf, −40 °C, 5 V) is 55 mV higher.

**Solver dependence of the zero-current state (revises finding 3).** The schematic subset was also run with the rcx
settings (`results/design_subset_sparse`). There c08, c10 and c23, which were no op or zero-current under KLU, have a
working op with normal results (c08 error max 5.3 mV). Two cases, c07 and c09, hit the 300 s limit with those
settings; both are on the working point under KLU. So every case of the subset has a working operating point on
both views under at least one solver setting. The zero-current results of the full grid are where the DC solver
lands, not a proof that the circuit is stuck there. The zero-current state still exists as a DC solution, so
start-up needs a power-up transient (row 6).
