
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99902 |            2 |    1.99934 |         2.01 |    1.99949 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   0.224 mV |          any |   0.755 mV |         2 mV |  43.333 mV |   Fail ❌    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -8.957 mV |          any |  -2.284 mV |        30 mV |   4.708 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any |  94.451 uA |          any |  96.077 uA |       135 uA |  97.500 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99774 |            2 |    1.99902 |         2.01 |    1.99943 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   1.467 mV |          any |   6.596 mV |         2 mV |  17.643 mV |   Fail ❌    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -4.445 mV |          any |   1.883 mV |        30 mV |  10.575 mV |   Pass ✅    |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any |  99.456 uA |          any | 102.385 uA |       205 uA | 106.732 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            1.99 |    1.99911 |            2 | 1.9992999999999999 |         2.01 |    1.99946 |   Pass ✅    |
| Input offset vs iref | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| INL vs iref          | ngspice              | INL                  |             any |   0.137 mV |          any |   0.326 mV |          any |   1.943 mV |   Pass ✅    |
| Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV |  -5.274 mV |          any |   0.246 mV |        30 mV |   3.973 mV |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any |  57.707 uA |          any |  98.681 uA |          any | 141.707 uA |   Pass ✅    |
| VDD current vs iref  | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs vref and vcm | ngspice              | Gain                 |             any |    1.25002 |            2 |    1.99764 |          any |    3.17692 |   Pass ✅    |
| INL vs vref and vcm (report) | ngspice              | INL                  |             any |   0.125 mV |          any |   1.584 mV |          any | 649.692 mV |   Pass ✅    |
| Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any | -120.419 mV |          any |   1.198 mV |          any |  11.627 mV |   Pass ✅    |
| Input range, low end | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.022 V |        0.1 V |    0.191 V |   Fail ❌    |
| Input range, high end | ngspice              | Vin_max              |           1.0 V |    0.835 V |          any |    1.110 V |          any |    1.292 V |   Fail ❌    |
| Input range, low end (PROPOSED 0.1 V x 5.0/3.3) | ngspice              | Vin_min              |             any |    0.021 V |          any |    0.137 V |      0.152 V |    0.293 V |   Fail ❌    |
| Input range, high end (PROPOSED 1.0 V x 5.0/3.3) | ngspice              | Vin_max              |         1.515 V |    1.258 V |          any |    1.415 V |          any |    1.525 V |   Fail ❌    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.011 dB |      6.02 dB |   6.017 dB |          any |   6.018 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.665 MHz |          any |  2.061 MHz |          any |  2.595 MHz |   Pass ✅    |
| Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   87.621 ° |          any |   89.043 ° |          any |   90.071 ° |   Pass ✅    |
| Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   70.141 ° |          any |   75.350 ° |          any |   79.764 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 121.253 dB |          any | 122.447 dB |          any | 123.686 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  81.283 dB |          any |  82.474 dB |          any |  83.716 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 115.708 dB |          any | 118.543 dB |          any | 122.243 dB |   Pass ✅    |
| PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  75.724 dB |          any |  78.558 dB |          any |  82.266 dB |   Pass ✅    |
| CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 113.924 dB |          any | 114.687 dB |          any | 115.473 dB |   Pass ✅    |
| Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -70.173 dB |          any | -51.028 dB |       -30 dB | -37.552 dB |   Pass ✅    |
| PSRR DVDD at 1 kHz, mismatch | ngspice              | PSRRp_1k             |           60 dB |  78.512 dB |          any |  86.987 dB |          any |  96.361 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, mismatch | ngspice              | PSRRn_1k             |           60 dB |  82.974 dB |          any |  89.413 dB |          any | 110.668 dB |   Pass ✅    |
| CMRR at 1 kHz, mismatch | ngspice              | CMRR_1k              |           70 dB |  82.961 dB |          any |  92.786 dB |          any | 102.967 dB |   Pass ✅    |
| Rise time 10-90 %    | ngspice              | t_rise               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Settling time to 1 % | ngspice              | t_settle             |             any |          ​ |          any |          ​ |      1000 ns |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |          5 % |          ​ |   Skip 🟧    |
| Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |          ​ |          any |          ​ |        50 mV |          ​ |   Skip 🟧    |
| Input noise density at 1 kHz | ngspice              | En_1k                |             any | 486.108 nV/rtHz |          any | 552.073 nV/rtHz | 1000 nV/rtHz | 629.441 nV/rtHz |   Pass ✅    |
| Input noise density at 100 kHz | ngspice              | En_100k              |             any | 135.259 nV/rtHz |          any | 136.941 nV/rtHz |  250 nV/rtHz | 141.248 nV/rtHz |   Pass ✅    |
| Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 432.056 uV |          any | 439.111 uV |      1000 uV | 452.042 uV |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   0.528 nA |          any |   0.756 nA |      1000 nA |   3.100 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.900 nA |          any |   0.095 nA |       100 nA |   7.740 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.004 mV |          any |   0.000 mV |         1 mV |   0.003 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   0.950 nA |          any |   1.324 nA |      1515 nA |   4.172 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -1.123 nA |          any |   0.152 nA |       100 nA |  10.187 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.002 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         3 us |          ​ |   Skip 🟧    |
| Output CM glitch, high | ngspice              | Vc_max               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output CM glitch, low | ngspice              | Vc_min               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |          ​ |        0.5 V |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, enabled | ngspice              | Iio_on               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Input offset, mismatch | ngspice              | Vos_in               |          -20 mV | -20.539 mV |          any |  -0.219 mV |        20 mV |   8.770 mV |   Fail ❌    |
| Gain, mismatch       | ngspice              | Gain                 |            1.93 |    1.99755 |          any |    1.99936 |         2.07 |    2.00129 |   Pass ✅    |
| Output CM error, mismatch | ngspice              | Vcm_err              |          -60 mV | -26.631 mV |          any |  -1.836 mV |        60 mV |  22.000 mV |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -1.095 mA |          any |   0.005 mA |          any |   4.899 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any |  -4.899 mA |          any |  -0.004 mA |          any |   0.105 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    3.300 V |          any |    5.500 V |   Pass ✅    |
| Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    1.056 V |          any |    4.719 V |   Pass ✅    |
| Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.141 V |          any |    0.345 V |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99902 |          any |    1.99934 |          any |    1.99949 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.665 MHz |          any |  2.054 MHz |          any |  2.568 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.534 V |          any |    1.103 V |          any |    1.593 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   87.670 ° |          any |   89.058 ° |          any |   90.071 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  94.451 uA |          any |  96.077 uA |          any |  97.500 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99905 |          any |    1.99933 |          any |     1.9995 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.627 MHz |          any |  2.054 MHz |          any |  2.669 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.546 V |          any |    1.079 V |          any |    1.613 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   88.126 ° |          any |   89.110 ° |          any |   89.787 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  73.499 uA |          any |  95.985 uA |          any | 129.886 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99774 |          any |    1.99902 |          any |    1.99943 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.672 MHz |          any |  2.069 MHz |          any |  2.595 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    0.941 V |          any |    1.262 V |          any |    1.497 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   87.621 ° |          any |   89.018 ° |          any |   90.028 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iq                   |             any |  99.456 uA |          any | 102.385 uA |          any | 106.732 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99785 |          any |   1.998935 |          any |    1.99935 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.637 MHz |          any |  2.069 MHz |          any |  2.691 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    0.722 V |          any |    1.263 V |          any |    1.589 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   88.059 ° |          any |   89.055 ° |          any |   89.768 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any |  78.972 uA |          any | 102.323 uA |          any | 137.811 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

