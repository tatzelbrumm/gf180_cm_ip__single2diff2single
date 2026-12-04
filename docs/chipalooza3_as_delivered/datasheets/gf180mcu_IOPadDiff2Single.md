<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# gf180mcu_IOPadDiff2Single: output pad (differential to single-ended, gain ½)

> **Scope.** The output pad as delivered is split (option (c), owner 2026-12-03 ~14:10 UTC): the **pad part**
> `gf180mcu_IOPadDiff2Single` (75 × 350 µm, at `s16_an[1]`: the gutted pad cell's output transistors, Miller
> capacitors, class-AB stage, clamps, pass switch XPS `pfet_06v0` 40 µm / 0.7 µm, 5 fingers) and **`d2s_slot`**
> (155 × 135 µm, inside `slot_16`: matched-pair front end, folded cascode, bias tree, `en_delay`). Seven nets at the
> core edge: `en_hvd vfb vabp a vcn2 b vabn` (`docs/migration/l2-output-pad/PARTITION_75UM.md`,
> `FLOORPLAN_SPLIT.md`). No silicon exists. The full deck ran on the schematic; a **representative subset (owner 4 Dec)** of 62 cases ran on the
> schematic and on the extracted layout (rcx), with the real Miller capacitors; the full grid was not run on rcx.

## Function

pad = vcm + (vinp − vinn) / 2, with vref = vcm from the replica bias; drives 1 kΩ ∥ 100 pF (characterized 10 to
300 pF). When disabled (`en_hvd` low or undriven: a weak pull-down in the pad part reads an undriven line as
"disabled"), the clamps tie the output gates to the rails and XPS opens, so the pad is high-impedance whether the
slot is powered or not.

## Core-edge nets

| Net | Direction (from the slot) | Function | Level at 3.0 / 3.3 / 5.0 / 5.5 V (typical, default mode) |
|---|---|---|---|
| `en_hvd` | out | delayed enable on the ring level | 2.99 / 3.29 / 4.98 / 5.47 V enabled, 0 V disabled |
| `vfb` | in | the pad, behind the CDM block: feedback input | 1.20 / 1.20 / 1.23 / 1.24 V |
| `vabp` | out | bias of the replica half and class-AB PMOS | 0.91 / 1.21 / 2.91 / 3.40 V |
| `a` | out | dominant-pole node to the PMOS output gates through XPS | 1.84 / 2.14 / 3.84 / 4.34 V |
| `vcn2` | out | class-AB cascode gate | 2.99 / 3.27 / 3.72 / 3.73 V |
| `b` | out | NMOS output gates | 0.72 / 0.73 / 0.73 / 0.74 V |
| `vabn` | out | bias of the replica half, NMOS side | 1.92 / 1.92 / 1.93 / 1.94 V |

Source: `docs/migration/g2-slot/INTERFACE.md` §2, `docs/migration/g2-slot/results/split_d2s/d2s_edge_levels.txt`.

## What was checked, and on which view

| Item | View | Result | Source |
|---|---|---|---|
| Full deck on `d2s_sys` (pad part + `d2s_slot`), joint corners | schematic | 98 pass, 1 fail (mismatch offset), 15 skipped | `results/design_d2ssys/summary.md`, `docs/migration/g1-test-decks/D2S_SYS_DECK.md` |
| Representative subset: AC, load stability 10 pF to 1 nF, transient, THD, enable, DC, noise, drive, power-down (62 cases, `cace/SUBSET.md`) | delivered split circuit, real Miller capacitors, schematic and rcx | 491 of 492 values within limits; the exception is the 300 pF peaking (4.041 dB, owner-accepted). Rcx: slew ≥ 1.395 V/µs, settling ≤ 0.877 µs, THD ≤ −56.2 dB, enable ≤ 1.656 µs; closest passes Zout 1 kHz 9.705 Ω (limit 10), output low at 5 V 1.353 V (limit 1.364) | `macros/gf180mcu_IOPadDiff2Single/verification/cace/results/SUBSET_RESULTS.md` |
| Slew rate, settling, overshoot, THD (earlier) | schematic, unsplit pad, linear Miller capacitors | pass | `results/linc_p2l/summary.md` |
| Enable / disable transients of the split circuit | schematic, linear Miller capacitors, bench outside the deck | enable 1.02 to 1.35 µs, pad − vref −203.5 / +1.6 mV | `macros/gf180mcu_IOPadDiff2Single/verification/sim/results/enable_split.md` |
| Slot unpowered, ring up, pad driven | schematic, typical, 27 °C | 0.00 µA pad current, no back-powering | `.../sim/results/split_gabs.md` §3 |
| Mismatch, 120 runs (unsplit) | schematic | σ 8.2 mV, −21.1 / +24.2 mV | `.../sim/results/mc.csv`, `docs/migration/g2-output-pad/SUMMARY.md` |
| Disabled, pad pulled past a rail through 1 kΩ, 5.5 V ring | extracted **earlier 155 µm** pad, typical | 6.07 / 6.15 V across the pad library's output devices (above the 6.0 V gate-node rating) | `docs/migration/l2-output-pad/SUMMARY.md`, `results/sim_stress_tt.txt` |
| DRC, LVS of pad part and `d2s_slot` | layout | pad part: DRC only DCF.1a / PL.8 of the pad cell, LVS match; `d2s_slot`: DRC fill / density only, LVS match; view LVS of the packaged pad: match; netgen reports `d_sab` / `s_sab` exchanged on 5 `_dss` transistors, a netgen pairing artifact (orientation check: all 20 `_dss` devices correct; layout unchanged). Earlier records said "no property errors"; corrected 4 Dec (`handoff/gf180_cm_slot16/README.md`) | `docs/migration/coordinator/STATUS.md` 4 Dec 12:00 |

First extracted result of the delivered pad (gap closure, representative subset; `docs/migration/coordinator/LIMIT_CHANGES.md`, 2026-12-04 16:15): peaking at 300 pF with no resistive load 4.041 dB against 4 dB at ss MOS / ff resistor / 125 °C / 3.0 V (phase margin 36.6°); schematic 3.763 dB; with 1 kΩ 1.24 dB. Owner: known deviation for now. Source: `macros/gf180mcu_IOPadDiff2Single/verification/cace/results/rcx_sub_ac/LOAD_TABLE.md`.

The mismatch offset failure is a known deviation (owner 2026-12-03 ~11:45 UTC: "tolerate the offset" covers the
output pad; `docs/migration/coordinator/LIMIT_CHANGES.md`). The vref (= vcm) window over which INL ≤ 10 mV holds
is 0.6 to 1.1 V at 3.0 V and 0.7 to 3.5 V at 5.5 V (unsplit schematic, `.../sim/results/vref.csv`; proposal pending).

## Deck table, split circuit (schematic)

<!-- CACE TABLE macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/summary.md -->
*Generated from `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/summary.md` (CACE "netlist source": schematic): 98 pass, 1 fail, 15 skipped (not reprinted).*

| # | Parameter | Min limit | Min | Typ | Max | Max limit | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Gain | 0.49 | 0.495253 | 0.499953 | 0.499978 | 0.51 | Pass |
| 2 | Output offset (systematic) | -5 mV | 0.018 mV | 0.040 mV | 1.378 mV | 5 mV | Pass |
| 3 | Integral nonlinearity | any | 0.147 mV | 0.370 mV | 2.584 mV | 10 mV | Pass |
| 4 | Ring current | any | 295.024 uA | 303.723 uA | 314.634 uA | 400 uA | Pass |
| 5 | Pad 3.3 V supply current | any | 0.013 nA | 0.015 nA | 3.996 nA | 100 nA | Pass |
| 6 | Quiescent current, PMOS output device | 150 uA | 197.592 uA | 203.817 uA | 213.607 uA | 300 uA | Pass |
| 7 | Quiescent current, NMOS output device | 150 uA | 197.240 uA | 203.686 uA | 213.566 uA | 300 uA | Pass |
| 8 | Class-AB floor | 30 uA | 83.528 uA | 90.069 uA | 100.637 uA | any | Pass |
| 9 | Gain | 0.49 | 0.495171 | 0.499952 | 0.499978 | 0.51 | Pass |
| 10 | Output offset (systematic) | -5 mV | 0.019 mV | 0.041 mV | 1.345 mV | 5 mV | Pass |
| 11 | Integral nonlinearity (report at 3.0 V, as IHP) | any | 0.252 mV | 0.843 mV | 7.474 mV | any | Pass |
| 12 | Ring current (report at 3.0 V, as IHP) | any | 286.815 uA | 294.445 uA | 304.546 uA | 400 uA | Pass |
| 13 | Pad 3.3 V supply current | any | 0.013 nA | 0.015 nA | 3.996 nA | 100 nA | Pass |
| 14 | Quiescent current, PMOS output device | 150 uA | 191.509 uA | 197.427 uA | 205.700 uA | 300 uA | Pass |
| 15 | Quiescent current, NMOS output device | 150 uA | 191.486 uA | 197.060 uA | 205.659 uA | 300 uA | Pass |
| 16 | Class-AB floor | 30 uA | 75.376 uA | 85.743 uA | 95.269 uA | any | Pass |
| 17 | Gain | 0.49 | 0.49511 | 0.4999555 | 0.49998 | 0.51 | Pass |
| 18 | Output offset (systematic) | -5 mV | 0.019 mV | 0.045 mV | 1.820 mV | 5 mV | Pass |
| 19 | Integral nonlinearity (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | any | 0.109 mV | 0.174 mV | 2.412 mV | 10 mV | Pass |
| 20 | Ring current (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | any | 321.229 uA | 339.879 uA | 363.489 uA | 606 uA | Pass |
| 21 | Pad 3.3 V supply current | any | 0.013 nA | 0.015 nA | 3.996 nA | 100 nA | Pass |
| 22 | Quiescent current, PMOS output device | 150 uA | 216.341 uA | 232.622 uA | 250.272 uA | 300 uA | Pass |
| 23 | Quiescent current, NMOS output device | 150 uA | 215.935 uA | 232.581 uA | 250.631 uA | 300 uA | Pass |
| 24 | Class-AB floor | 30 uA | 97.287 uA | 108.539 uA | 121.403 uA | any | Pass |
| 25 | Gain vs iref | 0.49 | 0.499878 | 0.499958 | 0.499974 | 0.51 | Pass |
| 26 | IqP vs iref | 120 uA | 139.930 uA | 220.731 uA | 313.734 uA | 350 uA | Pass |
| 27 | IqN vs iref | 120 uA | 139.912 uA | 220.718 uA | 313.710 uA | 350 uA | Pass |
| 28 | Ring current vs iref | any | 212.697 uA | 323.075 uA | 446.685 uA | any | Pass |
| 29 | Gain vs vref (report) | any | 0.295571 | 0.496634 | 0.708422 | any | Pass |
| 30 | Offset vs vref | any | -2.751 mV | 0.011 mV | 0.766 mV | any | Pass |
| 31 | INL vs vref (report) | any | 0.045 mV | 4.669 mV | 1044.150 mV | any | Pass |
| 32 | IqP vs vref | any | 228.766 uA | 396.856 uA | 643.647 uA | any | Pass |
| 33 | Closed-loop gain at 1 kHz | -6.2 dB | -6.108 dB | -6.021 dB | -6.021 dB | -5.85 dB | Pass |
| 34 | Closed-loop -3 dB bandwidth | 1 MHz | 1.493 MHz | 1.898 MHz | 2.517 MHz | any | Pass |
| 35 | Closed-loop peaking above the 1 kHz value | any | -0.000 dB | 0.000 dB | 0.000 dB | 1 dB | Pass |
| 36 | Phase margin (equivalent), 1 kOhm and 100 pF | 60 ° | 70.374 ° | 75.960 ° | 80.694 ° | any | Pass |
| 37 | PSRR DVDD at 1 kHz (-20 log/pad / DVDD/) | 60 dB | 65.495 dB | 70.406 dB | 72.343 dB | any | Pass |
| 38 | PSRR DVDD at 100 kHz | 25 dB | 28.685 dB | 30.545 dB | 32.374 dB | any | Pass |
| 39 | CMRR at 1 kHz (Acl - Acm) | 70 dB | 87.586 dB | 113.941 dB | 123.182 dB | any | Pass |
| 40 | Output impedance at 1 kHz, closed loop, load included | any | 0.107 Ω | 0.183 Ω | 9.514 Ω | 10 Ω | Pass |
| 41 | Output impedance at 1 MHz | any | 86.298 Ω | 137.919 Ω | 210.744 Ω | 300 Ω | Pass |
| 42 | Bandwidth, 10 ... 300 pF | 1 MHz | 1.483 MHz | 2.047 MHz | 2.869 MHz | any | Pass |
| 43 | Peaking, 10 ... 300 pF | any | -0.000 dB | 0.000 dB | 3.039 dB | 4 dB | Pass |
| 44 | Phase margin (equivalent), 10 ... 300 pF (stated) | any | 41.269 ° | 73.648 ° | 87.127 ° | any | Pass |
| 45 | Bandwidth, 1 nF (report) | any | 1.352 MHz | 1.485 MHz | 1.632 MHz | any | Pass |
| 46 | Peaking, 1 nF (report) | any | 3.665 dB | 4.879 dB | 6.766 dB | any | Pass |
| 47 | Phase margin (equivalent), 1 nF (stated) | any | 26.465 ° | 33.153 ° | 38.270 ° | any | Pass |
| 55 | Output noise density at 1 kHz | any | 513.266 nV/rtHz | 591.118 nV/rtHz | 672.368 nV/rtHz | 1000 nV/rtHz | Pass |
| 56 | Output noise density at 100 kHz | any | 144.549 nV/rtHz | 145.853 nV/rtHz | 149.893 nV/rtHz | 200 nV/rtHz | Pass |
| 57 | Output noise, 10 Hz - 10 MHz | any | 227.332 uV | 230.033 uV | 234.278 uV | 300 uV | Pass |
| 58 | Output high, vd = +vdbig, 1 kOhm to vterm | 3.0 V | 3.234 V | 3.258 V | 3.275 V | any | Pass |
| 59 | Output low, vd = -vdbig, 1 kOhm to vterm | any | 0.655 V | 0.727 V | 0.783 V | 0.9 V | Pass |
| 60 | Short-circuit current, sourcing | 20 mA | 24.955 mA | 38.381 mA | 58.580 mA | any | Pass |
| 61 | Short-circuit current, sinking | 20 mA | 27.699 mA | 41.739 mA | 60.680 mA | any | Pass |
| 62 | Output high, vd = +vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | 4.545 V | 4.933 V | 4.956 V | 4.972 V | any | Pass |
| 63 | Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | any | 1.277 V | 1.322 V | 1.350 V | 1.364 V | Pass |
| 64 | Short-circuit current, sourcing | 20 mA | 60.745 mA | 88.576 mA | 125.655 mA | any | Pass |
| 65 | Short-circuit current, sinking | 20 mA | 57.921 mA | 83.507 mA | 116.429 mA | any | Pass |
| 66 | Ring current, off | any | 0.456 nA | 0.700 nA | 4.514 nA | 1000 nA | Pass |
| 67 | VDD current, off | any | 0.021 nA | 0.229 nA | 4.002 nA | 100 nA | Pass |
| 68 | Pad leakage, off | -100 nA | -1.076 nA | 0.104 nA | 12.464 nA | 100 nA | Pass |
| 69 | Ring current, off (PROPOSED 1 uA x 5.0/3.3) | any | 0.795 nA | 1.153 nA | 6.698 nA | 1515 nA | Pass |
| 70 | VDD current, off | any | 0.021 nA | 0.229 nA | 4.002 nA | 100 nA | Pass |
| 71 | Pad leakage, off | -100 nA | -1.334 nA | 0.167 nA | 19.465 nA | 100 nA | Pass |
| 80 | Output offset, mismatch | -20 mV | -24.222 mV | 3.245 mV | 21.148 mV | 20 mV | **Fail** |
| 81 | Gain, mismatch | 0.49 | 0.499271 | 0.4999755 | 0.500311 | 0.51 | Pass |
| 82 | IqP, mismatch | 100 uA | 175.215 uA | 208.127 uA | 233.354 uA | 400 uA | Pass |
| 83 | Pad current under fault (report: first criterion 3) | any | -138.289 mA | 1.277 mA | 120.078 mA | any | Pass |
| 84 | Ring current under fault | any | -4.904 mA | -0.004 mA | 137.475 mA | any | Pass |
| 85 | DVDD under fault | any | 0.000 V | 3.300 V | 5.500 V | any | Pass |
| 86 | VDD current under fault | any | -0.000 mA | 0.000 mA | 0.000 mA | any | Pass |
| 87 | Gain, ideal 5 uA, 3.0 / 3.3 V | any | 0.495171 | 0.499953 | 0.499978 | any | Pass |
| 88 | Bandwidth, ideal 5 uA, 3.0 / 3.3 V | any | 1.497 MHz | 1.889 MHz | 2.478 MHz | any | Pass |
| 89 | Usable output swing (within 10 mV of the line), ideal 5 uA, 3.0 / 3.3 V | any | 1.058 V | 1.819 V | 2.319 V | any | Pass |
| 90 | Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | any | 70.374 ° | 75.636 ° | 80.060 ° | any | Pass |
| 91 | Ring current, ideal 5 uA, 3.0 / 3.3 V | any | 286.815 uA | 298.238 uA | 314.634 uA | any | Pass |
| 92 | Output-stage quiescent current, ideal 5 uA, 3.0 / 3.3 V | any | 191.509 uA | 200.600 uA | 213.607 uA | any | Pass |
| 93 | Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 94 | Gain, slot reference, 3.0 / 3.3 V | any | 0.494584 | 0.4999495 | 0.499981 | any | Pass |
| 95 | Bandwidth, slot reference, 3.0 / 3.3 V | any | 1.417 MHz | 1.905 MHz | 2.613 MHz | any | Pass |
| 96 | Usable output swing (within 10 mV of the line), slot reference, 3.0 / 3.3 V | any | 1.083 V | 1.953 V | 2.346 V | any | Pass |
| 97 | Phase margin (equivalent), slot reference, 3.0 / 3.3 V | any | 71.402 ° | 75.655 ° | 78.975 ° | any | Pass |
| 98 | Ring current, slot reference, 3.0 / 3.3 V | any | 213.685 uA | 301.059 uA | 435.479 uA | any | Pass |
| 99 | Output-stage quiescent current, slot reference, 3.0 / 3.3 V | any | 139.248 uA | 203.168 uA | 302.173 uA | any | Pass |
| 100 | Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | any | 3.880 uA | 5.000 uA | 6.700 uA | any | Pass |
| 101 | Gain, ideal 5 uA, 5.0 / 5.5 V | any | 0.495109 | 0.4999555 | 0.49998 | any | Pass |
| 102 | Bandwidth, ideal 5 uA, 5.0 / 5.5 V | any | 1.503 MHz | 1.910 MHz | 2.522 MHz | any | Pass |
| 103 | Usable output swing (within 10 mV of the line), ideal 5 uA, 5.0 / 5.5 V | any | 1.849 V | 2.186 V | 2.469 V | any | Pass |
| 104 | Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | any | 71.178 ° | 76.440 ° | 80.694 ° | any | Pass |
| 105 | Ring current, ideal 5 uA, 5.0 / 5.5 V | any | 321.229 uA | 339.879 uA | 363.489 uA | any | Pass |
| 106 | Output-stage quiescent current, ideal 5 uA, 5.0 / 5.5 V | any | 216.341 uA | 232.622 uA | 250.272 uA | any | Pass |
| 107 | Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 108 | Gain, slot reference, 5.0 / 5.5 V | any | 0.494686 | 0.4999535 | 0.499981 | any | Pass |
| 109 | Bandwidth, slot reference, 5.0 / 5.5 V | any | 1.434 MHz | 1.931 MHz | 2.653 MHz | any | Pass |
| 110 | Usable output swing (within 10 mV of the line), slot reference, 5.0 / 5.5 V | any | 2.070 V | 2.167 V | 2.516 V | any | Pass |
| 111 | Phase margin (equivalent), slot reference, 5.0 / 5.5 V | any | 72.345 ° | 76.481 ° | 79.637 ° | any | Pass |
| 112 | Ring current, slot reference, 5.0 / 5.5 V | any | 252.850 uA | 342.632 uA | 482.633 uA | any | Pass |
| 113 | Output-stage quiescent current, slot reference, 5.0 / 5.5 V | any | 168.788 uA | 235.653 uA | 342.947 uA | any | Pass |
| 114 | Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | any | 3.880 uA | 5.000 uA | 6.700 uA | any | Pass |

<!-- CACE TABLE END -->

## Deck table, unsplit circuit with linear Miller capacitors (transient, THD)

<!-- CACE TABLE macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/linc_p2l/summary.md -->
*Generated from `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/linc_p2l/summary.md` (CACE "netlist source": schematic): 7 pass, 0 fail, 107 skipped (not reprinted).*

| # | Parameter | Min limit | Min | Typ | Max | Max limit | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 48 | Slew rate rising, 10-90 % | 1 V/us | 1.726 V/us | 2.282 V/us | 2.878 V/us | any | Pass |
| 49 | Slew rate falling, 90-10 % | 1 V/us | 1.752 V/us | 2.263 V/us | 3.017 V/us | any | Pass |
| 50 | Overshoot | any | -0.000 % | 0.000 % | 9.869 % | 15 % | Pass |
| 51 | Settling to 1 %, rising | any | 0.326 us | 0.458 us | 0.775 us | 1 us | Pass |
| 52 | Settling to 1 %, falling | any | 0.268 us | 0.406 us | 0.476 us | 1 us | Pass |
| 53 | THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | any | -77.782 dB | -72.997 dB | -69.382 dB | -35 dB | Pass |
| 54 | Fundamental at the pad | any | 0.250 V | 0.500 V | 0.750 V | any | Pass |

<!-- CACE TABLE END -->
