
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| S01 Gain             | ngspice              | Gain                 |            1.99 |    1.99975 |            2 |    1.99975 |         2.01 |    1.99975 |   Pass ✅    |
| S01 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.050 mV |         0 mV |  -0.050 mV |         1 mV |  -0.050 mV |   Pass ✅    |
| S01 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.191 mV |          any |   0.191 mV |         2 mV |   0.191 mV |   Pass ✅    |
| S01 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -2.223 mV |          any |  -2.223 mV |        30 mV |  -2.223 mV |   Pass ✅    |
| S01 Ring current     | ngspice              | Iio                  |             any |  96.308 uA |          any |  96.308 uA |       135 uA |  96.308 uA |   Pass ✅    |
| S01 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S02 Gain             | ngspice              | Gain                 |            1.99 |    2.00159 |            2 |    2.00159 |         2.01 |    2.00159 |   Pass ✅    |
| S02 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.068 mV |         0 mV |  -0.068 mV |         1 mV |  -0.068 mV |   Pass ✅    |
| S02 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   4.362 mV |          any |   4.362 mV |         2 mV |   4.362 mV |   Fail ❌    |
| S02 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -1.762 mV |          any |  -1.762 mV |        30 mV |  -1.762 mV |   Pass ✅    |
| S02 Ring current     | ngspice              | Iio                  |             any |  94.399 uA |          any |  94.399 uA |       135 uA |  94.399 uA |   Pass ✅    |
| S02 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S03 Gain             | ngspice              | Gain                 |            1.99 |    2.00008 |            2 |    2.00008 |         2.01 |    2.00008 |   Pass ✅    |
| S03 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.047 mV |         0 mV |  -0.047 mV |         1 mV |  -0.047 mV |   Pass ✅    |
| S03 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.494 mV |          any |   0.494 mV |         2 mV |   0.494 mV |   Pass ✅    |
| S03 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -9.606 mV |          any |  -9.606 mV |        30 mV |  -9.606 mV |   Pass ✅    |
| S03 Ring current     | ngspice              | Iio                  |             any |  95.797 uA |          any |  95.797 uA |       135 uA |  95.797 uA |   Pass ✅    |
| S03 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S04 Gain             | ngspice              | Gain                 |            1.99 |    2.00082 |            2 |    2.00082 |         2.01 |    2.00082 |   Pass ✅    |
| S04 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.049 mV |         0 mV |  -0.049 mV |         1 mV |  -0.049 mV |   Pass ✅    |
| S04 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   2.145 mV |          any |   2.145 mV |         2 mV |   2.145 mV |   Fail ❌    |
| S04 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -1.267 mV |          any |  -1.267 mV |        30 mV |  -1.267 mV |   Pass ✅    |
| S04 Ring current     | ngspice              | Iio                  |             any |  94.399 uA |          any |  94.399 uA |       135 uA |  94.399 uA |   Pass ✅    |
| S04 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S05 Gain             | ngspice              | Gain                 |            1.99 |    1.99966 |            2 |    1.99966 |         2.01 |    1.99966 |   Pass ✅    |
| S05 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.049 mV |         0 mV |  -0.049 mV |         1 mV |  -0.049 mV |   Pass ✅    |
| S05 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.238 mV |          any |   0.238 mV |         2 mV |   0.238 mV |   Pass ✅    |
| S05 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -6.172 mV |          any |  -6.172 mV |        30 mV |  -6.172 mV |   Pass ✅    |
| S05 Ring current     | ngspice              | Iio                  |             any |  97.397 uA |          any |  97.397 uA |       135 uA |  97.397 uA |   Pass ✅    |
| S05 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S06 Gain             | ngspice              | Gain                 |            1.99 |    1.99945 |            2 |    1.99945 |         2.01 |    1.99945 |   Pass ✅    |
| S06 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.050 mV |         0 mV |  -0.050 mV |         1 mV |  -0.050 mV |   Pass ✅    |
| S06 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.126 mV |          any |   0.126 mV |         2 mV |   0.126 mV |   Pass ✅    |
| S06 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |   0.796 mV |          any |   0.796 mV |        30 mV |   0.796 mV |   Pass ✅    |
| S06 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 101.176 uA |          any | 101.176 uA |       205 uA | 101.176 uA |   Pass ✅    |
| S06 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S07 Gain             | ngspice              | Gain                 |            1.99 |     1.9988 |            2 |     1.9988 |         2.01 |     1.9988 |   Pass ✅    |
| S07 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.045 mV |         0 mV |  -0.045 mV |         1 mV |  -0.045 mV |   Pass ✅    |
| S07 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.572 mV |          any |   0.572 mV |         2 mV |   0.572 mV |   Pass ✅    |
| S07 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -1.468 mV |          any |  -1.468 mV |        30 mV |  -1.468 mV |   Pass ✅    |
| S07 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 101.137 uA |          any | 101.137 uA |       205 uA | 101.137 uA |   Pass ✅    |
| S07 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S08 Gain             | ngspice              | Gain                 |            1.99 |    1.99774 |            2 |    1.99774 |         2.01 |    1.99774 |   Pass ✅    |
| S08 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.068 mV |         0 mV |  -0.068 mV |         1 mV |  -0.068 mV |   Pass ✅    |
| S08 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.133 mV |          any |   0.133 mV |         2 mV |   0.133 mV |   Pass ✅    |
| S08 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |   9.424 mV |          any |   9.424 mV |        30 mV |   9.424 mV |   Pass ✅    |
| S08 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 104.893 uA |          any | 104.893 uA |       205 uA | 104.893 uA |   Pass ✅    |
| S08 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S09 Gain             | ngspice              | Gain                 |            1.99 |    1.99788 |            2 |    1.99788 |         2.01 |    1.99788 |   Pass ✅    |
| S09 Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.059 mV |         0 mV |  -0.059 mV |         1 mV |  -0.059 mV |   Pass ✅    |
| S09 Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.125 mV |          any |   0.125 mV |         2 mV |   0.125 mV |   Pass ✅    |
| S09 Output common-mode error | ngspice              | Vcm_err              |          -30 mV |   4.827 mV |          any |   4.827 mV |        30 mV |   4.827 mV |   Pass ✅    |
| S09 Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 106.651 uA |          any | 106.651 uA |       205 uA | 106.651 uA |   Pass ✅    |
| S09 Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| S10 Gain vs iref     | ngspice              | Gain                 |            1.99 |    2.00006 |            2 |    2.00006 |         2.01 |    2.00006 |   Pass ✅    |
| S10 Input offset vs iref | ngspice              | Vos_in               |           -1 mV |  -0.079 mV |         0 mV |  -0.079 mV |         1 mV |  -0.079 mV |   Pass ✅    |
| S10 INL vs iref      | ngspice              | INL                  |             any |   0.593 mV |          any |   0.593 mV |          any |   0.593 mV |   Pass ✅    |
| S10 Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV |  -5.702 mV |          any |  -5.702 mV |        30 mV |  -5.702 mV |   Pass ✅    |
| S10 Ring current vs iref | ngspice              | Iio                  |             any | 132.972 uA |          any | 132.972 uA |          any | 132.972 uA |   Pass ✅    |
| S10 VDD current vs iref | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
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

