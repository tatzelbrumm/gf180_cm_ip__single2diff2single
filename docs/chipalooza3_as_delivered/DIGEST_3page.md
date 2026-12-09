<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Slot 16 in three pages

**GlobalFoundries GF180MCU (gf180mcuD) · Chipalooza #3, slot 16 · delivered 2026-12-04 · source commit in the page footer**

> **No silicon; simulation and checks only.** Every number is a simulation (ngspice-47, gf180mcuD models) or a layout
> check, identical to the full data sheet `pdf/slot16_datasheet.pdf`, which gives each number's conditions and
> source file (keys in brackets). Full documentation: `pdf/slot16_databook.pdf`. Both on branch `claude/d-docs` of
> `tatzelbrumm/gf180_cm_ip__single2diff2single`, built from the same commit as this page. Deliverable: `tatzelbrumm/gf180_cm_slot16` `main` @ `25f1f51`.

**What it is.** Two custom 75 × 350 µm analog pads and slot 16 behind them. Input pad `s16_an[0]`: outp − outn =
2 (pad − vref). Output pad `s16_an[1]`: pad = vcm + (vinp − vinn) / 2. The amplifier blocks of both pads
(`s2d_slot`, `d2s_slot`), an Oguey-Aebischer reference (bandgap as fallback), bias distribution, replica bias
(vcm, vref) and control sit in the slot. Pad ring 3.0 to 5.5 V; slot logic 3.3 V.

![Block diagram of slot 16 as delivered](pix/slot16_block_diagram.svg)

## Key specifications

Joint corners (5 MOS × 3 resistor corners × −40 / 27 / 125 °C) unless stated; ext = extracted layout, sch = schematic.

| Parameter | Conditions | Min | Typ | Max | Unit | Src |
|---|---|---:|---:|---:|---|---|
| Input pad gain | 3.0 to 5.5 V, ext | 1.99774 | 1.99934 | 1.99949 | | I1 |
| Input pad INL over u = ±0.35 V | 3.0 / 3.3 V, sch (limit 2 mV) | 0.141 | 0.285 | **4.313** | mV | I2 |
| Input pad −3 dB bandwidth | 3.0 to 5.5 V, ext | 1.665 | 2.061 | 2.595 | MHz | I1 |
| Input pad noise density, 1 kHz | 5 MOS corners × 3 temperatures, ext | 486 | 552 | 629 | nV/√Hz | I1 |
| Output pad gain | 3.0 to 5.5 V, sch | 0.49511 | 0.49995 | 0.49998 | | O1 |
| Output pad −3 dB bandwidth / phase margin, 1 kΩ ∥ 100 pF | 3.0 to 5.5 V, sch | 1.493 / 70.4 | 1.898 / 76.0 | 2.517 / 80.7 | MHz / ° | O1 |
| Output pad ring current | 3.0 to 5.5 V, sch | 286.8 | | 363.5 | µA | O1 |
| Offset, mismatch, 30 draws: input / output pad (limit ±20 mV) | typical, 27 °C, 3.3 V | **−20.54** / **−24.22** | | 8.77 / **21.15** | mV | I1, O1 |
| Oguey-Aebischer reference current | slot corners, 3.0 to 5.5 V, sch | 4.099 | 4.879 | 6.035 | µA | S1 |
| vcm / vref | slot corners, 3.0 to 5.5 V, sch | 1.0882 / 0.4689 | 1.104 / 0.5915 | 1.1494 / 0.8056 | V | S3 |
| vcm / vref, delivered slot | representative subset, mixed MOS × resistor corners, rcx | 1.087 / 0.4207 | | 1.151 / 0.9588 | V | S12 |
| Slot current `vdd_5v0`, enabled (disabled: ≤ 0.105) | same subset, rcx | 145.2 | | 269.7 | µA | S12 |

"Slot corners": 5 MOS corners with the resistor corner tied to them, × 3 temperatures × 4 supplies.

## Pins

| Pin | Function |
|---|---|
| `s16_an[0]`, `s16_an[1]` | input pad, output pad |
| `enable` | slot on / off (3.3 V logic) |
| `dig_in[3]` = 1, `dig_in[4]` = 0 | key: mode bits act only with it |
| `dig_in[0]`, `[1]`, `[2]`, `[5]`, `[6]` | modes swap, mon, feed, ext; reference select (1 = bandgap) |
| `analog_bus0..3` (50 kΩ each) | mon / feed of the input pad outputs and output pad inputs; vcm, vref |
| `dig_out[11:0]`; `dig_in[7..23]`, `clk`, `reset`, `vbias`, `ibias0/1` | held low; not used |
| `vdd_5v0`, `vdd_3v3`, `vss_5v0` = `vss_3v3` | slot supplies (analog; logic) |

## Absolute maximum ratings

From the foundry documents of the GF180MCU PDK (`google/gf180mcu-pdk` @ `de3240d`): Design Manual (DM) and Electrical
Parameters Specification (EPS, revision 10).

| Parameter | Value | Source |
|---|---|---|
| DC gate-to-any-node voltage, 6 V devices / 3.3 V devices | 6.0 V / 3.63 V | DM 14.1.4.2 |
| Supply overshoot over the nominal 5 V / 6 V | 10 % | DM 14.1.2 |
| Junction breakdown, 6 V NMOS / PMOS | ≥ 8.5 V / ≤ −8.5 V | EPS 5.5 |
| Temperature, design range | −40 to 125 °C | DM 14.1.1 |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit |
|---|---:|---:|---:|---|
| Pad ring `DVDD` (= slot `vdd_5v0`) | 3.0 | 5.0 | 5.5 | V |
| Slot `vdd_3v3`, pad `VDD` | 3.0 | 3.3 | 3.6 | V |
| Input pad voltage, linear | vref − 0.35 | | vref + 0.35 | V |
| Output pad load capacitance (load resistance ≥ 1 kΩ) | 10 | 100 | 300 | pF |
| Pad pins, any state | DVSS − 0.3 | | DVDD + 0.3 | V |

**Power sequencing (hard rule):** on: `enable` = 0, `vdd_3v3` (register 0x51 bit 2) **before** `vdd_5v0` (bit 1), then
`enable` = 1. Off: `enable` = 0 first, then `vdd_5v0` before `vdd_3v3`. Two separate writes to 0x51.

## Verification status

| Checked | Result |
|---|---|
| `slot_16` layout (md5 `05e0f3ab`) | KLayout DRC 0, LVS match (41 ports), Magic DRC 0, netgen match; LU.3 / LU.4 met [V1], [V2] |
| Pad parts | DRC (pad-cell / fill items only), LVS match. Packaged views, LVS match: input pad no property errors; output pad 5 `d_sab` / `s_sab` exchanges (netgen artifact, orientation check 20 of 20 correct) [P3] |
| Region LVS: slot + both pads as placed, against the schematic top | match [ST] |
| Slot + pads as placed in harness run 11 | interface DRC 0 design-rule items [H1] |
| Harness run 12, delivered package | final chip GDS and extraction ran; slot and both pads XOR 0 against the delivered files; final DRC complete (19 of 19 deck groups): 7599 items elsewhere in the chip, none in slot 16 or the pads; density clean [H2] |
| Input pad deck | schematic: 82 pass / 1 fail [I2]; representative subset (owner 4 Dec), 41 cases: schematic 233 pass / 2 fail, rcx 228 pass / 7 fail [I5] |
| Output pad deck | schematic: 98 pass / 1 fail [O1]; representative subset (owner 4 Dec), schematic + rcx, 62 cases: 1 of 492 values outside (300 pF peaking, accepted) [O6] |
| Round trip, delivered circuit | schematic, 360 runs: gain 0.996 to 0.999, offset ≤ 3.21 mV, bandwidth ≥ 1.37 MHz, no peaking, INL ≤ 0.71 mV over u = ±0.35 V; extracted, 24-case subset: gain 0.996 to 0.999, offset ≤ 3.32 mV, INL ≤ 0.65 mV, bandwidth 1.50 MHz typical, ≥ 1.14 MHz, no peaking; every fail is error max over the SPEC input window (schematic 31 of 81 runs at 3.0 / 3.3 V, all 90 at 5.0 / 5.5 V; rcx 32.7 / 244 mV): window against vref, open [R1] |
| Device voltages at 5.5 V | 644 devices, worst 5.50 V (ff, −40 °C, default mode) [S6] |
| ESD, HBM ±2 kV at typical, both views, all pin pairs | within every rating, both pads; pass / fail / stopped: input 12 / 6 / 6, output 12 / 3 / 9 [E1] |

**Owner-accepted deviations** [ST], [L1]: input pad offset under mismatch (−20.54 mV, limit ±20 mV) · output pad offset
under mismatch (−24.22 / +21.15 mV) · input pad INL 4.31 mV (rcx 4.38 mV) at 3.0 V, −40 °C, ss (limit 2 mV; 2.23 mV at ss MOS / ff resistor, same known limit) · input window
±0.35 V around vref at every supply (IHP windows not met) · power sequencing rule (`vdd_3v3` before `vdd_5v0`) ·
enable control `vdd_3v3` static current 1158.57 nA, slot enabled with the bandgap selected, when `vdd_3v3` > `vdd_5v0`, under a provisional 2 µA limit ·
LU.7\* guideline 2.94 % (> 3 % asked) in n-wells 50 and 58 · output pad peaking 4.041 dB at 300 pF without resistive load (limit 4 dB; extracted, ss / 125 °C / 3.0 V) · input pad output common-mode error 41.5 to 89.0 mV on the extracted slot (limit ±30 mV; `vdd_5v0` IR drop), fix planned: wider `vdd_5v0` routing [I6], [L1].

**Open fails** [E1]: ESD, HBM at the rail clamp's worst
corner: oxide 6.05 to 6.68 V against the 6 V DC rating [E1] · ESD, CDM ±500 V: DVDD − DVSS 10.19 to 13.50 V, input pair
oxide 11.78 V (pessimistic bench without snapback: a finding, not a verdict); output pad CDM not shown [E1].

**Open** [ST]: firmware must write register 0x51 in two steps · after a `vdd_3v3` drop the output pad stays enabled
(124.8 µA) · pending limits: enabled 5 V control current; disabled output pad pulled past a rail at 5.5 V (6.07 /
6.15 V on the pad library's devices) · Magic CO.4 / CO.1 items (KLayout clean) · keeper junction areas · pad LEF rail
pins · harness `config.txt` placeholder pad names · round-trip input window: SPEC window (IHP 0 to 1.0 V; 0 to 1.515 V proposed at 5 V) against the slot's vref of 0.47 to 0.78 V; error max 35 to 44 mV at 125 °C / 3.3 V and in all 90 runs at 5 V, gain and offset pass [R1].

**Not done** (the nine gap rows of 4 Dec are closed; what remains): no silicon · no chip-level LVS of slot 16's pads (the harness's top-level LVS cannot compare custom pads; region LVS passes) ·
both pads, the slot and the round trip on extracted layout: representative subsets only (owner 4 Dec), full grid not run; slot start-up and enable transients not simulated · slot reference start-up not verified (its zero-current state is a DC solution; every subset case reaches the working point under one of two solver settings) · ESD: subset only; the 6 V DC oxide rating used as the limit (no ns rating in the PDK); the models cannot show
snapback, thermal failure or oxide breakdown.
