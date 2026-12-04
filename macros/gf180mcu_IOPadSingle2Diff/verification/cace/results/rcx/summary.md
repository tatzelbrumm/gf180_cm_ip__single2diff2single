
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| S01 Gain             | ngspice              | Gain                 |            1.99 |    1.99984 |            2 |    1.99984 |         2.01 |    1.99984 |   Pass ✅    |
| S01 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.055 mV |         0 mV |  -0.055 mV |         1 mV |  -0.055 mV |   Pass ✅    |
| S01 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.174 mV |          any |   0.174 mV |         2 mV |   0.174 mV |   Pass ✅    |
| S01 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  26.710 mV |          any |  26.710 mV |        30 mV |  26.710 mV |   Pass ✅    |
| S01 Ring current     | ngspice              | Iio                  |             any |  96.307 uA |          any |  96.307 uA |       135 uA |  96.307 uA |   Pass ✅    |
| S01 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S02 Gain             | ngspice              | Gain                 |            1.99 |    2.00092 |            2 |    2.00092 |         2.01 |    2.00092 |   Pass ✅    |
| S02 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.074 mV |         0 mV |  -0.074 mV |         1 mV |  -0.074 mV |   Pass ✅    |
| S02 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   4.378 mV |          any |   4.378 mV |         2 mV |   4.378 mV |   Fail ❌    |
| S02 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  36.106 mV |          any |  36.106 mV |        30 mV |  36.106 mV |   Fail ❌    |
| S02 Ring current     | ngspice              | Iio                  |             any |  94.399 uA |          any |  94.399 uA |       135 uA |  94.399 uA |   Pass ✅    |
| S02 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S03 Gain             | ngspice              | Gain                 |            1.99 |    1.99997 |            2 |    1.99997 |         2.01 |    1.99997 |   Pass ✅    |
| S03 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.053 mV |         0 mV |  -0.053 mV |         1 mV |  -0.053 mV |   Pass ✅    |
| S03 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.533 mV |          any |   0.533 mV |         2 mV |   0.533 mV |   Pass ✅    |
| S03 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  17.261 mV |          any |  17.261 mV |        30 mV |  17.261 mV |   Pass ✅    |
| S03 Ring current     | ngspice              | Iio                  |             any |  95.796 uA |          any |  95.796 uA |       135 uA |  95.796 uA |   Pass ✅    |
| S03 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S04 Gain             | ngspice              | Gain                 |            1.99 |    2.00075 |            2 |    2.00075 |         2.01 |    2.00075 |   Pass ✅    |
| S04 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.053 mV |         0 mV |  -0.053 mV |         1 mV |  -0.053 mV |   Pass ✅    |
| S04 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   2.225 mV |          any |   2.225 mV |         2 mV |   2.225 mV |   Fail ❌    |
| S04 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  25.845 mV |          any |  25.845 mV |        30 mV |  25.845 mV |   Pass ✅    |
| S04 Ring current     | ngspice              | Iio                  |             any |  94.399 uA |          any |  94.399 uA |       135 uA |  94.399 uA |   Pass ✅    |
| S04 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S05 Gain             | ngspice              | Gain                 |            1.99 |    1.99968 |            2 |    1.99968 |         2.01 |    1.99968 |   Pass ✅    |
| S05 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.054 mV |         0 mV |  -0.054 mV |         1 mV |  -0.054 mV |   Pass ✅    |
| S05 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.203 mV |          any |   0.203 mV |         2 mV |   0.203 mV |   Pass ✅    |
| S05 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  23.282 mV |          any |  23.282 mV |        30 mV |  23.282 mV |   Pass ✅    |
| S05 Ring current     | ngspice              | Iio                  |             any |  97.396 uA |          any |  97.396 uA |       135 uA |  97.396 uA |   Pass ✅    |
| S05 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S06 Gain             | ngspice              | Gain                 |            1.99 |    1.99966 |            2 |    1.99966 |         2.01 |    1.99966 |   Pass ✅    |
| S06 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.055 mV |         0 mV |  -0.055 mV |         1 mV |  -0.055 mV |   Pass ✅    |
| S06 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.104 mV |          any |   0.104 mV |         2 mV |   0.104 mV |   Pass ✅    |
| S06 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  32.163 mV |          any |  32.163 mV |        30 mV |  32.163 mV |   Fail ❌    |
| S06 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 101.178 uA |          any | 101.178 uA |       205 uA | 101.178 uA |   Pass ✅    |
| S06 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S07 Gain             | ngspice              | Gain                 |            1.99 |    1.99904 |            2 |    1.99904 |         2.01 |    1.99904 |   Pass ✅    |
| S07 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.050 mV |         0 mV |  -0.050 mV |         1 mV |  -0.050 mV |   Pass ✅    |
| S07 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.353 mV |          any |   0.353 mV |         2 mV |   0.353 mV |   Pass ✅    |
| S07 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  27.575 mV |          any |  27.575 mV |        30 mV |  27.575 mV |   Pass ✅    |
| S07 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 101.138 uA |          any | 101.138 uA |       205 uA | 101.138 uA |   Pass ✅    |
| S07 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S08 Gain             | ngspice              | Gain                 |            1.99 |    1.99839 |            2 |    1.99839 |         2.01 |    1.99839 |   Pass ✅    |
| S08 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.074 mV |         0 mV |  -0.074 mV |         1 mV |  -0.074 mV |   Pass ✅    |
| S08 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.108 mV |          any |   0.108 mV |         2 mV |   0.108 mV |   Pass ✅    |
| S08 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  57.490 mV |          any |  57.490 mV |        30 mV |  57.490 mV |   Fail ❌    |
| S08 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 104.903 uA |          any | 104.903 uA |       205 uA | 104.903 uA |   Pass ✅    |
| S08 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S09 Gain             | ngspice              | Gain                 |            1.99 |    1.99851 |            2 |    1.99851 |         2.01 |    1.99851 |   Pass ✅    |
| S09 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.064 mV |         0 mV |  -0.064 mV |         1 mV |  -0.064 mV |   Pass ✅    |
| S09 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.096 mV |          any |   0.096 mV |         2 mV |   0.096 mV |   Pass ✅    |
| S09 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  47.433 mV |          any |  47.433 mV |        30 mV |  47.433 mV |   Fail ❌    |
| S09 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 106.662 uA |          any | 106.662 uA |       205 uA | 106.662 uA |   Pass ✅    |
| S09 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S10 Gain vs iref     | ngspice              | Gain                 |            1.99 |    1.99987 |            2 |    1.99987 |         2.01 |    1.99987 |   Pass ✅    |
| S10 Input offset vs iref | ngspice              | Vos_in               |           -1 mV |  -0.086 mV |         0 mV |  -0.086 mV |         1 mV |  -0.086 mV |   Pass ✅    |
| S10 INL vs iref      | ngspice              | INL                  |             any |   0.485 mV |          any |   0.485 mV |          any |   0.485 mV |   Pass ✅    |
| S10 Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV |  37.687 mV |          any |  37.687 mV |        30 mV |  37.687 mV |   Fail ❌    |
| S10 Ring current vs iref | ngspice              | Iio                  |             any | 132.968 uA |          any | 132.968 uA |          any | 132.968 uA |   Pass ✅    |
| S10 VDD current vs iref | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S11 Gain vs vref and vcm | ngspice              | Gain                 |             any |    3.21637 |            2 |    3.21637 |          any |    3.21637 |   Pass ✅    |
| S11 INL vs vref and vcm (report) | ngspice              | INL                  |             any | 115.831 mV |          any | 115.831 mV |          any | 115.831 mV |   Pass ✅    |
| S11 Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any | -94.089 mV |          any | -94.089 mV |          any | -94.089 mV |   Pass ✅    |
| S12 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.000 V |       0.15 V |    0.000 V |   Pass ✅    |
| S12 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |          0.85 V |    1.140 V |          any |    1.140 V |          any |    1.140 V |   Pass ✅    |
| S13 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.096 V |          any |    0.096 V |       0.15 V |    0.096 V |   Pass ✅    |
| S13 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |          0.85 V |    0.953 V |          any |    0.953 V |          any |    0.953 V |   Pass ✅    |
| S14 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.175 V |          any |    0.175 V |      0.408 V |    0.175 V |   Pass ✅    |
| S14 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |         1.108 V |    1.376 V |          any |    1.376 V |          any |    1.376 V |   Pass ✅    |
| S15 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.343 V |          any |    0.343 V |      0.408 V |    0.343 V |   Pass ✅    |
| S15 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |         1.108 V |    1.200 V |          any |    1.200 V |          any |    1.200 V |   Pass ✅    |
| S16 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.018 dB |      6.02 dB |   6.018 dB |          any |   6.018 dB |   Pass ✅    |
| S16 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.060 MHz |          any |  2.060 MHz |          any |  2.060 MHz |   Pass ✅    |
| S16 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   89.035 ° |          any |   89.035 ° |          any |   89.035 ° |   Pass ✅    |
| S16 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   74.827 ° |          any |   74.827 ° |          any |   74.827 ° |   Pass ✅    |
| S16 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 119.378 dB |          any | 119.378 dB |          any | 119.378 dB |   Pass ✅    |
| S16 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  82.036 dB |          any |  82.036 dB |          any |  82.036 dB |   Pass ✅    |
| S16 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 111.920 dB |          any | 111.920 dB |          any | 111.920 dB |   Pass ✅    |
| S16 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  78.763 dB |          any |  78.763 dB |          any |  78.763 dB |   Pass ✅    |
| S16 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 113.971 dB |          any | 113.971 dB |          any | 113.971 dB |   Pass ✅    |
| S16 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -46.173 dB |          any | -46.173 dB |       -30 dB | -46.173 dB |   Pass ✅    |
| S17 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.018 dB |      6.02 dB |   6.018 dB |          any |   6.018 dB |   Pass ✅    |
| S17 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.073 MHz |          any |  2.073 MHz |          any |  2.073 MHz |   Pass ✅    |
| S17 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   88.969 ° |          any |   88.969 ° |          any |   88.969 ° |   Pass ✅    |
| S17 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   75.030 ° |          any |   75.030 ° |          any |   75.030 ° |   Pass ✅    |
| S17 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 115.304 dB |          any | 115.304 dB |          any | 115.304 dB |   Pass ✅    |
| S17 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  83.111 dB |          any |  83.111 dB |          any |  83.111 dB |   Pass ✅    |
| S17 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 118.330 dB |          any | 118.330 dB |          any | 118.330 dB |   Pass ✅    |
| S17 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  78.791 dB |          any |  78.791 dB |          any |  78.791 dB |   Pass ✅    |
| S17 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 114.613 dB |          any | 114.613 dB |          any | 114.613 dB |   Pass ✅    |
| S17 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -50.426 dB |          any | -50.426 dB |       -30 dB | -50.426 dB |   Pass ✅    |
| S18 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.016 dB |      6.02 dB |   6.016 dB |          any |   6.016 dB |   Pass ✅    |
| S18 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.669 MHz |          any |  1.669 MHz |          any |  1.669 MHz |   Pass ✅    |
| S18 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   89.827 ° |          any |   89.827 ° |          any |   89.827 ° |   Pass ✅    |
| S18 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   78.758 ° |          any |   78.758 ° |          any |   78.758 ° |   Pass ✅    |
| S18 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 116.669 dB |          any | 116.669 dB |          any | 116.669 dB |   Pass ✅    |
| S18 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  81.928 dB |          any |  81.928 dB |          any |  81.928 dB |   Pass ✅    |
| S18 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 108.859 dB |          any | 108.859 dB |          any | 108.859 dB |   Pass ✅    |
| S18 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  75.984 dB |          any |  75.984 dB |          any |  75.984 dB |   Pass ✅    |
| S18 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 113.217 dB |          any | 113.217 dB |          any | 113.217 dB |   Pass ✅    |
| S18 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -41.163 dB |          any | -41.163 dB |       -30 dB | -41.163 dB |   Pass ✅    |
| S19 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.019 dB |      6.02 dB |   6.019 dB |          any |   6.019 dB |   Pass ✅    |
| S19 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.524 MHz |          any |  2.524 MHz |          any |  2.524 MHz |   Pass ✅    |
| S19 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   87.532 ° |          any |   87.532 ° |          any |   87.532 ° |   Pass ✅    |
| S19 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   69.818 ° |          any |   69.818 ° |          any |   69.818 ° |   Pass ✅    |
| S19 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 120.291 dB |          any | 120.291 dB |          any | 120.291 dB |   Pass ✅    |
| S19 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  83.329 dB |          any |  83.329 dB |          any |  83.329 dB |   Pass ✅    |
| S19 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 121.412 dB |          any | 121.412 dB |          any | 121.412 dB |   Pass ✅    |
| S19 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  81.546 dB |          any |  81.546 dB |          any |  81.546 dB |   Pass ✅    |
| S19 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 114.975 dB |          any | 114.975 dB |          any | 114.975 dB |   Pass ✅    |
| S19 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -56.156 dB |          any | -56.156 dB |       -30 dB | -56.156 dB |   Pass ✅    |
| S20 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.019 dB |      6.02 dB |   6.019 dB |          any |   6.019 dB |   Pass ✅    |
| S20 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.570 MHz |          any |  2.570 MHz |          any |  2.570 MHz |   Pass ✅    |
| S20 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   87.657 ° |          any |   87.657 ° |          any |   87.657 ° |   Pass ✅    |
| S20 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   69.423 ° |          any |   69.423 ° |          any |   69.423 ° |   Pass ✅    |
| S20 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 121.107 dB |          any | 121.107 dB |          any | 121.107 dB |   Pass ✅    |
| S20 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  81.881 dB |          any |  81.881 dB |          any |  81.881 dB |   Pass ✅    |
| S20 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 114.804 dB |          any | 114.804 dB |          any | 114.804 dB |   Pass ✅    |
| S20 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  81.954 dB |          any |  81.954 dB |          any |  81.954 dB |   Pass ✅    |
| S20 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 114.174 dB |          any | 114.174 dB |          any | 114.174 dB |   Pass ✅    |
| S20 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -48.983 dB |          any | -48.983 dB |       -30 dB | -48.983 dB |   Pass ✅    |
| S21 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.017 dB |      6.02 dB |   6.017 dB |          any |   6.017 dB |   Pass ✅    |
| S21 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.807 MHz |          any |  1.807 MHz |          any |  1.807 MHz |   Pass ✅    |
| S21 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   88.787 ° |          any |   88.787 ° |          any |   88.787 ° |   Pass ✅    |
| S21 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   74.395 ° |          any |   74.395 ° |          any |   74.395 ° |   Pass ✅    |
| S21 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 119.484 dB |          any | 119.484 dB |          any | 119.484 dB |   Pass ✅    |
| S21 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  81.513 dB |          any |  81.513 dB |          any |  81.513 dB |   Pass ✅    |
| S21 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 111.927 dB |          any | 111.927 dB |          any | 111.927 dB |   Pass ✅    |
| S21 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  77.091 dB |          any |  77.091 dB |          any |  77.091 dB |   Pass ✅    |
| S21 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 113.291 dB |          any | 113.291 dB |          any | 113.291 dB |   Pass ✅    |
| S21 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -42.107 dB |          any | -42.107 dB |       -30 dB | -42.107 dB |   Pass ✅    |
| S22 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.012 dB |      6.02 dB |   6.012 dB |          any |   6.012 dB |   Pass ✅    |
| S22 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.671 MHz |          any |  1.671 MHz |          any |  1.671 MHz |   Pass ✅    |
| S22 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   89.888 ° |          any |   89.888 ° |          any |   89.888 ° |   Pass ✅    |
| S22 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   78.761 ° |          any |   78.761 ° |          any |   78.761 ° |   Pass ✅    |
| S22 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 113.907 dB |          any | 113.907 dB |          any | 113.907 dB |   Pass ✅    |
| S22 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  81.452 dB |          any |  81.452 dB |          any |  81.452 dB |   Pass ✅    |
| S22 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 108.185 dB |          any | 108.185 dB |          any | 108.185 dB |   Pass ✅    |
| S22 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  76.036 dB |          any |  76.036 dB |          any |  76.036 dB |   Pass ✅    |
| S22 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 112.128 dB |          any | 112.128 dB |          any | 112.128 dB |   Pass ✅    |
| S22 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -35.909 dB |          any | -35.909 dB |       -30 dB | -35.909 dB |   Pass ✅    |
| S23 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.013 dB |      6.02 dB |   6.013 dB |          any |   6.013 dB |   Pass ✅    |
| S23 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.702 MHz |          any |  1.702 MHz |          any |  1.702 MHz |   Pass ✅    |
| S23 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   89.956 ° |          any |   89.956 ° |          any |   89.956 ° |   Pass ✅    |
| S23 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   79.271 ° |          any |   79.271 ° |          any |   79.271 ° |   Pass ✅    |
| S23 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 104.024 dB |          any | 104.024 dB |          any | 104.024 dB |   Pass ✅    |
| S23 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  83.301 dB |          any |  83.301 dB |          any |  83.301 dB |   Pass ✅    |
| S23 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 106.894 dB |          any | 106.894 dB |          any | 106.894 dB |   Pass ✅    |
| S23 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  76.302 dB |          any |  76.302 dB |          any |  76.302 dB |   Pass ✅    |
| S23 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 114.071 dB |          any | 114.071 dB |          any | 114.071 dB |   Pass ✅    |
| S23 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -40.727 dB |          any | -40.727 dB |       -30 dB | -40.727 dB |   Pass ✅    |
| S24 Input noise density at 1 kHz | ngspice              | En_1k                |             any | 551.423 nV/rtHz |          any | 551.423 nV/rtHz | 1000 nV/rtHz | 551.423 nV/rtHz |   Pass ✅    |
| S24 Input noise density at 100 kHz | ngspice              | En_100k              |             any | 136.519 nV/rtHz |          any | 136.519 nV/rtHz |  250 nV/rtHz | 136.519 nV/rtHz |   Pass ✅    |
| S24 Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 438.521 uV |          any | 438.521 uV |      1000 uV | 438.521 uV |   Pass ✅    |
| S25 Input noise density at 1 kHz | ngspice              | En_1k                |             any | 628.903 nV/rtHz |          any | 628.903 nV/rtHz | 1000 nV/rtHz | 628.903 nV/rtHz |   Pass ✅    |
| S25 Input noise density at 100 kHz | ngspice              | En_100k              |             any | 138.899 nV/rtHz |          any | 138.899 nV/rtHz |  250 nV/rtHz | 138.899 nV/rtHz |   Pass ✅    |
| S25 Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 431.631 uV |          any | 431.631 uV |      1000 uV | 431.631 uV |   Pass ✅    |
| S26 Input noise density at 1 kHz | ngspice              | En_1k                |             any | 485.363 nV/rtHz |          any | 485.363 nV/rtHz | 1000 nV/rtHz | 485.363 nV/rtHz |   Pass ✅    |
| S26 Input noise density at 100 kHz | ngspice              | En_100k              |             any | 136.652 nV/rtHz |          any | 136.652 nV/rtHz |  250 nV/rtHz | 136.652 nV/rtHz |   Pass ✅    |
| S26 Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 451.608 uV |          any | 451.608 uV |      1000 uV | 451.608 uV |   Pass ✅    |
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
| S33 Ring current, off | ngspice              | Iio_pd               |             any |   7.802 nA |          any |   7.802 nA |      1000 nA |   7.802 nA |   Pass ✅    |
| S33 VDD current, off | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| S33 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |   0.023 nA |          any |   0.023 nA |       100 nA |   0.023 nA |   Pass ✅    |
| S33 Differential output, off | ngspice              | Vod_pd               |           -1 mV |   0.009 mV |          any |   0.009 mV |         1 mV |   0.009 mV |   Pass ✅    |
| S33 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.003 mV |          any |  -0.003 mV |         1 mV |  -0.003 mV |   Pass ✅    |
| S34 Ring current, off | ngspice              | Iio_pd               |             any |  10.972 nA |          any |  10.972 nA |      1000 nA |  10.972 nA |   Pass ✅    |
| S34 VDD current, off | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| S34 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |   7.740 nA |          any |   7.740 nA |       100 nA |   7.740 nA |   Pass ✅    |
| S34 Differential output, off | ngspice              | Vod_pd               |           -1 mV |   0.013 mV |          any |   0.013 mV |         1 mV |   0.013 mV |   Pass ✅    |
| S34 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.001 mV |          any |  -0.001 mV |         1 mV |  -0.001 mV |   Pass ✅    |
| S35 Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |  18.045 nA |          any |  18.045 nA |      1515 nA |  18.045 nA |   Pass ✅    |
| S35 VDD current, off | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| S35 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |  10.187 nA |          any |  10.187 nA |       100 nA |  10.187 nA |   Pass ✅    |
| S35 Differential output, off | ngspice              | Vod_pd               |           -1 mV |   0.010 mV |          any |   0.010 mV |         1 mV |   0.010 mV |   Pass ✅    |
| S35 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.001 mV |          any |  -0.001 mV |         1 mV |  -0.001 mV |   Pass ✅    |
| S36 Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |  19.442 nA |          any |  19.442 nA |      1515 nA |  19.442 nA |   Pass ✅    |
| S36 VDD current, off | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| S36 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |  -1.123 nA |          any |  -1.123 nA |       100 nA |  -1.123 nA |   Pass ✅    |
| S36 Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.000 mV |          any |  -0.000 mV |         1 mV |  -0.000 mV |   Pass ✅    |
| S36 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |   0.013 mV |          any |   0.013 mV |         1 mV |   0.013 mV |   Pass ✅    |
| S37 Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |   4.884 mA |          any |   4.884 mA |          any |   4.884 mA |   Pass ✅    |
| S37 Ring current under fault | ngspice              | Iring_f              |             any |  -4.884 mA |          any |  -4.884 mA |          any |  -4.884 mA |   Pass ✅    |
| S37 DVDD under fault | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    0.000 V |          any |    0.000 V |   Pass ✅    |
| S37 Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    0.000 V |          any |    0.000 V |   Pass ✅    |
| S37 Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.000 V |          any |    0.000 V |   Pass ✅    |
| S38 Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -0.013 mA |          any |  -0.013 mA |          any |  -0.013 mA |   Pass ✅    |
| S38 Ring current under fault | ngspice              | Iring_f              |             any |   0.102 mA |          any |   0.102 mA |          any |   0.102 mA |   Pass ✅    |
| S38 DVDD under fault | ngspice              | Vdvdd_f              |             any |    5.500 V |          any |    5.500 V |          any |    5.500 V |   Pass ✅    |
| S38 Higher output under fault | ngspice              | Vout_max             |             any |    4.794 V |          any |    4.794 V |          any |    4.794 V |   Pass ✅    |
| S38 Lower output under fault | ngspice              | Vout_min             |             any |    0.305 V |          any |    0.305 V |          any |    0.305 V |   Pass ✅    |
| S39 Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |     1.9994 |          any |     1.9994 |          any |     1.9994 |   Pass ✅    |
| S39 Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  2.060 MHz |          any |  2.060 MHz |          any |  2.060 MHz |   Pass ✅    |
| S39 Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    1.362 V |          any |    1.362 V |          any |    1.362 V |   Pass ✅    |
| S39 Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   89.035 ° |          any |   89.035 ° |          any |   89.035 ° |   Pass ✅    |
| S39 Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  96.311 uA |          any |  96.311 uA |          any |  96.311 uA |   Pass ✅    |
| S39 Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| S40 Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99946 |          any |    1.99946 |          any |    1.99946 |   Pass ✅    |
| S40 Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  2.073 MHz |          any |  2.073 MHz |          any |  2.073 MHz |   Pass ✅    |
| S40 Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.357 V |          any |    1.357 V |          any |    1.357 V |   Pass ✅    |
| S40 Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   88.969 ° |          any |   88.969 ° |          any |   88.969 ° |   Pass ✅    |
| S40 Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any | 101.182 uA |          any | 101.182 uA |          any | 101.182 uA |   Pass ✅    |
| S40 Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| S41 Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99932 |          any |    1.99932 |          any |    1.99932 |   Pass ✅    |
| S41 Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  2.678 MHz |          any |  2.678 MHz |          any |  2.678 MHz |   Pass ✅    |
| S41 Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.969 V |          any |    0.969 V |          any |    0.969 V |   Pass ✅    |
| S41 Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   88.337 ° |          any |   88.337 ° |          any |   88.337 ° |   Pass ✅    |
| S41 Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any | 129.820 uA |          any | 129.820 uA |          any | 129.820 uA |   Pass ✅    |
| S41 Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   6.700 uA |          any |   6.700 uA |          any |   6.700 uA |   Pass ✅    |

