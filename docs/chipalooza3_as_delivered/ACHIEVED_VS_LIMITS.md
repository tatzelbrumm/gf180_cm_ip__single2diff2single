<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Achieved against the limits

Limits: `docs/SPEC.md` (written from the acceptance decks; Appendix A). For each deck: which result stands for the
delivered design, and every row that is not a plain pass. Status words: **pass**; **known deviation** (fails its
limit, accepted by the owner, with the date); **fail** (fails, not accepted as a deviation); **not checked** (no
result on the delivered circuit). Row-by-row values are in the data sheets of Part II.

## Summary

| Deck (SPEC section) | Result used | View | Pass | Known deviation | Fail | Not checked on the delivered circuit |
|---|---|---|---:|---:|---:|---|
| Input pad | representative subset (owner 4 Dec), current definitions; earlier `pexsplit` / `design` | subset schematic + rcx (41 cases) | rcx 228 rows | INL ss / ss and ss / ff, output CM error, mismatch offset | 0 (INL ss / ff and the output CM error are known deviations) | full corner grid on rcx; wiring pad part ↔ `s2d_slot` estimated |
| Output pad | `design_d2ssys`; representative subset (owner 4 Dec) | schematic; subset schematic + rcx | 98; subset 491 of 492 values | 1; subset 1 (300 pF peaking) | 0 | full corner grid on rcx (the subset covers 62 cases per view, `macros/gf180mcu_IOPadDiff2Single/verification/cace/SUBSET.md`) |
| Replica bias `pad_ref_rb` | `g2slot` | schematic, ideal 5 µA | 49 | 0 | 0 | extracted layout |
| Enable control `en_ctrl` | `g2slot` | schematic | 13 + 1 under the provisional limit | 1 | 0 | extracted layout |
| Slot `slot_16` (deck `macros/slot_16/verification/cace/slot_16.yaml`) | representative subset (owner 4 Dec) | schematic + rcx, DC | 39 cases each | 0 | 0 | full corner grid; start-up and enable transients; reference currents (internal) |
| Round trip | `design` (4 Dec), the delivered circuit, slot's own vcm / vref (`docs/migration/g1-test-decks/ROUNDTRIP_DELIVERED.md`) | schematic, 360 runs; schematic + rcx, 24-case subset | gain, offset, ring current, bandwidth, peaking in every working run, both views | — | error max over the SPEC input window: 31 of 81 (3.0 / 3.3 V), 90 of 90 (5.0 / 5.5 V); rcx subset 10 of 16 DC cases (32.7 / 244 mV); window against vref, owner's decision | full grid on rcx; start-up (the reference's zero-current state is a DC solution; no power-up transient) |

## Input pad

| SPEC row | Limit | Result | Status |
|---|---|---|---|
| INL over u = ±0.35 V, 3.0 / 3.3 V | ≤ 2 mV | ss MOS / ss resistor / −40 °C / 3.0 V: 4.31 mV schematic, 4.38 mV rcx | known deviation (owner 2026-12-03 ~12:15 UTC, addendum 12:35) |
| same | ≤ 2 mV | ss MOS / ff resistor / −40 °C / 3.0 V: 2.12 mV schematic, 2.23 mV rcx (ideal 5 µA); with the slot's own reference 1.90 mV (ss resistor) / 0.98 mV (ff resistor) | known deviation: covered by the known limit of the input window (owner 3 Dec); with the slot's own reference below 2 mV |
| INL over u = ±0.35 V, 5.0 / 5.5 V | ≤ 2 mV | 0.75 mV schematic, 0.35 mV rcx | pass, representative subset |
| Output common-mode error | ±30 mV | pad part rcx + whole delivered `slot_16` rcx: 41.5 to 89.0 mV, all 10 DC cases (worst ff / typical / −40 °C / 5.5 V); schematic −17 to +15 mV | known deviation (owner 2026-12-04 ~18:20 UTC, \"accept for now\"); cause `vdd_5v0` IR drop, half in `s2d_slot`, half slot-level; fix planned: wider `vdd_5v0` routing (`docs/migration/coordinator/TODO.md`) |
| Settling, overshoot, CM deviation in the step, enable time | ≤ 1000 ns; ≤ 5 %; ≤ 50 mV; ≤ 3 µs | rcx: 438 ns, 0 %, 38.0 mV, 1.27 µs | pass, representative subset (charge-form load capacitors) |
| INL, old window ±0.5 V (3 V) / ±0.758 V (5 V) | ≤ 2 mV | 43.333 / 17.643 mV, extracted | superseded definition; known limit of the tape-out (owner 12:15) |
| Input range, old windows (0.1 / 1.0 V; 0.152 / 1.515 V) | | low end up to 0.191 / 0.293 V, high end down to 0.835 / 1.258 V, extracted | superseded definition; known limit |
| Input range at vref ± 0.35 V (current) | low ≤ 0.15 / 0.408 V, high ≥ 0.85 / 1.108 V | schematic low ≤ 0.122 / 0.383 V, high ≥ 0.922 / 1.156 V; rcx 0.096 / 0.343 V and 0.953 / 1.200 V | pass (schematic) |
| Input offset, mismatch | ±20 mV | −20.539 mV in 30 draws, extracted | known deviation (owner 2026-12-03 ~11:40 UTC) |
| All other rows (gain, offset, ring current, AC, noise, power-down, mismatch gain and CM) | | | pass, representative subset on rcx and earlier extracted runs |

## Output pad

| SPEC row | Limit | Result | Status |
|---|---|---|---|
| Output offset, mismatch | ±20 mV | −24.222 / +21.148 mV in 30 draws | known deviation (owner 2026-12-03 ~11:45 UTC) |
| Peaking, 10 to 300 pF | ≤ 4 dB | schematic: 3.039 dB (pass); extracted delivered pad (representative subset): 4.041 dB at 300 pF, no resistive load, ss MOS / ff resistor / 125 °C / 3.0 V; 1.24 dB with 1 kΩ | known deviation (owner 2026-12-04 ~16:20 UTC, "for now"; limit stays 4 dB) |
| Slew rate, settling, overshoot | ≥ 1 V/µs; ≤ 1 µs; ≤ 15 % | rcx: 1.395 V/µs, 0.877 µs, 0.141 % | pass, delivered split circuit, representative subset (owner 4 Dec), schematic + rcx; full grid not run |
| THD at 10 kHz | ≤ −35 dB | rcx: −56.2 dB worst of 3 cases | pass, representative subset |
| Enable time, pad − vref after enable | ≤ 5 µs; ±400 mV | rcx: 1.656 µs; −205.3 / +1.78 mV | pass, representative subset |
| Closest passes on rcx | Zout 1 kHz ≤ 10 Ω; output low at 5 V ≤ 1.364 V | 9.705 Ω; 1.353 V | pass, representative subset |
| All other rows | | | pass, schematic |

The vref (= vcm) window per supply proposed by `g2-output-pad` (3.0 V: 0.6 to 1.1 V; 5.5 V: 0.7 to 3.5 V) is pending
with the owner (`docs/migration/coordinator/LIMIT_CHANGES.md`, 2026-12-01 23:05); the slot's vcm (1.088 to 1.107 V at
3.0 V) lies inside it.

## Replica bias

All 49 rows pass under the limits set on 2026-12-03 (supply current ≤ 35 µA typical, ≤ 46 µA over joint corners;
replaces 25 / 38 µA). The vcm and vref windows are the coordinator's interface values (owner may override).

## Enable control

| SPEC row | Limit | Result | Status |
|---|---|---|---|
| Static current `vdd_3v3` | 240 nA (old, still for `vdd_3v3` ≤ `vdd_5v0`); 2 µA while `vdd_3v3` > `vdd_5v0` | 1158.57 nA at ff, 125 °C with `vdd_3v3` 3.6 V above `vdd_5v0` 3.0 V, slot enabled, bandgap selected (en_ctrl case 2: `enable` = 1, refsel = 1) | pass (provisional limit, owner 4 Dec, "for now"); fails the old 240 nA |
| Static current `vdd_5v0` | 364 nA (PROPOSED) | 4.12 mA with `vdd_3v3` off, `vdd_5v0` on | known deviation: excluded by the power-sequencing rule (owner 2026-12-03 11:35 UTC) |
| Disable delay | 410 ns | 1.337 to 3.291 ns | pass (an earlier 1.39 µs fail belonged to the superseded `ls_up_fs` shifter) |

## ESD (no SPEC limit; ratings from the PDK documents)

| Stress | Rating used | Result | Status |
|---|---|---|---|
| HBM ±2 kV, typical corner, both views, all pin pairs | 6 V DC gate-oxide rating (DM 14.1.4.2; no ns rating exists) | input ≤ 5.47 V, output ≤ 4.80 V | pass, representative subset |
| HBM ±2 kV, rail clamp's worst corner (ss / ff resistor / 125 °C) | same | input 6.60 / 6.64 V, output 6.05 to 6.68 V | **fail**, open |
| CDM ±500 V | same | input pair oxide 11.78 V at −500 V; DVDD − DVSS 10.19 to 13.50 V; output pad no complete case | **fail** (input) / **not shown** (output); pessimistic bench without snapback: a finding, not a verdict |

Source: `docs/migration/g1-pad-devices/ESD_V8.md` section 5.3. Counts pass / fail / stopped: input 12 / 6 / 6, output
12 / 3 / 9.

## Limits not in SPEC.md, decided or pending

| Item | State | Source |
|---|---|---|
| Power sequencing rule | decided, hard rule | `docs/OPERATING_LIMITS.md` §1 |
| Output pad disabled, pulled past a rail at a 5.5 V ring: 6.07 / 6.15 V on the pad library's devices | pending with the owner | `docs/migration/coordinator/LIMIT_CHANGES.md` 2026-12-02 06:04 |
| Enabled control current on `vdd_5v0`, 2.32 µA (proposal 3 µA) | pending | same, 2026-12-02 05:46 |

## Disagreements between sources

Where sources disagree, this book uses the newer accepted result on `migration`. The disagreements found are listed
here. The ones with `docs/OPERATING_LIMITS.md` are resolved in that file (brought up to date on 2026-12-04, its
section 7 lists each change with its source); the table keeps the older statement for the record.

| Item | Older statement | Used here |
|---|---|---|
| Output pad geometry, slot pins, slot LVS ports | `docs/OPERATING_LIMITS.md` (3 Dec): output pad 155 µm unsplit, 39 ports, output-pad pins `vinp vinn vref iref en_3v3 en_3v3_b` | coordinator's status 4 Dec 12:00: both pads 75 µm and split, 41 ports, 7 core-edge nets |
| Whole-slot `vdd_5v0` current | `docs/OPERATING_LIMITS.md` §2: 43.48 to 46.04 µA | 184.09 µA at typical 3.3 V after both amplifier blocks moved into the slot (`results/split_d2s/slot_modes_3v3_d2s.txt`); 145.2 to 269.7 µA over the representative subset on the extracted slot (`macros/slot_16/verification/cace/results/README.md`) |
| vcm at 3.0 V | 1.082 to 1.102 V (`OPERATING_LIMITS.md`, `LIMIT_CHANGES.md`) | 1.0882 to 1.1071 V (`results/rb_corners_oa.txt`) |
| "Every device is a 6 V device" | `OPERATING_LIMITS.md` §2 | the slot's glue cells (harness level shifters, standard cells) contain `*_05v0` and `*_03v3` devices; the device-voltage check covers them |
| Oguey-Aebischer current range | `docs/migration/g2-slot/SUMMARY.md`: 4.334 to 5.907 µA | `results/dist_corners_oa.txt`: 4.099 to 6.035 µA |
| Latch-up | l2-slot check summaries: "LU ok" (wrong for LU.7: they counted only the rules) | `macros/slot_16/verification/lu7/README.md`: LU.7\* guideline 2.94 % in n-wells 50 and 58 (> 3 % asked); owner 4 Dec: accepted for now |
| Input-pad mismatch offset σ | 7.3 mV (`LIMIT_CHANGES.md`), 7.5 mV (`g2-input-pad/SUMMARY.md`) | 6.54 mV, extracted split (`l2-input-pad/SPLIT_DECK.md`) |
| Output pad view LVS | records of 3 and 4 Dec: "no property errors" for both pads | `handoff/gf180_cm_slot16/README.md` (corrected 4 Dec): output pad 5 `d_sab` / `s_sab` exchanges, a netgen pairing artifact; orientation check all 20 `_dss` devices correct |
| Slot pin y positions | `docs/migration/g2-slot/INTERFACE.md` | labels in the delivered GDS |
