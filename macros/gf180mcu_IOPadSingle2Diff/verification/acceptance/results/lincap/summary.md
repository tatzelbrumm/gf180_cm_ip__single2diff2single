
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99794 |            2 |    1.99924 |         2.01 |    2.00099 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.105 mV |          any |   0.216 mV |         2 mV |   4.381 mV |   Fail ❌    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV | -23.830 mV |          any | -13.564 mV |        30 mV |  -5.134 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any |  95.700 uA |          any |  96.911 uA |       135 uA |  98.600 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99577 |            2 |   1.998285 |         2.01 |    1.99949 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.085 mV |          any |   0.116 mV |         2 mV |   0.134 mV |   Pass ✅    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV | -19.040 mV |          any |  -8.379 mV |        30 mV |   1.212 mV |   Pass ✅    |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 100.267 uA |          any | 103.440 uA |       205 uA | 108.041 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            1.99 |     1.9981 |            2 |   1.998825 |         2.01 |    1.99994 |   Pass ✅    |
| Input offset vs iref | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| INL vs iref          | ngspice              | INL                  |             any |   0.036 mV |          any |   0.118 mV |          any |   0.439 mV |   Pass ✅    |
| Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV | -26.558 mV |          any | -10.261 mV |        30 mV |  -0.707 mV |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any |  58.507 uA |          any |  99.636 uA |          any | 142.691 uA |   Pass ✅    |
| VDD current vs iref  | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs vref and vcm | ngspice              | Gain                 |             any |    1.31422 |            2 | 1.9971649999999999 |          any |    3.16645 |   Pass ✅    |
| INL vs vref and vcm (report) | ngspice              | INL                  |             any |   0.056 mV |          any |   0.210 mV |          any | 158.158 mV |   Pass ✅    |
| Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any | -136.574 mV |          any |  -9.914 mV |          any |   3.837 mV |   Pass ✅    |
| Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.000 V |       0.15 V |    0.098 V |   Pass ✅    |
| Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |          0.85 V |    0.945 V |          any |    1.200 V |          any |    1.322 V |   Pass ✅    |
| Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.048 V |      0.408 V |    0.155 V |   Pass ✅    |
| Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |         1.108 V |    1.378 V |          any |    1.483 V |          any |    1.561 V |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.004 dB |      6.02 dB |   6.014 dB |          any |   6.018 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.870 MHz |          any |  2.318 MHz |          any |  2.914 MHz |   Pass ✅    |
| Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   87.245 ° |          any |   88.275 ° |          any |   89.026 ° |   Pass ✅    |
| Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   70.473 ° |          any |   75.218 ° |          any |   79.165 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 122.874 dB |          any | 124.115 dB |          any | 125.205 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  82.874 dB |          any |  84.116 dB |          any |  85.205 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.401 dB |          any | 123.755 dB |          any | 124.139 dB |   Pass ✅    |
| PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.401 dB |          any |  83.755 dB |          any |  84.139 dB |   Pass ✅    |
| CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.113 dB |          any | 117.911 dB |          any | 118.635 dB |   Pass ✅    |
| Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -60.839 dB |          any | -48.338 dB |       -30 dB | -37.785 dB |   Pass ✅    |
| PSRR DVDD at 1 kHz, mismatch | ngspice              | PSRRp_1k             |           60 dB |  76.149 dB |          any |  81.975 dB |          any | 105.098 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, mismatch | ngspice              | PSRRn_1k             |           60 dB |  78.206 dB |          any |  85.450 dB |          any |  97.559 dB |   Pass ✅    |
| CMRR at 1 kHz, mismatch | ngspice              | CMRR_1k              |           70 dB |  84.177 dB |          any |  91.939 dB |          any | 112.659 dB |   Pass ✅    |
| Rise time 10-90 %    | ngspice              | t_rise               |             any |  44.685 ns |          any |  97.813 ns |          any | 159.532 ns |   Pass ✅    |
| Settling time to 1 % | ngspice              | t_settle             |             any |  96.528 ns |          any | 208.001 ns |      1000 ns | 336.754 ns |   Pass ✅    |
| Overshoot            | ngspice              | Overshoot            |             any |    0.000 % |          any |    0.000 % |          5 % |    0.000 % |   Pass ✅    |
| Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |   8.894 mV |          any |  31.969 mV |        50 mV |  56.109 mV |   Fail ❌    |
| Input noise density at 1 kHz | ngspice              | En_1k                |             any | 422.987 nV/rtHz |          any | 479.563 nV/rtHz | 1000 nV/rtHz | 546.128 nV/rtHz |   Pass ✅    |
| Input noise density at 100 kHz | ngspice              | En_100k              |             any | 143.335 nV/rtHz |          any | 145.650 nV/rtHz |  250 nV/rtHz | 148.610 nV/rtHz |   Pass ✅    |
| Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 484.382 uV |          any | 496.092 uV |      1000 uV | 510.520 uV |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   0.274 nA |          any |   0.460 nA |      1000 nA |   3.071 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.887 nA |          any |   0.095 nA |       100 nA |   7.727 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.002 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.001 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   0.481 nA |          any |   0.756 nA |      1515 nA |   3.899 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -1.109 nA |          any |   0.152 nA |       100 nA |  10.175 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.001 mV |          any |   0.000 mV |         1 mV |   0.001 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |   0.990 us |          any |   1.127 us |         3 us |   1.315 us |   Pass ✅    |
| Output CM glitch, high | ngspice              | Vc_max               |             any |    0.136 V |          any |    0.308 V |          any |    0.483 V |   Pass ✅    |
| Output CM glitch, low | ngspice              | Vc_min               |             any |   -0.054 V |          any |   -0.012 V |          any |   -0.006 V |   Pass ✅    |
| Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |    0.499 V |        0.5 V |    0.500 V |          any |    0.501 V |   Pass ✅    |
| Ring current, enabled | ngspice              | Iio_on               |             any |  95.697 uA |          any |  99.879 uA |          any | 108.041 uA |   Pass ✅    |
| Input offset, mismatch | ngspice              | Vos_in               |          -20 mV | -11.219 mV |          any |   3.030 mV |        20 mV |  15.795 mV |   Pass ✅    |
| Gain, mismatch       | ngspice              | Gain                 |            1.93 |    1.99661 |          any | 1.9982600000000001 |         2.07 |    2.00093 |   Pass ✅    |
| Output CM error, mismatch | ngspice              | Vcm_err              |          -60 mV | -39.024 mV |          any |  -6.564 mV |        60 mV |  15.194 mV |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -1.083 mA |          any |   0.005 mA |          any |   4.895 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any |  -4.895 mA |          any |  -0.004 mA |          any |   0.106 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    3.300 V |          any |    5.500 V |   Pass ✅    |
| Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    1.042 V |          any |    4.607 V |   Pass ✅    |
| Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.117 V |          any |    0.282 V |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99747 |          any |    1.99872 |          any |    1.99945 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.870 MHz |          any |  2.309 MHz |          any |  2.884 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.542 V |          any |    1.391 V |          any |    1.713 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   87.265 ° |          any |   88.295 ° |          any |   89.026 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  95.700 uA |          any |  96.911 uA |          any |  98.601 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99733 |          any | 1.9987249999999999 |          any |    1.99973 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.811 MHz |          any |  2.309 MHz |          any |  3.017 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.554 V |          any |    1.312 V |          any |    1.818 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   87.599 ° |          any |   88.327 ° |          any |   88.863 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  74.668 uA |          any |  96.895 uA |          any | 130.421 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99607 |          any |   1.998275 |          any |    1.99931 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.879 MHz |          any |  2.328 MHz |          any |  2.914 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.345 V |          any |    1.552 V |          any |    1.714 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   87.245 ° |          any |   88.258 ° |          any |   88.994 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iq                   |             any | 100.268 uA |          any | 103.441 uA |          any | 108.043 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |      1.996 |          any |    1.99825 |          any |    1.99936 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.825 MHz |          any |  2.328 MHz |          any |  3.041 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.226 V |          any |    1.549 V |          any |    1.743 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   87.562 ° |          any |   88.280 ° |          any |   88.843 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any |  80.261 uA |          any | 103.377 uA |          any | 138.607 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

