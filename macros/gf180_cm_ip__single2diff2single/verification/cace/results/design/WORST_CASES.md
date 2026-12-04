# Worst cases, results/design

From the CACE tables in `parameters/` and the limits of the deck (`worst_cases.py`), values converted to the deck's units. OPok 1: working operating point; 0: no operating point (not run); -1 / -2: the slot reference in its zero-current state at the op / during the analysis (listed below).

| Group | Quantity | Limit | Runs (working op) | Not run (no op) | Zero-current state | Measure failed (working op) | Fail (working op) | Min (conditions) | Max (conditions) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| dc_3v3_params | Gain_rt | 0.975 ... 1.025 | 81 | 2 | 7 | 0 | 0 | 0.996 (vdd 3.0, corner_mos fs, corner_r ss, temp -40) | 0.999 (vdd 3.3, corner_mos typical, corner_r ff, temp 125) |
| dc_3v3_params | Offset | -6 ... 6 mV | 81 | 2 | 7 | 0 | 0 | 0.0161 (vdd 3.3, corner_mos ss, corner_r ff, temp -40) | 2.516 (vdd 3.3, corner_mos ff, corner_r ss, temp 125) |
| dc_3v3_params | Err_max | <= 6.5 mV | 81 | 2 | 7 | 0 | 31 | 0.5928 (vdd 3.3, corner_mos ss, corner_r ff, temp -40) | 43.84 (vdd 3.3, corner_mos ff, corner_r ss, temp 125) |
| dc_3v3_params | INL | none (reported) | 81 | 2 | 7 | 0 | 0 | 0.01903 (vdd 3.0, corner_mos sf, corner_r typical, temp -40) | 0.7107 (vdd 3.3, corner_mos ss, corner_r ss, temp 125) |
| dc_3v3_params | Iring | <= 535 uA | 81 | 2 | 7 | 0 | 0 | 199 (vdd 3.3, corner_mos ss, corner_r ff, temp -40) | 320.4 (vdd 3.3, corner_mos ff, corner_r typical, temp 125) |
| dc_3v3_params | Ivddd | none (reported) | 81 | 2 | 7 | 0 | 0 | 3.3e-06 (vdd 3.0, corner_mos ff, corner_r ff, temp -40) | 3.3e-06 (vdd 3.3, corner_mos typical, corner_r typical, temp 27) |
| dc_3v3_params | Islot5 | none (reported) | 81 | 2 | 7 | 0 | 0 | 158.9 (vdd 3.3, corner_mos sf, corner_r ss, temp -40) | 230.8 (vdd 3.3, corner_mos ff, corner_r ff, temp 125) |
| dc_3v3_params | Islot3 | none (reported) | 81 | 2 | 7 | 0 | 0 | 0.7154 (vdd 3.3, corner_mos ss, corner_r ff, temp 125) | 2.178 (vdd 3.3, corner_mos ff, corner_r typical, temp -40) |
| dc_3v3_params | Vcm | none (reported) | 81 | 2 | 7 | 0 | 0 | 1.088 (vdd 3.0, corner_mos ss, corner_r ss, temp 125) | 1.112 (vdd 3.3, corner_mos ff, corner_r ff, temp 27) |
| dc_3v3_params | Vref | none (reported) | 81 | 2 | 7 | 0 | 0 | 0.469 (vdd 3.0, corner_mos fs, corner_r ff, temp -40) | 0.779 (vdd 3.3, corner_mos ss, corner_r typical, temp 125) |
| dc_5v0_params | Gain_rt | 0.975 ... 1.025 | 90 | 0 | 0 | 0 | 0 | 0.997 (vdd 5.5, corner_mos ff, corner_r ss, temp 125) | 0.999 (vdd 5.5, corner_mos ss, corner_r typical, temp 125) |
| dc_5v0_params | Offset | -6 ... 6 mV | 90 | 0 | 0 | 0 | 0 | 0.01694 (vdd 5.0, corner_mos ss, corner_r ff, temp -40) | 3.212 (vdd 5.5, corner_mos ff, corner_r ss, temp 125) |
| dc_5v0_params | Err_max | <= 6.5 mV | 90 | 0 | 0 | 0 | 90 | 34.07 (vdd 5.0, corner_mos fs, corner_r ff, temp 125) | 189 (vdd 5.0, corner_mos sf, corner_r ff, temp -40) |
| dc_5v0_params | INL | none (reported) | 90 | 0 | 0 | 0 | 0 | 0.03074 (vdd 5.5, corner_mos sf, corner_r ss, temp -40) | 0.5764 (vdd 5.0, corner_mos ss, corner_r ss, temp 125) |
| dc_5v0_params | Iring | <= 811 uA | 90 | 0 | 0 | 0 | 0 | 227 (vdd 5.0, corner_mos ss, corner_r ss, temp -40) | 358.9 (vdd 5.5, corner_mos ff, corner_r ff, temp 125) |
| dc_5v0_params | Ivddd | none (reported) | 90 | 0 | 0 | 0 | 0 | 3.3e-06 (vdd 5.0, corner_mos ff, corner_r ff, temp -40) | 3.3e-06 (vdd 5.5, corner_mos typical, corner_r typical, temp 27) |
| dc_5v0_params | Islot5 | none (reported) | 90 | 0 | 0 | 0 | 0 | 167 (vdd 5.0, corner_mos ss, corner_r ss, temp -40) | 247.9 (vdd 5.5, corner_mos ff, corner_r ff, temp 125) |
| dc_5v0_params | Islot3 | none (reported) | 90 | 0 | 0 | 0 | 0 | 0.7154 (vdd 5.0, corner_mos ss, corner_r ff, temp 125) | 2.178 (vdd 5.5, corner_mos ff, corner_r typical, temp -40) |
| dc_5v0_params | Vcm | none (reported) | 90 | 0 | 0 | 0 | 0 | 1.12 (vdd 5.0, corner_mos ss, corner_r ss, temp 125) | 1.149 (vdd 5.5, corner_mos ff, corner_r ff, temp 125) |
| dc_5v0_params | Vref | none (reported) | 90 | 0 | 0 | 0 | 0 | 0.486 (vdd 5.0, corner_mos fs, corner_r ff, temp -40) | 0.806 (vdd 5.5, corner_mos sf, corner_r typical, temp 125) |
| ac_params | Acl_dB | none (reported) | 169 | 0 | 11 | 0 | 0 | -0.1325 (vdd 3.0, corner_mos ff, corner_r ss, temp 125) | -0.01169 (vdd 5.0, corner_mos ss, corner_r ff, temp 125) |
| ac_params | f3dB | 0.64 min MHz | 169 | 0 | 11 | 0 | 0 | 1.365 (vdd 3.3, corner_mos ss, corner_r ss, temp -40) | 2.378 (vdd 5.5, corner_mos ff, corner_r ff, temp 125) |
| ac_params | Peak_dB | <= 1 dB | 169 | 0 | 11 | 0 | 0 | 7.66e-08 (vdd 3.0, corner_mos sf, corner_r ff, temp 125) | 2.349e-06 (vdd 5.0, corner_mos fs, corner_r ss, temp -40) |

## Runs in the zero-current state (18)

- dc_3v3_params: vdd 3.0, corner_mos ss, corner_r typical, temp -40 (op)
- dc_3v3_params: vdd 3.3, corner_mos ss, corner_r typical, temp -40 (op)
- dc_3v3_params: vdd 3.0, corner_mos ss, corner_r ff, temp -40 (op)
- dc_3v3_params: vdd 3.0, corner_mos sf, corner_r ff, temp -40 (op)
- dc_3v3_params: vdd 3.0, corner_mos sf, corner_r ss, temp -40 (op)
- dc_3v3_params: vdd 3.0, corner_mos sf, corner_r typical, temp 27 (during the analysis)
- dc_3v3_params: vdd 3.0, corner_mos sf, corner_r ff, temp 27 (during the analysis)
- ac_params: vdd 3.0, corner_mos ss, corner_r typical, temp -40 (op)
- ac_params: vdd 3.3, corner_mos ss, corner_r typical, temp -40 (op)
- ac_params: vdd 3.0, corner_mos sf, corner_r typical, temp -40 (op)
- ac_params: vdd 3.0, corner_mos ss, corner_r ff, temp -40 (op)
- ac_params: vdd 3.3, corner_mos ss, corner_r ff, temp -40 (op)
- ac_params: vdd 3.0, corner_mos sf, corner_r ff, temp -40 (op)
- ac_params: vdd 3.0, corner_mos ss, corner_r ss, temp -40 (op)
- ac_params: vdd 3.0, corner_mos ss, corner_r typical, temp 27 (op)
- ac_params: vdd 3.0, corner_mos sf, corner_r typical, temp 27 (op)
- ac_params: vdd 3.0, corner_mos ss, corner_r ff, temp 27 (op)
- ac_params: vdd 3.0, corner_mos sf, corner_r ff, temp 27 (during the analysis)
