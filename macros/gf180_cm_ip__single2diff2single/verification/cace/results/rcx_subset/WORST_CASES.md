# Worst cases, results/rcx_subset

From the CACE tables in `parameters/` and the limits of the deck (`worst_cases.py`), values converted to the deck's units. OPok 1: working operating point; 0: no operating point (not run); -1 / -2: the slot reference in its zero-current state at the op / during the analysis (listed below).

| Group | Quantity | Limit | Runs (working op) | Not run (no op) | Zero-current state | Measure failed (working op) | Fail (working op) | Min (conditions) | Max (conditions) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| dc_3v3_params | Gain_rt | 0.975 ... 1.025 | 10 | 0 | 0 | 0 | 0 | 0.996 (case c04) | 0.999 (case c05) |
| dc_3v3_params | Offset | -6 ... 6 mV | 10 | 0 | 0 | 0 | 0 | 0.04851 (case c07) | 2.561 (case c03) |
| dc_3v3_params | Err_max | <= 6.5 mV | 10 | 0 | 0 | 0 | 4 | 0.9071 (case c07) | 32.7 (case c03) |
| dc_3v3_params | INL | none (reported) | 10 | 0 | 0 | 0 | 0 | 0.05149 (case c09) | 0.6529 (case c04) |
| dc_3v3_params | Iring | <= 535 uA | 10 | 0 | 0 | 0 | 0 | 191.6 (case c08) | 322.1 (case c03) |
| dc_3v3_params | Ivddd | none (reported) | 10 | 0 | 0 | 0 | 0 | 3.3e-06 (case c01) | 3.3e-06 (case c10) |
| dc_3v3_params | Islot5 | none (reported) | 10 | 0 | 0 | 0 | 0 | 148.7 (case c08) | 224 (case c06) |
| dc_3v3_params | Islot3 | none (reported) | 10 | 0 | 0 | 0 | 0 | 0.7138 (case c05) | 2.023 (case c04) |
| dc_3v3_params | Vcm | none (reported) | 10 | 0 | 0 | 0 | 0 | 1.089 (case c08) | 1.107 (case c06) |
| dc_3v3_params | Vref | none (reported) | 10 | 0 | 0 | 0 | 0 | 0.47 (case c04) | 0.781 (case c05) |
| dc_5v0_params | Gain_rt | 0.975 ... 1.025 | 6 | 0 | 0 | 0 | 0 | 0.997 (case c13) | 0.998 (case c16) |
| dc_5v0_params | Offset | -6 ... 6 mV | 6 | 0 | 0 | 0 | 0 | 0.05881 (case c12) | 3.318 (case c13) |
| dc_5v0_params | Err_max | <= 6.5 mV | 6 | 0 | 0 | 0 | 6 | 22.03 (case c16) | 244 (case c12) |
| dc_5v0_params | INL | none (reported) | 6 | 0 | 0 | 0 | 0 | 0.05299 (case c15) | 0.2751 (case c14) |
| dc_5v0_params | Iring | <= 811 uA | 6 | 0 | 0 | 0 | 0 | 247.3 (case c12) | 362.6 (case c13) |
| dc_5v0_params | Ivddd | none (reported) | 6 | 0 | 0 | 0 | 0 | 3.3e-06 (case c11) | 3.3e-06 (case c16) |
| dc_5v0_params | Islot5 | none (reported) | 6 | 0 | 0 | 0 | 0 | 178.1 (case c12) | 245.6 (case c14) |
| dc_5v0_params | Islot3 | none (reported) | 6 | 0 | 0 | 0 | 0 | 1.102 (case c16) | 2.17 (case c15) |
| dc_5v0_params | Vcm | none (reported) | 6 | 0 | 0 | 0 | 0 | 1.131 (case c11) | 1.151 (case c14) |
| dc_5v0_params | Vref | none (reported) | 6 | 0 | 0 | 0 | 0 | 0.496 (case c15) | 0.786 (case c13) |
| ac_params | Acl_dB | none (reported) | 8 | 0 | 0 | 0 | 0 | -0.1044 (case c20) | -0.01486 (case c18) |
| ac_params | f3dB | 0.64 min MHz | 8 | 0 | 0 | 0 | 0 | 1.139 (case c19) | 2.018 (case c20) |
| ac_params | Peak_dB | <= 1 dB | 8 | 0 | 0 | 0 | 0 | 1.016e-06 (case c20) | 2.579e-06 (case c21) |

## Runs in the zero-current state (0)

