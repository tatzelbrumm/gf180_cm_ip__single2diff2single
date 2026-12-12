<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Slot 16: single-ended to differential and back, analog pad pair with replica bias — data sheet

**GlobalFoundries GF180MCU (PDK variant gf180mcuD) · Chipalooza #3, slot 16 · delivered 2026-12-04 · preliminary**

> **No silicon exists.** Every number below is a simulation (ngspice-47, gf180mcuD models `sm141064.ngspice`) or a
> layout check. Each row names its view (schematic or extracted layout), its conditions and its source file (key in
> the column "Src", resolved in the section "Sources"). Deviations from the specification and checks that were
> not run are listed in "Limitations" and are not softened anywhere else.
>
> **Not done:** no silicon; no chip-level LVS of slot 16's pads in the harness flow (harness run 12 with the delivered
> package ran to the final GDS and extraction; its top-level LVS cannot compare custom pads). Both delivered pads and the delivered slot were simulated on their extracted layout for a
> representative subset of cases only (owner 4 Dec); the full corner grid was not run.

## Features

- Input pad `s16_an[0]`: single-ended to differential, gain 2: outp − outn = 2 (pad − vref), output common mode vcm.
- Output pad `s16_an[1]`: differential to single-ended, gain ½: pad = vcm + (vinp − vinn) / 2; drives 1 kΩ ∥ 100 pF.
- Both pads are standard 75 × 350 µm cells (gutted `gf180_cm_io__asig_in` / `_out`, protection structures removed);
  the amplifier blocks they need sit in the slot (`s2d_slot`, `d2s_slot`).
- Bias from an on-chip Oguey-Aebischer current reference (primary) or a bandgap (fallback), selected by a digital
  input. A replica bias derives vcm and vref from copies of the pads' own devices.
- Pad ring 3.0 to 5.5 V; slot logic at 3.3 V. All analog devices are 6 V devices (`*_06v0`).
- Modes by digital inputs: loop direct or crossed, monitor and feed through the analog buses, external vcm / vref.

## Description

In the default mode the two pads form a loop through the slot's switch matrix: the output pad repeats the input
pad, shifted by vcm − vref. The input pad part holds the pad cell, the CDM block and the four PMOS input-pair units;
its folded-cascode sinks, loads, common-mode feedback and enable are `s2d_slot` in the slot. The output pad part
holds the pad cell's output transistors, the Miller capacitors, the class-AB stage, clamps and a pass switch; its
front end, folded cascode and bias tree are `d2s_slot` in the slot. A bias distribution sends one 5 µA copy of the
selected reference to each amplifier and to the replica bias.

Design principle: the references are not trimmed to an absolute value. Their variation over process, temperature
and supply follows that of the pad circuits they bias (same devices, same 1 kΩ/sq resistor `ppolyf_u_1k_6p0`),
so that gain, bandwidth and swing hold. Corners are applied jointly to reference and pads.

![Block diagram of slot 16 as delivered](pix/slot16_block_diagram.svg)

*Block diagram, drawn by `pix/make_block_diagram.py` from `docs/migration/g2-slot/INTERFACE.md` and
`macros/slot_16/netlist/source/slot_16.spice`.*

## Pins

| Pin | Type | Function |
|---|---|---|
| `s16_an[0]` | analog input, pad | input pad `gf180mcu_IOPadSingle2Diff` |
| `s16_an[1]` | analog output, pad | output pad `gf180mcu_IOPadDiff2Single` |
| `enable` | digital input, 3.3 V | slot on / off |
| `dig_in[3]`, `dig_in[4]` | digital inputs | key: mode bits act only with `dig_in[3]` = 1 and `dig_in[4]` = 0 |
| `dig_in[0]`, `[1]`, `[2]`, `[5]` | digital inputs | modes swap, mon, feed, ext |
| `dig_in[6]` | digital input | reference select: 0 Oguey-Aebischer, 1 bandgap (with the key) |
| `dig_in[7..23]`, `clk`, `reset`, `vbias`, `ibias0/1` | — | not used, open |
| `dig_out[11:0]` | digital outputs | not used, held low (`nfet_06v0` pull-downs) |
| `analog_bus0`, `analog_bus1` | analog, 50 kΩ in series | mon: input pad outp / outn out; feed: output pad inputs in |
| `analog_bus2`, `analog_bus3` | analog, 50 kΩ in series | vcm / vref out (high-impedance meter); ext: vcm / vref in |
| `vdd_5v0`, `vss_5v0` | supply | all analog of the slot; the pad ring behind the slot's power gate |
| `vdd_3v3`, `vss_3v3` | supply | mode logic, level-shifter inputs, `dig_out` pull-down gates; `vss_3v3` = `vss_5v0` |
| pad ring `DVDD` / `DVSS` (chip `vdd5v0` / `vss5v0`) | supply | both pads; not switched |
| pad `VDD` / `VSS` (chip `vddd` / `vss3v3`) | supply | pads' 3.3 V side |
| 14 pad-interface labels `s16_an_0_*`, `s16_an_1_*` | analog, internal | slot to pad parts: `outn outp vref vbp vcm x y` (input), `en_hvd vfb vabp a vcn2 b vabn` (output); Metal2 at slot x 0.12 µm |

Src: [P1], [P2], [P3]. The slot LVS has 41 ports [V1].

## Absolute maximum ratings

From the foundry documents of the GF180MCU PDK (`google/gf180mcu-pdk` at commit `de3240d`, folder `docs/`): the
Design Manual ("DM", `physical_verification/design_manual/`) and the Electrical Parameters Specification ("EPS",
`analog/spice/elec_specs/`, revision 10 by its revision table `9_Appendix.csv`). This repository adds no rating.

| Parameter | Value | Source |
|---|---|---|
| DC voltage between gate and any other node, 6 V (thick-oxide) devices | 6.0 V (6.5 V for the 5 V process option) | DM 14.1.4.2 |
| same, 3.3 V (thin-oxide) devices (standard cells and latches of the slot logic) | 3.63 V | DM 14.1.4.2 |
| Supply overshoot over the nominal 5 V / 6 V | 10 %; drain and gate voltages not more than 10 % above the maximum operating voltage | DM 14.1.2 |
| Junction breakdown, 6 V NMOS N+/P− ; 6 V PMOS P+/N− | ≥ 8.5 V ; ≤ −8.5 V (typical 11 / −10.5 V) | EPS 5.5 |
| Punch-through BVDSS, 6 V NMOS W/L 10/0.7 ; PMOS 10/0.55 | ≥ 8.5 V ; ≤ −8.5 V | EPS 2.0, item 5 |
| Oxide breakdown, 6 V gate | 12 V minimum (typical 16 V) | EPS 5.4 |
| Temperature, design range | −40 to 125 °C | DM 14.1.1 |
| Burn-in | 150 °C junction, 1.1 × VDD | DM 14.1.3 |

The ngspice models contain junction breakdown only (11 V); a simulation does not flag oxide over-voltage. Every
device voltage was therefore checked separately (section "Verification", first criteria) [S6]. No ESD or latch-up
rating of the pads is stated. The pads keep the pad library's CDM block and output devices; an ESD simulation of the
delivered pads (representative subset, models without snapback) is in section "Verification" [E1].

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---:|---:|---:|---|---|
| Pad ring `DVDD` (= slot `vdd_5v0`) | 3.0 | 5.0 | 5.5 | V | design range, `docs/launch/COMMON_RULES.md` §2 |
| Slot `vdd_3v3`, pad `VDD` | 3.0 | 3.3 | 3.6 | V | assumption of the slot design [P1] §1 |
| Temperature (simulated) | −40 | 27 | 125 | °C | |
| Input pad: pad voltage, linear (u = pad − vref) | vref − 0.35 | | vref + 0.35 | V | known limit, owner 2026-12-03 [L1] |
| Input pad: vref from the slot, 3.0 to 5.5 V | 0.469 | 0.59 | 0.806 | V | [S3] |
| Output pad: load capacitance (characterized) | 10 | 100 | 300 | pF | [O1] |
| Output pad: load resistance | 1 | | | kΩ | [O1] |
| Pad pins, any state | DVSS − 0.3 | | DVDD + 0.3 | V | inferred from the outside-rail simulations [OL] §3 |

**Power sequencing (hard rule, owner 2026-12-03):** switch on with `enable` = 0, slot `vdd_3v3` (register 0x51 bit 2)
**before** `vdd_5v0` (bit 1), then `enable` = 1; switch off with `enable` = 0 first, then `vdd_5v0` before `vdd_3v3`.
Two separate writes to 0x51 are needed; the harness defines no order between bits written together [OL] §1, §1.1.

## Electrical characteristics

Default conditions unless stated: `DVDD` 3.3 V; `VDD` 3.3 V; 27 °C. "Joint corners": MOS typical, ff, ss, sf, fs ×
resistor typical, ff, ss × −40 / 27 / 125 °C, applied to the circuit and its reference together. Min / max are over
the conditions of the row; typ is the CACE "typ" column (typical corner or median as the deck reports it).
View: **ext** = extracted layout, **sch** = schematic.

### Input pad `gf180mcu_IOPadSingle2Diff` (pad part + `s2d_slot`)

Bench: deck on the extracted pad part and extracted `s2d_slot`, joined with estimated wiring (20 fF per output, 1 fF on
the other nets); vref 1.2 V, vcm 1.2 V, iref ideal 5 µA, 0.5 pF per output, unless stated [I1].

| Parameter | Conditions | Min | Typ | Max | Unit | View | Src |
|---|---|---:|---:|---:|---|---|---|
| Gain (outp − outn) / (pad − vref) | joint corners, 3.0 / 3.3 V | 1.99902 | 1.99934 | 1.99949 | | ext | I1 |
| Gain | joint corners, 5.0 / 5.5 V | 1.99774 | 1.99902 | 1.99943 | | ext | I1 |
| Systematic input offset | joint corners, all supplies | −0.000 | 0.000 | 0.000 | mV | ext | I1 |
| INL over u = ±0.35 V, vcm 1.12 V | joint corners, 3.0 / 3.3 V | 0.141 | 0.285 | **4.313** | mV | sch | I2 |
| INL over u = ±0.35 V, vcm 1.12 V | joint corners, 5.0 / 5.5 V | 0.094 | 0.138 | 0.749 | mV | sch | I2 |
| INL over u = ±0.5 V (old window), vcm 1.2 V | joint corners, 3.0 / 3.3 V | 0.224 | 0.755 | **43.333** | mV | ext | I1 |
| Output common-mode error | joint corners, 3.0 / 3.3 V | −8.957 | −2.284 | 4.708 | mV | ext | I1 |
| Output common-mode error | joint corners, 5.0 / 5.5 V | −4.445 | 1.883 | 10.575 | mV | ext | I1 |
| Input range at vref 0.5 V: low / high end (INL ≤ 2 mV, vcm 1.12 V) | ss / tt / ff, 3 temperatures, 3.0 / 3.3 V | 0.000 / 0.922 | 0.000 / 1.073 | 0.122 / 1.218 | V | sch | I2 |
| Input range at vref 0.758 V: low / high end | same, 5.0 / 5.5 V | 0.092 / 1.156 | 0.216 / 1.330 | 0.383 / 1.453 | V | sch | I2 |
| Supply current, pad part + `s2d_slot` | joint corners, 3.0 / 3.3 V | 94.451 | 96.077 | 97.500 | µA | ext | I1 |
| Supply current, pad part + `s2d_slot` | joint corners, 5.0 / 5.5 V | 99.456 | 102.385 | 106.732 | µA | ext | I1 |
| −3 dB bandwidth | joint corners, 3.0 to 5.5 V | 1.665 | 2.061 | 2.595 | MHz | ext | I1 |
| Phase margin (equivalent), differential / common mode | same | 87.6 / 70.1 | 89.0 / 75.4 | 90.1 / 79.8 | ° | ext | I1 |
| PSRR at 1 kHz, DVDD / DVSS, input-referred | same | 121.3 / 115.7 | 122.4 / 118.5 | | dB | ext | I1 |
| CMRR at 1 kHz (pad and vref together) | same | 113.9 | 114.7 | | dB | ext | I1 |
| Input noise density, 1 kHz / 100 kHz | 5 MOS corners × 3 temperatures | 486 / 135 | 552 / 137 | 629 / 141 | nV/√Hz | ext | I1 |
| Differential output noise, 10 Hz – 10 MHz | same | 432 | 439 | 452 | µV | ext | I1 |
| Settling to 1 %, 0.5 V step | ss / tt / ff, 3 temperatures, 3.0 / 5.5 V | 184 | 298 | 429 | ns | ext¹ | I3 |
| Enable time | same | 1.060 | 1.340 | 1.597 | µs | ext¹ | I3 |
| Ring current, disabled | tt / ff, 27 / 125 °C, 3.0 to 5.5 V | 0.53 | | 4.17 | nA | ext | I1 |
| Pad leakage, disabled | same, pad at 0, ½, 1 × DVDD | −1.12 | | 10.19 | nA | ext | I1 |
| Input offset, mismatch (30 draws) | typical, 27 °C, 3.3 V | **−20.54** | mean −0.81, σ 6.54 | 8.77 | mV | ext | I1, I4 |
| Gain, mismatch (30 draws) | same | 1.99755 | 1.99936 | 2.00129 | | ext | I1 |
| Output CM error, mismatch (30 draws) | same | −26.63 | σ 12.40 | 22.00 | mV | ext | I1, I4 |

¹ Pre-split layout (155 µm pad, linear load capacitors); superseded by the subset below.

**Delivered input pad, representative subset (owner 4 Dec)** [I5]: 41 cases, the same on the schematic and on the
extracted delivered pad part + `s2d_slot` (rcx, R + C), current definitions (INL over u = ±0.35 V, vcm 1.12 V). The
transients use the charge form of the `cap_nmos_06v0` load capacitors (identical small-signal C; with the PDK form no
transient finishes). The full corner grid (5665 cases per view) was not run. Worst case per figure; conditions MOS /
resistor / temperature / DVDD.

| Parameter | Worst case | Schematic | rcx | Limit | Src |
|---|---|---:|---:|---|---|
| INL over u = ±0.35 V, 3.0 / 3.3 V | ss / ss / −40 °C / 3.0 V | **4.31** | **4.38** | ≤ 2 mV | I5 |
| same | ss / ff / −40 °C / 3.0 V | **2.12** | **2.23** | ≤ 2 mV | I5 |
| same, with the slot's own reference current (whole slot extracted) instead of the ideal 5 µA | ss / ss and ss / ff / −40 °C / 3.0 V | | 1.90 / 0.98 | ≤ 2 mV | I6 |
| INL over u = ±0.35 V, 5.0 / 5.5 V | ss / ss / 125 °C / 5.5 V | 0.75 | 0.35 | ≤ 2 mV | I5 |
| Output common-mode error, 10 DC cases, pad part rcx + whole delivered `slot_16` rcx | worst ff / typical / −40 °C / 5.5 V; typical 3.3 V 53.3 | −17 to +15 | **41.5 to 89.0** | ±30 mV | I6 |
| Input range, 3.0 / 3.3 V: low / high end (vref 0.5 V) | ss / typical / 125 °C / 3.0 V | 0.122 / 0.922 | 0.096 / 0.953 | ≤ 0.15 / ≥ 0.85 V | I5 |
| Input range, 5.0 / 5.5 V: low / high end (vref 0.758 V) | ss / typical / 125 °C / 5.5 V | 0.383 / 1.156 | 0.343 / 1.200 | ≤ 0.408 / ≥ 1.108 V | I5 |
| −3 dB bandwidth (minimum) | ss / ss / −40 °C / 3.3 V | 1.91 | 1.67 | ≥ 1 MHz | I5 |
| Phase margin, differential / common mode (minimum) | | 88.3 / 70.9 | 87.5 / 69.4 | ≥ 60 / 55 ° | I5 |
| PSRR DVSS at 1 kHz (rcx with the pad part's grounds kept apart) | ff / ss / −40 °C / 5.5 V | 123.4 | 107.2 | ≥ 60 dB | I5 |
| Input noise density, 1 kHz / 100 kHz | ss / typical / −40 °C | 630 / 138 | 629 / 139 | ≤ 1000 / 250 nV/√Hz | I5 |
| Settling to 1 % | ss / ss / −40 °C / 3.0 V | 384 | 438 | ≤ 1000 ns | I5 |
| Overshoot / output CM deviation in the step | | 0 / 32.5 | 0 / 38.0 | ≤ 5 % / 50 mV | I5 |
| Enable time | ff / ff / 125 °C / 5.5 V | 1.16 | 1.27 | ≤ 3 µs | I5 |
| Pad leakage, disabled | ff / typical / 125 °C / 5.5 V | 10.2 | 10.2 | ±100 nA | I5 |

Rows pass / fail: schematic 233 / 2, rcx 228 / 7 (pad part rcx + `s2d_slot` rcx with estimated wiring between them)
[I5]. The output common-mode error fails on the extraction only. With the whole delivered `slot_16` extracted (its
real `vdd` path, the switch and the pad-to-slot wiring) all 10 DC cases fail, 41.5 to 89.0 mV [I6]; owner-accepted as a known deviation for now, fix planned (section
"Limitations"). Cause: the output
loads' supply drops in the `vdd` routing of `s2d_slot` (about 62 Ω of Metal2 at 55 µA; in the whole slot their sources
sit 5.8 mV below DVDD), and the common-mode loop turns that drop into the error; found by elimination [I5], [I6].

### Output pad `gf180mcu_IOPadDiff2Single` (pad part + `d2s_slot`)

Bench: deck on the schematic of pad part + `d2s_slot` (`d2s_sys`), pass switch XPS 40 µm / 0.7 µm, 5 fingers;
vref = input common mode = load termination 1.12 V; 1 kΩ ∥ 100 pF; iref ideal 5 µA [O1]. Rows marked [O6]: **representative subset (owner 4 Dec)** of the deck on the delivered split circuit with its real
Miller capacitors, schematic and extracted (rcx) on the same 62 cases; the full corner grid was not run on the extracted
layout [O6].

| Parameter | Conditions | Min | Typ | Max | Unit | View | Src |
|---|---|---:|---:|---:|---|---|---|
| Gain pad / (vinp − vinn) | joint corners, 3.0 / 3.3 / 5.0 / 5.5 V | 0.49511 | 0.49995 | 0.49998 | | sch | O1 |
| Systematic output offset | joint corners, 3.3 V / 5.0–5.5 V | 0.018 | 0.040 | 1.820 | mV | sch | O1 |
| INL over vd = ±1 V | joint corners, 3.3 V / 5.0–5.5 V | 0.109 | 0.370 | 2.584 | mV | sch | O1 |
| INL over vd = ±1 V | joint corners, 3.0 V (reported, no limit) | 0.252 | 0.843 | 7.474 | mV | sch | O1 |
| Ring current | joint corners, 3.0 V / 3.3 V / 5.0–5.5 V | 286.8 / 295.0 / 321.2 | 294.4 / 303.7 / 339.9 | 304.5 / 314.6 / 363.5 | µA | sch | O1 |
| Quiescent current, output PMOS / NMOS | joint corners, 3.0 to 5.5 V | 191.5 / 191.5 | 203.8 / 203.7 | 250.3 / 250.6 | µA | sch | O1 |
| Class-AB minimum current | joint corners, 3.0 to 5.5 V | 75.4 | 90.1 | 121.4 | µA | sch | O1 |
| −3 dB bandwidth | joint corners, 3.0 to 5.5 V | 1.493 | 1.898 | 2.517 | MHz | sch | O1 |
| Phase margin (equivalent), 1 kΩ ∥ 100 pF | same | 70.4 | 76.0 | 80.7 | ° | sch | O1 |
| Bandwidth / peaking, 10 to 300 pF, 1 kΩ or open | ss / tt / ff, −40 / 125 °C, 3.0 / 5.5 V | 1.483 / 0.0 | 2.047 / 0.0 | 2.869 / 3.04 | MHz / dB | sch | O1 |
| PSRR DVDD at 1 kHz / 100 kHz | joint corners | 65.5 / 28.7 | 70.4 / 30.5 | | dB | sch | O1 |
| CMRR at 1 kHz | joint corners | 87.6 | 113.9 | | dB | sch | O1 |
| Output impedance at 1 kHz (closed loop) / 1 MHz | joint corners | | 0.18 / 138 | 9.51 / 211 | Ω | sch | O1 |
| Output high / low, 1 kΩ to 1.65 V | 3.3 V, 5 MOS corners, −40 / 125 °C | 3.234 / — | | — / 0.783 | V | sch | O1 |
| Short-circuit current, source / sink | 3.3 V, same | 24.96 / 27.70 | 38.4 / 41.7 | 58.6 / 60.7 | mA | sch | O1 |
| Slew rate, rising / falling | subset: 5 cases, 10 / 100 / 300 pF, 3.0 to 5.5 V | 1.395 / 1.425 | 2.046 / 2.047 | | V/µs | rcx | O6 |
| same | same | 1.543 / 1.58 | 2.255 / 2.256 | | V/µs | sch | O6 |
| Settling to 1 %, rising / falling, 1 V step | same | | 0.405 / 0.4123 | 0.877 / 0.6864 | µs | rcx | O6 |
| Overshoot | same | | | 0.141 | % | rcx | O6 |
| THD, harmonics 2–7, 10 kHz, 1.5 V amplitude | subset: 3 cases, 3.3 / 5.0 V | | −66.49 | −56.2 | dB | rcx | O6 |
| Bandwidth / phase margin, 1 kΩ ∥ 100 pF | subset: typical 3.3 V; ss MOS / ff resistor / 125 °C / 3.0 V | 1.73 / 70.3 | 1.73 / 75.89 | | MHz / ° | rcx | O6 |
| Output impedance at 1 kHz (closest pass) | subset: ff MOS / ss resistor / 125 °C / 5.5 V | | | 9.705 | Ω | rcx | O6 |
| Output low at 5.0 V, 1 kΩ to 2.5 V (closest pass) | subset: ff, 125 °C | | | 1.353 | V | rcx | O6 |
| Output noise density, 1 kHz / 100 kHz | 5 MOS corners × 3 temperatures | 513 / 145 | 591 / 146 | 672 / 150 | nV/√Hz | sch | O1 |
| Output noise, 10 Hz – 10 MHz | same | 227 | 230 | 234 | µV | sch | O1 |
| Enable time | subset: 3 cases, 3.0 to 5.5 V | | 1.334 | 1.656 | µs | rcx | O6 |
| Pad − vref excursion at enable | same | −205.3 | | 1.78 | mV | rcx | O6 |
| Ring / VDD current, disabled | tt / ff, 27 / 125 °C, 3.0 to 5.5 V | | 0.70 / 0.23 | 6.70 / 4.00 | nA | sch | O1 |
| Pad leakage, disabled | same | −1.33 | | 19.47 | nA | sch | O1 |
| Output offset, mismatch (30 draws) | typical, 27 °C, 3.3 V | **−24.22** | 3.25 | **21.15** | mV | sch | O1 |
| Output offset, mismatch (60 runs, unsplit circuit) | same | −21.1 | mean −1.70, σ 8.19 | 15.9 | mV | sch | O4 |
| Gain, mismatch (30 draws) | same | 0.49927 | 0.49998 | 0.50031 | | sch | O1 |


### References, replica bias and slot

"Slot corners": the slot benches' 60 runs, 5 MOS corners with the resistor and MOS-capacitor corner tied to them (ff
and ss to resistor ff and ss, typical / sf / fs to resistor typical) × −40 / 27 / 125 °C × 3.0 / 3.3 / 5.0 / 5.5 V
(`scripts/g2slot/simlib.py`, `RES_FOR`, `joint_corners`). The replica-bias deck (S5) uses the full joint corners.

| Parameter | Conditions | Min | Typ | Max | Unit | View | Src |
|---|---|---:|---:|---:|---|---|---|
| Oguey-Aebischer reference current | slot corners | 4.099 | 4.879 | 6.035 | µA | sch | S1 |
| same, change from 3.0 to 5.5 V | per corner | +0.30 | | +1.09 | % | sch | S1 |
| Bandgap reference current | slot corners | 3.893 | 5.120 | 7.167 | µA | sch | S1 |
| Reference current, Oguey-Aebischer / bandgap | 5 MOS × 3 temperatures, 3.0 and 5.5 V | 4.099 / 3.893 | | 6.037 / 7.167 | µA | ext⁴ | S2 |
| Oguey-Aebischer current, mismatch (60 runs) | typical, 27 °C, 3.3 V | 3.734 | mean 5.003, σ 9.87 % | 5.892 | µA | sch | S4 |
| Bandgap current, mismatch (60 runs) | same | 4.903 | mean 5.113, σ 1.67 % | 5.239 | µA | sch | S4 |
| vcm | slot corners, 3.0 V | 1.0882 | | 1.1071 | V | sch | S3 |
| vcm | slot corners, 3.3 / 5.0 / 5.5 V | 1.0936 | 1.104 | 1.1494 | V | sch | S3 |
| vref | slot corners, 3.0 to 5.5 V | 0.4689 | 0.5915 | 0.8056 | V | sch | S3 |
| vref at −40 / 27 / 125 °C | typical, 3.3 V | | 0.477 / 0.592 / 0.767 | | V | sch | S3 |
| vcm / vref, mismatch (60 runs) | typical, 27 °C, 3.3 V | 1.0885 / — | mean 1.133 / 0.602, σ 19.4 / 29.4 mV | 1.1825 / — | V | sch | S4 |
| Replica bias supply current, without the reference | joint corners, 3.0 to 5.5 V | 22.77 | 26.46 | 33.80 | µA | sch | S5 |
| Slot `vdd_5v0` current, enabled, default mode / bandgap mode | typical, 27 °C, 3.3 V | | 184.09 / 189.15 | | µA | sch | S7 |
| Slot `vdd_3v3` current, enabled | same | | 1.26 | | µA | sch | S7 |
| Slot `vdd_5v0` / `vdd_3v3` current, disabled | same | | 0.01 / 0.00 | | µA | sch | S7 |
| Round-trip gain, delivered circuit (input pad → slot → output pad), default mode | joint corners, 3.0 to 5.5 V, working operating point⁵ | 0.996 | 0.998 | 0.999 | | sch | R1 |
| Round-trip offset at pad input = vref | same | | 0.034 | 3.21 | mV | sch | R1 |
| Round-trip INL, u = ±0.35 V around vref | same | | 0.071 | 0.71 | mV | sch | R1 |
| Round-trip bandwidth, 1 kΩ to vcm ∥ 100 pF / peaking | same | 1.37 / — | 1.79 / none | — / 2.3e-6 dB | MHz | sch | R1 |
| Round-trip gain, extracted | 24-case subset, 3.0 to 5.5 V⁵ | 0.996 | | 0.999 | | rcx | R1 |
| Round-trip offset / INL, extracted | same | | | 3.32 / 0.65 | mV | rcx | R1 |
| Round-trip bandwidth, extracted, 1 kΩ to vcm ∥ 100 pF | same | 1.14 | 1.50 | | MHz | rcx | R1 |
| Enable delay, `enable` rise / fall to `en_3v3` | 5 MOS × −40 / 125 °C × 3.0 / 5.5 V | 0.885 / 1.337 | 1.527 / 2.038 | 2.780 / 3.291 | ns | sch | S8 |
| Enable control static current, `vdd_3v3` / `vdd_5v0` | `vdd_3v3` ≤ `vdd_5v0`, all cases | | 0.33 / 0.37 | 3.63 / 0.99 | nA | sch | S8 |
| Enable control static current, `vdd_3v3`, slot enabled with the bandgap selected | `vdd_3v3` 3.6 V > `vdd_5v0` 3.0 V, 5 MOS × −40 / 125 °C | | 0.34 | 1158.57 | nA | sch | S8 |

⁴ Earlier layout of the same reference cells (block `s16_core`).

⁵ Round trip [R1]: the whole delivered circuit, schematic view: `slot_16` with the pad parts of both pads, the slot's own vcm and vref, no ideal bias source. 5 MOS × 3 resistor corners × −40 / 27 / 125 °C × 3.0 / 3.3 / 5.0 / 5.5 V, 360 runs; typical = typical / typical / 27 °C / 3.3 V. Ranges over the runs on the working operating point; for the runs where DC analysis lands on the slot reference's zero-current state see "Limitations". The slot bench before the deck gave gain 0.997001, offset −0.353 mV at typical 3.3 V [S7]. Extracted (rcx): the delivered `slot_16` extraction (with `s2d_slot`, `d2s_slot` and the top-level wiring), the input pad part rcx and the output pad part full-RC extraction, nothing estimated; the 24-case representative subset (owner 4 Dec: typical, the worst corner of each figure, ss / ff resistor and the reverse, sf, fs, the input pad's INL corner, the corners where the schematic met the zero-current state), the same cases on both views; typical of the rcx row is typical / 27 °C / 3.3 V.

**Delivered slot, representative subset (owner 4 Dec)** [S12]: 39 cases at mixed MOS × resistor corners, −40 / 27 /
125 °C, `vdd_3v3` 3.0 to 3.6 V, `vdd_5v0` 3.0 to 5.5 V, all modes, the same cases on the schematic and on the extracted
layout of the delivered `slot_16.gds` (rcx). DC operating point; the full corner grid was not run. 39 of 39 cases pass on
both views.

| Parameter | Conditions | Schematic min | Schematic max | rcx min | rcx max | Unit | Src |
|---|---|---:|---:|---:|---:|---|---|
| vcm | all supplies | 1.0882 | 1.1495 | 1.087 | 1.151 | V | S12 |
| vref, −40 / 27 / 125 °C | | 0.4198 / 0.5214 / 0.6593 | 0.5972 / 0.7084 / 0.9577 | 0.4207 / 0.5224 / 0.6602 | 0.5985 / 0.7094 / 0.9588 | V | S12 |
| Slot `vdd_5v0` current, enabled (modes 0 to 5) | | 146.9 | 273.4 | 145.2 | 269.7 | µA | S12 |
| Slot `vdd_3v3` current, enabled (no SPEC limit) | | 572.6 | 2647 | 571.2 | 2638 | nA | S12 |
| Slot `vdd_5v0` current, disabled | | 0.007 | 0.091 | 0.017 | 0.105 | µA | S12 |
| Slot `vdd_3v3` current, disabled, ff / ff 125 °C, `vdd_3v3` 3.6 V (limit 240 nA) | | | 65.8 | | 66.5 | nA | S12 |

The mixed MOS × resistor corners widen vref against the resistor-tied slot corners (0.461 to 0.852 V there, 0.4198 to
0.9588 V here); vcm stays where it was. All cases are inside the SPEC bands. Not covered by this deck: start-up and the
enable-control transients (DC operating point only; the transient stalls on the `cap_nmos_06v0_b` model), the
reference currents themselves (internal, no port), and cases outside the subset [S12].

## Typical curves

Drawn by `pix/make_plots.py` from committed results; no simulation was run for them. Pads: every run of the deck
(joint corners: colour = MOS corner, marker = resistor corner, supplies side by side), with the SPEC limit dashed.
References: slot benches [S1], [S3] (slot corners, 3.0 and 5.5 V).

![Input pad INL and bandwidth over corners](pix/plots/input_pad_inl_bw.png)

*Input pad: INL over u = ±0.35 V (schematic, [I2]) and bandwidth (extracted split, [I1]). The four points above 2 mV
at 3.0 V, −40 °C are the known deviation.*

![Output pad INL, bandwidth, phase margin and quiescent current over corners](pix/plots/output_pad_inl_bw_pm_iq.png)

*Output pad, pad part + `d2s_slot`, schematic [O1]: INL over ±1 V, bandwidth and phase margin at 1 kΩ ∥ 100 pF,
quiescent current of the PMOS output device (limits 150 and 300 µA).*

![Reference current over temperature](pix/plots/reference_current_vs_temp.png)

*Reference current per distribution leg over temperature: Oguey-Aebischer (left) and bandgap (right).*

![vcm and vref over temperature](pix/plots/vcm_vref_vs_temp.png)

*Replica bias outputs over temperature with the Oguey-Aebischer reference. Shaded: the vcm window at 3.0 V. vref
rises with temperature by design: it replicates the input pad's folding node.*

## Modes

Mode bits act only with the key (`dig_in[3]` = 1, `dig_in[4]` = 0); without a valid key the slot is in the default
mode. Bench values: typical, 27 °C, 3.3 V, input pad driven 0.1 V above vref; 14 of 14 cases correct [S7].

| Mode | Control | Function | Bench result |
|---|---|---|---|
| default | none | loop direct; Oguey-Aebischer reference; vcm, vref on `analog_bus2`, `analog_bus3` | pad out − vcm = +0.100 V |
| swap | `dig_in[0]` | loop crossed: out = vcm − (in − vref) | −0.100 V |
| mon | `dig_in[1]` | input pad outp / outn also on `analog_bus0` / `analog_bus1` | buses 1.205 / 1.006 V |
| feed | `dig_in[2]` (wins over swap and mon) | output pad driven from `analog_bus0` / `analog_bus1`; loop open | +0.200 V (bench drive) |
| ext | `dig_in[5]` | pads' vcm / vref only from `analog_bus2` / `analog_bus3` | vcm 1.250, vref 0.550 V (bench drive) |
| bandgap | `dig_in[6]` | Oguey-Aebischer core off, bandgap legs feed the distribution | +0.100 V |
| disabled | `enable` = 0 | everything off; vcm, vref pulled to 0 V | `vdd_5v0` 0.01 µA |

The bandgap core runs whenever the slot is enabled, because vcm = I_BG × R [P1].

## Power sequencing and fault states

| State | Result | Src |
|---|---|---|
| Rule followed (section "Recommended operating conditions") | every latch defined; disabled state 0.01 µA | S7 |
| `vdd_3v3` off, `vdd_5v0` on, steady state | `vdd_5v0` draws up to **4.12 mA** (63 µA to 4.1 mA at −40 °C) | S8 |
| `vdd_3v3` removed while enabled | latches hold "on": `vdd_5v0` 124.8 µA, output pad stays enabled at vcm (1.103 V) | S7 |
| `vdd_5v0` ramped with `vdd_3v3` off, `enable` high | after the input-pad split, before the output-pad split: all 20 cases end off, end current ≤ 145.6 nA, peak ≤ 87.11 µA (1 µs ramps); no run on the delivered circuit | S10 |
| Slot unpowered, ring up, output pad driven through 1 kΩ | pad current 0.00 µA, no back-powering (typical, 27 °C) | O5 |
| Ring unpowered, pad driven through 1 kΩ | pad clamps at ≤ 0.76 V, up to 4.7 mA | OL §3 |
| Output pad disabled, 5.5 V ring, pad pulled past a rail through 1 kΩ | **6.07 / 6.15 V** across the pad library's output devices (above the 6.0 V gate-node rating) | OL §3 |

## Layout

![slot_16 layout, 1274.27 × 412.71 µm, from the delivered GDS](pix/layout/slot_16.png)

*`slot_16` from `handoff/gf180_cm_slot16/final/gds/slot_16.gds` (Nwell, COMP, Poly2, Metal1 to Metal5 shown; rendered
by `pix/make_layout_png.py`). The circuits sit in the west part, next to the two pads; the east part is empty.*

| | |
|---|---|
| ![input pad part layout](pix/layout/gf180mcu_IOPadSingle2Diff.png) | ![output pad part layout](pix/layout/gf180mcu_IOPadDiff2Single.png) |
| Input pad part, 75 × 350 µm (bounding box 75.32 µm wide). | Output pad part, 75 × 350 µm (bounding box 75.32 µm wide). |

## Verification

### The three first criteria

| Criterion | Result | Src |
|---|---|---|
| 1. Headroom at 3.0 V | references within −0.45 % of their 5.5 V value (worst corner 4.099 vs 4.144 µA); vcm 1.088 to 1.107 V, inside the window 1.03 to 1.15 V; input window ±0.35 V met at 5.0 / 5.5 V but INL reaches 4.31 mV at 3.0 V, −40 °C, ss (known deviation); output pad INL 7.47 mV at 3.0 V (no limit) | S1, S3, I2, O1 |
| 2. Device voltages at 5.5 V | 644 devices of the slot with both amplifier blocks, ff, −40 °C, default mode: worst \|V_GS\|, \|V_GD\|, \|V_DS\| = 5.50 V (the ring), on 6 V devices; 3.3 V cells ≤ 3.30 V. Only this case was run after the output-pad split; the earlier 555-device runs covered ff −40 °C and ss 125 °C in three cases | S6 |
| 3. Pad nets outside the rails, ring or slot unpowered | 76 cases, ring 5.0 V, each pad-interface net forced through 1 kΩ: with the slot unpowered and a net at 5.5 V, up to 4.58 mA into the dead `vdd_5v0` (outp / outn); any net at −0.5 V ≤ 5.5 µA. Pad pins: the table above | S11 |

### Round trip on the delivered circuit (schematic full grid; schematic and extracted subset)

Input pad → `slot_16` (default mode) → output pad, the slot making vcm and vref itself; 360 runs (DC 3.0 / 3.3 V 90, DC 5.0 / 5.5 V 90, AC 180), limits from `docs/SPEC.md`, "Round trip" [R1].

| Quantity | Limit | Working runs | Fail | Worst case |
|---|---|---:|---:|---|
| Gain | 0.975 to 1.025 | 81 + 90 | 0 | 0.996 (3.0 V, fs, resistor ss, −40 °C) |
| Offset at pad input = vref | ±6 mV | 81 + 90 | 0 | 3.21 mV (5.5 V, ff, resistor ss, 125 °C) |
| Error max over the SPEC input window, 3.0 / 3.3 V (pad input 0 to 1.0 V) | 6.5 mV | 81 | **31** | **43.8 mV** (3.3 V, ff, resistor ss, 125 °C) |
| Error max over the SPEC input window, 5.0 / 5.5 V (0 to 1.515 V, proposed) | 6.5 mV | 90 | **90** | **189 mV** (5.0 V, sf, resistor ff, −40 °C); best 34 mV |
| INL, u = ±0.35 V around vref | none | 81 + 90 | – | 0.71 mV (3.3 V, ss, resistor ss, 125 °C) |
| Ring current | 535 µA (811 µA proposed at 5 V) | 81 + 90 | 0 | 359 µA (5.5 V, ff, resistor ff, 125 °C) |
| Bandwidth, 1 kΩ to vcm ∥ 100 pF | ≥ 0.64 MHz | 169 | 0 | 1.37 MHz (3.3 V, ss, resistor ss, −40 °C) |
| Peaking | ≤ 1 dB | 169 | 0 | none (2.3e-6 dB) |

The error-max fails are a window question, not a gain or offset one: the SPEC window is IHP's, centred on vref = 0.5 V (at 5 V the proposed window assumes vref = 0.758 V), while the slot's vref moves from 0.47 V at −40 °C to 0.78 V at 125 °C. Hot at 3.3 V, pad input 0 V means u = −0.78 V, past the input pad's range: 35 to 44 mV. Gain and offset pass in the same runs. Not counted as working: DC 3.0 / 3.3 V 7 runs in the zero-current state and 2 with no operating point; AC 11 runs (see "Limitations"). `summary.md` of the deck lists min / max over all runs, including the placeholder values of those runs; `WORST_CASES.md` splits them.

Representative subset, 24 cases, the same on both views (`results/design_subset`, `results/rcx_subset`, `results/COMPARE_design_subset_vs_rcx_subset.md`) [R1]:

| Group | View | Cases | Pass | Fail | Gain | Offset max | Error max worst | INL max | f−3dB min |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| DC 3.0 / 3.3 V | schematic | 10 | 4 | 4; 1 no op, 1 zero-current | 0.996 to 0.999 | 2.52 mV | 43.8 mV | 0.71 mV | |
| DC 3.0 / 3.3 V | rcx | 10 | 6 | 4 | 0.996 to 0.999 | 2.56 mV | 32.7 mV | 0.65 mV | |
| DC 5.0 / 5.5 V | schematic | 6 | 0 | 6 | 0.997 to 0.998 | 3.21 mV | 189 mV | 0.45 mV | |
| DC 5.0 / 5.5 V | rcx | 6 | 0 | 6 | 0.997 to 0.998 | 3.32 mV | 244 mV | 0.28 mV | |
| AC | schematic | 8 | 7 | 0; 1 zero-current | | | | | 1.37 MHz |
| AC | rcx | 8 | 8 | 0 | | | | | 1.14 MHz |

Every fail on both views is error max over the SPEC window. Extraction lowers the bandwidth by about 16 % (typical 1.79 → 1.50 MHz, worst 1.14 MHz against ≥ 0.64 MHz), raises the offset by about 0.04 mV and leaves the gain unchanged to 0.001; no peaking. The extracted top converges only with the Sparse solver and ngspice's transient-op fallback on; with those settings all 24 rcx cases are on the working point, and the schematic cases that were no op or zero-current under the schematic settings (KLU, fallback off) find the working point too. So every subset case has a working operating point on both views under one of the two solver settings. The zero-current state is still a DC solution of the circuit: start-up is not verified (no power-up transient).

### ESD of the delivered pads (representative subset, owner 4 Dec)

HBM ±2 kV (pad against DVSS, DVDD and VSS) and field-induced CDM ±500 V, the pad library's targets, with the pad
library's RC-triggered rail clamp on the ring; 24 cases per pad: typical corner on the schematic and on the C-only
extraction of the delivered pad, and the clamp's worst corner (ss MOS / ff resistor / 125 °C) on the schematic [E1].
**Limits of the method:** the PDK gives no oxide rating for ns pulses, so the 6 V DC gate-oxide rating (DM 14.1.4.2)
is used as the limit. The models cannot show snapback (no parasitic bipolar), thermal failure or oxide breakdown;
ngspice stopped some cases early. The full corner set was not run.

| Pad | HBM ±2 kV, typical, both views | HBM, clamp's worst corner | CDM ±500 V | Pass / fail / stopped |
|---|---|---|---|---|
| input | within every rating; circuit oxide ≤ 5.47 V | **fail**: circuit oxide 6.60 V, pad fingers 6.64 V (> 6 V DC rating) | +500 V: DVDD − DVSS 10.19 to 11.28 V (the RC clamp does not turn on within 1 ns); −500 V: input pair oxide **11.78 V**, pad 14.96 V | 12 / 6 / 6 |
| output | within every rating; circuit oxide ≤ 4.80 V | **fail**: circuit oxide 6.05 V, Miller capacitor 6.07 V, output fingers 6.68 V | not shown: no case completed; partial data rails to about 10 V | 12 / 3 / 9 |

The CDM results come from a pessimistic bench (no snapback, one clamp, 35 pF ring decoupling, assumed body
capacitances): they are a finding, not a verdict [E1].

### Physical verification of the delivered layouts

| Check | `slot_16` (md5 `05e0f3ab`) | Input pad part | Output pad part | Src |
|---|---|---|---|---|
| KLayout DRC, PDK deck | 0 items (743 rules) | 0 design-rule items (fill / density only) | DCF.1a / PL.8 of the pad cell only | V1, ST |
| KLayout LVS | match, 41 ports | match | match | V1, ST |
| Magic DRC / netgen LVS | 0 / match uniquely | view LVS: match uniquely, no property errors (26 devices) | view LVS: match uniquely (24 devices); netgen reports `d_sab` / `s_sab` exchanged on 5 `_dss` transistors, a netgen pairing artifact: the orientation check finds all 20 `_dss` devices correct, layout unchanged | V1, H1, P3 |
| Region LVS: slot and both pads as placed, against the schematic top | match (PASS); negative test fails as it should | | | ST |
| Latch-up rules and guidelines (script, per n-well) | 106 n-wells: LU.3 / LU.4 tap distance ≤ 9.80 µm (limit 15), 0 over the limit, 0 without a tap; **LU.7 guideline (Design Manual 14.3.1, "LU.7\*", a guideline, not coded in the deck): n-wells 50 and 58 in `d2s_slot` at 2.94 % against > 3 %**; owner-accepted for now | | | V2 |
| Slot / pad interface DRC (as placed in harness run 11) | 0 design-rule items; 30 fill / density items | | | H1 |
| Harness run 12 (Tim's harness `main` `76eea2f`, scratch clone, the delivered package) | final chip GDS and extraction ran (rc 0); in the final chip GDS `slot_16` and both pads are identical to the delivered files (XOR 0); final DRC complete, 19 of 19 deck groups: 7599 items in 28 rules elsewhere in the chip (other slots, frame, fill), none in slot 16's cells or the pads; M1.2a 0 (the run 11 edge item fixed); density checks clean | | | H2 |
| Chip-level LVS in the harness flow | **does not cover slot 16's pads**: the harness's top-level LVS cannot compare custom pads at chip level; a fix needs harness changes (custom-pad signal and power names in `parse_config.py`, a slot wrapper or abstract that exports the 14 core-edge nets, LVS reading the custom pads' spice). The chip-level LVS does not match for harness blocks either (as in run 11). Region LVS above covers slot and pads as placed | | | H2 |
| Post-layout simulation | input pad: representative subset, 41 cases on schematic and rcx (rcx 228 pass / 7 fail); output pad: representative subset, 62 cases on schematic and rcx, 1 of 492 values outside its limit (300 pF peaking, owner-accepted); slot: representative subset, 39 cases on schematic and rcx, DC, 39 of 39 pass | | | I1, O6 |
| Acceptance decks (CACE) | | extracted: 76 pass / 7 fail (old INL and window definitions); schematic: 82 pass / 1 fail | schematic: 98 pass / 1 fail | I1, I2, O1 |

Tools: KLayout 0.30.12, Magic 8.3.706, netgen 1.5.332, CACE 2.11.0, ngspice-47; PDK open_pdks `e7a6777`.

## Limitations

**Known deviations, accepted by the owner** [ST], [L1]:

- Input pad offset under mismatch: one of 30 draws at −20.54 mV, limit ±20 mV (σ 6.54 mV extracted).
- Output pad offset under mismatch: −24.22 / +21.15 mV in 30 draws, limit ±20 mV (σ 8.2 mV).
- Input pad INL: up to 4.31 mV (schematic) / 4.38 mV (rcx) over u = ±0.35 V at 3.0 V, −40 °C, ss MOS / ss resistor
  (limit 2 mV); 86 of 90 schematic runs ≤ 1.98 mV. At ss MOS / ff resistor 2.12 / 2.23 mV, the same mechanism, covered by
  the same known limit of the input window (owner 3 Dec). With the slot's own reference current instead of the ideal
  5 µA: 1.90 mV (ss resistor) and 0.98 mV (ff resistor), both below 2 mV [I6].
- Input pad output common-mode error with the whole delivered slot extracted: 41.5 to 89.0 mV in all 10 DC cases
  against ±30 mV (worst ff MOS / typical resistor / −40 °C / 5.5 V; typical 3.3 V 53.3 mV; schematic −17 to +15 mV).
  Cause: `vdd_5v0` IR drop, about half in `s2d_slot`'s internal routing (about 62 Ω of Metal2 at 55 µA) and half on
  the slot-level path; with all slot `vdd_5v0` wiring ideal −12 to +10 mV. Owner 2026-12-04 ~18:20 UTC: "accept for
  now, on the To-do list if design review passes": known deviation, limit stays ±30 mV, delivered files unchanged;
  fix planned: wider `vdd_5v0` routing (both routes, `docs/migration/coordinator/TODO.md`) [I6], [L1].
- Input range: ±0.35 V around vref at every supply. The IHP window at 3.3 V (−0.4 to +0.5 V) and the scaled 5 V
  window (±0.758 V) are not met; the slot's vcm does not rise with the supply (owner: "keep today's design").
- Power sequencing rule (section "Recommended operating conditions").
- Output pad peaking at 300 pF with no resistive load, extracted (rcx) delivered pad: 4.041 dB against the 4 dB limit
  at ss MOS / ff resistor / 125 °C / 3.0 V (phase margin 36.6°); schematic 3.763 dB; with 1 kΩ 1.24 dB. Owner
  2026-12-04 ~16:20 UTC: accepted as a known deviation for now; the limit stays 4 dB [L1], [O6]
  (`macros/gf180mcu_IOPadDiff2Single/verification/cace/results/rcx_sub_ac/LOAD_TABLE.md`).
- Latch-up guideline LU.7\* (Design Manual 14.3.1, a guideline, not coded in the PDK deck): n-wells 50 and 58 in
  `d2s_slot` have tap-contact area / PMOS gate area 2.94 % against > 3 % (5 contacts per well short); owner 2026-12-04:
  "don't add the taps for now". LU.3 / LU.4 rules are met. The earlier check summaries' "LU ok" was wrong for LU.7 [V2].
- Enable control, `vdd_3v3` static current, slot enabled, bandgap selected (en_ctrl case 2: `enable` = 1, refsel = 1): 1158.57 nA at ff, 125 °C
  with `vdd_3v3` 3.6 V above `vdd_5v0` 3.0 V (earlier versions of this text said "slot disabled"; that was wrong). Limit 240 nA (unchanged while `vdd_3v3` ≤ `vdd_5v0`); **2 µA while `vdd_3v3` > `vdd_5v0`, provisional
  limit, owner 2026-12-04 ("for now")**: pass under the provisional limit [S8], [L1].

**Open fails** [E1]:

- ESD, HBM at the rail clamp's worst corner (ss / ff resistor / 125 °C): gate oxide 6.05 to 6.68 V against the 6 V DC
  rating on both pads (input 6.60 / 6.64 V, output 6.05 to 6.68 V) [E1].
- ESD, CDM ±500 V: DVDD − DVSS reaches 10.19 to 13.50 V and the input pair oxide 11.78 V at −500 V; output pad CDM not
  shown (no case completed). A finding from a pessimistic bench without snapback, not a verdict [E1].
- Round trip, error max over the SPEC input window: 31 of 81 working runs at 3.0 / 3.3 V (35 to 44 mV at 125 °C, 3.3 V; limit 6.5 mV) and all 90 at 5.0 / 5.5 V (34 to 189 mV); extracted subset 32.7 mV at 3.3 V and 244 mV at 5 V. Cause: the window (IHP's 0 to 1.0 V; at 5 V the proposed 0 to 1.515 V) against the slot's vref of 0.47 to 0.78 V; gain and offset pass. The window is the owner's decision (open) [R1].

**Open for the owner** [ST]:

- Firmware: register 0x51 must be written in two steps on power-up and cleared in reverse before 0x50 changes.
- After a `vdd_3v3` drop with `vdd_5v0` on, `d2s_slot`'s latch keeps the output pad enabled (124.8 µA, pad at vcm);
  excluded by the sequencing rule.
- Pending limit proposals: enabled 5 V control current; disabled output pad pulled past a rail at 5.5 V (6.07 / 6.15 V on the pad library's
  devices).
- Magic DRC CO.4 (PDK diode PCell) and CO.1 (`pmos_d2s_loads`) in the pad blocks; KLayout DRC is clean.
- `s2d_en` keeper XKP1 / XKP2 junction areas: simulation only.
- Custom pad LEF rail pins: extraction in the harness flow only.
- Round-trip input window: keep the SPEC window (IHP 0 to 1.0 V; proposed 0 to 1.515 V at 5 V) or define it around the slot's vref [R1].
- Harness `config.txt` lines 169 / 170 still name the placeholders `gf180_cm_io__asig_in` / `_out`; they should
  become `gf180mcu_IOPadSingle2Diff` / `gf180mcu_IOPadDiff2Single`.

**Gaps found while writing this data sheet** (all nine rows of the owner's order of 4 Dec, `docs/launch/V_gaps_TASK.md`, are closed; what remains of each is stated here):

- Input pad on extracted layout: representative subset only (41 cases, owner 4 Dec); the full corner grid was not
  run; the wiring between pad part and `s2d_slot` is estimated in that model.
- Output pad on extracted layout: representative subset only (owner 4 Dec); the full corner grid was not run.
- Delivered slot: representative subset only (39 cases, owner 4 Dec), schematic and rcx, DC operating point; the full
  corner grid, start-up and the enable-control transients were not simulated on the delivered slot; the reference
  currents are internal and not observed.
- Round trip input pad → slot → output pad on the delivered circuit: schematic full grid (360 runs) and a 24-case representative subset on schematic and extracted layout (owner 4 Dec); the full grid was not run extracted [R1].
- Slot reference start-up: the reference has a zero-current state as a DC solution. In the schematic full grid, DC analysis lands there at cold, slow-NMOS, low-supply corners (7 DC and 11 AC runs; 2 with no operating point at ss / resistor ss / −40 °C, 3.0 and 3.3 V); in the subset every case reaches the working point on both views under one of the two solver settings. Start-up is not verified (no power-up transient) [R1].
- ESD: representative subset (48 cases), models without snapback, no ns oxide rating; output pad CDM not shown.

## Files

| What | Where |
|---|---|
| Delivered slot layout (top cell `slot_16`) | `tatzelbrumm/gf180_cm_slot16` `main` @ `25f1f51` (files byte-identical to `914eea3`; only the README changed), `final/gds/slot_16.gds`; same bytes as `handoff/gf180_cm_slot16/final/gds/slot_16.gds` and `macros/slot_16/layout/slot_16.gds` here |
| Custom pad views (GDS, LEF, SPICE), pad list | `pads/` of the same package; provenance of every file in `handoff/gf180_cm_slot16/PROVENANCE.json` |
| Slot netlist | `macros/slot_16/netlist/source/slot_16.spice` |
| Specification, operating limits, limit changes | `docs/SPEC.md`, `docs/OPERATING_LIMITS.md`, `docs/migration/coordinator/LIMIT_CHANGES.md` |
| Status and acceptance records | `docs/migration/coordinator/STATUS.md`, `ACCEPTANCE.md` |
| This data sheet and the data book | `docs/chipalooza3_as_delivered/`, built by `book/build_book.py` |

## Sources

All paths in `tatzelbrumm/gf180_cm_ip__single2diff2single` at the commit printed in the footer of every page.

| Key | File |
|---|---|
| P1 | `docs/migration/g2-slot/INTERFACE.md` |
| P2 | `docs/migration/g2-slot/CONTROL_PINLIST.md` |
| P3 | `handoff/gf180_cm_slot16/README.md`, `pads/pads.txt` |
| I1 | `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexsplit/summary.md` (and `parameters/`), deck run 2026-12-03 |
| I2 | `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/design/summary.md` |
| I3 | `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexlincap/summary.md` |
| I4 | `docs/migration/l2-input-pad/SPLIT_DECK.md` §3 |
| E1 | `docs/migration/g1-pad-devices/ESD_V8.md` (section 5.3; ratings section 3; model limits section 4); per case `macros/gf180mcu_IOPadSingle2Diff/verification/cace/results/gf180mcu_IOPadSingle2Diff_esd/summary.md`, `macros/gf180mcu_IOPadDiff2Single/verification/cace/results/gf180mcu_IOPadDiff2Single_esd/summary.md` |
| I6 | `macros/gf180mcu_IOPadSingle2Diff/verification/cace/SUMMARY.md` sections "Follow-up: the whole delivered slot extracted" and "What-if"; `results/rcx16_dc/`, `results/whatif_s2dvdd_dc/` |
| I5 | `macros/gf180mcu_IOPadSingle2Diff/verification/cace/SUMMARY.md`, `results/subset_report.md` (every case on every view), cases and reasons `macros/gf180mcu_IOPadSingle2Diff/verification/cace/README.md` |
| O1 | `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/summary.md`; report `docs/migration/g1-test-decks/D2S_SYS_DECK.md` |
| O3 | `macros/gf180mcu_IOPadDiff2Single/verification/sim/results/enable_split.md` |
| O6 | `macros/gf180mcu_IOPadDiff2Single/verification/cace/results/SUBSET_RESULTS.md`; the cases and reasons in `macros/gf180mcu_IOPadDiff2Single/verification/cace/SUBSET.md`; load table `results/rcx_sub_ac/LOAD_TABLE.md`; Miller capacitors in transients: `macros/gf180mcu_IOPadDiff2Single/verification/cace/README.md` |
| O4 | `macros/gf180mcu_IOPadDiff2Single/verification/sim/results/mc.csv`; `docs/migration/g2-output-pad/SUMMARY.md` |
| O5 | `macros/gf180mcu_IOPadDiff2Single/verification/sim/results/split_gabs.md` §3 |
| S1 | `docs/migration/g2-slot/results/dist_corners_oa.txt`, `dist_corners_bg.txt` |
| S2 | `macros/slot_16/verification/sim/corners_extracted.txt` |
| S3 | `docs/migration/g2-slot/results/rb_corners_oa.txt` |
| S4 | `docs/migration/g2-slot/results/mc_oa.txt`, `mc_bg.txt`, `mc_rb.txt` |
| S5 | `macros/slot_16/verification/acceptance/pad_ref_rb/results/g2slot/summary.md` |
| S6 | `docs/migration/g2-slot/results/split_d2s/devv_5v5_ff_m40_d2s.txt`; `slot_modes_split/devv_README.txt`; `docs/migration/g1-devices/SUMMARY.md` §3 |
| S7 | `docs/migration/g2-slot/results/split_d2s/slot_modes_3v3_d2s.txt`, `tb_sheets.txt` |
| S8 | `macros/slot_16/verification/acceptance/en_ctrl/results/g2slot/summary.md` |
| S9 | `docs/migration/g2-slot/results/slot_modes_3v0_ss.txt`, `slot_modes_5v5_ff.txt` |
| S10 | `docs/migration/g2-slot/results/slot_modes_split/ramp_glitch_split.txt` |
| S11 | `docs/migration/g2-slot/results/split_d2s/crit3_d2s.txt` |
| V1 | `macros/slot_16/verification/layout/RESULTS.json` and the reports it names; `docs/migration/l2-slot/SLOT_16.md` |
| V2 | `macros/slot_16/verification/lu7/README.md`, `lu_check_delivered.md` (delivered GDS) |
| H2 | `docs/migration/h-harness/run12/README.md` (and `RUN12_CHANGES.md`, `logs/`), `scripts/harness/region_lvs.sh` results, `docs/migration/coordinator/ACCEPTANCE.md` (h-harness, run 12) |
| R1 | `docs/migration/g1-test-decks/ROUNDTRIP_DELIVERED.md`; deck `macros/gf180_cm_ip__single2diff2single/verification/cace/gf180_cm_ip__single2diff2single.yaml`, results `results/design/` (`WORST_CASES.md`, `summary.md`, `parameters/`) |
| H1 | `docs/migration/h-harness/interface_drc/README.md`, `docs/migration/h-harness/package_provenance/` |
| L1 | `docs/migration/coordinator/LIMIT_CHANGES.md` |
| OL | `docs/OPERATING_LIMITS.md` |
| S12 | `macros/slot_16/verification/cace/results/README.md`; per case `results/schematic/cases.md`, `results/rcx/cases.md`; comparison `results/compare_schematic_rcx.md`; cases and reasons `macros/slot_16/verification/cace/README.md` |
| ST | `docs/migration/coordinator/STATUS.md`, section "Decision point 4 Dec 12:00"; `docs/migration/coordinator/ACCEPTANCE.md` (h-harness d1313a14: view LVS correction, region LVS) |

## Repository and license

Design repository `tatzelbrumm/gf180_cm_ip__single2diff2single`; this document on branch `claude/d-docs`. Delivery
repository `tatzelbrumm/gf180_cm_slot16`. License: Solderpad Hardware License 2.1 (`LICENSE`); documentation
Apache 2.0. Built with `python3 docs/chipalooza3_as_delivered/book/build_book.py --digest-only`.
