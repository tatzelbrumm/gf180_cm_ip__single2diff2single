<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Enable control: `en_ctrl` (s16_ctrl / s16_mode with the 5 V level shifters)

> **Scope.** The slot's enable path: 3.3 V decode (`s16_mode`) and level shifting to the ring level (`s16_ls5`:
> `std_inv_2`, the harness's `level_shift_5v` wired inverted, `hv_inv_1`). The shifters have no keepers (owner
> 2026-12-03 11:35 UTC); their state is defined only while `vdd_3v3` is up, which is why the power sequencing
> rule exists. Results on the **schematic**. No silicon exists.

## Power sequencing (hard rule)

| | Order |
|---|---|
| Switch on | `enable` = 0; slot `vdd_3v3` (register 0x51 bit 2) before `vdd_5v0` (bit 1); then `enable` = 1 |
| Switch off | `enable` = 0 first; then `vdd_5v0` before `vdd_3v3` |

The harness resets all bits of 0x51 to 0, applies them only to the slot selected in 0x50, and sets all bits written
in one SPI write on the same clock edge, so the order is the firmware's: two separate writes are needed
(`docs/OPERATING_LIMITS.md` §1.1, harness RTL read at Tim's `main` `fd1c3ba`).

## The two failing rows

Both are outside the sequencing rule or in a case the old limit did not foresee (`docs/SPEC.md` and `docs/migration/coordinator/LIMIT_CHANGES.md` on `migration` @ `f5581c61`):

| Row | Value | Case | Status |
|---|---|---|---|
| Static current `vdd_3v3` | 1158.57 nA (old limit 240 nA) | ff, 125 °C, `vdd_3v3` 3.6 V above `vdd_5v0` 3.0 V; slot enabled, bandgap selected (en_ctrl case 2: `enable` = 1, refsel = 1), run 211 of `results/g2slot/parameters/pvt_params.md` | pass (provisional limit 2 µA while `vdd_3v3` > `vdd_5v0`, owner 4 Dec, "for now"); the deck table below was run with the old 240 nA and shows Fail |
| Static current `vdd_5v0` | 4.12 mA (limit 364 nA) | `vdd_3v3` off, `vdd_5v0` on (violates the sequencing rule) | excluded by the rule |

## Deck table (schematic)

<!-- CACE TABLE macros/slot_16/verification/acceptance/en_ctrl/results/g2slot/summary.md -->
*Generated from `macros/slot_16/verification/acceptance/en_ctrl/results/g2slot/summary.md` (CACE "netlist source": schematic): 13 pass, 2 fail, 0 skipped (not reprinted).*

| # | Parameter | Min limit | Min | Typ | Max | Max limit | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | en_3v3 error | any | 0.000 V | 0.000 V | 0.000 V | 0.1 V | Pass |
| 2 | en_3v3_b error (cases 0-3) | any | 0.000 V | 0.000 V | 0.000 V | 0.1 V | Pass |
| 3 | sel_bg error (cases 0-3) | any | 0.000 V | 0.000 V | 0.000 V | 0.1 V | Pass |
| 4 | Static current, vdd_3v3 | any | 0.000 nA | 0.325 nA | 3.630 nA | 240 nA | Pass |
| 5 | Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | any | -0.000 nA | 0.371 nA | 0.989 nA | 364 nA | Pass |
| 6 | Current into the enable input | any | -0.000 nA | -0.000 nA | -0.000 nA | 0.3 nA | Pass |
| 7 | en_3v3 error | any | 0.000 V | 0.000 V | 0.000 V | 0.1 V | Pass |
| 8 | en_3v3_b error (cases 0-3) | any | 0.000 V | 0.000 V | 0.002 V | 0.1 V | Pass |
| 9 | sel_bg error (cases 0-3) | any | 0.000 V | 0.000 V | 0.000 V | 0.1 V | Pass |
| 10 | Static current, vdd_3v3 | any | -0.000 nA | 0.337 nA | 1158.570 nA | 240 nA | **Fail** |
| 11 | Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | any | -0.000 nA | 0.433 nA | 4117200.000 nA | 364 nA | **Fail** |
| 12 | Current into the enable input | any | -0.000 nA | -0.000 nA | -0.000 nA | 0.3 nA | Pass |
| 13 | Delay, enable rise to en_3v3 rise (50 %) | any | 0.885 ns | 1.527 ns | 2.780 ns | 40 ns | Pass |
| 14 | Delay, enable fall to en_3v3 fall (50 %) | any | 1.337 ns | 2.038 ns | 3.291 ns | 410 ns | Pass |
| 15 | en_3v3 3 us after vdd_5v0 went off (enable held high) | any | 0.000 V | 0.000 V | 0.000 V | 0.1 V | Pass |

<!-- CACE TABLE END -->
