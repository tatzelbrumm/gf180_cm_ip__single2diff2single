
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99936 |            2 |   1.999365 |         2.01 |    1.99937 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   0.388 mV |          any |   0.745 mV |         2 mV |   1.103 mV |   Pass ✅    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -4.529 mV |          any |  -3.853 mV |        30 mV |  -3.176 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any |  95.583 uA |          any |  95.975 uA |       135 uA |  96.366 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99861 |            2 | 1.9989400000000002 |         2.01 |    1.99927 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   6.184 mV |          any |   6.384 mV |         2 mV |   6.583 mV |   Fail ❌    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -0.220 mV |          any |   0.144 mV |        30 mV |   0.509 mV |   Pass ✅    |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 101.247 uA |          any | 102.406 uA |       205 uA | 103.565 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            1.99 |    1.99915 |            2 |    1.99931 |         2.01 |    1.99941 |   Pass ✅    |
| Input offset vs iref | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| INL vs iref          | ngspice              | INL                  |             any |   0.146 mV |          any |   0.341 mV |          any |   1.177 mV |   Pass ✅    |
| Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV |  -8.142 mV |          any |  -1.489 mV |        30 mV |   3.485 mV |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any |  58.383 uA |          any |  98.807 uA |          any | 139.995 uA |   Pass ✅    |
| VDD current vs iref  | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs vref and vcm | ngspice              | Gain                 |             any |    1.93231 |            2 |   1.997695 |          any |    2.06534 |   Pass ✅    |
| INL vs vref and vcm (report) | ngspice              | INL                  |             any |   0.131 mV |          any |   2.613 mV |          any | 136.588 mV |   Pass ✅    |
| Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any | -16.198 mV |          any |   0.105 mV |          any |   5.017 mV |   Pass ✅    |
| Input range, low end | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.007 V |        0.1 V |    0.013 V |   Pass ✅    |
| Input range, high end | ngspice              | Vin_max              |           1.0 V |    1.081 V |          any |    1.133 V |          any |    1.186 V |   Pass ✅    |
| Input range, low end (PROPOSED 0.1 V x 5.0/3.3) | ngspice              | Vin_min              |             any |    0.138 V |          any |    0.140 V |      0.152 V |    0.141 V |   Pass ✅    |
| Input range, high end (PROPOSED 1.0 V x 5.0/3.3) | ngspice              | Vin_max              |         1.515 V |    1.405 V |          any |    1.412 V |          any |    1.419 V |   Fail ❌    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.015 dB |      6.02 dB |   6.018 dB |          any |   6.018 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.341 MHz |          any |  2.350 MHz |          any |  2.363 MHz |   Pass ✅    |
| Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   88.957 ° |          any |   89.001 ° |          any |   89.049 ° |   Pass ✅    |
| Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   75.432 ° |          any |   75.599 ° |          any |   75.839 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 123.165 dB |          any | 124.048 dB |          any | 124.905 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  83.165 dB |          any |  84.048 dB |          any |  84.905 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.753 dB |          any | 123.754 dB |          any | 123.755 dB |   Pass ✅    |
| PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.753 dB |          any |  83.754 dB |          any |  83.755 dB |   Pass ✅    |
| CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.434 dB |          any | 117.874 dB |          any | 118.290 dB |   Pass ✅    |
| Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -58.701 dB |          any | -51.666 dB |       -30 dB | -44.691 dB |   Pass ✅    |
| Rise time 10-90 %    | ngspice              | t_rise               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Settling time to 1 % | ngspice              | t_settle             |             any |          ​ |          any |          ​ |      1000 ns |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |          5 % |          ​ |   Skip 🟧    |
| Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |          ​ |          any |          ​ |        50 mV |          ​ |   Skip 🟧    |
| Input noise density at 1 kHz | ngspice              | En_1k                |             any | 552.119 nV/rtHz |          any | 552.119 nV/rtHz | 1000 nV/rtHz | 552.119 nV/rtHz |   Pass ✅    |
| Input noise density at 100 kHz | ngspice              | En_100k              |             any | 136.056 nV/rtHz |          any | 136.056 nV/rtHz |  250 nV/rtHz | 136.056 nV/rtHz |   Pass ✅    |
| Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 459.930 uV |          any | 459.930 uV |      1000 uV | 459.930 uV |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1000 nA |          ​ |   Error ❗   |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Error ❗   |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Error ❗   |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Error ❗   |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Error ❗   |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   0.820 nA |          any |   0.992 nA |      1515 nA |   1.190 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.206 nA |          any |   0.035 nA |       100 nA |   0.276 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |   0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         3 us |          ​ |   Skip 🟧    |
| Output CM glitch, high | ngspice              | Vc_max               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output CM glitch, low | ngspice              | Vc_min               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |          ​ |        0.5 V |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, enabled | ngspice              | Iio_on               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -0.110 mA |          any |   0.004 mA |          any |   4.727 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any |  -4.727 mA |          any |   0.044 mA |          any |   0.103 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    3.300 V |          any |    5.500 V |   Pass ✅    |
| Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    1.111 V |          any |    4.608 V |   Pass ✅    |
| Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.144 V |          any |    0.296 V |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99936 |          any |   1.999365 |          any |    1.99937 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  2.341 MHz |          any |  2.342 MHz |          any |  2.343 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.977 V |          any |    1.128 V |          any |    1.279 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   89.028 ° |          any |   89.039 ° |          any |   89.049 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  95.583 uA |          any |  95.975 uA |          any |  96.366 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99936 |          any |   1.999365 |          any |    1.99937 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  2.341 MHz |          any |  2.342 MHz |          any |  2.343 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.977 V |          any |    1.128 V |          any |    1.279 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   89.028 ° |          any |   89.039 ° |          any |   89.049 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  95.586 uA |          any |  95.978 uA |          any |  96.370 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99861 |          any | 1.9989400000000002 |          any |    1.99927 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  2.358 MHz |          any |  2.360 MHz |          any |  2.363 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.246 V |          any |    1.257 V |          any |    1.267 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   88.957 ° |          any |   88.965 ° |          any |   88.974 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iq                   |             any | 101.247 uA |          any | 102.406 uA |          any | 103.565 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99861 |          any | 1.9989400000000002 |          any |    1.99927 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  2.358 MHz |          any |  2.360 MHz |          any |  2.363 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.246 V |          any |    1.257 V |          any |    1.267 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   88.957 ° |          any |   88.966 ° |          any |   88.974 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any | 101.251 uA |          any | 102.410 uA |          any | 103.569 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |

