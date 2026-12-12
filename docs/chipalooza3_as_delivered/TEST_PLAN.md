<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Test plan: bring-up and measurement on silicon

Expected values are simulations (data sheet, Part 0). Where a step has no simulated expectation for the delivered
circuit, the step says so. Bench: two SMUs on the pads (`s16_an[0]` source, `s16_an[1]` measure), a high-impedance
meter on `analog_bus2` / `analog_bus3`, the harness's SPI for registers 0x50 / 0x51, a temperature chamber.

## 1. Safe bring-up

| Step | Action | Expect | Stop if |
|---:|---|---|---|
| 1 | All bench sources at 0 V. Chip powered, 0x50 = slot 16, 0x51 = 0 | pads disabled: pad leakage ≤ 20 nA | pad current > 1 µA |
| 2 | Route `dig_in[0..6]` to 0, `enable` = 0 | | |
| 3 | 0x51: bit 2 alone (`vdd_3v3` on) | `vdd_3v3` static ≤ 240 nA (slot disabled) | > 2 µA |
| 4 | 0x51: bits 2 and 1 (`vdd_5v0` on), still `enable` = 0 | slot `vdd_5v0` 0.01 µA (typical) | > 10 µA: the shifter latches are not off; switch off in reverse order |
| 5 | `enable` = 1 (bit 0), default mode | slot `vdd_5v0` rises to about 184 µA (typical 3.3 V only), ring current rises by the output pad's 287 to 363 µA and the input pad part | > 1 mA |
| 6 | Close bus switches 2 and 3; read `analog_bus2`, `analog_bus3` | vcm 1.088 to 1.149 V, vref 0.469 to 0.806 V (through 50 kΩ; meter ≥ 1 GΩ) | outside by > 50 mV |

Never write 0x51 bits 1 and 2 in one write; never change 0x50 while slot 16 is enabled or powered (`docs/OPERATING_LIMITS.md` §1.1).

## 2. Characterization

| Step | Measurement | Expected (simulated) |
|---:|---|---|
| 7 | Sweep `s16_an[0]` from vref − 0.35 V to vref + 0.35 V, read `s16_an[1]` | out = vcm + (in − vref) × 0.997 (typical 3.3 V); no corner run of the delivered loop |
| 8 | Mode mon: read `analog_bus0`, `analog_bus1` during step 7 | outp − outn = 2 (in − vref) (input pad gain 1.9977 to 1.9995) |
| 9 | Mode feed: drive `analog_bus0`, `analog_bus1`, read `s16_an[1]` (1 kΩ ∥ 100 pF) | gain 0.4951 to 0.5000; INL over ±1 V ≤ 2.6 mV at 3.3 V |
| 10 | Mode swap | out = vcm − (in − vref) |
| 11 | Mode ext: drive vcm, vref through `analog_bus2`, `analog_bus3` | the pads follow the driven values |
| 12 | `dig_in[6]` = 1 (bandgap): repeat steps 6 and 7; with the ring below `vdd_3v3` the control may draw up to 1.16 µA on `vdd_3v3` (provisional limit 2 µA) | slot current +5 µA (189 µA typical); vcm unchanged (bandgap sets it in both modes) |
| 13 | Small-signal response of the loop, step response | input pad 1.67 to 2.60 MHz, output pad 1.49 to 2.52 MHz (separate pads); loop: no simulated corner data on the delivered circuit |
| 14 | Steps 6 to 13 at ring 3.0, 3.3, 5.0, 5.5 V and at −40, 27, 125 °C | input window stays ±0.35 V around vref at every supply |
| 15 | Offset statistics over the available dies | σ about 6.5 mV (input) and 8.2 mV (output); single dies beyond ±20 mV are expected |

## 3. Switch-off

Open the bus switches; `enable` = 0; then bit 1 (`vdd_5v0`) off; then bit 2 (`vdd_3v3`) off; then the bench sources
to 0 V.

## 4. What the measurements decide

- Whether the references track the pads (step 14 with both references): the design principle.
- Whether the two n-wells with LU.7\* at 2.94 % (guideline > 3 %, owner-accepted) matter (latch-up test at the pads, if available).
- The real disabled-state and unpowered behaviour of the pads (step 1 repeated with the ring at 3.0 and 5.5 V).
