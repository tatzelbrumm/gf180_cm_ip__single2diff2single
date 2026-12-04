# slot_16 deck: schematic vs rcx, case by case

Difference rcx - schematic over the 39 cases of the representative subset (written by
`scripts/g2slot/cace_slot16_table.py --compare`).

| Output | Unit | max abs difference | case (param, mode) | schematic | rcx |
| --- | --- | ---: | --- | ---: | ---: |
| Vcm | V | 0.00344 | C_ff_ff_m40C_3v6_5v5_mode01, mode 1 | 1.144 | 1.1406 |
| Vref | V | 0.002518 | B_ff_ss_125C_3v3_5v5_mode01, mode 0 | 0.78317 | 0.78569 |
| Ivdd5 | uA | 3.794 | B_ss_ff_m40C_3v3_5v5_mode01, mode 1 | 238.15 | 234.36 |
| Ivdd3 | nA | 10.39 | C_ff_ff_m40C_3v6_5v5_mode01, mode 1 | 2647.4 | 2637 |
| Iring | uA | 5.45 | B_ss_ff_125C_3v3_5v5_mode01, mode 0 | 1353.7 | 1359.1 |
| Ven_hvd | V | 0.00686 | B_ss_ff_125C_3v3_5v5_mode01, mode 1 | 5.4769 | 5.47 |
