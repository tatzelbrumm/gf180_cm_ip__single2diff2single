# Tracking comparison, model `ideal`

Written by `python3 scripts/acceptance/tracking_table.py --model ideal` from the CACE summaries.
Spread = (max - min) / typ over the joint corners. With the behavioural models the pads have no corner dependence of their own, so the ideal-5-uA column shows zero spread and the slot-reference column shows only what the placeholder current (unit resistor of the same corner) does to them: the tables prove the decks, not a design.

### Input pad

Source: `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/ideal/summary.md` (parameters `track_ideal_*`, `track_ref_*`; joint corners corner_mos x corner_r x temp x supply).

| Supply | Quantity | ideal 5 uA: min / typ / max | spread | slot reference: min / typ / max | spread |
| --- | --- | --- | ---: | --- | ---: |
| 3.0 / 3.3 V | Gain | 2.00001 / 2.00001 / 2.00001 | 0.0 % | 2.00001 / 2.00001 / 2.00001 | 0.0 % |
| 3.0 / 3.3 V | Bandwidth | 4.243 / 4.243 / 4.243 MHz | 0.0 % | 3.292 / 4.243 / 5.685 MHz | 56.4 % |
| 3.0 / 3.3 V | Usable input swing (linear to 1 mV) | 2.006 / 2.006 / 2.006 V | 0.0 % | 2.006 / 2.006 / 2.006 V | 0.0 % |
| 3.0 / 3.3 V | Phase margin (equivalent) | 65.525 / 65.525 / 65.525 ° | 0.0 % | 65.522 / 65.523 / 65.527 ° | 0.0 % |
| 3.0 / 3.3 V | Ring current | 80.001 / 80.001 / 80.001 uA | 0.0 % | 62.085 / 80.004 / 107.201 uA | 56.4 % |
| 3.0 / 3.3 V | Reference current itself | 5 / 5 / 5 uA | 0.0 % | 3.88 / 5 / 6.7 uA | 56.4 % |
| 5.0 / 5.5 V | Gain | 2 / 2 / 2.00001 | 0.0 % | 2 / 2 / 2.00001 | 0.0 % |
| 5.0 / 5.5 V | Bandwidth | 4.243 / 4.243 / 4.243 MHz | 0.0 % | 3.292 / 4.243 / 5.685 MHz | 56.4 % |
| 5.0 / 5.5 V | Usable input swing (linear to 1 mV) | 2.008 / 2.008 / 2.009 V | 0.0 % | 2.008 / 2.008 / 2.009 V | 0.0 % |
| 5.0 / 5.5 V | Phase margin (equivalent) | 65.525 / 65.525 / 65.525 ° | 0.0 % | 65.522 / 65.523 / 65.527 ° | 0.0 % |
| 5.0 / 5.5 V | Ring current | 80.001 / 80.001 / 80.001 uA | 0.0 % | 62.085 / 80.004 / 107.201 uA | 56.4 % |
| 5.0 / 5.5 V | Reference current itself | 5 / 5 / 5 uA | 0.0 % | 3.88 / 5 / 6.7 uA | 56.4 % |

### Output pad

Source: `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/ideal/summary.md` (parameters `track_ideal_*`, `track_ref_*`; joint corners corner_mos x corner_r x temp x supply).

| Supply | Quantity | ideal 5 uA: min / typ / max | spread | slot reference: min / typ / max | spread |
| --- | --- | --- | ---: | --- | ---: |
| 3.0 / 3.3 V | Gain | 0.4995 / 0.499501 / 0.499501 | 0.0 % | 0.4995 / 0.499501 / 0.499501 | 0.0 % |
| 3.0 / 3.3 V | Bandwidth | 4.243 / 4.243 / 4.243 MHz | 0.0 % | 3.292 / 4.243 / 5.685 MHz | 56.4 % |
| 3.0 / 3.3 V | Usable output swing (within 10 mV of the line) | 2.518 / 2.667 / 2.817 V | 11.2 % | 2.518 / 2.667 / 2.817 V | 11.2 % |
| 3.0 / 3.3 V | Phase margin (equivalent) | 65.558 / 65.558 / 65.558 ° | 0.0 % | 65.549 / 65.558 / 65.564 ° | 0.0 % |
| 3.0 / 3.3 V | Ring current | 280.047 / 280.049 / 280.05 uA | 0.0 % | 217.343 / 280.06 / 375.251 uA | 56.4 % |
| 3.0 / 3.3 V | Output-stage quiescent current | 200.046 / 200.048 / 200.049 uA | 0.0 % | 155.257 / 200.055 / 268.05 uA | 56.4 % |
| 3.0 / 3.3 V | Reference current itself | 5 / 5 / 5 uA | 0.0 % | 3.88 / 5 / 6.7 uA | 56.4 % |
| 5.0 / 5.5 V | Gain | 0.4995 / 0.499501 / 0.499501 | 0.0 % | 0.4995 / 0.499501 / 0.499501 | 0.0 % |
| 5.0 / 5.5 V | Bandwidth | 4.243 / 4.243 / 4.243 MHz | 0.0 % | 3.292 / 4.243 / 5.685 MHz | 56.4 % |
| 5.0 / 5.5 V | Usable output swing (within 10 mV of the line) | 2.907 / 2.907 / 2.907 V | 0.0 % | 2.907 / 2.907 / 2.907 V | 0.0 % |
| 5.0 / 5.5 V | Phase margin (equivalent) | 65.558 / 65.558 / 65.558 ° | 0.0 % | 65.549 / 65.558 / 65.564 ° | 0.0 % |
| 5.0 / 5.5 V | Ring current | 280.067 / 280.07 / 280.072 uA | 0.0 % | 217.363 / 280.081 / 375.273 uA | 56.4 % |
| 5.0 / 5.5 V | Output-stage quiescent current | 200.066 / 200.068 / 200.071 uA | 0.0 % | 155.277 / 200.077 / 268.072 uA | 56.4 % |
| 5.0 / 5.5 V | Reference current itself | 5 / 5 / 5 uA | 0.0 % | 3.88 / 5 / 6.7 uA | 56.4 % |

### Replica bias

Source: `macros/slot_16/verification/acceptance/pad_ref_rb/results/ideal/summary.md` (parameters `track_ideal_*`, `track_ref_*`; joint corners corner_mos x corner_r x temp x supply).

| Supply | Quantity | ideal 5 uA: min / typ / max | spread | slot reference: min / typ / max | spread |
| --- | --- | --- | ---: | --- | ---: |
| 3.0 / 3.3 V | Vcm | 1.25 / 1.25 / 1.25 V | 0.0 % | 1.244 / 1.25 / 1.258 V | 1.1 % |
| 3.0 / 3.3 V | Vref | 0.41 / 0.49 / 0.608 V | 40.4 % | 0.405 / 0.49 / 0.618 V | 43.5 % |
| 3.0 / 3.3 V | Supply current | 20 / 20 / 20 uA | 0.0 % | 15.521 / 20.001 / 26.8 uA | 56.4 % |
| 3.0 / 3.3 V | Reference current | 5 / 5 / 5 uA | 0.0 % | 3.88 / 5 / 6.7 uA | 56.4 % |
| 5.0 / 5.5 V | Vcm | 1.25 / 1.25 / 1.25 V | 0.0 % | 1.244 / 1.25 / 1.258 V | 1.1 % |
| 5.0 / 5.5 V | Vref | 0.41 / 0.49 / 0.608 V | 40.4 % | 0.405 / 0.49 / 0.618 V | 43.5 % |
| 5.0 / 5.5 V | Supply current | 20 / 20 / 20 uA | 0.0 % | 15.521 / 20.001 / 26.8 uA | 56.4 % |
| 5.0 / 5.5 V | Reference current | 5 / 5 / 5 uA | 0.0 % | 3.88 / 5 / 6.7 uA | 56.4 % |

### Round trip

Source: `macros/slot_16/verification/acceptance/roundtrip/results/ideal/summary.md` (parameters `track_ideal_*`, `track_ref_*`; joint corners corner_mos x corner_r x temp x supply).

| Supply | Quantity | ideal 5 uA: min / typ / max | spread | slot reference: min / typ / max | spread |
| --- | --- | --- | ---: | --- | ---: |
| 3.0 / 3.3 V | Round-trip gain | 0.999 / 0.999 / 0.999 | 0.0 % | 0.999 / 0.999 / 0.999 | 0.0 % |
| 3.0 / 3.3 V | Round-trip bandwidth | 3.399 / 3.399 / 3.399 MHz | 0.0 % | 2.638 / 3.399 / 4.556 MHz | 56.4 % |
| 3.0 / 3.3 V | Usable input swing (within 2 mV of the line) | 1.557 / 1.557 / 1.557 V | 0.0 % | 1.557 / 1.557 / 1.557 V | 0.0 % |
| 3.0 / 3.3 V | Ring current, both pads | 360.077 / 360.08 / 360.083 uA | 0.0 % | 279.457 / 360.093 / 482.483 uA | 56.4 % |
| 3.0 / 3.3 V | Reference current itself | 5 / 5 / 5 uA | 0.0 % | 3.88 / 5 / 6.7 uA | 56.4 % |
| 5.0 / 5.5 V | Round-trip gain | 0.999005 / 0.999005 / 0.999005 | 0.0 % | 0.999005 / 0.999005 / 0.999005 | 0.0 % |
| 5.0 / 5.5 V | Round-trip bandwidth | 3.399 / 3.399 / 3.399 MHz | 0.0 % | 2.638 / 3.399 / 4.556 MHz | 56.4 % |
| 5.0 / 5.5 V | Usable input swing (within 2 mV of the line) | 1.817 / 1.817 / 1.817 V | 0.0 % | 1.817 / 1.817 / 1.817 V | 0.0 % |
| 5.0 / 5.5 V | Ring current, both pads | 360.002 / 360.002 / 360.002 uA | 0.0 % | 279.382 / 360.016 / 482.402 uA | 56.4 % |
| 5.0 / 5.5 V | Reference current itself | 5 / 5 / 5 uA | 0.0 % | 3.88 / 5 / 6.7 uA | 56.4 % |
