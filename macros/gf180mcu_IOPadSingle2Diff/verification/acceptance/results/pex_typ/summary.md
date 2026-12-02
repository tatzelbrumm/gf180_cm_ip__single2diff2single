
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99935 |            2 |    1.99935 |         2.01 |    1.99935 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   0.386 mV |          any |   0.752 mV |         2 mV |   1.117 mV |   Pass ✅    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -2.869 mV |          any |  -2.183 mV |        30 mV |  -1.497 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any |  95.572 uA |          any |  95.963 uA |       135 uA |  96.354 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99862 |            2 |   1.998945 |         2.01 |    1.99927 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   5.990 mV |          any |   6.185 mV |         2 mV |   6.380 mV |   Fail ❌    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |   1.569 mV |          any |   1.967 mV |        30 mV |   2.364 mV |   Pass ✅    |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 101.229 uA |          any | 102.385 uA |       205 uA | 103.541 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            1.99 |    1.99914 |            2 | 1.9992999999999999 |         2.01 |    1.99941 |   Pass ✅    |
| Input offset vs iref | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| INL vs iref          | ngspice              | INL                  |             any |   0.146 mV |          any |   0.340 mV |          any |   1.125 mV |   Pass ✅    |
| Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV |  -4.640 mV |          any |   0.276 mV |        30 mV |   3.548 mV |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any |  58.382 uA |          any |  98.792 uA |          any | 139.964 uA |   Pass ✅    |
| VDD current vs iref  | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs vref and vcm | ngspice              | Gain                 |             any |    1.93019 |            2 |    1.99769 |          any |    2.06586 |   Pass ✅    |
| INL vs vref and vcm (report) | ngspice              | INL                  |             any |   0.131 mV |          any |   2.530 mV |          any | 136.750 mV |   Pass ✅    |
| Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any | -14.580 mV |          any |   1.818 mV |          any |   6.815 mV |   Pass ✅    |
| Input range, low end | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.008 V |        0.1 V |    0.015 V |   Pass ✅    |
| Input range, high end | ngspice              | Vin_max              |           1.0 V |    1.080 V |          any |    1.134 V |          any |    1.189 V |   Pass ✅    |
| Input range, low end (PROPOSED 0.1 V x 5.0/3.3) | ngspice              | Vin_min              |             any |    0.135 V |          any |    0.137 V |      0.152 V |    0.138 V |   Pass ✅    |
| Input range, high end (PROPOSED 1.0 V x 5.0/3.3) | ngspice              | Vin_max              |         1.515 V |    1.409 V |          any |    1.415 V |          any |    1.422 V |   Fail ❌    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.015 dB |      6.02 dB |   6.018 dB |          any |   6.018 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  3.845 MHz |          any |  3.867 MHz |          any |  3.891 MHz |   Pass ✅    |
| Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   86.255 ° |          any |   86.325 ° |          any |   86.389 ° |   Pass ✅    |
| Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   61.910 ° |          any |   61.973 ° |          any |   62.194 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 116.377 dB |          any | 116.844 dB |          any | 117.192 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  76.333 dB |          any |  76.793 dB |          any |  77.136 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 117.530 dB |          any | 117.579 dB |          any | 117.818 dB |   Pass ✅    |
| PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  77.528 dB |          any |  77.577 dB |          any |  77.816 dB |   Pass ✅    |
| CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 112.660 dB |          any | 112.951 dB |          any | 113.203 dB |   Pass ✅    |
| Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -58.007 dB |          any | -51.204 dB |       -30 dB | -44.587 dB |   Pass ✅    |
| Rise time 10-90 %    | ngspice              | t_rise               |             any |  90.064 ns |          any |  90.650 ns |          any |  91.236 ns |   Pass ✅    |
| Settling time to 1 % | ngspice              | t_settle             |             any | 192.013 ns |          any | 193.330 ns |      1000 ns | 194.648 ns |   Pass ✅    |
| Overshoot            | ngspice              | Overshoot            |             any |    0.000 % |          any |    0.000 % |          5 % |    0.000 % |   Pass ✅    |
| Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |  31.516 mV |          any |  36.228 mV |        50 mV |  40.940 mV |   Pass ✅    |
| Input noise density at 1 kHz | ngspice              | En_1k                |             any | 552.073 nV/rtHz |          any | 552.073 nV/rtHz | 1000 nV/rtHz | 552.073 nV/rtHz |   Pass ✅    |
| Input noise density at 100 kHz | ngspice              | En_100k              |             any | 136.785 nV/rtHz |          any | 136.785 nV/rtHz |  250 nV/rtHz | 136.785 nV/rtHz |   Pass ✅    |
| Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 555.784 uV |          any | 555.784 uV |      1000 uV | 555.784 uV |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   0.367 nA |          any |   0.464 nA |      1000 nA |   0.571 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.123 nA |          any |  -0.027 nA |       100 nA |   0.061 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.001 mV |          any |   0.000 mV |         1 mV |   0.001 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   0.702 nA |          any |   0.863 nA |      1515 nA |   1.034 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.206 nA |          any |  -0.049 nA |       100 nA |   0.102 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |   0.000 mV |          any |   0.000 mV |         1 mV |   0.001 mV |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         3 us |          ​ |   Error ❗   |
| Output CM glitch, high | ngspice              | Vc_max               |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Output CM glitch, low | ngspice              | Vc_min               |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |          ​ |        0.5 V |          ​ |          any |          ​ |   Error ❗   |
| Ring current, enabled | ngspice              | Iio_on               |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -0.110 mA |          any |   0.004 mA |          any | 3931520.000 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any | -3931520.000 mA |          any |   0.044 mA |          any |   0.103 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    1.752 V |          any |    3.616 V |          any |    5.500 V |   Pass ✅    |
| Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    1.115 V |          any |    4.614 V |   Pass ✅    |
| Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.144 V |          any |    0.296 V |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99935 |          any |    1.99935 |          any |    1.99935 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  3.845 MHz |          any |  3.849 MHz |          any |  3.852 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.976 V |          any |    1.130 V |          any |    1.284 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   86.351 ° |          any |   86.370 ° |          any |   86.389 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  95.572 uA |          any |  95.963 uA |          any |  96.354 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99935 |          any |    1.99935 |          any |    1.99935 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  3.845 MHz |          any |  3.849 MHz |          any |  3.852 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.976 V |          any |    1.130 V |          any |    1.284 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   86.351 ° |          any |   86.370 ° |          any |   86.389 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  95.575 uA |          any |  95.966 uA |          any |  96.358 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99862 |          any |   1.998945 |          any |    1.99927 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  3.883 MHz |          any |  3.887 MHz |          any |  3.891 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.252 V |          any |    1.263 V |          any |    1.273 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   86.255 ° |          any |   86.278 ° |          any |   86.300 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iq                   |             any | 101.229 uA |          any | 102.385 uA |          any | 103.541 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99862 |          any |   1.998945 |          any |    1.99927 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  3.883 MHz |          any |  3.887 MHz |          any |  3.891 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.252 V |          any |    1.263 V |          any |    1.273 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   86.255 ° |          any |   86.278 ° |          any |   86.300 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any | 101.233 uA |          any | 102.389 uA |          any | 103.545 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |

