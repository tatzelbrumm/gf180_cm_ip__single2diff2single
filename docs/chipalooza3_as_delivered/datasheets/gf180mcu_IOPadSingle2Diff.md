<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# gf180mcu_IOPadSingle2Diff: input pad (single-ended to differential, gain 2)

> **Scope.** The input pad as delivered is split: the **pad part** `gf180mcu_IOPadSingle2Diff` (75 × 350 µm, at
> `s16_an[0]`: pad cell `gf180_cm_io__asig_in_cdmr`, CDM block, four PMOS input-pair units, degeneration resistors)
> and **`s2d_slot`** (112 × 133 µm, inside `slot_16` at (4.2, 225.4) µm: folded-cascode sinks and cascodes, loads,
> common-mode feedback, enable). They connect through seven nets at the pad's core edge: `outn outp vref vbp vcm x y`
> (`docs/migration/l2-input-pad/PAD_PART.md`, `SLOT_PART.md`). No silicon exists.

## Function

outp − outn = 2 (pad − vref), output common mode vcm. vref (about 0.47 to 0.81 V over temperature) and vcm (about
1.10 V) come from the slot's replica bias; `vbp` (about DVDD − 1.2 V) biases the pad part's PMOS tails from
`s2d_slot`'s bias tree. The folding nodes `x`, `y` (about 0.48 V) carry the input pairs' drain currents into
`s2d_slot`. Supply: pad part on the ring `DVDD`; `s2d_slot` on the slot's `vdd_5v0` (the ring behind the slot's
power gate).

## Devices

| Part | Devices (from the extracted netlists; counts inferred) | Source |
|---|---|---|
| pad part | `pfet_06v0` 64, `pfet_06v0_dss` 12, `nfet_06v0_dss` 8 (pad clamps), `ppolyf_u_1k_6p0` 24, `ppolyf_u` 4; LVS 48 devices, 22 nets, 12 ports | `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/models/gf180mcu_IOPadSingle2Diff_pexsplit.spice`, `PAD_PART.md` |
| `s2d_slot` | `nfet_06v0` 58, `pfet_06v0` 83, `ppolyf_u_1k_6p0` 10, `cap_nmos_06v0` 2; LVS 51 devices | same model, `SLOT_PART.md` |

## What was checked, and on which view

| Item | View | Result | Source |
|---|---|---|---|
| Full deck, joint corners, current definitions (INL over u = ±0.35 V, vcm 1.12 V) | schematic (`s2d_sys`) | 82 pass, 1 fail (INL 4.313 mV at 3.0 V, −40 °C, ss), 9 skipped | `results/design/summary.md` |
| Full deck, joint corners, **old** definitions (INL over u = ±0.5 V and ±0.758 V, vcm 1.2 V; windows 0.1 / 1.0 V and 0.152 / 1.515 V) | extracted pad part + extracted `s2d_slot`, estimated wiring (20 fF per output, 1 fF elsewhere) | 76 pass, 7 fail (INL, input range, mismatch offset), 9 skipped (transient and enable groups not run) | `results/pexsplit/summary.md` |
| Mismatch, 30 draws | same extracted model | offset mean −0.81, σ 6.54 mV, −20.54 / +8.77 mV | `docs/migration/l2-input-pad/SPLIT_DECK.md` §3 |
| Settling, overshoot, enable time | **earlier 155 µm (unsplit) extracted pad**, linear load capacitors | all pass | `results/pexlincap/summary.md` |
| DRC, LVS of the pad part and `s2d_slot` | layout | KLayout DRC 0 (fill / density only), LVS match; view LVS of the packaged pad: match, no property errors (`handoff/gf180_cm_slot16/README.md`) | `docs/migration/coordinator/STATUS.md` 4 Dec 12:00, `handoff/gf180_cm_slot16/README.md` |

The seven failures of the extracted run against the old definitions are the known limits of this tape-out: the
owner kept the constant vcm of 1.12 V ("keep today's design", 2026-12-03 ~12:15 UTC), which limits the input
window to about ±0.35 V around vref at every supply, and tolerated the mismatch offset ("tolerate the offset for
now", ~11:40 UTC) (`docs/migration/coordinator/LIMIT_CHANGES.md`). **No extracted run with the current
definitions exists.**

The CACE header of the extracted run says "netlist source: schematic" because the deck substitutes the extracted
model for the schematic (`models/gf180mcu_IOPadSingle2Diff_pexsplit.spice`); the device under test is extracted.

The extracted run's "Ring current" is the pad part and `s2d_slot` together on one supply (the model ties
`s2d_slot` to DVDD); in the slot `s2d_slot` draws from `vdd_5v0`.

## Delivered pad, representative subset (owner 4 Dec)

Deck `macros/gf180mcu_IOPadSingle2Diff/verification/cace/gf180mcu_IOPadSingle2Diff.yaml`, 41 cases, the same on the
schematic and on the extracted delivered pad part + `s2d_slot` (rcx); current INL / window definitions; transients with
the charge-form load capacitors. Schematic 233 pass / 2 fail, rcx 228 pass / 7 fail. The full grid (5665 cases per
view) was not run. Worst cases and causes: `macros/gf180mcu_IOPadSingle2Diff/verification/cace/SUMMARY.md`; every
case: `results/subset_report.md`. Summary in the data sheet (Part 0), section "Input pad".

- INL 4.31 / 4.38 mV (schematic / rcx) at ss / ss / −40 °C / 3.0 V: the owner-accepted deviation.
- INL 2.12 / 2.23 mV at ss / ff / −40 °C / 3.0 V: covered by the same known limit of the input window (owner 3 Dec).
- Output common-mode error with the whole delivered `slot_16` extracted: 41.5 to 89.0 mV in all 10 DC cases (limit
  ±30 mV; worst ff / typical / −40 °C / 5.5 V; typical 3.3 V 53.3 mV): known deviation (owner 4 Dec ~18:20 UTC, "accept for now"); fix planned:
  wider `vdd_5v0` routing. Cause: `vdd_5v0` IR drop, about half in `s2d_slot` (about 62 Ω of Metal2 at 55 µA; the loads'
  sources 5.8 mV below DVDD) and half on the slot-level path. Source: `SUMMARY.md` sections
  "Follow-up" and "What-if", `results/rcx16_dc/`.
- With the slot's own reference current, INL at ss / −40 °C / 3.0 V is 1.90 mV (ss resistor) and 0.98 mV (ff resistor).
- Settling 438 ns, enable 1.27 µs, bandwidth ≥ 1.67 MHz, phase margin ≥ 87.5° (rcx): pass.
- PSRR DVSS at 1 kHz 107.2 dB, valid on the extraction that keeps the pad part's DVSS and VSS apart.

## Deck table, extracted split (old INL / window definitions)

<!-- CACE TABLE macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexsplit/summary.md -->
*Generated from `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexsplit/summary.md` (CACE "netlist source": schematic): 76 pass, 7 fail, 9 skipped (not reprinted).*

| # | Parameter | Min limit | Min | Typ | Max | Max limit | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Gain | 1.99 | 1.99902 | 1.99934 | 1.99949 | 2.01 | Pass |
| 2 | Input offset (systematic) | -1 mV | -0.000 mV | 0.000 mV | 0.000 mV | 1 mV | Pass |
| 3 | Integral nonlinearity | any | 0.224 mV | 0.755 mV | 43.333 mV | 2 mV | **Fail** |
| 4 | Output common-mode error | -30 mV | -8.957 mV | -2.284 mV | 4.708 mV | 30 mV | Pass |
| 5 | Ring current | any | 94.451 uA | 96.077 uA | 97.500 uA | 135 uA | Pass |
| 6 | Pad 3.3 V supply current | any | 0.000 uA | 0.000 uA | 0.000 uA | any | Pass |
| 7 | Gain | 1.99 | 1.99774 | 1.99902 | 1.99943 | 2.01 | Pass |
| 8 | Input offset (systematic) | -1 mV | -0.000 mV | 0.000 mV | 0.000 mV | 1 mV | Pass |
| 9 | Integral nonlinearity | any | 1.467 mV | 6.596 mV | 17.643 mV | 2 mV | **Fail** |
| 10 | Output common-mode error | -30 mV | -4.445 mV | 1.883 mV | 10.575 mV | 30 mV | Pass |
| 11 | Ring current (PROPOSED 135 uA x 5.0/3.3) | any | 99.456 uA | 102.385 uA | 106.732 uA | 205 uA | Pass |
| 12 | Pad 3.3 V supply current | any | 0.000 uA | 0.000 uA | 0.000 uA | any | Pass |
| 13 | Gain vs iref | 1.99 | 1.99911 | 1.9992999999999999 | 1.99946 | 2.01 | Pass |
| 14 | Input offset vs iref | -1 mV | 0.000 mV | 0.000 mV | 0.000 mV | 1 mV | Pass |
| 15 | INL vs iref | any | 0.137 mV | 0.326 mV | 1.943 mV | any | Pass |
| 16 | Output CM error vs iref | -30 mV | -5.274 mV | 0.246 mV | 3.973 mV | 30 mV | Pass |
| 17 | Ring current vs iref | any | 57.707 uA | 98.681 uA | 141.707 uA | any | Pass |
| 18 | VDD current vs iref | any | 0.000 uA | 0.000 uA | 0.000 uA | any | Pass |
| 19 | Gain vs vref and vcm | any | 1.25002 | 1.99764 | 3.17692 | any | Pass |
| 20 | INL vs vref and vcm (report) | any | 0.125 mV | 1.584 mV | 649.692 mV | any | Pass |
| 21 | Output CM error vs vref and vcm (report) | any | -120.419 mV | 1.198 mV | 11.627 mV | any | Pass |
| 22 | Input range, low end | any | 0.000 V | 0.022 V | 0.191 V | 0.1 V | **Fail** |
| 23 | Input range, high end | 1.0 V | 0.835 V | 1.110 V | 1.292 V | any | **Fail** |
| 24 | Input range, low end (PROPOSED 0.1 V x 5.0/3.3) | any | 0.021 V | 0.137 V | 0.293 V | 0.152 V | **Fail** |
| 25 | Input range, high end (PROPOSED 1.0 V x 5.0/3.3) | 1.515 V | 1.258 V | 1.415 V | 1.525 V | any | **Fail** |
| 26 | Closed-loop gain at 1 kHz | any | 6.011 dB | 6.017 dB | 6.018 dB | any | Pass |
| 27 | Closed-loop -3 dB bandwidth | 1 MHz | 1.665 MHz | 2.061 MHz | 2.595 MHz | any | Pass |
| 28 | Phase margin, differential (equivalent) | 60 ° | 87.621 ° | 89.043 ° | 90.071 ° | any | Pass |
| 29 | Phase margin, common mode (equivalent) | 55 ° | 70.141 ° | 75.350 ° | 79.764 ° | any | Pass |
| 30 | PSRR DVDD at 1 kHz, input-referred | 60 dB | 121.253 dB | 122.447 dB | 123.686 dB | any | Pass |
| 31 | PSRR DVDD at 100 kHz, input-referred | any | 81.283 dB | 82.474 dB | 83.716 dB | any | Pass |
| 32 | PSRR DVSS at 1 kHz, input-referred | 60 dB | 115.708 dB | 118.543 dB | 122.243 dB | any | Pass |
| 33 | PSRR DVSS at 100 kHz, input-referred | any | 75.724 dB | 78.558 dB | 82.266 dB | any | Pass |
| 34 | CMRR at 1 kHz (pad and vref together) | 70 dB | 113.924 dB | 114.687 dB | 115.473 dB | any | Pass |
| 35 | Output CM response to DVDD at 1 kHz | any | -70.173 dB | -51.028 dB | -37.552 dB | -30 dB | Pass |
| 36 | PSRR DVDD at 1 kHz, mismatch | 60 dB | 78.512 dB | 86.987 dB | 96.361 dB | any | Pass |
| 37 | PSRR DVSS at 1 kHz, mismatch | 60 dB | 82.974 dB | 89.413 dB | 110.668 dB | any | Pass |
| 38 | CMRR at 1 kHz, mismatch | 70 dB | 82.961 dB | 92.786 dB | 102.967 dB | any | Pass |
| 43 | Input noise density at 1 kHz | any | 486.108 nV/rtHz | 552.073 nV/rtHz | 629.441 nV/rtHz | 1000 nV/rtHz | Pass |
| 44 | Input noise density at 100 kHz | any | 135.259 nV/rtHz | 136.941 nV/rtHz | 141.248 nV/rtHz | 250 nV/rtHz | Pass |
| 45 | Differential output noise, 10 Hz - 10 MHz | any | 432.056 uV | 439.111 uV | 452.042 uV | 1000 uV | Pass |
| 46 | Ring current, off | any | 0.528 nA | 0.756 nA | 3.100 nA | 1000 nA | Pass |
| 47 | VDD current, off | any | 0.003 nA | 0.003 nA | 0.003 nA | 100 nA | Pass |
| 48 | Pad leakage, off | -100 nA | -0.900 nA | 0.095 nA | 7.740 nA | 100 nA | Pass |
| 49 | Differential output, off | -1 mV | -0.004 mV | 0.000 mV | 0.003 mV | 1 mV | Pass |
| 50 | Output common mode - vcm, off | -1 mV | -0.000 mV | 0.000 mV | 0.002 mV | 1 mV | Pass |
| 51 | Ring current, off (PROPOSED 1 uA x 5.0/3.3) | any | 0.950 nA | 1.324 nA | 4.172 nA | 1515 nA | Pass |
| 52 | VDD current, off | any | 0.003 nA | 0.003 nA | 0.003 nA | 100 nA | Pass |
| 53 | Pad leakage, off | -100 nA | -1.123 nA | 0.152 nA | 10.187 nA | 100 nA | Pass |
| 54 | Differential output, off | -1 mV | -0.002 mV | 0.000 mV | 0.002 mV | 1 mV | Pass |
| 55 | Output common mode - vcm, off | -1 mV | -0.000 mV | 0.000 mV | 0.002 mV | 1 mV | Pass |
| 61 | Input offset, mismatch | -20 mV | -20.539 mV | -0.219 mV | 8.770 mV | 20 mV | **Fail** |
| 62 | Gain, mismatch | 1.93 | 1.99755 | 1.99936 | 2.00129 | 2.07 | Pass |
| 63 | Output CM error, mismatch | -60 mV | -26.631 mV | -1.836 mV | 22.000 mV | 60 mV | Pass |
| 64 | Pad current under fault (report: first criterion 3) | any | -1.095 mA | 0.005 mA | 4.899 mA | any | Pass |
| 65 | Ring current under fault | any | -4.899 mA | -0.004 mA | 0.105 mA | any | Pass |
| 66 | DVDD under fault | any | 0.000 V | 3.300 V | 5.500 V | any | Pass |
| 67 | Higher output under fault | any | 0.000 V | 1.056 V | 4.719 V | any | Pass |
| 68 | Lower output under fault | any | 0.000 V | 0.141 V | 0.345 V | any | Pass |
| 69 | Gain, ideal 5 uA, 3.0 / 3.3 V | any | 1.99902 | 1.99934 | 1.99949 | any | Pass |
| 70 | Bandwidth, ideal 5 uA, 3.0 / 3.3 V | any | 1.665 MHz | 2.054 MHz | 2.568 MHz | any | Pass |
| 71 | Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | any | 0.534 V | 1.103 V | 1.593 V | any | Pass |
| 72 | Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | any | 87.670 ° | 89.058 ° | 90.071 ° | any | Pass |
| 73 | Ring current, ideal 5 uA, 3.0 / 3.3 V | any | 94.451 uA | 96.077 uA | 97.500 uA | any | Pass |
| 74 | Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 75 | Gain, slot reference, 3.0 / 3.3 V | any | 1.99905 | 1.99933 | 1.9995 | any | Pass |
| 76 | Bandwidth, slot reference, 3.0 / 3.3 V | any | 1.627 MHz | 2.054 MHz | 2.669 MHz | any | Pass |
| 77 | Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | any | 0.546 V | 1.079 V | 1.613 V | any | Pass |
| 78 | Phase margin (equivalent), slot reference, 3.0 / 3.3 V | any | 88.126 ° | 89.110 ° | 89.787 ° | any | Pass |
| 79 | Ring current, slot reference, 3.0 / 3.3 V | any | 73.499 uA | 95.985 uA | 129.886 uA | any | Pass |
| 80 | Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | any | 3.880 uA | 5.000 uA | 6.700 uA | any | Pass |
| 81 | Gain, ideal 5 uA, 5.0 / 5.5 V | any | 1.99774 | 1.99902 | 1.99943 | any | Pass |
| 82 | Bandwidth, ideal 5 uA, 5.0 / 5.5 V | any | 1.672 MHz | 2.069 MHz | 2.595 MHz | any | Pass |
| 83 | Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | any | 0.941 V | 1.262 V | 1.497 V | any | Pass |
| 84 | Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | any | 87.621 ° | 89.018 ° | 90.028 ° | any | Pass |
| 85 | Ring current, ideal 5 uA, 5.0 / 5.5 V | any | 99.456 uA | 102.385 uA | 106.732 uA | any | Pass |
| 86 | Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 87 | Gain, slot reference, 5.0 / 5.5 V | any | 1.99785 | 1.998935 | 1.99935 | any | Pass |
| 88 | Bandwidth, slot reference, 5.0 / 5.5 V | any | 1.637 MHz | 2.069 MHz | 2.691 MHz | any | Pass |
| 89 | Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | any | 0.722 V | 1.263 V | 1.589 V | any | Pass |
| 90 | Phase margin (equivalent), slot reference, 5.0 / 5.5 V | any | 88.059 ° | 89.055 ° | 89.768 ° | any | Pass |
| 91 | Ring current, slot reference, 5.0 / 5.5 V | any | 78.972 uA | 102.323 uA | 137.811 uA | any | Pass |
| 92 | Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | any | 3.880 uA | 5.000 uA | 6.700 uA | any | Pass |

<!-- CACE TABLE END -->

## Deck table, schematic (current definitions)

<!-- CACE TABLE macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/design/summary.md -->
*Generated from `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/design/summary.md` (CACE "netlist source": schematic): 82 pass, 1 fail, 9 skipped (not reprinted).*

| # | Parameter | Min limit | Min | Typ | Max | Max limit | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Gain | 1.99 | 1.9995 | 1.999825 | 2.00167 | 2.01 | Pass |
| 2 | Input offset (systematic) | -1 mV | -0.000 mV | 0.000 mV | 0.000 mV | 1 mV | Pass |
| 3 | Integral nonlinearity over u = +-0.35 V | any | 0.141 mV | 0.285 mV | 4.313 mV | 2 mV | **Fail** |
| 4 | Output common-mode error | -30 mV | -17.090 mV | -3.879 mV | 9.455 mV | 30 mV | Pass |
| 5 | Ring current | any | 94.489 uA | 96.111 uA | 97.440 uA | 135 uA | Pass |
| 6 | Pad 3.3 V supply current | any | 0.000 uA | 0.000 uA | 0.000 uA | any | Pass |
| 7 | Gain | 1.99 | 1.99759 | 1.99915 | 1.99969 | 2.01 | Pass |
| 8 | Input offset (systematic) | -1 mV | -0.000 mV | 0.000 mV | 0.000 mV | 1 mV | Pass |
| 9 | Integral nonlinearity over u = +-0.35 V | any | 0.094 mV | 0.138 mV | 0.749 mV | 2 mV | Pass |
| 10 | Output common-mode error | -30 mV | -13.061 mV | 0.209 mV | 15.475 mV | 30 mV | Pass |
| 11 | Ring current (PROPOSED 135 uA x 5.0/3.3) | any | 99.546 uA | 102.406 uA | 106.651 uA | 205 uA | Pass |
| 12 | Pad 3.3 V supply current | any | 0.000 uA | 0.000 uA | 0.000 uA | any | Pass |
| 13 | Gain vs iref | 1.99 | 1.99937 | 1.999495 | 2.00014 | 2.01 | Pass |
| 14 | Input offset vs iref | -1 mV | 0.000 mV | 0.000 mV | 0.000 mV | 1 mV | Pass |
| 15 | INL vs iref | any | 0.038 mV | 0.147 mV | 0.665 mV | any | Pass |
| 16 | Output CM error vs iref | -30 mV | -14.574 mV | -1.121 mV | 6.132 mV | 30 mV | Pass |
| 17 | Ring current vs iref | any | 57.740 uA | 98.703 uA | 141.637 uA | any | Pass |
| 18 | VDD current vs iref | any | 0.000 uA | 0.000 uA | 0.000 uA | any | Pass |
| 19 | Gain vs vref and vcm | any | 1.26745 | 1.997585 | 3.16771 | any | Pass |
| 20 | INL vs vref and vcm (report) | any | 0.067 mV | 0.380 mV | 157.043 mV | any | Pass |
| 21 | Output CM error vs vref and vcm (report) | any | -123.173 mV | -1.241 mV | 15.725 mV | any | Pass |
| 22 | Input range, low end (vref - 0.35 V) | any | 0.000 V | 0.000 V | 0.122 V | 0.15 V | Pass |
| 23 | Input range, high end (vref + 0.35 V) | 0.85 V | 0.922 V | 1.073 V | 1.218 V | any | Pass |
| 24 | Input range, low end (vref - 0.35 V) | any | 0.092 V | 0.216 V | 0.383 V | 0.408 V | Pass |
| 25 | Input range, high end (vref + 0.35 V) | 1.108 V | 1.156 V | 1.330 V | 1.453 V | any | Pass |
| 26 | Closed-loop gain at 1 kHz | any | 6.011 dB | 6.017 dB | 6.019 dB | any | Pass |
| 27 | Closed-loop -3 dB bandwidth | 1 MHz | 1.910 MHz | 2.350 MHz | 2.934 MHz | any | Pass |
| 28 | Phase margin, differential (equivalent) | 60 ° | 88.249 ° | 88.974 ° | 89.533 ° | any | Pass |
| 29 | Phase margin, common mode (equivalent) | 55 ° | 70.925 ° | 75.457 ° | 79.226 ° | any | Pass |
| 30 | PSRR DVDD at 1 kHz, input-referred | 60 dB | 122.874 dB | 124.115 dB | 125.205 dB | any | Pass |
| 31 | PSRR DVDD at 100 kHz, input-referred | any | 82.874 dB | 84.115 dB | 85.205 dB | any | Pass |
| 32 | PSRR DVSS at 1 kHz, input-referred | 60 dB | 123.399 dB | 123.754 dB | 124.139 dB | any | Pass |
| 33 | PSRR DVSS at 100 kHz, input-referred | any | 83.399 dB | 83.754 dB | 84.139 dB | any | Pass |
| 34 | CMRR at 1 kHz (pad and vref together) | 70 dB | 117.112 dB | 117.910 dB | 118.635 dB | any | Pass |
| 35 | Output CM response to DVDD at 1 kHz | any | -82.453 dB | -51.345 dB | -37.755 dB | -30 dB | Pass |
| 36 | PSRR DVDD at 1 kHz, mismatch | 60 dB | 79.287 dB | 83.617 dB | 99.230 dB | any | Pass |
| 37 | PSRR DVSS at 1 kHz, mismatch | 60 dB | 79.454 dB | 87.963 dB | 105.515 dB | any | Pass |
| 38 | CMRR at 1 kHz, mismatch | 70 dB | 82.290 dB | 88.210 dB | 101.592 dB | any | Pass |
| 43 | Input noise density at 1 kHz | any | 485.653 nV/rtHz | 552.119 nV/rtHz | 630.161 nV/rtHz | 1000 nV/rtHz | Pass |
| 44 | Input noise density at 100 kHz | any | 134.838 nV/rtHz | 136.281 nV/rtHz | 140.091 nV/rtHz | 250 nV/rtHz | Pass |
| 45 | Differential output noise, 10 Hz - 10 MHz | any | 452.505 uV | 460.316 uV | 473.616 uV | 1000 uV | Pass |
| 46 | Ring current, off | any | 0.468 nA | 0.689 nA | 2.864 nA | 1000 nA | Pass |
| 47 | VDD current, off | any | 0.003 nA | 0.003 nA | 0.003 nA | 100 nA | Pass |
| 48 | Pad leakage, off | -100 nA | -0.887 nA | 0.095 nA | 7.727 nA | 100 nA | Pass |
| 49 | Differential output, off | -1 mV | -0.003 mV | 0.000 mV | 0.002 mV | 1 mV | Pass |
| 50 | Output common mode - vcm, off | -1 mV | -0.000 mV | 0.000 mV | 0.002 mV | 1 mV | Pass |
| 51 | Ring current, off (PROPOSED 1 uA x 5.0/3.3) | any | 0.820 nA | 1.142 nA | 3.804 nA | 1515 nA | Pass |
| 52 | VDD current, off | any | 0.003 nA | 0.003 nA | 0.003 nA | 100 nA | Pass |
| 53 | Pad leakage, off | -100 nA | -1.109 nA | 0.152 nA | 10.175 nA | 100 nA | Pass |
| 54 | Differential output, off | -1 mV | -0.002 mV | 0.000 mV | 0.001 mV | 1 mV | Pass |
| 55 | Output common mode - vcm, off | -1 mV | -0.000 mV | 0.000 mV | 0.002 mV | 1 mV | Pass |
| 61 | Input offset, mismatch | -20 mV | -13.014 mV | 0.120 mV | 14.394 mV | 20 mV | Pass |
| 62 | Gain, mismatch | 1.93 | 1.99814 | 1.99939 | 2.00122 | 2.07 | Pass |
| 63 | Output CM error, mismatch | -60 mV | -25.739 mV | -3.555 mV | 16.437 mV | 60 mV | Pass |
| 64 | Pad current under fault (report: first criterion 3) | any | -1.083 mA | 0.005 mA | 4.895 mA | any | Pass |
| 65 | Ring current under fault | any | -4.895 mA | -0.004 mA | 0.105 mA | any | Pass |
| 66 | DVDD under fault | any | 0.000 V | 3.300 V | 5.500 V | any | Pass |
| 67 | Higher output under fault | any | 0.000 V | 1.051 V | 4.695 V | any | Pass |
| 68 | Lower output under fault | any | 0.000 V | 0.141 V | 0.344 V | any | Pass |
| 69 | Gain, ideal 5 uA, 3.0 / 3.3 V | any | 1.99895 | 1.99937 | 1.99959 | any | Pass |
| 70 | Bandwidth, ideal 5 uA, 3.0 / 3.3 V | any | 1.910 MHz | 2.342 MHz | 2.903 MHz | any | Pass |
| 71 | Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | any | 0.536 V | 1.100 V | 1.566 V | any | Pass |
| 72 | Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | any | 88.308 ° | 89.006 ° | 89.533 ° | any | Pass |
| 73 | Ring current, ideal 5 uA, 3.0 / 3.3 V | any | 94.489 uA | 96.111 uA | 97.440 uA | any | Pass |
| 74 | Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 75 | Gain, slot reference, 3.0 / 3.3 V | any | 1.99901 | 1.99934 | 1.99969 | any | Pass |
| 76 | Bandwidth, slot reference, 3.0 / 3.3 V | any | 1.862 MHz | 2.342 MHz | 3.029 MHz | any | Pass |
| 77 | Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | any | 0.549 V | 1.073 V | 1.655 V | any | Pass |
| 78 | Phase margin (equivalent), slot reference, 3.0 / 3.3 V | any | 88.522 ° | 89.036 ° | 89.395 ° | any | Pass |
| 79 | Ring current, slot reference, 3.0 / 3.3 V | any | 73.526 uA | 95.995 uA | 129.860 uA | any | Pass |
| 80 | Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | any | 3.880 uA | 5.000 uA | 6.700 uA | any | Pass |
| 81 | Gain, ideal 5 uA, 5.0 / 5.5 V | any | 1.99781 | 1.999025 | 1.99948 | any | Pass |
| 82 | Bandwidth, ideal 5 uA, 5.0 / 5.5 V | any | 1.919 MHz | 2.360 MHz | 2.934 MHz | any | Pass |
| 83 | Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | any | 0.903 V | 1.256 V | 1.530 V | any | Pass |
| 84 | Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | any | 88.249 ° | 88.946 ° | 89.461 ° | any | Pass |
| 85 | Ring current, ideal 5 uA, 5.0 / 5.5 V | any | 99.546 uA | 102.406 uA | 106.652 uA | any | Pass |
| 86 | Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 87 | Gain, slot reference, 5.0 / 5.5 V | any | 1.99792 | 1.998945 | 1.99937 | any | Pass |
| 88 | Bandwidth, slot reference, 5.0 / 5.5 V | any | 1.873 MHz | 2.360 MHz | 3.054 MHz | any | Pass |
| 89 | Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | any | 0.680 V | 1.257 V | 1.621 V | any | Pass |
| 90 | Phase margin (equivalent), slot reference, 5.0 / 5.5 V | any | 88.451 ° | 88.962 ° | 89.338 ° | any | Pass |
| 91 | Ring current, slot reference, 5.0 / 5.5 V | any | 79.040 uA | 102.343 uA | 137.745 uA | any | Pass |
| 92 | Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | any | 3.880 uA | 5.000 uA | 6.700 uA | any | Pass |

<!-- CACE TABLE END -->

## Deck table, earlier 155 µm extracted pad, transient and enable

<!-- CACE TABLE macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexlincap/summary.md -->
*Generated from `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexlincap/summary.md` (CACE "netlist source": schematic): 9 pass, 0 fail, 83 skipped (not reprinted).*

| # | Parameter | Min limit | Min | Typ | Max | Max limit | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 39 | Rise time 10-90 % | any | 85.794 ns | 140.041 ns | 202.950 ns | any | Pass |
| 40 | Settling time to 1 % | any | 184.315 ns | 297.959 ns | 429.163 ns | 1000 ns | Pass |
| 41 | Overshoot | any | 0.000 % | 0.000 % | 0.000 % | 5 % | Pass |
| 42 | Largest output CM deviation during the step | any | 13.817 mV | 26.373 mV | 45.162 mV | 50 mV | Pass |
| 56 | Enable time | any | 1.060 us | 1.340 us | 1.597 us | 3 us | Pass |
| 57 | Output CM glitch, high | any | 0.178 V | 0.302 V | 0.516 V | any | Pass |
| 58 | Output CM glitch, low | any | -0.119 V | -0.050 V | -0.044 V | any | Pass |
| 59 | Differential output at the end (ideal 0.5 V) | any | 0.500 V | 0.500 V | 0.501 V | any | Pass |
| 60 | Ring current, enabled | any | 94.450 uA | 98.962 uA | 106.730 uA | any | Pass |

<!-- CACE TABLE END -->
