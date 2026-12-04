<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# pad_ref_rb: replica bias (vcm, vref)

> **Scope.** `pad_ref_rb` inside `slot_16`: a replica of the input pad's folding node sets vref; vcm is the
> bandgap current through a `ppolyf_u_1k_6p0` resistor, buffered by a unit-device amplifier. Results on the
> **schematic** in the deck fixture with an ideal 5 µA reference; with the slot's own references in
> [slot_16_system.md](slot_16_system.md). No silicon exists.

| Output | Load | Disabled |
|---|---|---|
| vcm (input pad output common mode = output pad vref) | gates only; bypass MOS capacitors in the slot | pulled to 0 V |
| vref (input pad reference) | gates only | pulled to 0 V |

Limits: the coordinator's interface values (vcm 1.03 to 1.15 V at 3.0 V, 1.03 to 1.25 V at 3.3 to 5.5 V; vref bands
per temperature) and the owner's supply-current limit (≤ 35 µA typical, ≤ 46 µA over joint corners, set
2026-12-03) (`docs/migration/coordinator/LIMIT_CHANGES.md`).

## Deck table (schematic)

<!-- CACE TABLE macros/slot_16/verification/acceptance/pad_ref_rb/results/g2slot/summary.md -->
*Generated from `macros/slot_16/verification/acceptance/pad_ref_rb/results/g2slot/summary.md` (CACE "netlist source": schematic): 49 pass, 0 fail, 0 skipped (not reprinted).*

| # | Parameter | Min limit | Min | Typ | Max | Max limit | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Vcm, 3.3 V (coordinator interface value, owner may override) | 1.03 V | 1.094 V | 1.103 V | 1.112 V | 1.25 V | Pass |
| 2 | Vref, 3.3 V (coordinator interface value, owner may override) | any | 0.472 V | 0.599 V | 0.780 V | any | Pass |
| 3 | Supply current, without the reference (owner: <= 46 uA over all joint corners, LIMIT_CHANGES 95f8bf7a) | any | 22.770 uA | 26.463 uA | 31.996 uA | 46 uA | Pass |
| 4 | Reference current (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 5 | Vcm, 3.0 V (coordinator interface value, owner may override) | 1.03 V | 1.088 V | 1.097 V | 1.107 V | 1.15 V | Pass |
| 6 | Vref, 3.0 V (coordinator interface value, owner may override) | any | 0.470 V | 0.596 V | 0.776 V | any | Pass |
| 7 | Supply current, without the reference (owner: <= 46 uA over all joint corners, LIMIT_CHANGES 95f8bf7a) | any | 22.571 uA | 26.267 uA | 31.789 uA | 46 uA | Pass |
| 8 | Reference current (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 9 | Vcm, 5.0 / 5.5 V (coordinator interface value, owner may override) | 1.03 V | 1.120 V | 1.134 V | 1.149 V | 1.25 V | Pass |
| 10 | Vref, 5.0 / 5.5 V (coordinator interface value, owner may override) | any | 0.486 V | 0.617 V | 0.803 V | any | Pass |
| 11 | Supply current, without the reference (owner: <= 46 uA over all joint corners, LIMIT_CHANGES 95f8bf7a) | any | 23.963 uA | 27.896 uA | 33.796 uA | 46 uA | Pass |
| 12 | Reference current (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 13 | Supply current, typical 27 C, 3.0 .. 5.5 V (owner: <= 35 uA, LIMIT_CHANGES 95f8bf7a) | any | 26.267 uA | 27.060 uA | 28.144 uA | 35 uA | Pass |
| 14 | Vcm, typical (reported) | any | 1.099 V | 1.117 V | 1.139 V | any | Pass |
| 15 | Vref, typical (reported) | any | 0.596 V | 0.606 V | 0.620 V | any | Pass |
| 16 | Reference current (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 17 | Vcm at 27 C (coordinator interface value, owner may override) | any | 1.091 V | 1.118 V | 1.148 V | any | Pass |
| 18 | Vref at 27 C (coordinator interface value, owner may override) | 0.13 V | 0.562 V | 0.606 V | 0.655 V | 1.2 V | Pass |
| 19 | Supply current, without the reference | any | 23.549 uA | 27.028 uA | 32.496 uA | any | Pass |
| 20 | Reference current (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 21 | Vcm at 125 C (coordinator interface value, owner may override) | any | 1.088 V | 1.116 V | 1.149 V | any | Pass |
| 22 | Vref at 125 C (coordinator interface value, owner may override) | 0.37 V | 0.688 V | 0.742 V | 0.803 V | 1.28 V | Pass |
| 23 | Supply current, without the reference | any | 24.488 uA | 28.103 uA | 33.796 uA | any | Pass |
| 24 | Reference current (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 25 | Vcm at -40 C (coordinator interface value, owner may override) | any | 1.090 V | 1.116 V | 1.144 V | any | Pass |
| 26 | Vref at -40 C (coordinator interface value, owner may override) | 0.1 V | 0.470 V | 0.506 V | 0.548 V | 1.15 V | Pass |
| 27 | Supply current, without the reference | any | 22.571 uA | 25.927 uA | 31.209 uA | any | Pass |
| 28 | Reference current (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 29 | Vcm, disabled | any | 0.000 V | 0.000 V | 0.000 V | 0.001 V | Pass |
| 30 | Vref, disabled | any | 0.000 V | 0.000 V | 0.000 V | 0.001 V | Pass |
| 31 | Supply current, disabled | any | 0.001 uA | 0.002 uA | 0.011 uA | 0.1 uA | Pass |
| 32 | Vcm, mismatch, 3.3 V (coordinator interface value, owner may override) | 1.03 V | 1.058 V | 1.104 V | 1.142 V | 1.25 V | Pass |
| 33 | Vref, mismatch, 27 C band (coordinator interface value, owner may override) | 0.13 V | 0.587 V | 0.598 V | 0.609 V | 1.2 V | Pass |
| 34 | Vcm, ideal 5 uA, 3.0 / 3.3 V | any | 1.088 V | 1.100 V | 1.112 V | any | Pass |
| 35 | Vref, ideal 5 uA, 3.0 / 3.3 V | any | 0.470 V | 0.597 V | 0.780 V | any | Pass |
| 36 | Supply current, ideal 5 uA, 3.0 / 3.3 V | any | 22.571 uA | 26.368 uA | 31.996 uA | any | Pass |
| 37 | Reference current, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 38 | Vcm, slot reference, 3.0 / 3.3 V | any | 1.088 V | 1.100 V | 1.113 V | any | Pass |
| 39 | Vref, slot reference, 3.0 / 3.3 V | any | 0.417 V | 0.597 V | 0.904 V | any | Pass |
| 40 | Supply current, slot reference, 3.0 / 3.3 V | any | 20.198 uA | 26.368 uA | 35.654 uA | any | Pass |
| 41 | Reference current, slot reference, 3.0 / 3.3 V (reported, never limited) | any | 3.880 uA | 5.000 uA | 6.700 uA | any | Pass |
| 42 | Vcm, ideal 5 uA, 5.0 / 5.5 V | any | 1.120 V | 1.134 V | 1.149 V | any | Pass |
| 43 | Vref, ideal 5 uA, 5.0 / 5.5 V | any | 0.486 V | 0.617 V | 0.803 V | any | Pass |
| 44 | Supply current, ideal 5 uA, 5.0 / 5.5 V | any | 23.963 uA | 27.896 uA | 33.796 uA | any | Pass |
| 45 | Reference current, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | any | 5.000 uA | 5.000 uA | 5.000 uA | any | Pass |
| 46 | Vcm, slot reference, 5.0 / 5.5 V | any | 1.120 V | 1.134 V | 1.149 V | any | Pass |
| 47 | Vref, slot reference, 5.0 / 5.5 V | any | 0.433 V | 0.617 V | 0.929 V | any | Pass |
| 48 | Supply current, slot reference, 5.0 / 5.5 V | any | 21.519 uA | 27.896 uA | 37.544 uA | any | Pass |
| 49 | Reference current, slot reference, 5.0 / 5.5 V (reported, never limited) | any | 3.880 uA | 5.000 uA | 6.700 uA | any | Pass |

<!-- CACE TABLE END -->
