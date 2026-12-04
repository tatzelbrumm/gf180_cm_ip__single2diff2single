# Representative subset: results per case, schematic vs rcx (task V row 3)

Owner, 4 Dec: representative subset instead of the full grid (`../SUBSET.md`: the cases and why). Made by `python3 scripts/l2_output_pad/v_subset_summary.py` from `results/<model>_<part>/parameters/`. Schematic = `design` / `schq`, rcx = `rcx` / `rcxq` (the delivered extraction); tran, thd and enable with the Miller caps in charge form (`../README.md`). Values in the deck's units. FAIL = outside the SPEC limit; '-' = no value (the simulation or the measure gave none).

**295 measure values (both views), 1 outside the limits, 0 without a value.**

- FAIL: ac_load_params__WM (cload 3e-10, rload 1000000000.0) Peak_dB = 4.041 dB on rcx (limit <= 4)

| entry | case | measure | unit | limit | schematic | rcx | verdict |
| --- | --- | --- | --- | --- | ---: | ---: | --- |
| `ac_load_params__T` | cload 1e-11, rload 1000 | f3dB | MHz | >= 1 | 1.559 | 1.41 | pass |
| `ac_load_params__T` | cload 1e-11, rload 1000 | Peak_dB | dB | <= 4 | 1.538e-06 | 2.183e-06 | pass |
| `ac_load_params__T` | cload 1e-11, rload 1000 | PM_eq | ° | none | 86.17 | 86.04 | pass |
| `ac_load_params__T` | cload 1e-11, rload 1000000000.0 | f3dB | MHz | >= 1 | 2.089 | 1.955 | pass |
| `ac_load_params__T` | cload 1e-11, rload 1000000000.0 | Peak_dB | dB | <= 4 | 1.26e-06 | 6.844e-07 | pass |
| `ac_load_params__T` | cload 1e-11, rload 1000000000.0 | PM_eq | ° | none | 84.41 | 84.02 | pass |
| `ac_load_params__T` | cload 5e-11, rload 1000 | f3dB | MHz | >= 1 | 1.713 | 1.549 | pass |
| `ac_load_params__T` | cload 5e-11, rload 1000 | Peak_dB | dB | <= 4 | 1.538e-06 | 2.183e-06 | pass |
| `ac_load_params__T` | cload 5e-11, rload 1000 | PM_eq | ° | none | 81.46 | 81.39 | pass |
| `ac_load_params__T` | cload 5e-11, rload 1000000000.0 | f3dB | MHz | >= 1 | 2.446 | 2.307 | pass |
| `ac_load_params__T` | cload 5e-11, rload 1000000000.0 | Peak_dB | dB | <= 4 | 2.596e-07 | 6.844e-07 | pass |
| `ac_load_params__T` | cload 5e-11, rload 1000000000.0 | PM_eq | ° | none | 76.72 | 76.02 | pass |
| `ac_load_params__T` | cload 1e-10, rload 1000 | f3dB | MHz | >= 1 | 1.914 | 1.73 | pass |
| `ac_load_params__T` | cload 1e-10, rload 1000 | Peak_dB | dB | <= 4 | 5.38e-07 | 1.183e-06 | pass |
| `ac_load_params__T` | cload 1e-10, rload 1000 | PM_eq | ° | none | 75.89 | 75.89 | pass |
| `ac_load_params__T` | cload 1e-10, rload 1000000000.0 | f3dB | MHz | >= 1 | 2.751 | 2.581 | pass |
| `ac_load_params__T` | cload 1e-10, rload 1000000000.0 | Peak_dB | dB | <= 4 | 2.596e-07 | -3.156e-07 | pass |
| `ac_load_params__T` | cload 1e-10, rload 1000000000.0 | PM_eq | ° | none | 68.34 | 67.4 | pass |
| `ac_load_params__T` | cload 3e-10, rload 1000 | f3dB | MHz | >= 1 | 2.081 | 1.886 | pass |
| `ac_load_params__T` | cload 3e-10, rload 1000 | Peak_dB | dB | <= 4 | 0.337 | 0.322 | pass |
| `ac_load_params__T` | cload 3e-10, rload 1000 | PM_eq | ° | none | 59.06 | 59.19 | pass |
| `ac_load_params__T` | cload 3e-10, rload 1000000000.0 | f3dB | MHz | >= 1 | 2.394 | 2.196 | pass |
| `ac_load_params__T` | cload 3e-10, rload 1000000000.0 | Peak_dB | dB | <= 4 | 1.754 | 1.922 | pass |
| `ac_load_params__T` | cload 3e-10, rload 1000000000.0 | PM_eq | ° | none | 48.37 | 47.33 | pass |
| `ac_load_params__W` | cload 1e-11, rload 1000 | f3dB | MHz | >= 1 | 1.483 | 1.34 | pass |
| `ac_load_params__W` | cload 1e-11, rload 1000 | Peak_dB | dB | <= 4 | 2.304e-06 | 2.117e-06 | pass |
| `ac_load_params__W` | cload 1e-11, rload 1000 | PM_eq | ° | none | 85.16 | 84.87 | pass |
| `ac_load_params__W` | cload 1e-11, rload 1000000000.0 | f3dB | MHz | >= 1 | 2.221 | 2.1 | pass |
| `ac_load_params__W` | cload 1e-11, rload 1000000000.0 | Peak_dB | dB | <= 4 | 7.297e-07 | 8.919e-07 | pass |
| `ac_load_params__W` | cload 1e-11, rload 1000000000.0 | PM_eq | ° | none | 82.05 | 81.24 | pass |
| `ac_load_params__W` | cload 5e-11, rload 1000 | f3dB | MHz | >= 1 | 1.662 | 1.498 | pass |
| `ac_load_params__W` | cload 5e-11, rload 1000 | Peak_dB | dB | <= 4 | 1.304e-06 | 2.117e-06 | pass |
| `ac_load_params__W` | cload 5e-11, rload 1000 | PM_eq | ° | none | 79.62 | 79.5 | pass |
| `ac_load_params__W` | cload 5e-11, rload 1000000000.0 | f3dB | MHz | >= 1 | 2.718 | 2.583 | pass |
| `ac_load_params__W` | cload 5e-11, rload 1000000000.0 | Peak_dB | dB | <= 4 | 7.297e-07 | -1.081e-07 | pass |
| `ac_load_params__W` | cload 5e-11, rload 1000000000.0 | PM_eq | ° | none | 71.73 | 70.63 | pass |
| `ac_load_params__W` | cload 1e-10, rload 1000 | f3dB | MHz | >= 1 | 1.876 | 1.691 | pass |
| `ac_load_params__W` | cload 1e-10, rload 1000 | Peak_dB | dB | <= 4 | 1.304e-06 | 1.117e-06 | pass |
| `ac_load_params__W` | cload 1e-10, rload 1000 | PM_eq | ° | none | 73.23 | 73.26 | pass |
| `ac_load_params__W` | cload 1e-10, rload 1000000000.0 | f3dB | MHz | >= 1 | 2.846 | 2.66 | pass |
| `ac_load_params__W` | cload 1e-10, rload 1000000000.0 | Peak_dB | dB | <= 4 | 0.116 | 0.196 | pass |
| `ac_load_params__W` | cload 1e-10, rload 1000000000.0 | PM_eq | ° | none | 61.56 | 60.33 | pass |
| `ac_load_params__W` | cload 3e-10, rload 1000 | f3dB | MHz | >= 1 | 1.892 | 1.716 | pass |
| `ac_load_params__W` | cload 3e-10, rload 1000 | Peak_dB | dB | <= 4 | 0.76 | 0.716 | pass |
| `ac_load_params__W` | cload 3e-10, rload 1000 | PM_eq | ° | none | 55.22 | 55.52 | pass |
| `ac_load_params__W` | cload 3e-10, rload 1000000000.0 | f3dB | MHz | >= 1 | 2.166 | 1.988 | pass |
| `ac_load_params__W` | cload 3e-10, rload 1000000000.0 | Peak_dB | dB | <= 4 | 3.039 | 3.256 | pass |
| `ac_load_params__W` | cload 3e-10, rload 1000000000.0 | PM_eq | ° | none | 41.27 | 40.19 | pass |
| `ac_load_params__WM` | cload 1e-11, rload 1000 | f3dB | MHz | >= 1 | 1.786 | 1.62 | pass |
| `ac_load_params__WM` | cload 1e-11, rload 1000 | Peak_dB | dB | <= 4 | 1.562e-06 | 1.266e-06 | pass |
| `ac_load_params__WM` | cload 1e-11, rload 1000 | PM_eq | ° | none | 84.12 | 83.66 | pass |
| `ac_load_params__WM` | cload 1e-11, rload 1000000000.0 | f3dB | MHz | >= 1 | 2.713 | 2.589 | pass |
| `ac_load_params__WM` | cload 1e-11, rload 1000000000.0 | Peak_dB | dB | <= 4 | 2.807e-07 | 9.041e-07 | pass |
| `ac_load_params__WM` | cload 1e-11, rload 1000000000.0 | PM_eq | ° | none | 80.38 | 79.25 | pass |
| `ac_load_params__WM` | cload 5e-11, rload 1000 | f3dB | MHz | >= 1 | 2.046 | 1.853 | pass |
| `ac_load_params__WM` | cload 5e-11, rload 1000 | Peak_dB | dB | <= 4 | 5.624e-07 | 1.266e-06 | pass |
| `ac_load_params__WM` | cload 5e-11, rload 1000 | PM_eq | ° | none | 77.66 | 77.38 | pass |
| `ac_load_params__WM` | cload 5e-11, rload 1000000000.0 | f3dB | MHz | >= 1 | 3.35 | 3.193 | pass |
| `ac_load_params__WM` | cload 5e-11, rload 1000000000.0 | Peak_dB | dB | <= 4 | 2.807e-07 | -9.587e-08 | pass |
| `ac_load_params__WM` | cload 5e-11, rload 1000000000.0 | PM_eq | ° | none | 68.6 | 67.18 | pass |
| `ac_load_params__WM` | cload 1e-10, rload 1000 | f3dB | MHz | >= 1 | 2.314 | 2.096 | pass |
| `ac_load_params__WM` | cload 1e-10, rload 1000 | Peak_dB | dB | <= 4 | 5.624e-07 | 2.66e-07 | pass |
| `ac_load_params__WM` | cload 1e-10, rload 1000 | PM_eq | ° | none | 70.37 | 70.3 | pass |
| `ac_load_params__WM` | cload 1e-10, rload 1000000000.0 | f3dB | MHz | >= 1 | 3.322 | 3.096 | pass |
| `ac_load_params__WM` | cload 1e-10, rload 1000000000.0 | Peak_dB | dB | <= 4 | 0.446 | 0.604 | pass |
| `ac_load_params__WM` | cload 1e-10, rload 1000000000.0 | PM_eq | ° | none | 57.71 | 56.21 | pass |
| `ac_load_params__WM` | cload 3e-10, rload 1000 | f3dB | MHz | >= 1 | 2.152 | 1.957 | pass |
| `ac_load_params__WM` | cload 3e-10, rload 1000 | Peak_dB | dB | <= 4 | 1.274 | 1.243 | pass |
| `ac_load_params__WM` | cload 3e-10, rload 1000 | PM_eq | ° | none | 51.43 | 51.6 | pass |
| `ac_load_params__WM` | cload 3e-10, rload 1000000000.0 | f3dB | MHz | >= 1 | 2.401 | 2.202 | pass |
| `ac_load_params__WM` | cload 3e-10, rload 1000000000.0 | Peak_dB | dB | <= 4 | 3.763 | 4.041 | rcx FAIL |
| `ac_load_params__WM` | cload 3e-10, rload 1000000000.0 | PM_eq | ° | none | 37.78 | 36.58 | pass |
| `ac_1nF_params__T` | rload 1000 | f3dB | MHz | none | 1.436 | 1.304 | pass |
| `ac_1nF_params__T` | rload 1000 | Peak_dB | dB | none | 4.053 | 4.027 | pass |
| `ac_1nF_params__T` | rload 1000 | PM_eq | ° | none | 36.51 | 36.64 | pass |
| `ac_1nF_params__T` | rload 1000000000.0 | f3dB | MHz | none | 1.489 | 1.356 | pass |
| `ac_1nF_params__T` | rload 1000000000.0 | Peak_dB | dB | none | 6.175 | 6.389 | pass |
| `ac_1nF_params__T` | rload 1000000000.0 | PM_eq | ° | none | 28.36 | 27.66 | pass |
| `ac_1nF_params__W` | rload 1000 | f3dB | MHz | none | 1.249 | 1.137 | pass |
| `ac_1nF_params__W` | rload 1000 | Peak_dB | dB | none | 4.78 | 4.708 | pass |
| `ac_1nF_params__W` | rload 1000 | PM_eq | ° | none | 33.46 | 33.74 | pass |
| `ac_1nF_params__W` | rload 1000000000.0 | f3dB | MHz | none | 1.295 | 1.183 | pass |
| `ac_1nF_params__W` | rload 1000000000.0 | Peak_dB | dB | none | 7.713 | 7.965 | pass |
| `ac_1nF_params__W` | rload 1000000000.0 | PM_eq | ° | none | 23.71 | 23.03 | pass |
| `ac_1nF_params__WM` | rload 1000 | f3dB | MHz | none | 1.373 | 1.251 | pass |
| `ac_1nF_params__WM` | rload 1000 | Peak_dB | dB | none | 5.537 | 5.491 | pass |
| `ac_1nF_params__WM` | rload 1000 | PM_eq | ° | none | 30.63 | 30.79 | pass |
| `ac_1nF_params__WM` | rload 1000000000.0 | f3dB | MHz | none | 1.415 | 1.292 | pass |
| `ac_1nF_params__WM` | rload 1000000000.0 | Peak_dB | dB | none | 8.539 | 8.841 | pass |
| `ac_1nF_params__WM` | rload 1000000000.0 | PM_eq | ° | none | 21.52 | 20.79 | pass |
| `ac_params__T` | - | Acl_dB | dB | >= -6.2 <= -5.85 | -6.021 | -6.021 | pass |
| `ac_params__T` | - | f3dB | MHz | >= 1 | 1.914 | 1.73 | pass |
| `ac_params__T` | - | Peak_dB | dB | <= 1 | 5.38e-07 | 1.183e-06 | pass |
| `ac_params__T` | - | PM_eq | ° | >= 60 | 75.89 | 75.89 | pass |
| `ac_params__T` | - | PSRR_1k | dB | >= 60 | 70.57 | 70.08 | pass |
| `ac_params__T` | - | PSRR_100k | dB | >= 25 | 30.58 | 30.09 | pass |
| `ac_params__T` | - | CMRR_1k | dB | >= 70 | 114.6 | 105.9 | pass |
| `ac_params__T` | - | Zout_1k | Ω | <= 10 | 0.176 | 0.206 | pass |
| `ac_params__T` | - | Zout_1M | Ω | <= 300 | 140.9 | 166.9 | pass |
| `ac_params__WM` | - | Acl_dB | dB | >= -6.2 <= -5.85 | -6.022 | -6.022 | pass |
| `ac_params__WM` | - | f3dB | MHz | >= 1 | 2.314 | 2.096 | pass |
| `ac_params__WM` | - | Peak_dB | dB | <= 1 | 5.624e-07 | 2.66e-07 | pass |
| `ac_params__WM` | - | PM_eq | ° | >= 60 | 70.37 | 70.3 | pass |
| `ac_params__WM` | - | PSRR_1k | dB | >= 60 | 72.2 | 71.73 | pass |
| `ac_params__WM` | - | PSRR_100k | dB | >= 25 | 32.21 | 31.73 | pass |
| `ac_params__WM` | - | CMRR_1k | dB | >= 70 | 111.8 | 103.5 | pass |
| `ac_params__WM` | - | Zout_1k | Ω | <= 10 | 0.256 | 0.279 | pass |
| `ac_params__WM` | - | Zout_1M | Ω | <= 300 | 171.2 | 203.1 | pass |
| `ac_params__FM` | - | Acl_dB | dB | >= -6.2 <= -5.85 | -6.108 | -6.11 | pass |
| `ac_params__FM` | - | f3dB | MHz | >= 1 | 1.626 | 1.466 | pass |
| `ac_params__FM` | - | Peak_dB | dB | <= 1 | 1.039e-06 | 1.831e-06 | pass |
| `ac_params__FM` | - | PM_eq | ° | >= 60 | 77.34 | 77.33 | pass |
| `ac_params__FM` | - | PSRR_1k | dB | >= 60 | 65.5 | 65.08 | pass |
| `ac_params__FM` | - | PSRR_100k | dB | >= 25 | 29.53 | 28.96 | pass |
| `ac_params__FM` | - | CMRR_1k | dB | >= 70 | 90.27 | 89.05 | pass |
| `ac_params__FM` | - | Zout_1k | Ω | <= 10 | 9.514 | 9.705 | pass |
| `ac_params__FM` | - | Zout_1M | Ω | <= 300 | 166.9 | 197.5 | pass |
| `ac_params__FS` | - | Acl_dB | dB | >= -6.2 <= -5.85 | -6.021 | -6.021 | pass |
| `ac_params__FS` | - | f3dB | MHz | >= 1 | 1.493 | 1.347 | pass |
| `ac_params__FS` | - | Peak_dB | dB | <= 1 | 1.763e-06 | 1.79e-06 | pass |
| `ac_params__FS` | - | PM_eq | ° | >= 60 | 79.5 | 79.69 | pass |
| `ac_params__FS` | - | PSRR_1k | dB | >= 60 | 68.9 | 68.42 | pass |
| `ac_params__FS` | - | PSRR_100k | dB | >= 25 | 28.92 | 28.44 | pass |
| `ac_params__FS` | - | CMRR_1k | dB | >= 70 | 115.1 | 107.1 | pass |
| `ac_params__FS` | - | Zout_1k | Ω | <= 10 | 0.189 | 0.222 | pass |
| `ac_params__FS` | - | Zout_1M | Ω | <= 300 | 142.5 | 165.9 | pass |
| `tran_params__T` | - | SR_rise | V/us | >= 1 | 2.255 | not run | pass |
| `tran_params__T` | - | SR_fall | V/us | >= 1 | 2.256 | not run | pass |
| `tran_params__T` | - | Overshoot | % | <= 15 | -4e-07 | not run | pass |
| `tran_params__T` | - | ts_rise | us | <= 1 | 0.3669 | not run | pass |
| `tran_params__T` | - | ts_fall | us | <= 1 | 0.3733 | not run | pass |
| `tran_params__W` | - | SR_rise | V/us | >= 1 | 2.514 | not run | pass |
| `tran_params__W` | - | SR_fall | V/us | >= 1 | 2.89 | not run | pass |
| `tran_params__W` | - | Overshoot | % | <= 15 | 0.103 | not run | pass |
| `tran_params__W` | - | ts_rise | us | <= 1 | 0.8001 | not run | pass |
| `tran_params__W` | - | ts_fall | us | <= 1 | 0.4651 | not run | pass |
| `tran_params__C` | - | SR_rise | V/us | >= 1 | 1.739 | not run | pass |
| `tran_params__C` | - | SR_fall | V/us | >= 1 | 1.792 | not run | pass |
| `tran_params__C` | - | Overshoot | % | <= 15 | -1e-07 | not run | pass |
| `tran_params__C` | - | ts_rise | us | <= 1 | 0.4835 | not run | pass |
| `tran_params__C` | - | ts_fall | us | <= 1 | 0.4615 | not run | pass |
| `tran_params__WM` | - | SR_rise | V/us | >= 1 | 2.981 | not run | pass |
| `tran_params__WM` | - | SR_fall | V/us | >= 1 | 3.487 | not run | pass |
| `tran_params__WM` | - | Overshoot | % | <= 15 | 0.136 | not run | pass |
| `tran_params__WM` | - | ts_rise | us | <= 1 | 0.7636 | not run | pass |
| `tran_params__WM` | - | ts_fall | us | <= 1 | 0.5914 | not run | pass |
| `tran_params__FM` | - | SR_rise | V/us | >= 1 | 1.543 | not run | pass |
| `tran_params__FM` | - | SR_fall | V/us | >= 1 | 1.58 | not run | pass |
| `tran_params__FM` | - | Overshoot | % | <= 15 | -5e-07 | not run | pass |
| `tran_params__FM` | - | ts_rise | us | <= 1 | 0.5403 | not run | pass |
| `tran_params__FM` | - | ts_fall | us | <= 1 | 0.5178 | not run | pass |
| `thd_params__T` | - | THD | dB | <= -35 | -66.5 | not run | pass |
| `thd_params__T` | - | Vout_amp | V | none | 0.75 | not run | pass |
| `thd_params__W` | - | THD | dB | <= -35 | -65.33 | not run | pass |
| `thd_params__W` | - | Vout_amp | V | none | 0.75 | not run | pass |
| `thd_params__FM` | - | THD | dB | <= -35 | -56.3 | not run | pass |
| `thd_params__FM` | - | Vout_amp | V | none | 0.745 | not run | pass |
| `enable_3v3_params__T` | - | t_on | us | <= 5 | 1.066 | not run | pass |
| `enable_3v3_params__T` | - | Glitch_max | mV | <= 400 | 1.094 | not run | pass |
| `enable_3v3_params__T` | - | Glitch_min | mV | >= -400 | -114.4 | not run | pass |
| `enable_3v3_params__T` | - | Iio_end | uA | >= 200 <= 400 | 304.3 | not run | pass |
| `enable_3v3_params__C` | - | t_on | us | <= 5 | 1.081 | not run | pass |
| `enable_3v3_params__C` | - | Glitch_max | mV | <= 400 | 0.8075 | not run | pass |
| `enable_3v3_params__C` | - | Glitch_min | mV | >= -400 | -181.4 | not run | pass |
| `enable_3v3_params__C` | - | Iio_end | uA | >= 200 <= 400 | 286.8 | not run | pass |
| `enable_5v0_params__F` | - | t_on | us | <= 5 | 1.35 | not run | pass |
| `enable_5v0_params__F` | - | Glitch_max | mV | <= 400 | 1.595 | not run | pass |
| `enable_5v0_params__F` | - | Glitch_min | mV | >= -400 | -28.92 | not run | pass |
| `enable_5v0_params__F` | - | Iio_end | uA | >= 200 <= 606 | 338.5 | not run | pass |
| `dc_3v3_params__T` | - | Gain |  | >= 0.49 <= 0.51 | not run | not run | pass |
| `dc_3v3_params__T` | - | Vos_out | mV | >= -5 <= 5 | not run | not run | pass |
| `dc_3v3_params__T` | - | INL | mV | <= 10 | not run | not run | pass |
| `dc_3v3_params__T` | - | Iio | uA | <= 400 | not run | not run | pass |
| `dc_3v3_params__T` | - | Icore | nA | <= 100 | not run | not run | pass |
| `dc_3v3_params__T` | - | IqP | uA | >= 150 <= 300 | not run | not run | pass |
| `dc_3v3_params__T` | - | IqN | uA | >= 150 <= 300 | not run | not run | pass |
| `dc_3v3_params__T` | - | Imin | uA | >= 30 | not run | not run | pass |
| `dc_3v3_params__FM` | - | Gain |  | >= 0.49 <= 0.51 | not run | not run | pass |
| `dc_3v3_params__FM` | - | Vos_out | mV | >= -5 <= 5 | not run | not run | pass |
| `dc_3v3_params__FM` | - | INL | mV | <= 10 | not run | not run | pass |
| `dc_3v3_params__FM` | - | Iio | uA | <= 400 | not run | not run | pass |
| `dc_3v3_params__FM` | - | Icore | nA | <= 100 | not run | not run | pass |
| `dc_3v3_params__FM` | - | IqP | uA | >= 150 <= 300 | not run | not run | pass |
| `dc_3v3_params__FM` | - | IqN | uA | >= 150 <= 300 | not run | not run | pass |
| `dc_3v3_params__FM` | - | Imin | uA | >= 30 | not run | not run | pass |
| `dc_3v0_params__C` | - | Gain |  | >= 0.49 <= 0.51 | not run | not run | pass |
| `dc_3v0_params__C` | - | Vos_out | mV | >= -5 <= 5 | not run | not run | pass |
| `dc_3v0_params__C` | - | INL | mV | none | not run | not run | pass |
| `dc_3v0_params__C` | - | Iio | uA | <= 400 | not run | not run | pass |
| `dc_3v0_params__C` | - | Icore | nA | <= 100 | not run | not run | pass |
| `dc_3v0_params__C` | - | IqP | uA | >= 150 <= 300 | not run | not run | pass |
| `dc_3v0_params__C` | - | IqN | uA | >= 150 <= 300 | not run | not run | pass |
| `dc_3v0_params__C` | - | Imin | uA | >= 30 | not run | not run | pass |
| `dc_5v0_params__SF` | - | Gain |  | >= 0.49 <= 0.51 | not run | not run | pass |
| `dc_5v0_params__SF` | - | Vos_out | mV | >= -5 <= 5 | not run | not run | pass |
| `dc_5v0_params__SF` | - | INL | mV | <= 10 | not run | not run | pass |
| `dc_5v0_params__SF` | - | Iio | uA | <= 606 | not run | not run | pass |
| `dc_5v0_params__SF` | - | Icore | nA | <= 100 | not run | not run | pass |
| `dc_5v0_params__SF` | - | IqP | uA | >= 150 <= 300 | not run | not run | pass |
| `dc_5v0_params__SF` | - | IqN | uA | >= 150 <= 300 | not run | not run | pass |
| `dc_5v0_params__SF` | - | Imin | uA | >= 30 | not run | not run | pass |
| `dc_iref_params__W` | - | Gain |  | >= 0.49 <= 0.51 | not run | not run | pass |
| `dc_iref_params__W` | - | IqP | uA | >= 120 <= 350 | not run | not run | pass |
| `dc_iref_params__W` | - | IqN | uA | >= 120 <= 350 | not run | not run | pass |
| `dc_iref_params__W` | - | Iio | uA | none | not run | not run | pass |
| `noise_params__T` | - | En_1k | nV/rtHz | <= 1000 | not run | not run | pass |
| `noise_params__T` | - | En_100k | nV/rtHz | <= 200 | not run | not run | pass |
| `noise_params__T` | - | Vn_int | uV | <= 300 | not run | not run | pass |
| `noise_params__C` | - | En_1k | nV/rtHz | <= 1000 | not run | not run | pass |
| `noise_params__C` | - | En_100k | nV/rtHz | <= 200 | not run | not run | pass |
| `noise_params__C` | - | Vn_int | uV | <= 300 | not run | not run | pass |
| `drive_3v3_params__W` | - | Vout_max | V | >= 3 | not run | not run | pass |
| `drive_3v3_params__W` | - | Vout_min | V | <= 0.9 | not run | not run | pass |
| `drive_3v3_params__W` | - | Isc_src | mA | >= 20 | not run | not run | pass |
| `drive_3v3_params__W` | - | Isc_snk | mA | >= 20 | not run | not run | pass |
| `drive_3v3_params__C` | - | Vout_max | V | >= 3 | not run | not run | pass |
| `drive_3v3_params__C` | - | Vout_min | V | <= 0.9 | not run | not run | pass |
| `drive_3v3_params__C` | - | Isc_src | mA | >= 20 | not run | not run | pass |
| `drive_3v3_params__C` | - | Isc_snk | mA | >= 20 | not run | not run | pass |
| `drive_5v0_params__F` | - | Vout_max | V | >= 4.545 | not run | not run | pass |
| `drive_5v0_params__F` | - | Vout_min | V | <= 1.364 | not run | not run | pass |
| `drive_5v0_params__F` | - | Isc_src | mA | >= 20 | not run | not run | pass |
| `drive_5v0_params__F` | - | Isc_snk | mA | >= 20 | not run | not run | pass |
| `drive_5v0_params__W` | - | Vout_max | V | >= 4.545 | not run | not run | pass |
| `drive_5v0_params__W` | - | Vout_min | V | <= 1.364 | not run | not run | pass |
| `drive_5v0_params__W` | - | Isc_src | mA | >= 20 | not run | not run | pass |
| `drive_5v0_params__W` | - | Isc_snk | mA | >= 20 | not run | not run | pass |
| `pd_5v0_params__F` | - | Iio_pd | nA | <= 1515 | not run | not run | pass |
| `pd_5v0_params__F` | - | Icore_pd | nA | <= 100 | not run | not run | pass |
| `pd_5v0_params__F` | - | Ipad_pd | nA | >= -100 <= 100 | not run | not run | pass |
| `pd_3v3_params__F` | - | Iio_pd | nA | <= 1000 | not run | not run | pass |
| `pd_3v3_params__F` | - | Icore_pd | nA | <= 100 | not run | not run | pass |
| `pd_3v3_params__F` | - | Ipad_pd | nA | >= -100 <= 100 | not run | not run | pass |
| `range_params__W` | - | Gain |  | none | not run | not run | pass |
| `range_params__W` | - | Vos_out | mV | none | not run | not run | pass |
| `range_params__W` | - | INL | mV | none | not run | not run | pass |
| `range_params__W` | - | IqP | uA | none | not run | not run | pass |
