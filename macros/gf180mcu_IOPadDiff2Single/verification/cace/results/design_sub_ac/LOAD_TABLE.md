# Stability against the load, model `design`, part `sub_ac` (task V row 3)

Made by `python3 scripts/l2_output_pad/v_load_table.py design` from the per-case tables of `results/design_sub_ac/parameters/` (ac_load_params, ac_1nF_params, ac_params). Each load over the corners of that part (the subset: SUBSET.md) and the groups' supplies. Limits (SPEC.md): PM_eq >= 60 deg (ac_params, 1 kOhm and 100 pF); peaking <= 4 dB (ac_load) / <= 1 dB (ac_params); f3dB >= 1 MHz. 'no value' = the measure gave none.

| cload | rload | cases | PM_eq min (deg) | PM_eq max | Peak max (dB) | f3dB min (MHz) | f3dB max | no value | worst PM case |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 10 pF | 1 kOhm | 3 | 84.1 | 86.2 | 2.3e-06 | 1.48 | 1.79 | 0 | ac_load__WM:  |
| 10 pF | open (1 GOhm) | 3 | 80.4 | 84.4 | 1.26e-06 | 2.09 | 2.71 | 0 | ac_load__WM:  |
| 50 pF | 1 kOhm | 3 | 77.7 | 81.5 | 1.54e-06 | 1.66 | 2.05 | 0 | ac_load__WM:  |
| 50 pF | open (1 GOhm) | 3 | 68.6 | 76.7 | 7.3e-07 | 2.45 | 3.35 | 0 | ac_load__WM:  |
| 100 pF | 1 kOhm | 7 | 70.4 | 79.5 | 1.76e-06 | 1.49 | 2.31 | 0 | ac_load__WM:  |
| 100 pF | open (1 GOhm) | 3 | 57.7 | 68.3 | 0.446 | 2.75 | 3.32 | 0 | ac_load__WM:  |
| 300 pF | 1 kOhm | 3 | 51.4 | 59.1 | 1.27 | 1.89 | 2.15 | 0 | ac_load__WM:  |
| 300 pF | open (1 GOhm) | 3 | 37.8 | 48.4 | 3.76 | 2.17 | 2.4 | 0 | ac_load__WM:  |
| 1 nF | 1 kOhm | 3 | 30.6 | 36.5 | 5.54 | 1.25 | 1.44 | 0 | ac_1nF__WM:  |
| 1 nF | open (1 GOhm) | 3 | 21.5 | 28.4 | 8.54 | 1.29 | 1.49 | 0 | ac_1nF__WM:  |
