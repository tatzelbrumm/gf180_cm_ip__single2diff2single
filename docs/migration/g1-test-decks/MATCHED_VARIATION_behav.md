# Matched-variation exploration, model `behav`

Written by `python3 scripts/acceptance/matched_report.py --model behav` from `macros/slot_16/verification/acceptance/matched/results/behav/parameters/*.md` (every run with its conditions). Overall limits from docs/SPEC.md: Gain_s2d 1.99..2.01, f3dB_s2d 1000000.0.., PM_s2d 60.., Gain_d2s 0.49..0.51, PM_d2s 60.., IqP 0.00015..0.0003, Gain_rt 0.975..1.025, f3dB_rt 640000.0.., Err_rt ..0.0065.

## matched_params

180 runs, overall limits failed in 45.

| Quantity | min | max | spread (max-min)/mean |
| --- | ---: | ---: | ---: |
| Iref | 3.88e-06 | 6.7e-06 | 54.8 % |
| IR | 0.76 | 0.76 | 0.0 % |
| Vcm | 1.244 | 1.258 | 1.1 % |
| Vref | 0.405 | 0.618 | 42.3 % |
| f3dB_s2d (limited) | 4.243e+06 | 4.243e+06 | 0.0 % |
| Swing_s2d | 0.933 | 1 | 6.7 % |
| PM_s2d (limited) | 65.51 | 65.51 | 0.0 % |
| Iq_s2d | 6.209e-05 | 0.0001072 | 54.8 % |
| PM_d2s (limited) | 65.49 | 65.49 | 0.0 % |
| IqP (limited) | 0.0001552 | 0.000268 | 54.8 % |
| Iq_d2s | 0.0002173 | 0.0003752 | 54.8 % |
| Hdrm_s2d | 1.15 | 3.735 | 108.6 % |
| Gain_s2d (limited) | 2 | 2 | 0.0 % |
| f3dB_s2d (limited) | 4.243e+06 | 4.243e+06 | 0.0 % |
| PM_s2d (limited) | 65.51 | 65.51 | 0.0 % |
| Gain_d2s (limited) | 0.5 | 0.5 | 0.0 % |
| PM_d2s (limited) | 65.49 | 65.49 | 0.0 % |
| IqP (limited) | 0.0001552 | 0.000268 | 54.8 % |
| Gain_rt (limited) | 1 | 1 | 0.0 % |
| f3dB_rt (limited) | 3.403e+06 | 3.403e+06 | 0.0 % |
| Err_rt (limited) | 7.598e-05 | 0.04344 | 913.3 % |

Runs that fail an overall limit (conditions; failed quantities with value):

- corner_mos typical, corner_r ff, vdd 3.0, temp -40: Err_rt 6.851e-03; Iref 5.818e-06, IR 0.760, Vref 0.413, Hdrm_s2d 1.170
- corner_mos ff, corner_r ff, vdd 3.0, temp -40: Err_rt 6.851e-03; Iref 5.818e-06, IR 0.760, Vref 0.413, Hdrm_s2d 1.170
- corner_mos ss, corner_r ff, vdd 3.0, temp -40: Err_rt 6.851e-03; Iref 5.818e-06, IR 0.760, Vref 0.413, Hdrm_s2d 1.170
- corner_mos sf, corner_r ff, vdd 3.0, temp -40: Err_rt 6.851e-03; Iref 5.818e-06, IR 0.760, Vref 0.413, Hdrm_s2d 1.170
- corner_mos fs, corner_r ff, vdd 3.0, temp -40: Err_rt 6.851e-03; Iref 5.818e-06, IR 0.760, Vref 0.413, Hdrm_s2d 1.170
- corner_mos typical, corner_r typical, vdd 3.0, temp 125: Err_rt 1.668e-02; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- corner_mos ff, corner_r typical, vdd 3.0, temp 125: Err_rt 1.668e-02; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- corner_mos ss, corner_r typical, vdd 3.0, temp 125: Err_rt 1.668e-02; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- corner_mos sf, corner_r typical, vdd 3.0, temp 125: Err_rt 1.668e-02; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- corner_mos fs, corner_r typical, vdd 3.0, temp 125: Err_rt 1.668e-02; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- corner_mos typical, corner_r ff, vdd 3.0, temp 125: Err_rt 4.344e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.189
- corner_mos ff, corner_r ff, vdd 3.0, temp 125: Err_rt 4.344e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.189
- corner_mos ss, corner_r ff, vdd 3.0, temp 125: Err_rt 4.344e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.189
- corner_mos sf, corner_r ff, vdd 3.0, temp 125: Err_rt 4.344e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.189
- corner_mos fs, corner_r ff, vdd 3.0, temp 125: Err_rt 4.344e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.189
- corner_mos typical, corner_r typical, vdd 3.3, temp 125: Err_rt 9.871e-03; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.445
- corner_mos ff, corner_r typical, vdd 3.3, temp 125: Err_rt 9.871e-03; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.445
- corner_mos ss, corner_r typical, vdd 3.3, temp 125: Err_rt 9.871e-03; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.445
- corner_mos sf, corner_r typical, vdd 3.3, temp 125: Err_rt 9.871e-03; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.445
- corner_mos fs, corner_r typical, vdd 3.3, temp 125: Err_rt 9.871e-03; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.445
- corner_mos typical, corner_r ff, vdd 3.3, temp 125: Err_rt 1.801e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.438
- corner_mos ff, corner_r ff, vdd 3.3, temp 125: Err_rt 1.801e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.438
- corner_mos ss, corner_r ff, vdd 3.3, temp 125: Err_rt 1.801e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.438
- corner_mos sf, corner_r ff, vdd 3.3, temp 125: Err_rt 1.801e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.438
- ... and 21 more (see the parameter file)

## const5u_params

180 runs, overall limits failed in 80.

| Quantity | min | max | spread (max-min)/mean |
| --- | ---: | ---: | ---: |
| Iref | 5e-06 | 5e-06 | 0.0 % |
| IR | 0.567 | 0.98 | 54.2 % |
| Vcm | 1.25 | 1.25 | 0.0 % |
| Vref | 0.41 | 0.608 | 39.4 % |
| f3dB_s2d (limited) | 3.166e+06 | 5.467e+06 | 54.1 % |
| Swing_s2d | 0.841 | 1 | 16.5 % |
| PM_s2d (limited) | 65.51 | 65.52 | 0.0 % |
| Iq_s2d | 8e-05 | 8e-05 | 0.0 % |
| PM_d2s (limited) | 65.48 | 65.5 | 0.0 % |
| IqP (limited) | 0.0002 | 0.0002 | 0.0 % |
| Iq_d2s | 0.00028 | 0.00028 | 0.0 % |
| Hdrm_s2d | 1.15 | 3.797 | 109.8 % |
| Gain_s2d (limited) | 2 | 2 | 0.0 % |
| f3dB_s2d (limited) | 3.166e+06 | 5.467e+06 | 54.1 % |
| PM_s2d (limited) | 65.51 | 65.52 | 0.0 % |
| Gain_d2s (limited) | 0.5 | 0.5 | 0.0 % |
| PM_d2s (limited) | 65.48 | 65.5 | 0.0 % |
| IqP (limited) | 0.0002 | 0.0002 | 0.0 % |
| Gain_rt (limited) | 1 | 1 | 0.0 % |
| f3dB_rt (limited) | 2.54e+06 | 4.385e+06 | 54.1 % |
| Err_rt (limited) | 7.605e-05 | 0.16 | 457.7 % |

Runs that fail an overall limit (conditions; failed quantities with value):

- corner_mos typical, corner_r ff, vdd 3.0, temp -40: Err_rt 7.474e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 1.231
- corner_mos ff, corner_r ff, vdd 3.0, temp -40: Err_rt 7.474e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 1.231
- corner_mos ss, corner_r ff, vdd 3.0, temp -40: Err_rt 7.474e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 1.231
- corner_mos sf, corner_r ff, vdd 3.0, temp -40: Err_rt 7.474e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 1.231
- corner_mos fs, corner_r ff, vdd 3.0, temp -40: Err_rt 7.474e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 1.231
- corner_mos typical, corner_r ff, vdd 3.3, temp -40: Err_rt 7.473e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 1.531
- corner_mos ff, corner_r ff, vdd 3.3, temp -40: Err_rt 7.473e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 1.531
- corner_mos ss, corner_r ff, vdd 3.3, temp -40: Err_rt 7.473e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 1.531
- corner_mos sf, corner_r ff, vdd 3.3, temp -40: Err_rt 7.473e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 1.531
- corner_mos fs, corner_r ff, vdd 3.3, temp -40: Err_rt 7.473e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 1.531
- corner_mos typical, corner_r ff, vdd 5.0, temp -40: Err_rt 7.472e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 3.229
- corner_mos ff, corner_r ff, vdd 5.0, temp -40: Err_rt 7.472e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 3.229
- corner_mos ss, corner_r ff, vdd 5.0, temp -40: Err_rt 7.472e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 3.229
- corner_mos sf, corner_r ff, vdd 5.0, temp -40: Err_rt 7.472e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 3.229
- corner_mos fs, corner_r ff, vdd 5.0, temp -40: Err_rt 7.472e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 3.229
- corner_mos typical, corner_r ff, vdd 5.5, temp -40: Err_rt 7.471e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 3.729
- corner_mos ff, corner_r ff, vdd 5.5, temp -40: Err_rt 7.471e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 3.729
- corner_mos ss, corner_r ff, vdd 5.5, temp -40: Err_rt 7.471e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 3.729
- corner_mos sf, corner_r ff, vdd 5.5, temp -40: Err_rt 7.471e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 3.729
- corner_mos fs, corner_r ff, vdd 5.5, temp -40: Err_rt 7.471e-02; Iref 5.000e-06, IR 0.653, Vref 0.410, Hdrm_s2d 3.729
- corner_mos typical, corner_r ff, vdd 3.0, temp 27: Err_rt 2.991e-02; Iref 5.000e-06, IR 0.608, Vref 0.490, Hdrm_s2d 1.267
- corner_mos ff, corner_r ff, vdd 3.0, temp 27: Err_rt 2.991e-02; Iref 5.000e-06, IR 0.608, Vref 0.490, Hdrm_s2d 1.267
- corner_mos ss, corner_r ff, vdd 3.0, temp 27: Err_rt 2.991e-02; Iref 5.000e-06, IR 0.608, Vref 0.490, Hdrm_s2d 1.267
- corner_mos sf, corner_r ff, vdd 3.0, temp 27: Err_rt 2.991e-02; Iref 5.000e-06, IR 0.608, Vref 0.490, Hdrm_s2d 1.267
- ... and 56 more (see the parameter file)

## matched_3v0_params

45 runs, overall limits failed in 15.

| Quantity | min | max | spread (max-min)/mean |
| --- | ---: | ---: | ---: |
| Iref | 3.88e-06 | 6.7e-06 | 54.8 % |
| IR | 0.76 | 0.76 | 0.0 % |
| Vcm | 1.244 | 1.258 | 1.1 % |
| Vref | 0.405 | 0.618 | 42.3 % |
| f3dB_s2d (limited) | 4.243e+06 | 4.243e+06 | 0.0 % |
| Swing_s2d | 0.933 | 1 | 6.8 % |
| PM_s2d (limited) | 65.51 | 65.51 | 0.0 % |
| Iq_s2d | 6.209e-05 | 0.0001072 | 54.8 % |
| PM_d2s (limited) | 65.49 | 65.49 | 0.0 % |
| IqP (limited) | 0.0001552 | 0.000268 | 54.8 % |
| Iq_d2s | 0.0002173 | 0.0003752 | 54.8 % |
| Hdrm_s2d | 1.15 | 1.237 | 7.3 % |
| Gain_s2d (limited) | 2 | 2 | 0.0 % |
| f3dB_s2d (limited) | 4.243e+06 | 4.243e+06 | 0.0 % |
| PM_s2d (limited) | 65.51 | 65.51 | 0.0 % |
| Gain_d2s (limited) | 0.5 | 0.5 | 0.0 % |
| PM_d2s (limited) | 65.49 | 65.49 | 0.0 % |
| IqP (limited) | 0.0001552 | 0.000268 | 54.8 % |
| Gain_rt (limited) | 1 | 1 | 0.0 % |
| f3dB_rt (limited) | 3.403e+06 | 3.403e+06 | 0.0 % |
| Err_rt (limited) | 7.598e-05 | 0.04344 | 543.6 % |

Runs that fail an overall limit (conditions; failed quantities with value):

- corner_mos typical, corner_r ff, temp -40: Err_rt 6.851e-03; Iref 5.818e-06, IR 0.760, Vref 0.413, Hdrm_s2d 1.170
- corner_mos ff, corner_r ff, temp -40: Err_rt 6.851e-03; Iref 5.818e-06, IR 0.760, Vref 0.413, Hdrm_s2d 1.170
- corner_mos ss, corner_r ff, temp -40: Err_rt 6.851e-03; Iref 5.818e-06, IR 0.760, Vref 0.413, Hdrm_s2d 1.170
- corner_mos sf, corner_r ff, temp -40: Err_rt 6.851e-03; Iref 5.818e-06, IR 0.760, Vref 0.413, Hdrm_s2d 1.170
- corner_mos fs, corner_r ff, temp -40: Err_rt 6.851e-03; Iref 5.818e-06, IR 0.760, Vref 0.413, Hdrm_s2d 1.170
- corner_mos typical, corner_r typical, temp 125: Err_rt 1.668e-02; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- corner_mos ff, corner_r typical, temp 125: Err_rt 1.668e-02; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- corner_mos ss, corner_r typical, temp 125: Err_rt 1.668e-02; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- corner_mos sf, corner_r typical, temp 125: Err_rt 1.668e-02; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- corner_mos fs, corner_r typical, temp 125: Err_rt 1.668e-02; Iref 5.361e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- corner_mos typical, corner_r ff, temp 125: Err_rt 4.344e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.189
- corner_mos ff, corner_r ff, temp 125: Err_rt 4.344e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.189
- corner_mos ss, corner_r ff, temp 125: Err_rt 4.344e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.189
- corner_mos sf, corner_r ff, temp 125: Err_rt 4.344e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.189
- corner_mos fs, corner_r ff, temp 125: Err_rt 4.344e-02; Iref 6.700e-06, IR 0.760, Vref 0.618, Hdrm_s2d 1.189

## mm_params

1 runs, overall limits failed in 1.

| Quantity | min | max | spread (max-min)/mean |
| --- | ---: | ---: | ---: |

Runs that fail an overall limit (conditions; failed quantities with value):

- iterations [1.000, 2.000, 3.000, …]: Gain_s2d [2.000, 2.000, 2.000, …], f3dB_s2d [4.243e+06, 4.243e+06, 4.243e+06, …], PM_s2d [65.509, 65.509, 65.509, …], Gain_d2s [0.500, 0.500, 0.500, …], PM_d2s [65.488, 65.488, 65.488, …], IqP [2.000e-04, 2.000e-04, 2.000e-04, …], Gain_rt [1.000, 1.000, 1.000, …], f3dB_rt [3.403e+06, 3.403e+06, 3.403e+06, …], Err_rt [8.225e-05, 8.225e-05, 8.225e-05, …]; Iref [5.000e-06, 5.000e-06, 5.000e-06, …], IR [0.760, 0.760, 0.760, …], Vref [0.490, 0.490, 0.490, …], Hdrm_s2d [1.537, 1.537, 1.537, …]

## broken_refss_padff_params

18 runs, overall limits failed in 18.

| Quantity | min | max | spread (max-min)/mean |
| --- | ---: | ---: | ---: |
| Iref | 3.881e-06 | 4.466e-06 | 14.0 % |
| IR | 0.44 | 0.584 | 28.3 % |
| Vcm | 1.244 | 1.247 | 0.2 % |
| Vref | 0.405 | 0.604 | 39.9 % |
| f3dB_s2d (limited) | 2.458e+06 | 3.257e+06 | 28.1 % |
| Swing_s2d | 0.695 | 0.868 | 21.8 % |
| PM_s2d (limited) | 65.51 | 65.52 | 0.0 % |
| Iq_s2d | 6.21e-05 | 7.146e-05 | 14.0 % |
| PM_d2s (limited) | 65.5 | 65.51 | 0.0 % |
| IqP (limited) | 0.0001552 | 0.0001787 | 14.1 % |
| Iq_d2s | 0.0002173 | 0.0002501 | 14.0 % |
| Hdrm_s2d | 1.289 | 3.902 | 100.6 % |
| Gain_s2d (limited) | 2 | 2 | 0.0 % |
| f3dB_s2d (limited) | 2.458e+06 | 3.257e+06 | 28.1 % |
| PM_s2d (limited) | 65.51 | 65.52 | 0.0 % |
| Gain_d2s (limited) | 0.5 | 0.5 | 0.0 % |
| PM_d2s (limited) | 65.5 | 65.51 | 0.0 % |
| IqP (limited) | 0.0001552 | 0.0001787 | 14.1 % |
| Gain_rt (limited) | 1 | 1 | 0.0 % |
| f3dB_rt (limited) | 1.971e+06 | 2.612e+06 | 28.2 % |
| Err_rt (limited) | 0.08372 | 0.253 | 100.3 % |

Runs that fail an overall limit (conditions; failed quantities with value):

- ref_temp -40, vdd 3.0, temp -40: Err_rt 0.195; Iref 3.881e-06, IR 0.507, Vref 0.405, Hdrm_s2d 1.352
- ref_temp 27, vdd 3.0, temp -40: Err_rt 0.164; Iref 4.167e-06, IR 0.545, Vref 0.406, Hdrm_s2d 1.321
- ref_temp 125, vdd 3.0, temp -40: Err_rt 0.132; Iref 4.466e-06, IR 0.584, Vref 0.407, Hdrm_s2d 1.289
- ref_temp -40, vdd 5.5, temp -40: Err_rt 0.195; Iref 3.881e-06, IR 0.507, Vref 0.405, Hdrm_s2d 3.850
- ref_temp 27, vdd 5.5, temp -40: Err_rt 0.164; Iref 4.167e-06, IR 0.545, Vref 0.406, Hdrm_s2d 3.819
- ref_temp 125, vdd 5.5, temp -40: Err_rt 0.132; Iref 4.466e-06, IR 0.584, Vref 0.407, Hdrm_s2d 3.787
- ref_temp -40, vdd 3.0, temp 27: Err_rt 0.143; Iref 3.881e-06, IR 0.472, Vref 0.485, Hdrm_s2d 1.380
- ref_temp 27, vdd 3.0, temp 27: Err_rt 0.114; Iref 4.167e-06, IR 0.507, Vref 0.486, Hdrm_s2d 1.351
- ref_temp 125, vdd 3.0, temp 27: Err_rt 8.375e-02; Iref 4.466e-06, IR 0.543, Vref 0.487, Hdrm_s2d 1.321
- ref_temp -40, vdd 5.5, temp 27: Err_rt 0.143; Iref 3.881e-06, IR 0.472, Vref 0.485, Hdrm_s2d 3.877
- ref_temp 27, vdd 5.5, temp 27: Err_rt 0.114; Iref 4.167e-06, IR 0.507, Vref 0.486, Hdrm_s2d 3.849
- ref_temp 125, vdd 5.5, temp 27: Err_rt 8.372e-02; Iref 4.466e-06, IR 0.543, Vref 0.487, Hdrm_s2d 3.818
- ref_temp -40, vdd 3.0, temp 125: Err_rt 0.253; Iref 3.881e-06, IR 0.440, Vref 0.601, Hdrm_s2d 1.405
- ref_temp 27, vdd 3.0, temp 125: Err_rt 0.229; Iref 4.167e-06, IR 0.473, Vref 0.603, Hdrm_s2d 1.378
- ref_temp 125, vdd 3.0, temp 125: Err_rt 0.204; Iref 4.466e-06, IR 0.507, Vref 0.604, Hdrm_s2d 1.350
- ref_temp -40, vdd 5.5, temp 125: Err_rt 0.253; Iref 3.881e-06, IR 0.440, Vref 0.601, Hdrm_s2d 3.902
- ref_temp 27, vdd 5.5, temp 125: Err_rt 0.230; Iref 4.167e-06, IR 0.473, Vref 0.603, Hdrm_s2d 3.875
- ref_temp 125, vdd 5.5, temp 125: Err_rt 0.205; Iref 4.466e-06, IR 0.507, Vref 0.604, Hdrm_s2d 3.847

## broken_refff_padss_params

18 runs, overall limits failed in 6.

| Quantity | min | max | spread (max-min)/mean |
| --- | ---: | ---: | ---: |
| Iref | 5.822e-06 | 6.7e-06 | 14.0 % |
| IR | 0.991 | 1.313 | 28.1 % |
| Vcm | 1.254 | 1.258 | 0.3 % |
| Vref | 0.413 | 0.618 | 40.3 % |
| f3dB_s2d (limited) | 5.529e+06 | 7.325e+06 | 28.1 % |
| Swing_s2d | 0.933 | 1 | 6.8 % |
| PM_s2d (limited) | 65.5 | 65.52 | 0.0 % |
| Iq_s2d | 9.315e-05 | 0.0001072 | 14.0 % |
| PM_d2s (limited) | 65.47 | 65.49 | 0.0 % |
| IqP (limited) | 0.0002329 | 0.000268 | 14.0 % |
| Iq_d2s | 0.000326 | 0.0003752 | 14.0 % |
| Hdrm_s2d | 1.17 | 3.734 | 105.3 % |
| Gain_s2d (limited) | 2 | 2 | 0.0 % |
| f3dB_s2d (limited) | 5.529e+06 | 7.325e+06 | 28.1 % |
| PM_s2d (limited) | 65.5 | 65.52 | 0.0 % |
| Gain_d2s (limited) | 0.5 | 0.5 | 0.0 % |
| PM_d2s (limited) | 65.47 | 65.49 | 0.0 % |
| IqP (limited) | 0.0002329 | 0.000268 | 14.0 % |
| Gain_rt (limited) | 1 | 1 | 0.0 % |
| f3dB_rt (limited) | 4.435e+06 | 5.875e+06 | 28.1 % |
| Err_rt (limited) | 7.63e-05 | 0.03447 | 521.9 % |

Runs that fail an overall limit (conditions; failed quantities with value):

- ref_temp -40, vdd 3.0, temp -40: Err_rt 6.893e-03; Iref 5.822e-06, IR 1.141, Vref 0.413, Hdrm_s2d 1.170
- ref_temp 27, vdd 3.0, temp -40: Err_rt 1.196e-02; Iref 6.250e-06, IR 1.225, Vref 0.415, Hdrm_s2d 1.180
- ref_temp 125, vdd 3.0, temp -40: Err_rt 1.710e-02; Iref 6.700e-06, IR 1.313, Vref 0.417, Hdrm_s2d 1.189
- ref_temp -40, vdd 3.0, temp 125: Err_rt 1.979e-02; Iref 5.822e-06, IR 0.991, Vref 0.613, Hdrm_s2d 1.170
- ref_temp 27, vdd 3.0, temp 125: Err_rt 2.704e-02; Iref 6.250e-06, IR 1.064, Vref 0.615, Hdrm_s2d 1.180
- ref_temp 125, vdd 3.0, temp 125: Err_rt 3.447e-02; Iref 6.700e-06, IR 1.140, Vref 0.618, Hdrm_s2d 1.189

## broken_temp_params

8 runs, overall limits failed in 4.

| Quantity | min | max | spread (max-min)/mean |
| --- | ---: | ---: | ---: |
| Iref | 4.657e-06 | 5.36e-06 | 14.0 % |
| IR | 0.661 | 0.875 | 28.0 % |
| Vcm | 1.248 | 1.252 | 0.3 % |
| Vref | 0.408 | 0.61 | 39.7 % |
| f3dB_s2d (limited) | 3.686e+06 | 4.884e+06 | 28.1 % |
| Swing_s2d | 0.916 | 1 | 8.6 % |
| PM_s2d (limited) | 65.51 | 65.52 | 0.0 % |
| Iq_s2d | 7.452e-05 | 8.576e-05 | 14.0 % |
| PM_d2s (limited) | 65.49 | 65.5 | 0.0 % |
| IqP (limited) | 0.0001863 | 0.0002144 | 14.0 % |
| Iq_d2s | 0.0002608 | 0.0003001 | 14.0 % |
| Hdrm_s2d | 1.157 | 3.725 | 106.0 % |
| Gain_s2d (limited) | 2 | 2 | 0.0 % |
| f3dB_s2d (limited) | 3.686e+06 | 4.884e+06 | 28.1 % |
| PM_s2d (limited) | 65.51 | 65.52 | 0.0 % |
| Gain_d2s (limited) | 0.5 | 0.5 | 0.0 % |
| PM_d2s (limited) | 65.49 | 65.5 | 0.0 % |
| IqP (limited) | 0.0001863 | 0.0002144 | 14.0 % |
| Gain_rt (limited) | 1 | 1 | 0.0 % |
| f3dB_rt (limited) | 2.957e+06 | 3.917e+06 | 28.1 % |
| Err_rt (limited) | 7.603e-05 | 0.08435 | 342.4 % |

Runs that fail an overall limit (conditions; failed quantities with value):

- ref_temp -40, vdd 3.0, temp 125: Err_rt 8.430e-02; Iref 4.657e-06, IR 0.661, Vref 0.606, Hdrm_s2d 1.227
- ref_temp 125, vdd 3.0, temp 125: Err_rt 1.671e-02; Iref 5.360e-06, IR 0.760, Vref 0.610, Hdrm_s2d 1.159
- ref_temp -40, vdd 5.5, temp 125: Err_rt 8.435e-02; Iref 4.657e-06, IR 0.661, Vref 0.606, Hdrm_s2d 3.725
- ref_temp 125, vdd 5.5, temp 125: Err_rt 9.998e-03; Iref 5.360e-06, IR 0.760, Vref 0.610, Hdrm_s2d 3.643

## broken_supply_params

4 runs, overall limits failed in 0.

| Quantity | min | max | spread (max-min)/mean |
| --- | ---: | ---: | ---: |
| Iref | 5e-06 | 5e-06 | 0.0 % |
| IR | 0.76 | 0.76 | 0.0 % |
| Vcm | 1.25 | 1.25 | 0.0 % |
| Vref | 0.49 | 0.49 | 0.0 % |
| f3dB_s2d (limited) | 4.243e+06 | 4.243e+06 | 0.0 % |
| Swing_s2d | 1 | 1 | 0.0 % |
| PM_s2d (limited) | 65.51 | 65.51 | 0.0 % |
| Iq_s2d | 8e-05 | 8e-05 | 0.0 % |
| PM_d2s (limited) | 65.49 | 65.49 | 0.0 % |
| IqP (limited) | 0.0002 | 0.0002 | 0.0 % |
| Iq_d2s | 0.00028 | 0.00028 | 0.0 % |
| Hdrm_s2d | 1.237 | 3.734 | 100.5 % |
| Gain_s2d (limited) | 2 | 2 | 0.0 % |
| f3dB_s2d (limited) | 4.243e+06 | 4.243e+06 | 0.0 % |
| PM_s2d (limited) | 65.51 | 65.51 | 0.0 % |
| Gain_d2s (limited) | 0.5 | 0.5 | 0.0 % |
| PM_d2s (limited) | 65.49 | 65.49 | 0.0 % |
| IqP (limited) | 0.0002 | 0.0002 | 0.0 % |
| Gain_rt (limited) | 1 | 1 | 0.0 % |
| f3dB_rt (limited) | 3.403e+06 | 3.403e+06 | 0.0 % |
| Err_rt (limited) | 7.625e-05 | 0.0001263 | 49.4 % |

