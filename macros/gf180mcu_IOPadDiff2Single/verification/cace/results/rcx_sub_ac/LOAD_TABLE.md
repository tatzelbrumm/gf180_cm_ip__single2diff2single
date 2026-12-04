# Stability against the load, model `rcx`, part `sub_ac` (task V row 3)

Made by `python3 scripts/l2_output_pad/v_load_table.py rcx` from the per-case tables of `results/rcx_sub_ac/parameters/` (ac_load_params, ac_1nF_params, ac_params). Each load over the corners of that part (the subset: SUBSET.md) and the groups' supplies. Limits (SPEC.md): PM_eq >= 60 deg (ac_params, 1 kOhm and 100 pF); peaking <= 4 dB (ac_load) / <= 1 dB (ac_params); f3dB >= 1 MHz. 'no value' = the measure gave none.

| cload | rload | cases | PM_eq min (deg) | PM_eq max | Peak max (dB) | f3dB min (MHz) | f3dB max | no value | worst PM case |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 10 pF | 1 kOhm | 3 | 83.7 | 86 | 2.18e-06 | 1.34 | 1.62 | 0 | ac_load__WM:  |
| 10 pF | open (1 GOhm) | 3 | 79.3 | 84 | 9.04e-07 | 1.95 | 2.59 | 0 | ac_load__WM:  |
| 50 pF | 1 kOhm | 3 | 77.4 | 81.4 | 2.18e-06 | 1.5 | 1.85 | 0 | ac_load__WM:  |
| 50 pF | open (1 GOhm) | 3 | 67.2 | 76 | 6.84e-07 | 2.31 | 3.19 | 0 | ac_load__WM:  |
| 100 pF | 1 kOhm | 7 | 70.3 | 79.7 | 1.83e-06 | 1.35 | 2.1 | 0 | ac_load__WM:  |
| 100 pF | open (1 GOhm) | 3 | 56.2 | 67.4 | 0.604 | 2.58 | 3.1 | 0 | ac_load__WM:  |
| 300 pF | 1 kOhm | 3 | 51.6 | 59.2 | 1.24 | 1.72 | 1.96 | 0 | ac_load__WM:  |
| 300 pF | open (1 GOhm) | 3 | 36.6 | 47.3 | 4.04 | 1.99 | 2.2 | 0 | ac_load__WM:  |
| 1 nF | 1 kOhm | 3 | 30.8 | 36.6 | 5.49 | 1.14 | 1.3 | 0 | ac_1nF__WM:  |
| 1 nF | open (1 GOhm) | 3 | 20.8 | 27.7 | 8.84 | 1.18 | 1.36 | 0 | ac_1nF__WM:  |
