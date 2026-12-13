
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99806 |            2 |    1.99925 |         2.01 |     2.0008 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.107 mV |          any |   0.213 mV |         2 mV |   4.312 mV |   Fail ❌    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV | -11.206 mV |          any |  -2.716 mV |        30 mV |   5.802 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any |  94.731 uA |          any |  95.945 uA |       135 uA |  97.637 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99613 |            2 | 1.9984250000000001 |         2.01 |    1.99945 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |  -0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.083 mV |          any |   0.110 mV |         2 mV |   0.127 mV |   Pass ✅    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -6.035 mV |          any |   2.675 mV |        30 mV |  14.693 mV |   Pass ✅    |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any |  99.256 uA |          any | 102.421 uA |       205 uA | 107.005 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            1.99 |    1.99828 |            2 |    1.99887 |         2.01 |    1.99984 |   Pass ✅    |
| Input offset vs iref | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| INL vs iref          | ngspice              | INL                  |             any |   0.042 mV |          any |   0.115 mV |          any |   0.435 mV |   Pass ✅    |
| Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV | -11.377 mV |          any |   0.454 mV |        30 mV |   7.738 mV |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any |  57.928 uA |          any |  98.647 uA |          any | 141.280 uA |   Pass ✅    |
| VDD current vs iref  | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs vref and vcm | ngspice              | Gain                 |             any |    1.27708 |            2 |    1.99721 |          any |    3.16528 |   Pass ✅    |
| INL vs vref and vcm (report) | ngspice              | INL                  |             any |   0.058 mV |          any |   0.208 mV |          any | 156.982 mV |   Pass ✅    |
| Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any | -125.207 mV |          any |   1.042 mV |          any |  15.320 mV |   Pass ✅    |
| Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.000 V |       0.15 V |    0.107 V |   Pass ✅    |
| Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |          0.85 V |    0.933 V |          any |    1.217 V |          any |    1.339 V |   Pass ✅    |
| Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.029 V |      0.408 V |    0.140 V |   Pass ✅    |
| Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |         1.108 V |    1.392 V |          any |    1.498 V |          any |    1.578 V |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.005 dB |      6.02 dB |   6.014 dB |          any |   6.018 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.873 MHz |          any |  2.322 MHz |          any |  2.920 MHz |   Pass ✅    |
| Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   87.168 ° |          any |   88.231 ° |          any |   88.995 ° |   Pass ✅    |
| Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   70.052 ° |          any |   74.925 ° |          any |   78.961 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 122.874 dB |          any | 124.115 dB |          any | 125.205 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  82.874 dB |          any |  84.116 dB |          any |  85.205 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.401 dB |          any | 123.755 dB |          any | 124.139 dB |   Pass ✅    |
| PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.401 dB |          any |  83.755 dB |          any |  84.139 dB |   Pass ✅    |
| CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.113 dB |          any | 117.911 dB |          any | 118.635 dB |   Pass ✅    |
| Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -59.736 dB |          any | -47.956 dB |       -30 dB | -37.481 dB |   Pass ✅    |
| PSRR DVDD at 1 kHz, mismatch | ngspice              | PSRRp_1k             |           60 dB |  76.213 dB |          any |  81.844 dB |          any | 105.916 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, mismatch | ngspice              | PSRRn_1k             |           60 dB |  78.127 dB |          any |  85.522 dB |          any | 100.192 dB |   Pass ✅    |
| CMRR at 1 kHz, mismatch | ngspice              | CMRR_1k              |           70 dB |  83.971 dB |          any |  92.142 dB |          any | 110.089 dB |   Pass ✅    |
| Rise time 10-90 %    | ngspice              | t_rise               |             any |  44.428 ns |          any |  97.537 ns |          any | 159.225 ns |   Pass ✅    |
| Settling time to 1 % | ngspice              | t_settle             |             any |  96.044 ns |          any | 207.523 ns |      1000 ns | 336.176 ns |   Pass ✅    |
| Overshoot            | ngspice              | Overshoot            |             any |    0.000 % |          any |    0.000 % |          5 % |    0.000 % |   Pass ✅    |
| Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |   7.760 mV |          any |  21.007 mV |        50 mV |  46.381 mV |   Pass ✅    |
| Input noise density at 1 kHz | ngspice              | En_1k                |             any | 420.876 nV/rtHz |          any | 477.208 nV/rtHz | 1000 nV/rtHz | 543.534 nV/rtHz |   Pass ✅    |
| Input noise density at 100 kHz | ngspice              | En_100k              |             any | 142.754 nV/rtHz |          any | 145.059 nV/rtHz |  250 nV/rtHz | 148.031 nV/rtHz |   Pass ✅    |
| Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 482.801 uV |          any | 494.542 uV |      1000 uV | 508.955 uV |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   0.273 nA |          any |   0.459 nA |      1000 nA |   3.066 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.887 nA |          any |   0.095 nA |       100 nA |   7.727 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.002 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.001 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   0.479 nA |          any |   0.753 nA |      1515 nA |   3.891 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -1.109 nA |          any |   0.152 nA |       100 nA |  10.175 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.001 mV |          any |   0.000 mV |         1 mV |   0.001 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.002 mV |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |   0.992 us |          any |   1.131 us |         3 us |   1.322 us |   Pass ✅    |
| Output CM glitch, high | ngspice              | Vc_max               |             any |    0.136 V |          any |    0.308 V |          any |    0.483 V |   Pass ✅    |
| Output CM glitch, low | ngspice              | Vc_min               |             any |   -0.051 V |          any |   -0.006 V |          any |   -0.002 V |   Pass ✅    |
| Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |    0.499 V |        0.5 V |    0.500 V |          any |    0.501 V |   Pass ✅    |
| Ring current, enabled | ngspice              | Iio_on               |             any |  94.729 uA |          any |  98.887 uA |          any | 107.004 uA |   Pass ✅    |
| Input offset, mismatch | ngspice              | Vos_in               |          -20 mV | -11.221 mV |          any |   3.029 mV |        20 mV |  15.693 mV |   Pass ✅    |
| Gain, mismatch       | ngspice              | Gain                 |            1.93 |    1.99659 |          any | 1.9982799999999998 |         2.07 |    2.00084 |   Pass ✅    |
| Output CM error, mismatch | ngspice              | Vcm_err              |          -60 mV | -27.849 mV |          any |   4.498 mV |        60 mV |  25.986 mV |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -1.083 mA |          any |   0.005 mA |          any |   4.895 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any |  -4.895 mA |          any |  -0.004 mA |          any |   0.105 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    3.300 V |          any |    5.500 V |   Pass ✅    |
| Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    1.052 V |          any |    4.689 V |   Pass ✅    |
| Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.119 V |          any |    0.285 V |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99754 |          any |   1.998705 |          any |    1.99931 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.873 MHz |          any |  2.314 MHz |          any |  2.890 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.539 V |          any |    1.409 V |          any |    1.778 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   87.188 ° |          any |   88.250 ° |          any |   88.995 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  94.731 uA |          any |  95.945 uA |          any |  97.638 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99746 |          any |     1.9987 |          any |    1.99947 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.814 MHz |          any |  2.314 MHz |          any |  3.022 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.552 V |          any |    1.332 V |          any |    1.807 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   87.535 ° |          any |   88.281 ° |          any |   88.826 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  73.925 uA |          any |  95.928 uA |          any | 129.117 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99639 |          any |   1.998385 |          any |    1.99925 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.882 MHz |          any |  2.332 MHz |          any |  2.920 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.375 V |          any |    1.589 V |          any |    1.762 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   87.168 ° |          any |   88.207 ° |          any |   88.955 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iq                   |             any |  99.256 uA |          any | 102.422 uA |          any | 107.006 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99633 |          any |    1.99837 |          any |     1.9993 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.828 MHz |          any |  2.332 MHz |          any |  3.047 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.254 V |          any |    1.582 V |          any |    1.838 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   87.500 ° |          any |   88.232 ° |          any |   88.800 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any |  79.476 uA |          any | 102.358 uA |          any | 137.232 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

