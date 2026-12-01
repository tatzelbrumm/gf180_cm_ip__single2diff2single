
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99935 |            2 |   1.999355 |         2.01 |    1.99936 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   0.386 mV |          any |   0.747 mV |         2 mV |   1.109 mV |   Pass ✅    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |  -2.878 mV |          any |  -2.196 mV |        30 mV |  -1.513 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any |  95.584 uA |          any |  95.975 uA |       135 uA |  96.367 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            1.99 |    1.99863 |            2 |    1.99895 |         2.01 |    1.99927 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   6.023 mV |          any |   6.220 mV |         2 mV |   6.417 mV |   Fail ❌    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |   1.531 mV |          any |   1.920 mV |        30 mV |   2.309 mV |   Pass ✅    |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any | 101.248 uA |          any | 102.407 uA |       205 uA | 103.566 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            1.99 |    1.99915 |            2 |   1.999305 |         2.01 |    1.99942 |   Pass ✅    |
| Input offset vs iref | ngspice              | Vos_in               |           -1 mV |   0.000 mV |         0 mV |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| INL vs iref          | ngspice              | INL                  |             any |   0.145 mV |          any |   0.340 mV |          any |   1.142 mV |   Pass ✅    |
| Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV |  -4.684 mV |          any |   0.248 mV |        30 mV |   3.555 mV |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any |  58.383 uA |          any |  98.808 uA |          any | 139.996 uA |   Pass ✅    |
| VDD current vs iref  | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs vref and vcm | ngspice              | Gain                 |             any |    1.93112 |            2 |     1.9977 |          any |    2.06487 |   Pass ✅    |
| INL vs vref and vcm (report) | ngspice              | INL                  |             any |   0.131 mV |          any |   2.555 mV |          any | 136.974 mV |   Pass ✅    |
| Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any | -14.511 mV |          any |   1.787 mV |          any |   6.769 mV |   Pass ✅    |
| Input range, low end | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.007 V |        0.1 V |    0.014 V |   Pass ✅    |
| Input range, high end | ngspice              | Vin_max              |           1.0 V |    1.081 V |          any |    1.134 V |          any |    1.188 V |   Pass ✅    |
| Input range, low end (PROPOSED 0.1 V x 5.0/3.3) | ngspice              | Vin_min              |             any |    0.136 V |          any |    0.138 V |      0.152 V |    0.139 V |   Pass ✅    |
| Input range, high end (PROPOSED 1.0 V x 5.0/3.3) | ngspice              | Vin_max              |         1.515 V |    1.408 V |          any |    1.414 V |          any |    1.421 V |   Fail ❌    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.015 dB |      6.02 dB |   6.018 dB |          any |   6.018 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  7.484 MHz |          any |  7.541 MHz |          any |  7.602 MHz |   Pass ✅    |
| Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   86.751 ° |          any |   86.855 ° |          any |   86.996 ° |   Pass ✅    |
| Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   54.171 ° |          any |   54.290 ° |          any |   54.561 ° |   Fail ❌    |
| PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 123.165 dB |          any | 124.048 dB |          any | 124.905 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |  83.165 dB |          any |  84.048 dB |          any |  84.905 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB | 123.753 dB |          any | 123.754 dB |          any | 123.755 dB |   Pass ✅    |
| PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  83.753 dB |          any |  83.754 dB |          any |  83.755 dB |   Pass ✅    |
| CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 117.434 dB |          any | 117.874 dB |          any | 118.290 dB |   Pass ✅    |
| Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -58.148 dB |          any | -51.343 dB |       -30 dB | -44.636 dB |   Pass ✅    |
| Rise time 10-90 %    | ngspice              | t_rise               |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Settling time to 1 % | ngspice              | t_settle             |             any |          ​ |          any |          ​ |      1000 ns |          ​ |   Error ❗   |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |          5 % |          ​ |   Error ❗   |
| Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |          ​ |          any |          ​ |        50 mV |          ​ |   Error ❗   |
| Input noise density at 1 kHz | ngspice              | En_1k                |             any | 552.055 nV/rtHz |          any | 552.055 nV/rtHz | 1000 nV/rtHz | 552.055 nV/rtHz |   Pass ✅    |
| Input noise density at 100 kHz | ngspice              | En_100k              |             any | 136.137 nV/rtHz |          any | 136.137 nV/rtHz |  250 nV/rtHz | 136.137 nV/rtHz |   Pass ✅    |
| Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any | 672.956 uV |          any | 672.956 uV |      1000 uV | 672.956 uV |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   0.126 nA |          any |   0.199 nA |      1000 nA |   0.281 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.123 nA |          any |  -0.027 nA |       100 nA |   0.061 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |   0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   0.241 nA |          any |   0.362 nA |      1515 nA |   0.494 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.206 nA |          any |  -0.049 nA |       100 nA |   0.102 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |  -0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |   0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |   0.609 us |          any |   0.642 us |         3 us |   0.676 us |   Pass ✅    |
| Output CM glitch, high | ngspice              | Vc_max               |             any |    0.403 V |          any |    0.728 V |          any |    1.053 V |   Pass ✅    |
| Output CM glitch, low | ngspice              | Vc_min               |             any |   -0.329 V |          any |   -0.240 V |          any |   -0.151 V |   Pass ✅    |
| Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |    0.500 V |        0.5 V |    0.500 V |          any |    0.500 V |   Pass ✅    |
| Ring current, enabled | ngspice              | Iio_on               |             any |  95.583 uA |          any |  99.574 uA |          any | 103.565 uA |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -0.110 mA |          any |   0.004 mA |          any | 3931520.000 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any | -3931520.000 mA |          any |   0.044 mA |          any |   0.103 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    1.752 V |          any |    3.616 V |          any |    5.500 V |   Pass ✅    |
| Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    1.115 V |          any |    4.613 V |   Pass ✅    |
| Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.144 V |          any |    0.296 V |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99935 |          any |   1.999355 |          any |    1.99936 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  7.484 MHz |          any |  7.493 MHz |          any |  7.502 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.978 V |          any |    1.130 V |          any |    1.283 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   86.940 ° |          any |   86.968 ° |          any |   86.996 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  95.584 uA |          any |  95.975 uA |          any |  96.367 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    1.99935 |          any |   1.999355 |          any |    1.99936 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  7.485 MHz |          any |  7.493 MHz |          any |  7.502 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.978 V |          any |    1.130 V |          any |    1.283 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   86.940 ° |          any |   86.968 ° |          any |   86.996 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  95.587 uA |          any |  95.979 uA |          any |  96.371 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99863 |          any |    1.99895 |          any |    1.99927 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  7.580 MHz |          any |  7.591 MHz |          any |  7.602 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.250 V |          any |    1.261 V |          any |    1.271 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   86.751 ° |          any |   86.760 ° |          any |   86.769 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iq                   |             any | 101.248 uA |          any | 102.407 uA |          any | 103.566 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    1.99863 |          any |    1.99895 |          any |    1.99927 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  7.580 MHz |          any |  7.591 MHz |          any |  7.602 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.250 V |          any |    1.261 V |          any |    1.271 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   86.751 ° |          any |   86.760 ° |          any |   86.769 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any | 101.252 uA |          any | 102.411 uA |          any | 103.570 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |

