
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| S01 Gain             | ngspice              | Gain                 |            1.99 |    2.00031 |            2 |    2.00031 |         2.01 |    2.00031 |   Pass ✅    |
| S01 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.125 mV |         0 mV |  -0.125 mV |         1 mV |  -0.125 mV |   Pass ✅    |
| S01 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.194 mV |          any |   0.194 mV |         2 mV |   0.194 mV |   Pass ✅    |
| S01 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  53.274 mV |          any |  53.274 mV |        30 mV |  53.274 mV |   Fail ❌    |
| S01 Ring current     | ngspice              | Iio                  |             any | 188.945 uA |          any | 188.945 uA |       135 uA | 188.945 uA |   Fail ❌    |
| S01 Pad 3.3 V supply current | ngspice              | Icore                |             any |   1.252 uA |          any |   1.252 uA |          any |   1.252 uA |   Pass ✅    |
| S02 Gain             | ngspice              | Gain                 |            1.99 |    2.00056 |            2 |    2.00056 |         2.01 |    2.00056 |   Pass ✅    |
| S02 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.130 mV |         0 mV |  -0.130 mV |         1 mV |  -0.130 mV |   Pass ✅    |
| S02 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   1.897 mV |          any |   1.897 mV |         2 mV |   1.897 mV |   Pass ✅    |
| S02 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  57.251 mV |          any |  57.251 mV |        30 mV |  57.251 mV |   Fail ❌    |
| S02 Ring current     | ngspice              | Iio                  |             any | 154.847 uA |          any | 154.847 uA |       135 uA | 154.847 uA |   Fail ❌    |
| S02 Pad 3.3 V supply current | ngspice              | Icore                |             any |   1.316 uA |          any |   1.316 uA |          any |   1.316 uA |   Pass ✅    |
| S03 Gain             | ngspice              | Gain                 |            1.99 |    2.00007 |            2 |    2.00007 |         2.01 |    2.00007 |   Pass ✅    |
| S03 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.155 mV |         0 mV |  -0.155 mV |         1 mV |  -0.155 mV |   Pass ✅    |
| S03 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.888 mV |          any |   0.888 mV |         2 mV |   0.888 mV |   Pass ✅    |
| S03 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  53.125 mV |          any |  53.125 mV |        30 mV |  53.125 mV |   Fail ❌    |
| S03 Ring current     | ngspice              | Iio                  |             any | 221.962 uA |          any | 221.962 uA |       135 uA | 221.962 uA |   Fail ❌    |
| S03 Pad 3.3 V supply current | ngspice              | Icore                |             any |   1.102 uA |          any |   1.102 uA |          any |   1.102 uA |   Pass ✅    |
| S04 Gain             | ngspice              | Gain                 |            1.99 |    2.00099 |            2 |    2.00099 |         2.01 |    2.00099 |   Pass ✅    |
| S04 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.093 mV |         0 mV |  -0.093 mV |         1 mV |  -0.093 mV |   Pass ✅    |
| S04 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.980 mV |          any |   0.980 mV |         2 mV |   0.980 mV |   Pass ✅    |
| S04 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  41.490 mV |          any |  41.490 mV |        30 mV |  41.490 mV |   Fail ❌    |
| S04 Ring current     | ngspice              | Iio                  |             any | 160.332 uA |          any | 160.332 uA |       135 uA | 160.332 uA |   Fail ❌    |
| S04 Pad 3.3 V supply current | ngspice              | Icore                |             any |   1.316 uA |          any |   1.316 uA |          any |   1.316 uA |   Pass ✅    |
| S05 Gain             | ngspice              | Gain                 |            1.99 |    1.99988 |            2 |    1.99988 |         2.01 |    1.99988 |   Pass ✅    |
| S05 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.165 mV |         0 mV |  -0.165 mV |         1 mV |  -0.165 mV |   Pass ✅    |
| S05 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.273 mV |          any |   0.273 mV |         2 mV |   0.273 mV |   Pass ✅    |
| S05 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  65.894 mV |          any |  65.894 mV |        30 mV |  65.894 mV |   Fail ❌    |
| S05 Ring current     | ngspice              | Iio                  |             any | 232.046 uA |          any | 232.046 uA |       135 uA | 232.046 uA |   Fail ❌    |
| S05 Pad 3.3 V supply current | ngspice              | Icore                |             any |   1.206 uA |          any |   1.206 uA |          any |   1.206 uA |   Pass ✅    |
| S06 Gain             | ngspice              | Gain                 |            1.99 |    2.00028 |            2 |    2.00028 |         2.01 |    2.00028 |   Pass ✅    |
| S06 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.132 mV |         0 mV |  -0.132 mV |         1 mV |  -0.132 mV |   Pass ✅    |
| S06 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.117 mV |          any |   0.117 mV |         2 mV |   0.117 mV |   Pass ✅    |
| S06 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  61.050 mV |          any |  61.050 mV |        30 mV |  61.050 mV |   Fail ❌    |
| S06 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 199.143 uA |          any | 199.143 uA |       205 uA | 199.143 uA |   Pass ✅    |
| S06 Pad 3.3 V supply current | ngspice              | Icore                |             any |   1.252 uA |          any |   1.252 uA |          any |   1.252 uA |   Pass ✅    |
| S07 Gain             | ngspice              | Gain                 |            1.99 |    1.99953 |            2 |    1.99953 |         2.01 |    1.99953 |   Pass ✅    |
| S07 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.126 mV |         0 mV |  -0.126 mV |         1 mV |  -0.126 mV |   Pass ✅    |
| S07 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.227 mV |          any |   0.227 mV |         2 mV |   0.227 mV |   Pass ✅    |
| S07 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  56.146 mV |          any |  56.146 mV |        30 mV |  56.146 mV |   Fail ❌    |
| S07 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 202.571 uA |          any | 202.571 uA |       205 uA | 202.571 uA |   Pass ✅    |
| S07 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.713 uA |          any |   0.713 uA |          any |   0.713 uA |   Pass ✅    |
| S08 Gain             | ngspice              | Gain                 |            1.99 |    1.99941 |            2 |    1.99941 |         2.01 |    1.99941 |   Pass ✅    |
| S08 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.155 mV |         0 mV |  -0.155 mV |         1 mV |  -0.155 mV |   Pass ✅    |
| S08 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.067 mV |          any |   0.067 mV |         2 mV |   0.067 mV |   Pass ✅    |
| S08 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  86.541 mV |          any |  86.541 mV |        30 mV |  86.541 mV |   Fail ❌    |
| S08 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 179.151 uA |          any | 179.151 uA |       205 uA | 179.151 uA |   Pass ✅    |
| S08 Pad 3.3 V supply current | ngspice              | Icore                |             any |   1.417 uA |          any |   1.417 uA |          any |   1.417 uA |   Pass ✅    |
| S09 Gain             | ngspice              | Gain                 |            1.99 |    1.99955 |            2 |    1.99955 |         2.01 |    1.99955 |   Pass ✅    |
| S09 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.179 mV |         0 mV |  -0.179 mV |         1 mV |  -0.179 mV |   Pass ✅    |
| S09 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.081 mV |          any |   0.081 mV |         2 mV |   0.081 mV |   Pass ✅    |
| S09 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  89.048 mV |          any |  89.048 mV |        30 mV |  89.048 mV |   Fail ❌    |
| S09 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 212.293 uA |          any | 212.293 uA |       205 uA | 212.293 uA |   Fail ❌    |
| S09 Pad 3.3 V supply current | ngspice              | Icore                |             any |   2.172 uA |          any |   2.172 uA |          any |   2.172 uA |   Pass ✅    |
| S10 Gain vs iref     | ngspice              | Gain                 |            1.99 |    2.00035 |            2 |    2.00035 |         2.01 |    2.00035 |   Pass ✅    |
| S10 Input offset vs iref | ngspice              | Vos_in               |           -1 mV |  -0.106 mV |         0 mV |  -0.106 mV |         1 mV |  -0.106 mV |   Pass ✅    |
| S10 INL vs iref      | ngspice              | INL                  |             any |   0.196 mV |          any |   0.196 mV |          any |   0.196 mV |   Pass ✅    |
| S10 Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV |  45.579 mV |          any |  45.579 mV |        30 mV |  45.579 mV |   Fail ❌    |
| S10 Ring current vs iref | ngspice              | Iio                  |             any | 172.429 uA |          any | 172.429 uA |          any | 172.429 uA |   Pass ✅    |
| S10 VDD current vs iref | ngspice              | Icore                |             any |   0.980 uA |          any |   0.980 uA |          any |   0.980 uA |   Pass ✅    |
| S11 Gain vs vref and vcm | ngspice              | Gain                 |             any |          ​ |            2 |          ​ |          any |          ​ |   Skip 🟧    |
| S11 INL vs vref and vcm (report) | ngspice              | INL                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S11 Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S12 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |          ​ |          any |          ​ |       0.15 V |          ​ |   Skip 🟧    |
| S12 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |          0.85 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S13 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |          ​ |          any |          ​ |       0.15 V |          ​ |   Skip 🟧    |
| S13 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |          0.85 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S14 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |          ​ |          any |          ​ |      0.408 V |          ​ |   Skip 🟧    |
| S14 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |         1.108 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S15 Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |          ​ |          any |          ​ |      0.408 V |          ​ |   Skip 🟧    |
| S15 Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |         1.108 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S16 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |          ​ |      6.02 dB |          ​ |          any |          ​ |   Skip 🟧    |
| S16 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S16 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S16 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S16 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S16 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S16 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S16 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S16 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S16 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any |          ​ |          any |          ​ |       -30 dB |          ​ |   Skip 🟧    |
| S17 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |          ​ |      6.02 dB |          ​ |          any |          ​ |   Skip 🟧    |
| S17 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S17 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S17 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S17 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S17 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S17 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S17 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S17 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S17 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any |          ​ |          any |          ​ |       -30 dB |          ​ |   Skip 🟧    |
| S18 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |          ​ |      6.02 dB |          ​ |          any |          ​ |   Skip 🟧    |
| S18 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S18 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S18 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S18 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S18 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S18 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S18 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S18 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S18 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any |          ​ |          any |          ​ |       -30 dB |          ​ |   Skip 🟧    |
| S19 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |          ​ |      6.02 dB |          ​ |          any |          ​ |   Skip 🟧    |
| S19 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S19 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S19 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S19 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S19 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S19 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S19 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S19 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S19 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any |          ​ |          any |          ​ |       -30 dB |          ​ |   Skip 🟧    |
| S20 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |          ​ |      6.02 dB |          ​ |          any |          ​ |   Skip 🟧    |
| S20 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S20 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S20 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S20 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S20 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S20 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S20 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S20 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S20 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any |          ​ |          any |          ​ |       -30 dB |          ​ |   Skip 🟧    |
| S21 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |          ​ |      6.02 dB |          ​ |          any |          ​ |   Skip 🟧    |
| S21 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S21 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S21 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S21 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S21 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S21 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S21 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S21 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S21 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any |          ​ |          any |          ​ |       -30 dB |          ​ |   Skip 🟧    |
| S22 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |          ​ |      6.02 dB |          ​ |          any |          ​ |   Skip 🟧    |
| S22 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S22 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S22 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S22 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S22 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S22 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S22 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S22 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S22 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any |          ​ |          any |          ​ |       -30 dB |          ​ |   Skip 🟧    |
| S23 Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |          ​ |      6.02 dB |          ​ |          any |          ​ |   Skip 🟧    |
| S23 Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S23 Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S23 Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S23 PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S23 PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S23 PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S23 PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S23 CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S23 Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any |          ​ |          any |          ​ |       -30 dB |          ​ |   Skip 🟧    |
| S24 Input noise density at 1 kHz | ngspice              | En_1k                |             any |          ​ |          any |          ​ | 1000 nV/rtHz |          ​ |   Skip 🟧    |
| S24 Input noise density at 100 kHz | ngspice              | En_100k              |             any |          ​ |          any |          ​ |  250 nV/rtHz |          ​ |   Skip 🟧    |
| S24 Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any |          ​ |          any |          ​ |      1000 uV |          ​ |   Skip 🟧    |
| S25 Input noise density at 1 kHz | ngspice              | En_1k                |             any |          ​ |          any |          ​ | 1000 nV/rtHz |          ​ |   Skip 🟧    |
| S25 Input noise density at 100 kHz | ngspice              | En_100k              |             any |          ​ |          any |          ​ |  250 nV/rtHz |          ​ |   Skip 🟧    |
| S25 Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any |          ​ |          any |          ​ |      1000 uV |          ​ |   Skip 🟧    |
| S26 Input noise density at 1 kHz | ngspice              | En_1k                |             any |          ​ |          any |          ​ | 1000 nV/rtHz |          ​ |   Skip 🟧    |
| S26 Input noise density at 100 kHz | ngspice              | En_100k              |             any |          ​ |          any |          ​ |  250 nV/rtHz |          ​ |   Skip 🟧    |
| S26 Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any |          ​ |          any |          ​ |      1000 uV |          ​ |   Skip 🟧    |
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
| S33 Ring current, off | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1000 nA |          ​ |   Skip 🟧    |
| S33 VDD current, off | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| S33 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| S33 Differential output, off | ngspice              | Vod_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| S33 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| S34 Ring current, off | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1000 nA |          ​ |   Skip 🟧    |
| S34 VDD current, off | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| S34 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| S34 Differential output, off | ngspice              | Vod_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| S34 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| S35 Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1515 nA |          ​ |   Skip 🟧    |
| S35 VDD current, off | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| S35 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| S35 Differential output, off | ngspice              | Vod_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| S35 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| S36 Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1515 nA |          ​ |   Skip 🟧    |
| S36 VDD current, off | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| S36 Pad leakage, off | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| S36 Differential output, off | ngspice              | Vod_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| S36 Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| S37 Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S37 Ring current under fault | ngspice              | Iring_f              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S37 DVDD under fault | ngspice              | Vdvdd_f              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S37 Higher output under fault | ngspice              | Vout_max             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S37 Lower output under fault | ngspice              | Vout_min             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S38 Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S38 Ring current under fault | ngspice              | Iring_f              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S38 DVDD under fault | ngspice              | Vdvdd_f              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S38 Higher output under fault | ngspice              | Vout_max             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S38 Lower output under fault | ngspice              | Vout_min             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S39 Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S39 Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S39 Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S39 Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S39 Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S39 Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S40 Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S40 Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S40 Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S40 Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S40 Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S40 Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S41 Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S41 Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S41 Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S41 Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S41 Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| S41 Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |

