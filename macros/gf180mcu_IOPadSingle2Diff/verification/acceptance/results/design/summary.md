
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99895 |            2 |    1.99937 |         2.01 |    1.99959 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.128 mV |          any |   0.248 mV |         2 mV |   3.267 mV |   Fail ❌    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV | -17.107 mV |          any |  -3.902 mV |        30 mV |   9.427 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any |  94.489 uA |          any |  96.111 uA |       135 uA |  97.440 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99781 |            2 |   1.999025 |         2.01 |    1.99948 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.085 mV |          any |   0.123 mV |         2 mV |   0.245 mV |   Pass ✅    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV | -13.107 mV |          any |   0.172 mV |        30 mV |  15.396 mV |   Pass ✅    |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any |  99.546 uA |          any | 102.406 uA |       205 uA | 106.652 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            1.99 |    1.99911 |            2 |    1.99931 |         2.01 |    1.99947 |   Pass ✅    |
| Input offset vs iref | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| INL vs iref          | ngspice              | INL                  |             any |   0.023 mV |          any |   0.134 mV |          any |   0.472 mV |   Pass ✅    |
| Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV | -14.594 mV |          any |  -1.139 mV |        30 mV |   6.107 mV |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any |  57.740 uA |          any |  98.703 uA |          any | 141.637 uA |   Pass ✅    |
| VDD current vs iref  | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs vref and vcm | ngspice              | Gain                 |             any |    1.26745 |            2 |   1.997585 |          any |    3.16771 |   Pass ✅    |
| INL vs vref and vcm (report) | ngspice              | INL                  |             any |   0.067 mV |          any |   0.380 mV |          any | 157.043 mV |   Pass ✅    |
| Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any | -123.173 mV |          any |  -1.241 mV |          any |  15.725 mV |   Pass ✅    |
| Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.024 V |       0.15 V |    0.186 V |   Fail ❌    |
| Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |          0.85 V |    0.840 V |          any |    1.112 V |          any |    1.303 V |   Fail ❌    |
| Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.008 V |          any |    0.140 V |      0.408 V |    0.310 V |   Pass ✅    |
| Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |         1.108 V |    1.239 V |          any |    1.412 V |          any |    1.536 V |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.011 dB |      6.02 dB |   6.017 dB |          any |   6.019 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.910 MHz |          any |  2.350 MHz |          any |  2.934 MHz |   Pass ✅    |
| Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   88.249 ° |          any |   88.974 ° |          any |   89.533 ° |   Pass ✅    |
| Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   70.925 ° |          any |   75.457 ° |          any |   79.226 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 122.874 dB |          any | 124.115 dB |          any | 125.205 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  82.874 dB |          any |  84.115 dB |          any |  85.205 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.399 dB |          any | 123.754 dB |          any | 124.139 dB |   Pass ✅    |
| PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.399 dB |          any |  83.754 dB |          any |  84.139 dB |   Pass ✅    |
| CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.112 dB |          any | 117.910 dB |          any | 118.635 dB |   Pass ✅    |
| Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -82.453 dB |          any | -51.345 dB |       -30 dB | -37.755 dB |   Pass ✅    |
| PSRR DVDD at 1 kHz, mismatch | ngspice              | PSRRp_1k             |           60 dB |  79.287 dB |          any |  83.617 dB |          any |  99.230 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, mismatch | ngspice              | PSRRn_1k             |           60 dB |  79.454 dB |          any |  87.963 dB |          any | 105.515 dB |   Pass ✅    |
| CMRR at 1 kHz, mismatch | ngspice              | CMRR_1k              |           70 dB |  82.290 dB |          any |  88.210 dB |          any | 101.592 dB |   Pass ✅    |
| Rise time 10-90 %    | ngspice              | t_rise               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Settling time to 1 % | ngspice              | t_settle             |             any |          ​ |          any |          ​ |      1000 ns |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |          5 % |          ​ |   Skip 🟧    |
| Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |          ​ |          any |          ​ |        50 mV |          ​ |   Skip 🟧    |
| Input noise density at 1 kHz | ngspice              | En_1k                |             any | 485.653 nV/rtHz |          any | 552.119 nV/rtHz | 1000 nV/rtHz | 630.161 nV/rtHz |   Pass ✅    |
| Input noise density at 100 kHz | ngspice              | En_100k              |             any | 134.838 nV/rtHz |          any | 136.281 nV/rtHz |  250 nV/rtHz | 140.091 nV/rtHz |   Pass ✅    |
| Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 452.505 uV |          any | 460.316 uV |      1000 uV | 473.616 uV |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   0.468 nA |          any |   0.689 nA |      1000 nA |   2.864 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.887 nA |          any |   0.095 nA |       100 nA |   7.727 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.003 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   0.820 nA |          any |   1.142 nA |      1515 nA |   3.804 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -1.109 nA |          any |   0.152 nA |       100 nA |  10.175 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.002 mV |          any |   0.000 mV |         1 mV |   0.001 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         3 us |          ​ |   Skip 🟧    |
| Output CM glitch, high | ngspice              | Vc_max               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output CM glitch, low | ngspice              | Vc_min               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |          ​ |        0.5 V |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, enabled | ngspice              | Iio_on               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Input offset, mismatch | ngspice              | Vos_in               |          -20 mV | -13.014 mV |          any |   0.120 mV |        20 mV |  14.394 mV |   Pass ✅    |
| Gain, mismatch       | ngspice              | Gain                 |            1.93 |    1.99814 |          any |    1.99939 |         2.07 |    2.00122 |   Pass ✅    |
| Output CM error, mismatch | ngspice              | Vcm_err              |          -60 mV | -25.739 mV |          any |  -3.555 mV |        60 mV |  16.437 mV |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -1.083 mA |          any |   0.005 mA |          any |   4.895 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any |  -4.895 mA |          any |  -0.004 mA |          any |   0.105 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    3.300 V |          any |    5.500 V |   Pass ✅    |
| Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    1.051 V |          any |    4.695 V |   Pass ✅    |
| Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.141 V |          any |    0.344 V |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99895 |          any |    1.99937 |          any |    1.99959 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.910 MHz |          any |  2.342 MHz |          any |  2.903 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.536 V |          any |    1.100 V |          any |    1.566 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   88.308 ° |          any |   89.006 ° |          any |   89.533 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  94.489 uA |          any |  96.111 uA |          any |  97.440 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99901 |          any |    1.99934 |          any |    1.99969 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.862 MHz |          any |  2.342 MHz |          any |  3.029 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.549 V |          any |    1.073 V |          any |    1.655 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   88.522 ° |          any |   89.036 ° |          any |   89.395 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  73.526 uA |          any |  95.995 uA |          any | 129.860 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99781 |          any |   1.999025 |          any |    1.99948 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.919 MHz |          any |  2.360 MHz |          any |  2.934 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    0.903 V |          any |    1.256 V |          any |    1.530 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   88.249 ° |          any |   88.946 ° |          any |   89.461 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iq                   |             any |  99.546 uA |          any | 102.406 uA |          any | 106.652 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99792 |          any |   1.998945 |          any |    1.99937 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.873 MHz |          any |  2.360 MHz |          any |  3.054 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    0.680 V |          any |    1.257 V |          any |    1.621 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   88.451 ° |          any |   88.962 ° |          any |   89.338 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any |  79.040 uA |          any | 102.343 uA |          any | 137.745 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

