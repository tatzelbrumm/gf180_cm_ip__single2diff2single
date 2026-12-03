
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            1.99 |    2.00001 |            2 |    2.00001 |         2.01 |    2.00001 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.036 mV |         0 mV |   0.038 mV |         1 mV |   0.039 mV |   Pass ✅    |
| Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.000 mV |          any |   0.000 mV |         2 mV |   0.000 mV |   Pass ✅    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |   3.000 mV |          any |   3.150 mV |        30 mV |   3.300 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any |  80.001 uA |          any |  80.001 uA |       135 uA |  80.003 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            1.99 |        2.0 |            2 |   2.000005 |         2.01 |    2.00001 |   Pass ✅    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |   0.056 mV |         0 mV |   0.059 mV |         1 mV |   0.061 mV |   Pass ✅    |
| Integral nonlinearity over u = +-0.35 V | ngspice              | INL                  |             any |   0.000 mV |          any |   0.000 mV |         2 mV |   0.000 mV |   Pass ✅    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |   5.000 mV |          any |   5.250 mV |        30 mV |   5.500 mV |   Pass ✅    |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any |  80.001 uA |          any |  80.001 uA |       205 uA |  80.003 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            1.99 |    2.00001 |            2 |    2.00001 |         2.01 |    2.00001 |   Pass ✅    |
| Input offset vs iref | ngspice              | Vos_in               |           -1 mV |   0.039 mV |         0 mV |   0.048 mV |         1 mV |   0.056 mV |   Pass ✅    |
| INL vs iref          | ngspice              | INL                  |             any |   0.000 mV |          any |   0.000 mV |          any |   0.000 mV |   Pass ✅    |
| Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV |   3.300 mV |          any |   4.150 mV |        30 mV |   5.000 mV |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any |  48.001 uA |          any |  80.001 uA |          any | 112.001 uA |   Pass ✅    |
| VDD current vs iref  | ngspice              | Icore                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Gain vs vref and vcm | ngspice              | Gain                 |             any |        2.0 |            2 |    2.00001 |          any |    2.00001 |   Pass ✅    |
| INL vs vref and vcm (report) | ngspice              | INL                  |             any |   0.000 mV |          any |   0.000 mV |          any |   0.000 mV |   Pass ✅    |
| Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any |   3.000 mV |          any |   4.000 mV |          any |   5.000 mV |   Pass ✅    |
| Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.000 V |       0.15 V |    0.000 V |   Pass ✅    |
| Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |          0.85 V |    1.423 V |          any |    1.423 V |          any |    1.423 V |   Pass ✅    |
| Input range, low end (vref - 0.35 V) | ngspice              | Vin_min              |             any |    0.000 V |          any |    0.000 V |      0.408 V |    0.000 V |   Pass ✅    |
| Input range, high end (vref + 0.35 V) | ngspice              | Vin_max              |         1.108 V |    1.683 V |          any |    1.683 V |          any |    1.683 V |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |   6.021 dB |      6.02 dB |   6.021 dB |          any |   6.021 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  4.243 MHz |          any |  4.243 MHz |          any |  4.243 MHz |   Pass ✅    |
| Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |   65.517 ° |          any |   65.517 ° |          any |   65.517 ° |   Pass ✅    |
| Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |   65.517 ° |          any |   65.517 ° |          any |   65.517 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB | 100.000 dB |          any | 100.000 dB |          any | 100.000 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any | 100.000 dB |          any | 100.000 dB |          any | 100.000 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB |  96.478 dB |          any |  96.478 dB |          any |  96.478 dB |   Pass ✅    |
| PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |  96.478 dB |          any |  96.478 dB |          any |  96.478 dB |   Pass ✅    |
| CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB | 106.021 dB |          any | 106.021 dB |          any | 106.021 dB |   Pass ✅    |
| Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any | -60.000 dB |          any | -60.000 dB |       -30 dB | -60.000 dB |   Pass ✅    |
| PSRR DVDD at 1 kHz, mismatch | ngspice              | PSRRp_1k             |           60 dB | 100.000 dB |          any | 100.000 dB |          any | 100.000 dB |   Pass ✅    |
| PSRR DVSS at 1 kHz, mismatch | ngspice              | PSRRn_1k             |           60 dB |  96.478 dB |          any |  96.478 dB |          any |  96.478 dB |   Pass ✅    |
| CMRR at 1 kHz, mismatch | ngspice              | CMRR_1k              |           70 dB | 106.021 dB |          any | 106.021 dB |          any | 106.021 dB |   Pass ✅    |
| Rise time 10-90 %    | ngspice              | t_rise               |             any |  80.570 ns |          any |  80.571 ns |          any |  80.572 ns |   Pass ✅    |
| Settling time to 1 % | ngspice              | t_settle             |             any | 247.067 ns |          any | 247.082 ns |      1000 ns | 247.097 ns |   Pass ✅    |
| Overshoot            | ngspice              | Overshoot            |             any |    4.327 % |          any |    4.327 % |          5 % |    4.327 % |   Pass ✅    |
| Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |   3.000 mV |          any |   4.250 mV |        50 mV |   5.500 mV |   Pass ✅    |
| Input noise density at 1 kHz | ngspice              | En_1k                |             any | 1.543 nV/rtHz |          any | 1.751 nV/rtHz | 1000 nV/rtHz | 2.017 nV/rtHz |   Pass ✅    |
| Input noise density at 100 kHz | ngspice              | En_100k              |             any | 1.543 nV/rtHz |          any | 1.751 nV/rtHz |  250 nV/rtHz | 2.017 nV/rtHz |   Pass ✅    |
| Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any |   7.125 uV |          any |   8.084 uV |      1000 uV |   9.311 uV |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   1.003 nA |          any |   1.005 nA |      1000 nA |   1.016 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.012 nA |          any |   0.005 nA |       100 nA |   0.022 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |   0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |  -0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   1.005 nA |          any |   1.009 nA |      1515 nA |   1.020 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.003 nA |          any |   0.003 nA |       100 nA |   0.003 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.015 nA |          any |   0.008 nA |       100 nA |   0.031 nA |   Pass ✅    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |   0.000 mV |          any |   0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |  -0.000 mV |          any |  -0.000 mV |         1 mV |   0.000 mV |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |   1.867 us |          any |   1.867 us |         3 us |   1.867 us |   Pass ✅    |
| Output CM glitch, high | ngspice              | Vc_max               |             any |    0.003 V |          any |    0.004 V |          any |    0.005 V |   Pass ✅    |
| Output CM glitch, low | ngspice              | Vc_min               |             any |   -0.000 V |          any |   -0.000 V |          any |   -0.000 V |   Pass ✅    |
| Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |    0.500 V |        0.5 V |    0.500 V |          any |    0.500 V |   Pass ✅    |
| Ring current, enabled | ngspice              | Iio_on               |             any |  80.001 uA |          any |  80.001 uA |          any |  80.003 uA |   Pass ✅    |
| Input offset, mismatch | ngspice              | Vos_in               |          -20 mV |   0.039 mV |          any |   0.039 mV |        20 mV |   0.039 mV |   Pass ✅    |
| Gain, mismatch       | ngspice              | Gain                 |            1.93 |    2.00001 |          any |    2.00001 |         2.07 |    2.00001 |   Pass ✅    |
| Output CM error, mismatch | ngspice              | Vcm_err              |          -60 mV |   3.300 mV |          any |   3.300 mV |        60 mV |   3.300 mV |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |  -0.018 mA |          any |   0.004 mA |          any |   4.318 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any |  -4.318 mA |          any |   0.030 mA |          any |   0.080 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    3.300 V |          any |    5.500 V |   Pass ✅    |
| Higher output under fault | ngspice              | Vout_max             |             any |    0.000 V |          any |    1.451 V |          any |    5.300 V |   Pass ✅    |
| Lower output under fault | ngspice              | Vout_min             |             any |    0.000 V |          any |    0.100 V |          any |    0.200 V |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    2.00001 |          any |    2.00001 |          any |    2.00001 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  4.243 MHz |          any |  4.243 MHz |          any |  4.243 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    2.006 V |          any |    2.006 V |          any |    2.006 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   65.517 ° |          any |   65.517 ° |          any |   65.517 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  80.001 uA |          any |  80.001 uA |          any |  80.003 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |    2.00001 |          any |    2.00001 |          any |    2.00001 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  3.292 MHz |          any |  4.243 MHz |          any |  5.685 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    2.006 V |          any |    2.006 V |          any |    2.006 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   65.513 ° |          any |   65.516 ° |          any |   65.519 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |  62.085 uA |          any |  80.004 uA |          any | 107.203 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |        2.0 |          any |   2.000005 |          any |    2.00001 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  4.243 MHz |          any |  4.243 MHz |          any |  4.243 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    2.008 V |          any |    2.008 V |          any |    2.009 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   65.517 ° |          any |   65.517 ° |          any |   65.517 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iq                   |             any |  80.001 uA |          any |  80.001 uA |          any |  80.003 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |        2.0 |          any |   2.000005 |          any |    2.00001 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  3.292 MHz |          any |  4.243 MHz |          any |  5.685 MHz |   Pass ✅    |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    2.008 V |          any |    2.008 V |          any |    2.009 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   65.513 ° |          any |   65.516 ° |          any |   65.519 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any |  62.085 uA |          any |  80.004 uA |          any | 107.203 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

