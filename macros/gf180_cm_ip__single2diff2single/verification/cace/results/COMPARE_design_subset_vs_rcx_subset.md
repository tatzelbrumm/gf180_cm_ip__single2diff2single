# design_subset vs rcx_subset, case by case

Values in the deck's units; 'failed' = the deck's placeholder (no value). OPok: 1 working op, -1 zero-current state at the op, -2 the analysis left it, 0 no op.

## dc_3v3_params

| Case | Conditions | Quantity | Limit | design_subset | rcx_subset |
| --- | --- | --- | --- | ---: | ---: |
| c01 | vdd 3.3, corner_mos typical, corner_r typical, temp 27 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.998 |
| c01 |  | Offset | -6 ... 6 mV | 0.03433 | 0.07032 |
| c01 |  | Err_max |  ... 6.5 mV | 2.859 | 2.014 |
| c01 |  | INL |  | 0.07124 | 0.08846 |
| c01 |  | Iring |  ... 535 uA | 249.3 | 251 |
| c01 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c01 |  | Islot5 |  | 184.1 | 182 |
| c01 |  | Islot3 |  | 1.255 | 1.252 |
| c01 |  | Vcm |  | 1.104 | 1.104 |
| c01 |  | Vref |  | 0.591 | 0.592 |
| c01 |  | OPok |  | 1 | 1 |
| c02 | vdd 3.0, corner_mos typical, corner_r typical, temp 27 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.998 |
| c02 |  | Offset | -6 ... 6 mV | 0.03441 | 0.07076 |
| c02 |  | Err_max |  ... 6.5 mV | 2.915 | 2.18 |
| c02 |  | INL |  | 0.06126 | 0.06143 |
| c02 |  | Iring |  ... 535 uA | 241.8 | 243.2 |
| c02 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c02 |  | Islot5 |  | 182 | 179.8 |
| c02 |  | Islot3 |  | 1.255 | 1.252 |
| c02 |  | Vcm |  | 1.098 | 1.099 |
| c02 |  | Vref |  | 0.588 | 0.589 |
| c02 |  | OPok |  | 1 | 1 |
| c03 | vdd 3.3, corner_mos ff, corner_r ss, temp 125 | Gain_rt | 0.975 ... 1.025  | 0.997 | 0.997 |
| c03 |  | Offset | -6 ... 6 mV | 2.516 | 2.561 |
| c03 |  | Err_max |  ... 6.5 mV | 43.84 | 32.7 |
| c03 |  | INL |  | 0.5314 | 0.2737 |
| c03 |  | Iring |  ... 535 uA | 320.3 | 322.1 |
| c03 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c03 |  | Islot5 |  | 223.8 | 221.3 |
| c03 |  | Islot3 |  | 1.21 | 1.205 |
| c03 |  | Vcm |  | 1.101 | 1.101 |
| c03 |  | Vref |  | 0.755 | 0.756 |
| c03 |  | OPok |  | 1 | 1 |
| c04 | vdd 3.0, corner_mos fs, corner_r ss, temp -40 | Gain_rt | 0.975 ... 1.025  | 0.996 | 0.996 |
| c04 |  | Offset | -6 ... 6 mV | 0.03024 | 0.1066 |
| c04 |  | Err_max |  ... 6.5 mV | 6.692 | 7.483 |
| c04 |  | INL |  | 0.6147 | 0.6529 |
| c04 |  | Iring |  ... 535 uA | 237.2 | 239.2 |
| c04 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c04 |  | Islot5 |  | 178.5 | 176.1 |
| c04 |  | Islot3 |  | 2.03 | 2.023 |
| c04 |  | Vcm |  | 1.094 | 1.092 |
| c04 |  | Vref |  | 0.469 | 0.47 |
| c04 |  | OPok |  | 1 | 1 |
| c05 | vdd 3.3, corner_mos ss, corner_r ss, temp 125 | Gain_rt | 0.975 ... 1.025  | 0.999 | 0.999 |
| c05 |  | Offset | -6 ... 6 mV | 0.05789 | 0.08065 |
| c05 |  | Err_max |  ... 6.5 mV | 43.63 | 28.77 |
| c05 |  | INL |  | 0.7107 | 0.1899 |
| c05 |  | Iring |  ... 535 uA | 248.6 | 252.3 |
| c05 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c05 |  | Islot5 |  | 184.6 | 182.7 |
| c05 |  | Islot3 |  | 0.7154 | 0.7138 |
| c05 |  | Vcm |  | 1.093 | 1.094 |
| c05 |  | Vref |  | 0.779 | 0.781 |
| c05 |  | OPok |  | 1 | 1 |
| c06 | vdd 3.3, corner_mos ff, corner_r typical, temp 125 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.997 |
| c06 |  | Offset | -6 ... 6 mV | 2.171 | 2.206 |
| c06 |  | Err_max |  ... 6.5 mV | 40.44 | 31.17 |
| c06 |  | INL |  | 0.4711 | 0.2872 |
| c06 |  | Iring |  ... 535 uA | 320.4 | 322 |
| c06 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c06 |  | Islot5 |  | 226.6 | 224 |
| c06 |  | Islot3 |  | 1.21 | 1.205 |
| c06 |  | Vcm |  | 1.106 | 1.107 |
| c06 |  | Vref |  | 0.755 | 0.756 |
| c06 |  | OPok |  | 1 | 1 |
| c07 | vdd 3.3, corner_mos ss, corner_r ff, temp -40 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.998 |
| c07 |  | Offset | -6 ... 6 mV | 0.0161 | 0.04851 |
| c07 |  | Err_max |  ... 6.5 mV | 0.5928 | 0.9071 |
| c07 |  | INL |  | 0.1063 | 0.08195 |
| c07 |  | Iring |  ... 535 uA | 199 | 200.8 |
| c07 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c07 |  | Islot5 |  | 159 | 157.1 |
| c07 |  | Islot3 |  | 1.319 | 1.316 |
| c07 |  | Vcm |  | 1.1 | 1.102 |
| c07 |  | Vref |  | 0.482 | 0.483 |
| c07 |  | OPok |  | 1 | 1 |
| c08 | vdd 3.0, corner_mos ss, corner_r ss, temp -40 | Gain_rt | 0.975 ... 1.025  | failed | 0.997 |
| c08 |  | Offset | -6 ... 6 mV | failed | 0.06717 |
| c08 |  | Err_max |  ... 6.5 mV | failed | 5.992 |
| c08 |  | INL |  | failed | 0.5556 |
| c08 |  | Iring |  ... 535 uA | failed | 191.6 |
| c08 |  | Ivddd |  | failed | 3.3e-06 |
| c08 |  | Islot5 |  | failed | 148.7 |
| c08 |  | Islot3 |  | failed | 1.316 |
| c08 |  | Vcm |  | failed | 1.089 |
| c08 |  | Vref |  | failed | 0.478 |
| c08 |  | OPok |  | 0 | 1 |
| c09 | vdd 3.0, corner_mos sf, corner_r typical, temp -40 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.998 |
| c09 |  | Offset | -6 ... 6 mV | 0.03062 | 0.06877 |
| c09 |  | Err_max |  ... 6.5 mV | 1.162 | 1.358 |
| c09 |  | INL |  | 0.01903 | 0.05149 |
| c09 |  | Iring |  ... 535 uA | 206.1 | 206.2 |
| c09 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c09 |  | Islot5 |  | 159.2 | 157.3 |
| c09 |  | Islot3 |  | 1.421 | 1.417 |
| c09 |  | Vcm |  | 1.097 | 1.097 |
| c09 |  | Vref |  | 0.479 | 0.48 |
| c09 |  | OPok |  | 1 | 1 |
| c10 | vdd 3.0, corner_mos sf, corner_r ff, temp 27 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.998 |
| c10 |  | Offset | -6 ... 6 mV | 0.03288 | 0.05637 |
| c10 |  | Err_max |  ... 6.5 mV | 1089 | 2.458 |
| c10 |  | INL |  | 0.1113 | 0.1017 |
| c10 |  | Iring |  ... 535 uA | 226.9 | 227.3 |
| c10 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c10 |  | Islot5 |  | 175.2 | 173.2 |
| c10 |  | Islot3 |  | 1.055 | 1.053 |
| c10 |  | Vcm |  | 1.102 | 1.104 |
| c10 |  | Vref |  | 0.596 | 0.597 |
| c10 |  | OPok |  | -2 | 1 |

## dc_5v0_params

| Case | Conditions | Quantity | Limit | design_subset | rcx_subset |
| --- | --- | --- | --- | ---: | ---: |
| c11 | vdd 5.0, corner_mos typical, corner_r typical, temp 27 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.998 |
| c11 |  | Offset | -6 ... 6 mV | 0.03729 | 0.0725 |
| c11 |  | Err_max |  ... 6.5 mV | 46.15 | 28.6 |
| c11 |  | INL |  | 0.106 | 0.1179 |
| c11 |  | Iring |  ... 811 uA | 277.7 | 280.9 |
| c11 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c11 |  | Islot5 |  | 196.9 | 195.2 |
| c11 |  | Islot3 |  | 1.255 | 1.252 |
| c11 |  | Vcm |  | 1.13 | 1.131 |
| c11 |  | Vref |  | 0.607 | 0.609 |
| c11 |  | OPok |  | 1 | 1 |
| c12 | vdd 5.0, corner_mos sf, corner_r ff, temp -40 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.998 |
| c12 |  | Offset | -6 ... 6 mV | 0.02781 | 0.05881 |
| c12 |  | Err_max |  ... 6.5 mV | 189 | 244 |
| c12 |  | INL |  | 0.1168 | 0.1336 |
| c12 |  | Iring |  ... 811 uA | 245.9 | 247.3 |
| c12 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c12 |  | Islot5 |  | 179.6 | 178.1 |
| c12 |  | Islot3 |  | 1.421 | 1.416 |
| c12 |  | Vcm |  | 1.132 | 1.133 |
| c12 |  | Vref |  | 0.497 | 0.499 |
| c12 |  | OPok |  | 1 | 1 |
| c13 | vdd 5.5, corner_mos ff, corner_r ss, temp 125 | Gain_rt | 0.975 ... 1.025  | 0.997 | 0.997 |
| c13 |  | Offset | -6 ... 6 mV | 3.212 | 3.318 |
| c13 |  | Err_max |  ... 6.5 mV | 47.21 | 36.5 |
| c13 |  | INL |  | 0.4459 | 0.2283 |
| c13 |  | Iring |  ... 811 uA | 358.8 | 362.6 |
| c13 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c13 |  | Islot5 |  | 240.7 | 238.6 |
| c13 |  | Islot3 |  | 1.21 | 1.205 |
| c13 |  | Vcm |  | 1.137 | 1.137 |
| c13 |  | Vref |  | 0.783 | 0.786 |
| c13 |  | OPok |  | 1 | 1 |
| c14 | vdd 5.5, corner_mos ff, corner_r ff, temp 125 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.998 |
| c14 |  | Offset | -6 ... 6 mV | 2.326 | 2.393 |
| c14 |  | Err_max |  ... 6.5 mV | 40.52 | 33.56 |
| c14 |  | INL |  | 0.3733 | 0.2751 |
| c14 |  | Iring |  ... 811 uA | 358.9 | 362.2 |
| c14 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c14 |  | Islot5 |  | 247.9 | 245.6 |
| c14 |  | Islot3 |  | 1.21 | 1.205 |
| c14 |  | Vcm |  | 1.149 | 1.151 |
| c14 |  | Vref |  | 0.783 | 0.785 |
| c14 |  | OPok |  | 1 | 1 |
| c15 | vdd 5.5, corner_mos ff, corner_r typical, temp -40 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.998 |
| c15 |  | Offset | -6 ... 6 mV | 0.05155 | 0.1199 |
| c15 |  | Err_max |  ... 6.5 mV | 61.74 | 55.74 |
| c15 |  | INL |  | 0.04513 | 0.05299 |
| c15 |  | Iring |  ... 811 uA | 306.5 | 308.7 |
| c15 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c15 |  | Islot5 |  | 214.6 | 212.6 |
| c15 |  | Islot3 |  | 2.178 | 2.17 |
| c15 |  | Vcm |  | 1.14 | 1.14 |
| c15 |  | Vref |  | 0.494 | 0.496 |
| c15 |  | OPok |  | 1 | 1 |
| c16 | vdd 5.0, corner_mos fs, corner_r ff, temp 125 | Gain_rt | 0.975 ... 1.025  | 0.998 | 0.998 |
| c16 |  | Offset | -6 ... 6 mV | 0.6408 | 0.5849 |
| c16 |  | Err_max |  ... 6.5 mV | 34.07 | 22.03 |
| c16 |  | INL |  | 0.3286 | 0.1696 |
| c16 |  | Iring |  ... 811 uA | 326.2 | 331.4 |
| c16 |  | Ivddd |  | 3.3e-06 | 3.3e-06 |
| c16 |  | Islot5 |  | 233.9 | 231.5 |
| c16 |  | Islot3 |  | 1.106 | 1.102 |
| c16 |  | Vcm |  | 1.136 | 1.138 |
| c16 |  | Vref |  | 0.774 | 0.775 |
| c16 |  | OPok |  | 1 | 1 |

## ac_params

| Case | Conditions | Quantity | Limit | design_subset | rcx_subset |
| --- | --- | --- | --- | ---: | ---: |
| c17 | vdd 3.3, corner_mos typical, corner_r typical, temp 27 | Acl_dB |  | -0.01672 | -0.01731 |
| c17 |  | f3dB | 0.64 ...  MHz | 1.79 | 1.5 |
| c17 |  | Peak_dB |  ... 1 dB | 8.977e-07 | 1.547e-06 |
| c17 |  | OPok |  | 1 | 1 |
| c18 | vdd 5.0, corner_mos typical, corner_r typical, temp 27 | Acl_dB |  | -0.0146 | -0.01486 |
| c18 |  | f3dB | 0.64 ...  MHz | 1.807 | 1.517 |
| c18 |  | Peak_dB |  ... 1 dB | 1.367e-06 | 1.352e-06 |
| c18 |  | OPok |  | 1 | 1 |
| c19 | vdd 3.3, corner_mos ss, corner_r ss, temp -40 | Acl_dB |  | -0.01845 | -0.01918 |
| c19 |  | f3dB | 0.64 ...  MHz | 1.365 | 1.139 |
| c19 |  | Peak_dB |  ... 1 dB | 1.994e-06 | 2.575e-06 |
| c19 |  | OPok |  | 1 | 1 |
| c20 | vdd 5.5, corner_mos ff, corner_r ff, temp 125 | Acl_dB |  | -0.09863 | -0.1044 |
| c20 |  | f3dB | 0.64 ...  MHz | 2.378 | 2.018 |
| c20 |  | Peak_dB |  ... 1 dB | 3.117e-07 | 1.016e-06 |
| c20 |  | OPok |  | 1 | 1 |
| c21 | vdd 5.0, corner_mos fs, corner_r ss, temp -40 | Acl_dB |  | -0.01582 | -0.01572 |
| c21 |  | f3dB | 0.64 ...  MHz | 1.403 | 1.175 |
| c21 |  | Peak_dB |  ... 1 dB | 2.349e-06 | 2.579e-06 |
| c21 |  | OPok |  | 1 | 1 |
| c22 | vdd 3.0, corner_mos ss, corner_r typical, temp 125 | Acl_dB |  | -0.01502 | -0.01521 |
| c22 |  | f3dB | 0.64 ...  MHz | 1.779 | 1.5 |
| c22 |  | Peak_dB |  ... 1 dB | 9.536e-07 | 1.113e-06 |
| c22 |  | OPok |  | 1 | 1 |
| c23 | vdd 3.0, corner_mos ss, corner_r ff, temp 27 | Acl_dB |  | -289.8 | -0.01562 |
| c23 |  | f3dB | 0.64 ...  MHz | 0 | 1.817 |
| c23 |  | Peak_dB |  ... 1 dB | 122.2 | 1.16e-06 |
| c23 |  | OPok |  | -1 | 1 |
| c24 | vdd 3.3, corner_mos ff, corner_r ss, temp 27 | Acl_dB |  | -0.0217 | -0.02232 |
| c24 |  | f3dB | 0.64 ...  MHz | 1.523 | 1.273 |
| c24 |  | Peak_dB |  ... 1 dB | 1.979e-06 | 2.4e-06 |
| c24 |  | OPok |  | 1 | 1 |

