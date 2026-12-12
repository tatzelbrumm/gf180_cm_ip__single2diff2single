
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| S01 Gain             | ngspice              | Gain                 |            1.99 |    1.99977 |            2 |    1.99977 |         2.01 |    1.99977 |   Pass ✅    |
| S01 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| S01 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.191 mV |          any |   0.191 mV |         2 mV |   0.191 mV |   Pass ✅    |
| S01 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -3.157 mV |          any |  -3.157 mV |        30 mV |  -3.157 mV |   Pass ✅    |
| S01 Ring current     | ngspice              | Iio                  |             any |  96.366 uA |          any |  96.366 uA |       135 uA |  96.366 uA |   Pass ✅    |
| S01 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S02 Gain             | ngspice              | Gain                 |            1.99 |    2.00167 |            2 |    2.00167 |         2.01 |    2.00167 |   Pass ✅    |
| S02 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| S02 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   4.313 mV |          any |   4.313 mV |         2 mV |   4.313 mV |   Fail ❌    |
| S02 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -5.755 mV |          any |  -5.755 mV |        30 mV |  -5.755 mV |   Pass ✅    |
| S02 Ring current     | ngspice              | Iio                  |             any |  94.489 uA |          any |  94.489 uA |       135 uA |  94.489 uA |   Pass ✅    |
| S02 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S03 Gain             | ngspice              | Gain                 |            1.99 |    2.00017 |            2 |    2.00017 |         2.01 |    2.00017 |   Pass ✅    |
| S03 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |  -0.000 mV |         1 mV |  -0.000 mV |   Pass ✅    |
| S03 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.466 mV |          any |   0.466 mV |         2 mV |   0.466 mV |   Pass ✅    |
| S03 Output common-mode error | ngspice              | Vcm_err              |          -30 mV | -17.090 mV |          any | -17.090 mV |        30 mV | -17.090 mV |   Pass ✅    |
| S03 Ring current     | ngspice              | Iio                  |             any |  95.888 uA |          any |  95.888 uA |       135 uA |  95.888 uA |   Pass ✅    |
| S03 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S04 Gain             | ngspice              | Gain                 |            1.99 |    2.00086 |            2 |    2.00086 |         2.01 |    2.00086 |   Pass ✅    |
| S04 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| S04 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   2.118 mV |          any |   2.118 mV |         2 mV |   2.118 mV |   Fail ❌    |
| S04 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -4.122 mV |          any |  -4.122 mV |        30 mV |  -4.122 mV |   Pass ✅    |
| S04 Ring current     | ngspice              | Iio                  |             any |  94.489 uA |          any |  94.489 uA |       135 uA |  94.489 uA |   Pass ✅    |
| S04 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S05 Gain             | ngspice              | Gain                 |            1.99 |    1.99966 |            2 |    1.99966 |         2.01 |    1.99966 |   Pass ✅    |
| S05 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |  -0.000 mV |         1 mV |  -0.000 mV |   Pass ✅    |
| S05 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.232 mV |          any |   0.232 mV |         2 mV |   0.232 mV |   Pass ✅    |
| S05 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -4.557 mV |          any |  -4.557 mV |        30 mV |  -4.557 mV |   Pass ✅    |
| S05 Ring current     | ngspice              | Iio                  |             any |  97.411 uA |          any |  97.411 uA |       135 uA |  97.411 uA |   Pass ✅    |
| S05 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S06 Gain             | ngspice              | Gain                 |            1.99 |    1.99946 |            2 |    1.99946 |         2.01 |    1.99946 |   Pass ✅    |
| S06 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| S06 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.127 mV |          any |   0.127 mV |         2 mV |   0.127 mV |   Pass ✅    |
| S06 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -0.196 mV |          any |  -0.196 mV |        30 mV |  -0.196 mV |   Pass ✅    |
| S06 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 101.247 uA |          any | 101.247 uA |       205 uA | 101.247 uA |   Pass ✅    |
| S06 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S07 Gain             | ngspice              | Gain                 |            1.99 |    1.99877 |            2 |    1.99877 |         2.01 |    1.99877 |   Pass ✅    |
| S07 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| S07 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.749 mV |          any |   0.749 mV |         2 mV |   0.749 mV |   Pass ✅    |
| S07 Output common-mode error | ngspice              | Vcm_err              |          -30 mV | -11.197 mV |          any | -11.197 mV |        30 mV | -11.197 mV |   Pass ✅    |
| S07 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 101.285 uA |          any | 101.285 uA |       205 uA | 101.285 uA |   Pass ✅    |
| S07 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S08 Gain             | ngspice              | Gain                 |            1.99 |    1.99781 |            2 |    1.99781 |         2.01 |    1.99781 |   Pass ✅    |
| S08 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| S08 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.130 mV |          any |   0.130 mV |         2 mV |   0.130 mV |   Pass ✅    |
| S08 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  15.475 mV |          any |  15.475 mV |        30 mV |  15.475 mV |   Pass ✅    |
| S08 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 104.991 uA |          any | 104.991 uA |       205 uA | 104.991 uA |   Pass ✅    |
| S08 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S09 Gain             | ngspice              | Gain                 |            1.99 |    1.99797 |            2 |    1.99797 |         2.01 |    1.99797 |   Pass ✅    |
| S09 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| S09 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.121 mV |          any |   0.121 mV |         2 mV |   0.121 mV |   Pass ✅    |
| S09 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  11.711 mV |          any |  11.711 mV |        30 mV |  11.711 mV |   Pass ✅    |
| S09 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 106.651 uA |          any | 106.651 uA |       205 uA | 106.651 uA |   Pass ✅    |
| S09 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S10 Gain vs iref     | ngspice              | Gain                 |            1.99 |    2.00014 |            2 |    2.00014 |         2.01 |    2.00014 |   Pass ✅    |
| S10 Input offset vs iref | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| S10 INL vs iref      | ngspice              | INL                  |             any |   0.665 mV |          any |   0.665 mV |          any |   0.665 mV |   Pass ✅    |
| S10 Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV | -14.574 mV |          any | -14.574 mV |        30 mV | -14.574 mV |   Pass ✅    |
| S10 Ring current vs iref | ngspice              | Iio                  |             any | 133.128 uA |          any | 133.128 uA |          any | 133.128 uA |   Pass ✅    |
| S10 VDD current vs iref | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S11 Gain vs vref and vcm | ngspice              | Gain                 |             any |    3.16771 |            2 |    3.16771 |          any |    3.16771 |   Pass ✅    |
| S11 INL vs vref and vcm (report) | ngspice              | INL                  |             any | 113.679 mV |          any | 113.679 mV |          any | 113.679 mV |   Pass ✅    |
| S11 Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any | -123.173 mV |          any | -123.173 mV |          any | -123.173 mV |   Pass ✅    |
| S12 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.000 V |       0.15 V |    0.000 V |   Pass ✅    |
| S12 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |          0.85 V |    1.100 V |          any |    1.100 V |          any |    1.100 V |   Pass ✅    |
| S13 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.122 V |          any |    0.122 V |       0.15 V |    0.122 V |   Pass ✅    |
| S13 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |          0.85 V |    0.922 V |          any |    0.922 V |          any |    0.922 V |   Pass ✅    |
| S14 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.214 V |          any |    0.214 V |      0.408 V |    0.214 V |   Pass ✅    |
| S14 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |         1.108 V |    1.335 V |          any |    1.335 V |          any |    1.335 V |   Pass ✅    |
| S15 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.383 V |          any |    0.383 V |      0.408 V |    0.383 V |   Pass ✅    |
| S15 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |         1.108 V |    1.156 V |          any |    1.156 V |          any |    1.156 V |   Pass ✅    |
| S16 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.018 dB |      6.02 dB |   6.018 dB |          any |   6.018 dB |   Pass ✅    |
| S16 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.343 MHz |          any |  2.343 MHz |          any |  2.343 MHz |   Pass ✅    |
| S16 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   89.028 ° |          any |   89.028 ° |          any |   89.028 ° |   Pass ✅    |
| S16 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   75.463 ° |          any |   75.463 ° |          any |   75.463 ° |   Pass ✅    |
| S16 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 123.452 dB |          any | 123.452 dB |          any | 123.452 dB |   Pass ✅    |
| S16 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  83.452 dB |          any |  83.452 dB |          any |  83.452 dB |   Pass ✅    |
| S16 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.753 dB |          any | 123.753 dB |          any | 123.753 dB |   Pass ✅    |
| S16 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.753 dB |          any |  83.753 dB |          any |  83.753 dB |   Pass ✅    |
| S16 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.581 dB |          any | 117.581 dB |          any | 117.581 dB |   Pass ✅    |
| S16 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -49.029 dB |          any | -49.029 dB |       -30 dB | -49.029 dB |   Pass ✅    |
| S17 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.017 dB |      6.02 dB |   6.017 dB |          any |   6.017 dB |   Pass ✅    |
| S17 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.358 MHz |          any |  2.358 MHz |          any |  2.358 MHz |   Pass ✅    |
| S17 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   88.957 ° |          any |   88.957 ° |          any |   88.957 ° |   Pass ✅    |
| S17 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   75.735 ° |          any |   75.735 ° |          any |   75.735 ° |   Pass ✅    |
| S17 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 124.644 dB |          any | 124.644 dB |          any | 124.644 dB |   Pass ✅    |
| S17 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  84.644 dB |          any |  84.644 dB |          any |  84.644 dB |   Pass ✅    |
| S17 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.754 dB |          any | 123.754 dB |          any | 123.754 dB |   Pass ✅    |
| S17 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.754 dB |          any |  83.754 dB |          any |  83.754 dB |   Pass ✅    |
| S17 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 118.167 dB |          any | 118.167 dB |          any | 118.167 dB |   Pass ✅    |
| S17 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -58.701 dB |          any | -58.701 dB |       -30 dB | -58.701 dB |   Pass ✅    |
| S18 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.017 dB |      6.02 dB |   6.017 dB |          any |   6.017 dB |   Pass ✅    |
| S18 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.910 MHz |          any |  1.910 MHz |          any |  1.910 MHz |   Pass ✅    |
| S18 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   89.433 ° |          any |   89.433 ° |          any |   89.433 ° |   Pass ✅    |
| S18 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   78.624 ° |          any |   78.624 ° |          any |   78.624 ° |   Pass ✅    |
| S18 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 123.647 dB |          any | 123.647 dB |          any | 123.647 dB |   Pass ✅    |
| S18 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  83.647 dB |          any |  83.647 dB |          any |  83.647 dB |   Pass ✅    |
| S18 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.941 dB |          any | 123.941 dB |          any | 123.941 dB |   Pass ✅    |
| S18 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.941 dB |          any |  83.941 dB |          any |  83.941 dB |   Pass ✅    |
| S18 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.772 dB |          any | 117.772 dB |          any | 117.772 dB |   Pass ✅    |
| S18 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -43.836 dB |          any | -43.836 dB |       -30 dB | -43.836 dB |   Pass ✅    |
| S19 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.018 dB |      6.02 dB |   6.018 dB |          any |   6.018 dB |   Pass ✅    |
| S19 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.829 MHz |          any |  2.829 MHz |          any |  2.829 MHz |   Pass ✅    |
| S19 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   88.249 ° |          any |   88.249 ° |          any |   88.249 ° |   Pass ✅    |
| S19 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   71.622 ° |          any |   71.622 ° |          any |   71.622 ° |   Pass ✅    |
| S19 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 124.557 dB |          any | 124.557 dB |          any | 124.557 dB |   Pass ✅    |
| S19 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  84.557 dB |          any |  84.557 dB |          any |  84.557 dB |   Pass ✅    |
| S19 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.556 dB |          any | 123.556 dB |          any | 123.556 dB |   Pass ✅    |
| S19 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.556 dB |          any |  83.556 dB |          any |  83.556 dB |   Pass ✅    |
| S19 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 118.021 dB |          any | 118.021 dB |          any | 118.021 dB |   Pass ✅    |
| S19 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -66.043 dB |          any | -66.043 dB |       -30 dB | -66.043 dB |   Pass ✅    |
| S20 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.018 dB |      6.02 dB |   6.018 dB |          any |   6.018 dB |   Pass ✅    |
| S20 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.886 MHz |          any |  2.886 MHz |          any |  2.886 MHz |   Pass ✅    |
| S20 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   88.347 ° |          any |   88.347 ° |          any |   88.347 ° |   Pass ✅    |
| S20 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   70.925 ° |          any |   70.925 ° |          any |   70.925 ° |   Pass ✅    |
| S20 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 123.016 dB |          any | 123.016 dB |          any | 123.016 dB |   Pass ✅    |
| S20 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  83.016 dB |          any |  83.016 dB |          any |  83.016 dB |   Pass ✅    |
| S20 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.567 dB |          any | 123.567 dB |          any | 123.567 dB |   Pass ✅    |
| S20 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.567 dB |          any |  83.567 dB |          any |  83.567 dB |   Pass ✅    |
| S20 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.266 dB |          any | 117.266 dB |          any | 117.266 dB |   Pass ✅    |
| S20 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -51.245 dB |          any | -51.245 dB |       -30 dB | -51.245 dB |   Pass ✅    |
| S21 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.018 dB |      6.02 dB |   6.018 dB |          any |   6.018 dB |   Pass ✅    |
| S21 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.049 MHz |          any |  2.049 MHz |          any |  2.049 MHz |   Pass ✅    |
| S21 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   88.917 ° |          any |   88.917 ° |          any |   88.917 ° |   Pass ✅    |
| S21 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   75.275 ° |          any |   75.275 ° |          any |   75.275 ° |   Pass ✅    |
| S21 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 122.874 dB |          any | 122.874 dB |          any | 122.874 dB |   Pass ✅    |
| S21 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  82.874 dB |          any |  82.874 dB |          any |  82.874 dB |   Pass ✅    |
| S21 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.399 dB |          any | 123.399 dB |          any | 123.399 dB |   Pass ✅    |
| S21 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.399 dB |          any |  83.399 dB |          any |  83.399 dB |   Pass ✅    |
| S21 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.112 dB |          any | 117.112 dB |          any | 117.112 dB |   Pass ✅    |
| S21 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -43.919 dB |          any | -43.919 dB |       -30 dB | -43.919 dB |   Pass ✅    |
| S22 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.018 dB |      6.02 dB |   6.018 dB |          any |   6.018 dB |   Pass ✅    |
| S22 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.912 MHz |          any |  1.912 MHz |          any |  1.912 MHz |   Pass ✅    |
| S22 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   89.458 ° |          any |   89.458 ° |          any |   89.458 ° |   Pass ✅    |
| S22 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   78.573 ° |          any |   78.573 ° |          any |   78.573 ° |   Pass ✅    |
| S22 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 123.374 dB |          any | 123.374 dB |          any | 123.374 dB |   Pass ✅    |
| S22 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  83.374 dB |          any |  83.374 dB |          any |  83.374 dB |   Pass ✅    |
| S22 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.941 dB |          any | 123.941 dB |          any | 123.941 dB |   Pass ✅    |
| S22 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.942 dB |          any |  83.942 dB |          any |  83.942 dB |   Pass ✅    |
| S22 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.632 dB |          any | 117.632 dB |          any | 117.632 dB |   Pass ✅    |
| S22 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -37.755 dB |          any | -37.755 dB |       -30 dB | -37.755 dB |   Pass ✅    |
| S23 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.011 dB |      6.02 dB |   6.011 dB |          any |   6.011 dB |   Pass ✅    |
| S23 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.953 MHz |          any |  1.953 MHz |          any |  1.953 MHz |   Pass ✅    |
| S23 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   89.461 ° |          any |   89.461 ° |          any |   89.461 ° |   Pass ✅    |
| S23 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   79.086 ° |          any |   79.086 ° |          any |   79.086 ° |   Pass ✅    |
| S23 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 125.081 dB |          any | 125.081 dB |          any | 125.081 dB |   Pass ✅    |
| S23 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  85.081 dB |          any |  85.081 dB |          any |  85.081 dB |   Pass ✅    |
| S23 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.988 dB |          any | 123.988 dB |          any | 123.988 dB |   Pass ✅    |
| S23 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.988 dB |          any |  83.988 dB |          any |  83.988 dB |   Pass ✅    |
| S23 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 118.497 dB |          any | 118.497 dB |          any | 118.497 dB |   Pass ✅    |
| S23 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -46.931 dB |          any | -46.931 dB |       -30 dB | -46.931 dB |   Pass ✅    |
| S24 Input noise density at 1 kHz | ngspice              | En_1k                |             any | 552.119 nV/rtHz |          any | 552.119 nV/rtHz | 1000 nV/rtHz | 552.119 nV/rtHz |   Pass ✅    |
| S24 Input noise density at 100 kHz | ngspice              | En_100k              |             any | 136.056 nV/rtHz |          any | 136.056 nV/rtHz |  250 nV/rtHz | 136.056 nV/rtHz |   Pass ✅    |
| S24 Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 459.930 uV |          any | 459.930 uV |      1000 uV | 459.930 uV |   Pass ✅    |
| S25 Input noise density at 1 kHz | ngspice              | En_1k                |             any | 630.161 nV/rtHz |          any | 630.161 nV/rtHz | 1000 nV/rtHz | 630.161 nV/rtHz |   Pass ✅    |
| S25 Input noise density at 100 kHz | ngspice              | En_100k              |             any | 138.345 nV/rtHz |          any | 138.345 nV/rtHz |  250 nV/rtHz | 138.345 nV/rtHz |   Pass ✅    |
| S25 Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 452.505 uV |          any | 452.505 uV |      1000 uV | 452.505 uV |   Pass ✅    |
| S26 Input noise density at 1 kHz | ngspice              | En_1k                |             any | 485.653 nV/rtHz |          any | 485.653 nV/rtHz | 1000 nV/rtHz | 485.653 nV/rtHz |   Pass ✅    |
| S26 Input noise density at 100 kHz | ngspice              | En_100k              |             any | 136.281 nV/rtHz |          any | 136.281 nV/rtHz |  250 nV/rtHz | 136.281 nV/rtHz |   Pass ✅    |
| S26 Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 473.616 uV |          any | 473.616 uV |      1000 uV | 473.616 uV |   Pass ✅    |
| S27 Rise time 10-90 % | ngspice              | t_rise               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S27 Settling time to 1 % | ngspice              | t_settle             |             any |          ​ |          any |          ​ |      1000 ns |          ​ |   Skip 🟧    |
| S27 Overshoot        | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |          5 % |          ​ |   Skip 🟧    |
| S27 Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |          ​ |          any |          ​ |        50 mV |          ​ |   Skip 🟧    |
| S28 Rise time 10-90 % | ngspice              | t_rise               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S28 Settling time to 1 % | ngspice              | t_settle             |             any |          ​ |          any |          ​ |      1000 ns |          ​ |   Skip 🟧    |
| S28 Overshoot        | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |          5 % |          ​ |   Skip 🟧    |
| S28 Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |          ​ |          any |          ​ |        50 mV |          ​ |   Skip 🟧    |
| S29 Rise time 10-90 % | ngspice              | t_rise               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S29 Settling time to 1 % | ngspice              | t_settle             |             any |          ​ |          any |          ​ |      1000 ns |          ​ |   Skip 🟧    |
| S29 Overshoot        | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |          5 % |          ​ |   Skip 🟧    |
| S29 Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |          ​ |          any |          ​ |        50 mV |          ​ |   Skip 🟧    |
| S30 Enable time      | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         3 us |          ​ |   Skip 🟧    |
| S30 Output CM glitch, high | ngspice              | Vc_max               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S30 Output CM glitch, low | ngspice              | Vc_min               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S30 Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |          ​ |        0.5 V |          ​ |          any |          ​ |   Skip 🟧    |
| S30 Ring current, enabled | ngspice              | Iio_on               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S31 Enable time      | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         3 us |          ​ |   Skip 🟧    |
| S31 Output CM glitch, high | ngspice              | Vc_max               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S31 Output CM glitch, low | ngspice              | Vc_min               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S31 Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |          ​ |        0.5 V |          ​ |          any |          ​ |   Skip 🟧    |
| S31 Ring current, enabled | ngspice              | Iio_on               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S32 Enable time      | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         3 us |          ​ |   Skip 🟧    |
| S32 Output CM glitch, high | ngspice              | Vc_max               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S32 Output CM glitch, low | ngspice              | Vc_min               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S32 Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |          ​ |        0.5 V |          ​ |          any |          ​ |   Skip 🟧    |
| S32 Ring current, enabled | ngspice              | Iio_on               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S33 Ring current, off | ngspice              | Iio_pd               |             any |   0.627 nA |          any |   0.627 nA |      1000 nA |   0.627 nA |   Pass ✅    |
| S33 VDD current, off | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| S33 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |   0.023 nA |          any |   0.023 nA |       100 nA |   0.023 nA |   Pass ✅    |
| S33 Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.000 mV |          any |  -0.000 mV |         1 mV |  -0.000 mV |   Pass ✅    |
| S33 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |  -0.000 mV |         1 mV |  -0.000 mV |   Pass ✅    |
| S34 Ring current, off | ngspice              | Iio_pd               |             any |   1.966 nA |          any |   1.966 nA |      1000 nA |   1.966 nA |   Pass ✅    |
| S34 VDD current, off | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| S34 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |   7.727 nA |          any |   7.727 nA |       100 nA |   7.727 nA |   Pass ✅    |
| S34 Differential output, off | ngspice              | Vod_pd               |           -1 mV |   0.002 mV |          any |   0.002 mV |         1 mV |   0.002 mV |   Pass ✅    |
| S34 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |  -0.000 mV |         1 mV |  -0.000 mV |   Pass ✅    |
| S35 Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   2.680 nA |          any |   2.680 nA |      1515 nA |   2.680 nA |   Pass ✅    |
| S35 VDD current, off | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| S35 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |  10.175 nA |          any |  10.175 nA |       100 nA |  10.175 nA |   Pass ✅    |
| S35 Differential output, off | ngspice              | Vod_pd               |           -1 mV |   0.001 mV |          any |   0.001 mV |         1 mV |   0.001 mV |   Pass ✅    |
| S35 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |   0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| S36 Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   3.739 nA |          any |   3.739 nA |      1515 nA |   3.739 nA |   Pass ✅    |
| S36 VDD current, off | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| S36 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |  -1.109 nA |          any |  -1.109 nA |       100 nA |  -1.109 nA |   Pass ✅    |
| S36 Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.000 mV |          any |  -0.000 mV |         1 mV |  -0.000 mV |   Pass ✅    |
| S36 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |   0.002 mV |          any |   0.002 mV |         1 mV |   0.002 mV |   Pass ✅    |
| S37 Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |   4.895 mA |          any |   4.895 mA |          any |   4.895 mA |   Pass ✅    |
| S37 Ring current under fault | ngspice              | Iring_f              |             any |  -4.895 mA |          any |  -4.895 mA |          any |  -4.895 mA |   Pass ✅    |
| S37 DVDD under fault | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    0.000 V |          any |    0.000 V |   Pass ✅    |
| S37 Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    0.000 V |          any |    0.000 V |   Pass ✅    |
| S37 Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.000 V |          any |    0.000 V |   Pass ✅    |
| S38 Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -0.013 mA |          any |  -0.013 mA |          any |  -0.013 mA |   Pass ✅    |
| S38 Ring current under fault | ngspice              | Iring_f              |             any |   0.101 mA |          any |   0.101 mA |          any |   0.101 mA |   Pass ✅    |
| S38 DVDD under fault | ngspice              | Vdvdd_f              |             any |    5.500 V |          any |    5.500 V |          any |    5.500 V |   Pass ✅    |
| S38 Higher output under fault | ngspice              | Vout_max             |             any |    4.695 V |          any |    4.695 V |          any |    4.695 V |   Pass ✅    |
| S38 Lower output under fault | ngspice              | Vout_min             |             any |    0.293 V |          any |    0.293 V |          any |    0.293 V |   Pass ✅    |
| S39 Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99936 |          any |    1.99936 |          any |    1.99936 |   Pass ✅    |
| S39 Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  2.343 MHz |          any |  2.343 MHz |          any |  2.343 MHz |   Pass ✅    |
| S39 Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    1.279 V |          any |    1.279 V |          any |    1.279 V |   Pass ✅    |
| S39 Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   89.028 ° |          any |   89.028 ° |          any |   89.028 ° |   Pass ✅    |
| S39 Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  96.370 uA |          any |  96.370 uA |          any |  96.370 uA |   Pass ✅    |
| S39 Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| S40 Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99927 |          any |    1.99927 |          any |    1.99927 |   Pass ✅    |
| S40 Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  2.358 MHz |          any |  2.358 MHz |          any |  2.358 MHz |   Pass ✅    |
| S40 Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.267 V |          any |    1.267 V |          any |    1.267 V |   Pass ✅    |
| S40 Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   88.957 ° |          any |   88.957 ° |          any |   88.957 ° |   Pass ✅    |
| S40 Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any | 101.251 uA |          any | 101.251 uA |          any | 101.251 uA |   Pass ✅    |
| S40 Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| S41 Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99933 |          any |    1.99933 |          any |    1.99933 |   Pass ✅    |
| S41 Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  3.029 MHz |          any |  3.029 MHz |          any |  3.029 MHz |   Pass ✅    |
| S41 Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.910 V |          any |    0.910 V |          any |    0.910 V |   Pass ✅    |
| S41 Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   88.636 ° |          any |   88.636 ° |          any |   88.636 ° |   Pass ✅    |
| S41 Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any | 129.860 uA |          any | 129.860 uA |          any | 129.860 uA |   Pass ✅    |
| S41 Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   6.700 uA |          any |   6.700 uA |          any |   6.700 uA |   Pass ✅    |

