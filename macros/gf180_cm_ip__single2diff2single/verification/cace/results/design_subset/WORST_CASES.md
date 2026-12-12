# Worst cases, results/design_subset

From the CACE tables in `parameters/` and the limits of the deck (`worst_cases.py`), values converted to the deck's units. OPok 1: working operating point; 0: no operating point (not run); -1 / -2: the slot reference in its zero-current state at the op / during the analysis (listed below).

| Group | Quantity | Limit | Runs (working op) | Not run (no op) | Zero-current state | Measure failed (working op) | Fail (working op) | Min (conditions) | Max (conditions) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| dc_3v3_params | Gain_rt | 0.975 ... 1.025 | 8 | 1 | 1 | 0 | 0 | 0.996 (case c04) | 0.999 (case c05) |
| dc_3v3_params | Offset | -6 ... 6 mV | 8 | 1 | 1 | 0 | 0 | 0.0161 (case c07) | 2.516 (case c03) |
| dc_3v3_params | Err_max | <= 6.5 mV | 8 | 1 | 1 | 0 | 4 | 0.5928 (case c07) | 43.84 (case c03) |
| dc_3v3_params | INL | none (reported) | 8 | 1 | 1 | 0 | 0 | 0.01903 (case c09) | 0.7107 (case c05) |
| dc_3v3_params | Iring | <= 535 uA | 8 | 1 | 1 | 0 | 0 | 199 (case c07) | 320.4 (case c06) |
| dc_3v3_params | Ivddd | none (reported) | 8 | 1 | 1 | 0 | 0 | 3.3e-06 (case c01) | 3.3e-06 (case c09) |
| dc_3v3_params | Islot5 | none (reported) | 8 | 1 | 1 | 0 | 0 | 159 (case c07) | 226.6 (case c06) |
| dc_3v3_params | Islot3 | none (reported) | 8 | 1 | 1 | 0 | 0 | 0.7154 (case c05) | 2.03 (case c04) |
| dc_3v3_params | Vcm | none (reported) | 8 | 1 | 1 | 0 | 0 | 1.093 (case c05) | 1.106 (case c06) |
| dc_3v3_params | Vref | none (reported) | 8 | 1 | 1 | 0 | 0 | 0.469 (case c04) | 0.779 (case c05) |
| dc_5v0_params | Gain_rt | 0.975 ... 1.025 | 6 | 0 | 0 | 0 | 0 | 0.997 (case c13) | 0.998 (case c16) |
| dc_5v0_params | Offset | -6 ... 6 mV | 6 | 0 | 0 | 0 | 0 | 0.02781 (case c12) | 3.212 (case c13) |
| dc_5v0_params | Err_max | <= 6.5 mV | 6 | 0 | 0 | 0 | 6 | 34.07 (case c16) | 189 (case c12) |
| dc_5v0_params | INL | none (reported) | 6 | 0 | 0 | 0 | 0 | 0.04513 (case c15) | 0.4459 (case c13) |
| dc_5v0_params | Iring | <= 811 uA | 6 | 0 | 0 | 0 | 0 | 245.9 (case c12) | 358.9 (case c14) |
| dc_5v0_params | Ivddd | none (reported) | 6 | 0 | 0 | 0 | 0 | 3.3e-06 (case c11) | 3.3e-06 (case c16) |
| dc_5v0_params | Islot5 | none (reported) | 6 | 0 | 0 | 0 | 0 | 179.6 (case c12) | 247.9 (case c14) |
| dc_5v0_params | Islot3 | none (reported) | 6 | 0 | 0 | 0 | 0 | 1.106 (case c16) | 2.178 (case c15) |
| dc_5v0_params | Vcm | none (reported) | 6 | 0 | 0 | 0 | 0 | 1.13 (case c11) | 1.149 (case c14) |
| dc_5v0_params | Vref | none (reported) | 6 | 0 | 0 | 0 | 0 | 0.494 (case c15) | 0.783 (case c14) |
| ac_params | Acl_dB | none (reported) | 7 | 0 | 1 | 0 | 0 | -0.09863 (case c20) | -0.0146 (case c18) |
| ac_params | f3dB | 0.64 min MHz | 7 | 0 | 1 | 0 | 0 | 1.365 (case c19) | 2.378 (case c20) |
| ac_params | Peak_dB | <= 1 dB | 7 | 0 | 1 | 0 | 0 | 3.117e-07 (case c20) | 2.349e-06 (case c21) |

## Runs in the zero-current state (2)

- dc_3v3_params: case c10 (during the analysis)
- ac_params: case c23 (op)
