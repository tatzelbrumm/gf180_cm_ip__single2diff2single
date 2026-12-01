
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99899 |            2 |   1.999345 |         2.01 |     1.9995 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   0.223 mV |          any |   0.767 mV |         2 mV |  42.846 mV |   Fail ❌    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -9.165 mV |          any |  -2.222 mV |        30 mV |   4.905 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any |  94.491 uA |          any |  96.112 uA |       135 uA |  97.436 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            1.99 |          ​ |            2 |          ​ |         2.01 |          ​ |   Error ❗   |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |          ​ |         0 mV |          ​ |         1 mV |          ​ |   Error ❗   |
| Integral nonlinearity | ngspice              | INL                  |             any |          ​ |          any |          ​ |         2 mV |          ​ |   Error ❗   |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |          ​ |          any |          ​ |        30 mV |          ​ |   Error ❗   |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any |          ​ |          any |          ​ |       205 uA |          ​ |   Error ❗   |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Gain vs iref         | ngspice              | Gain                 |            1.99 |    1.99911 |            2 |     1.9993 |         2.01 |    1.99948 |   Pass ✅    |
| Input offset vs iref | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| INL vs iref          | ngspice              | INL                  |             any |   0.137 mV |          any |   0.323 mV |          any |   2.051 mV |   Pass ✅    |
| Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV |  -5.138 mV |          any |   0.058 mV |        30 mV |   3.851 mV |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any |  57.742 uA |          any |  98.704 uA |          any | 141.636 uA |   Pass ✅    |
| VDD current vs iref  | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs vref and vcm | ngspice              | Gain                 |             any |    1.25264 |            2 |   1.997595 |          any |    3.17387 |   Pass ✅    |
| INL vs vref and vcm (report) | ngspice              | INL                  |             any |   0.125 mV |          any |   1.651 mV |          any | 646.581 mV |   Pass ✅    |
| Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any | -119.053 mV |          any |   1.173 mV |          any |  11.486 mV |   Pass ✅    |
| Input range, low end | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.024 V |        0.1 V |    0.189 V |   Fail ❌    |
| Input range, high end | ngspice              | Vin_max              |           1.0 V |    0.836 V |          any |    1.111 V |          any |    1.295 V |   Fail ❌    |
| Input range, low end (PROPOSED 0.1 V x 5.0/3.3) | ngspice              | Vin_min              |             any |    0.017 V |          any |    0.138 V |      0.152 V |    0.302 V |   Fail ❌    |
| Input range, high end (PROPOSED 1.0 V x 5.0/3.3) | ngspice              | Vin_max              |         1.515 V |    1.249 V |          any |    1.414 V |          any |    1.528 V |   Fail ❌    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.011 dB |      6.02 dB |   6.017 dB |          any |   6.018 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  5.909 MHz |          any |  7.375 MHz |          any |  9.368 MHz |   Pass ✅    |
| Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   84.627 ° |          any |   86.755 ° |          any |   88.454 ° |   Pass ✅    |
| Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   46.397 ° |          any |   54.059 ° |          any |   61.488 ° |   Fail ❌    |
| PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 122.874 dB |          any | 124.115 dB |          any | 125.205 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  82.874 dB |          any |  84.115 dB |          any |  85.205 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.399 dB |          any | 123.754 dB |          any | 124.139 dB |   Pass ✅    |
| PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.399 dB |          any |  83.754 dB |          any |  84.139 dB |   Pass ✅    |
| CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.112 dB |          any | 117.910 dB |          any | 118.635 dB |   Pass ✅    |
| Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -72.973 dB |          any | -51.074 dB |       -30 dB | -37.621 dB |   Pass ✅    |
| PSRR DVDD at 1 kHz, mismatch | ngspice              | PSRRp_1k             |           60 dB |  77.013 dB |          any |  83.205 dB |          any |  94.719 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, mismatch | ngspice              | PSRRn_1k             |           60 dB |  81.507 dB |          any |  90.091 dB |          any |  95.179 dB |   Pass ✅    |
| CMRR at 1 kHz, mismatch | ngspice              | CMRR_1k              |           70 dB |  85.864 dB |          any |  92.469 dB |          any | 101.106 dB |   Pass ✅    |
| Rise time 10-90 %    | ngspice              | t_rise               |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Settling time to 1 % | ngspice              | t_settle             |             any |          ​ |          any |          ​ |      1000 ns |          ​ |   Error ❗   |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |          5 % |          ​ |   Error ❗   |
| Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |          ​ |          any |          ​ |        50 mV |          ​ |   Error ❗   |
| Input noise density at 1 kHz | ngspice              | En_1k                |             any | 485.679 nV/rtHz |          any | 552.051 nV/rtHz | 1000 nV/rtHz | 630.062 nV/rtHz |   Pass ✅    |
| Input noise density at 100 kHz | ngspice              | En_100k              |             any | 134.908 nV/rtHz |          any | 136.365 nV/rtHz |  250 nV/rtHz | 140.200 nV/rtHz |   Pass ✅    |
| Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 658.575 uV |          any | 670.528 uV |      1000 uV | 689.185 uV |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1000 nA |          ​ |   Error ❗   |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Error ❗   |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Error ❗   |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Error ❗   |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Error ❗   |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1515 nA |          ​ |   Error ❗   |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Error ❗   |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Error ❗   |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Error ❗   |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Error ❗   |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         3 us |          ​ |   Error ❗   |
| Output CM glitch, high | ngspice              | Vc_max               |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Output CM glitch, low | ngspice              | Vc_min               |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |          ​ |        0.5 V |          ​ |          any |          ​ |   Error ❗   |
| Ring current, enabled | ngspice              | Iio_on               |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Input offset, mismatch | ngspice              | Vos_in               |          -20 mV | -10.022 mV |          any |  -1.228 mV |        20 mV |  10.724 mV |   Pass ✅    |
| Gain, mismatch       | ngspice              | Gain                 |            1.93 |    1.99771 |          any |    1.99955 |         2.07 |     2.0016 |   Pass ✅    |
| Output CM error, mismatch | ngspice              | Vcm_err              |          -60 mV | -30.759 mV |          any |   0.286 mV |        60 mV |  24.094 mV |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -1.083 mA |          any |   0.005 mA |          any | 3931530.000 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any | -3931530.000 mA |          any |  -0.004 mA |          any |   0.105 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    1.641 V |          any |    3.556 V |          any |    5.500 V |   Pass ✅    |
| Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    1.057 V |          any |    4.718 V |   Pass ✅    |
| Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.141 V |          any |    0.345 V |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99899 |          any |   1.999345 |          any |     1.9995 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  5.909 MHz |          any |  7.320 MHz |          any |  9.221 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.536 V |          any |    1.102 V |          any |    1.592 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   84.810 ° |          any |   86.891 ° |          any |   88.454 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  94.491 uA |          any |  96.112 uA |          any |  97.436 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99902 |          any | 1.9993349999999999 |          any |    1.99951 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  5.778 MHz |          any |  7.320 MHz |          any |  9.556 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.548 V |          any |    1.080 V |          any |    1.620 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   85.439 ° |          any |   86.966 ° |          any |   88.045 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  73.527 uA |          any |  95.997 uA |          any | 129.858 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iq                   |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |

