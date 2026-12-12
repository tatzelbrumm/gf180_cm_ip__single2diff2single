
# CACE Summary for gf180mcu_IOPadDiff2Single

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            0.49 |   0.495253 |          0.5 |   0.499953 |         0.51 |   0.499978 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.018 mV |          any |   0.040 mV |         5 mV |   1.378 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   0.147 mV |          any |   0.370 mV |        10 mV |   2.584 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any | 295.024 uA |          any | 303.723 uA |       400 uA | 314.634 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.013 nA |          any |   0.015 nA |       100 nA |   3.996 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 197.592 uA |          any | 203.817 uA |       300 uA | 213.607 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 197.240 uA |          any | 203.686 uA |       300 uA | 213.566 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  83.528 uA |          any |  90.069 uA |          any | 100.637 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            0.49 |   0.495171 |          0.5 |   0.499952 |         0.51 |   0.499978 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.019 mV |          any |   0.041 mV |         5 mV |   1.345 mV |   Pass ✅    |
| Integral nonlinearity (report at 3.0 V, as IHP) | ngspice              | INL                  |             any |   0.252 mV |          any |   0.843 mV |          any |   7.474 mV |   Pass ✅    |
| Ring current (report at 3.0 V, as IHP) | ngspice              | Iio                  |             any | 286.815 uA |          any | 294.445 uA |       400 uA | 304.546 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.013 nA |          any |   0.015 nA |       100 nA |   3.996 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 191.509 uA |          any | 197.427 uA |       300 uA | 205.700 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 191.486 uA |          any | 197.060 uA |       300 uA | 205.659 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  75.376 uA |          any |  85.743 uA |          any |  95.269 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            0.49 |    0.49511 |          0.5 |  0.4999555 |         0.51 |    0.49998 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.019 mV |          any |   0.045 mV |         5 mV |   1.820 mV |   Pass ✅    |
| Integral nonlinearity (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | INL                  |             any |   0.109 mV |          any |   0.174 mV |        10 mV |   2.412 mV |   Pass ✅    |
| Ring current (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | Iio                  |             any | 321.229 uA |          any | 339.879 uA |       606 uA | 363.489 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.013 nA |          any |   0.015 nA |       100 nA |   3.996 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 216.341 uA |          any | 232.622 uA |       300 uA | 250.272 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 215.935 uA |          any | 232.581 uA |       300 uA | 250.631 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  97.287 uA |          any | 108.539 uA |          any | 121.403 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            0.49 |   0.499878 |          0.5 |   0.499958 |         0.51 |   0.499974 |   Pass ✅    |
| IqP vs iref          | ngspice              | IqP                  |          120 uA | 139.930 uA |          any | 220.731 uA |       350 uA | 313.734 uA |   Pass ✅    |
| IqN vs iref          | ngspice              | IqN                  |          120 uA | 139.912 uA |          any | 220.718 uA |       350 uA | 313.710 uA |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any | 212.697 uA |          any | 323.075 uA |          any | 446.685 uA |   Pass ✅    |
| Gain vs vref (report) | ngspice              | Gain                 |             any |   0.295571 |          0.5 |   0.496634 |          any |   0.708422 |   Pass ✅    |
| Offset vs vref       | ngspice              | Vos_out              |             any |  -2.751 mV |          any |   0.011 mV |          any |   0.766 mV |   Pass ✅    |
| INL vs vref (report) | ngspice              | INL                  |             any |   0.045 mV |          any |   4.669 mV |          any | 1044.150 mV |   Pass ✅    |
| IqP vs vref          | ngspice              | IqP                  |             any | 228.766 uA |          any | 396.856 uA |          any | 643.647 uA |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |         -6.2 dB |  -6.108 dB |     -6.02 dB |  -6.021 dB |     -5.85 dB |  -6.021 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.493 MHz |          any |  1.898 MHz |          any |  2.517 MHz |   Pass ✅    |
| Closed-loop peaking above the 1 kHz value | ngspice              | Peak_dB              |             any |  -0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 1 kOhm and 100 pF | ngspice              | PM_eq                |            60 ° |   70.374 ° |          any |   75.960 ° |          any |   80.694 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz (-20 log |pad / DVDD|) | ngspice              | PSRR_1k              |           60 dB |  65.495 dB |          any |  70.406 dB |          any |  72.343 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz | ngspice              | PSRR_100k            |           25 dB |  28.685 dB |          any |  30.545 dB |          any |  32.374 dB |   Pass ✅    |
| CMRR at 1 kHz (Acl - Acm) | ngspice              | CMRR_1k              |           70 dB |  87.586 dB |          any | 113.941 dB |          any | 123.182 dB |   Pass ✅    |
| Output impedance at 1 kHz, closed loop, load included | ngspice              | Zout_1k              |             any |    0.107 Ω |          any |    0.183 Ω |         10 Ω |    9.514 Ω |   Pass ✅    |
| Output impedance at 1 MHz | ngspice              | Zout_1M              |             any |   86.298 Ω |          any |  137.919 Ω |        300 Ω |  210.744 Ω |   Pass ✅    |
| Bandwidth, 10 ... 300 pF | ngspice              | f3dB                 |           1 MHz |  1.483 MHz |          any |  2.047 MHz |          any |  2.869 MHz |   Pass ✅    |
| Peaking, 10 ... 300 pF | ngspice              | Peak_dB              |             any |  -0.000 dB |          any |   0.000 dB |         4 dB |   3.039 dB |   Pass ✅    |
| Phase margin (equivalent), 10 ... 300 pF (stated) | ngspice              | PM_eq                |             any |   41.269 ° |          any |   73.648 ° |          any |   87.127 ° |   Pass ✅    |
| Bandwidth, 1 nF (report) | ngspice              | f3dB                 |             any |  1.352 MHz |          any |  1.485 MHz |          any |  1.632 MHz |   Pass ✅    |
| Peaking, 1 nF (report) | ngspice              | Peak_dB              |             any |   3.665 dB |          any |   4.879 dB |          any |   6.766 dB |   Pass ✅    |
| Phase margin (equivalent), 1 nF (stated) | ngspice              | PM_eq                |             any |   26.465 ° |          any |   33.153 ° |          any |   38.270 ° |   Pass ✅    |
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Skip 🟧    |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | ngspice              | THD                  |             any |          ​ |          any |          ​ |       -35 dB |          ​ |   Skip 🟧    |
| Fundamental at the pad | ngspice              | Vout_amp             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output noise density at 1 kHz | ngspice              | En_1k                |             any | 513.266 nV/rtHz |          any | 591.118 nV/rtHz | 1000 nV/rtHz | 672.368 nV/rtHz |   Pass ✅    |
| Output noise density at 100 kHz | ngspice              | En_100k              |             any | 144.549 nV/rtHz |          any | 145.853 nV/rtHz |  200 nV/rtHz | 149.893 nV/rtHz |   Pass ✅    |
| Output noise, 10 Hz - 10 MHz | ngspice              | Vn_int               |             any | 227.332 uV |          any | 230.033 uV |       300 uV | 234.278 uV |   Pass ✅    |
| Output high, vd = +vdbig, 1 kOhm to vterm | ngspice              | Vout_max             |           3.0 V |    3.234 V |          any |    3.258 V |          any |    3.275 V |   Pass ✅    |
| Output low, vd = -vdbig, 1 kOhm to vterm | ngspice              | Vout_min             |             any |    0.655 V |          any |    0.727 V |        0.9 V |    0.783 V |   Pass ✅    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |  24.955 mA |          any |  38.381 mA |          any |  58.580 mA |   Pass ✅    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |  27.699 mA |          any |  41.739 mA |          any |  60.680 mA |   Pass ✅    |
| Output high, vd = +vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_max             |         4.545 V |    4.933 V |          any |    4.956 V |          any |    4.972 V |   Pass ✅    |
| Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_min             |             any |    1.277 V |          any |    1.322 V |      1.364 V |    1.350 V |   Pass ✅    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |  60.745 mA |          any |  88.576 mA |          any | 125.655 mA |   Pass ✅    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |  57.921 mA |          any |  83.507 mA |          any | 116.429 mA |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   0.456 nA |          any |   0.700 nA |      1000 nA |   4.514 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.021 nA |          any |   0.229 nA |       100 nA |   4.002 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -1.076 nA |          any |   0.104 nA |       100 nA |  12.464 nA |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   0.795 nA |          any |   1.153 nA |      1515 nA |   6.698 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.021 nA |          any |   0.229 nA |       100 nA |   4.002 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -1.334 nA |          any |   0.167 nA |       100 nA |  19.465 nA |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         5 us |          ​ |   Skip 🟧    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |          ​ |          any |          ​ |       400 mV |          ​ |   Skip 🟧    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current at the end | ngspice              | Iio_end              |          200 uA |          ​ |          any |          ​ |       400 uA |          ​ |   Skip 🟧    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         5 us |          ​ |   Skip 🟧    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |          ​ |          any |          ​ |       400 mV |          ​ |   Skip 🟧    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current at the end (PROPOSED max 400 uA x 5.0/3.3) | ngspice              | Iio_end              |          200 uA |          ​ |          any |          ​ |       606 uA |          ​ |   Skip 🟧    |
| Output offset, mismatch | ngspice              | Vos_out              |          -20 mV | -24.222 mV |          any |   3.245 mV |        20 mV |  21.148 mV |   Fail ❌    |
| Gain, mismatch       | ngspice              | Gain                 |            0.49 |   0.499271 |          any |  0.4999755 |         0.51 |   0.500311 |   Pass ✅    |
| IqP, mismatch        | ngspice              | IqP                  |          100 uA | 175.215 uA |          any | 208.127 uA |       400 uA | 233.354 uA |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any | -138.289 mA |          any |   1.277 mA |          any | 120.078 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any |  -4.904 mA |          any |  -0.004 mA |          any | 137.475 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    3.300 V |          any |    5.500 V |   Pass ✅    |
| VDD current under fault | ngspice              | Ivdd_f               |             any |  -0.000 mA |          any |   0.000 mA |          any |   0.000 mA |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |   0.495171 |          any |   0.499953 |          any |   0.499978 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.497 MHz |          any |  1.889 MHz |          any |  2.478 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    1.058 V |          any |    1.819 V |          any |    2.319 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   70.374 ° |          any |   75.636 ° |          any |   80.060 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iio                  |             any | 286.815 uA |          any | 298.238 uA |          any | 314.634 uA |   Pass ✅    |
| Output-stage quiescent current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | IqP                  |             any | 191.509 uA |          any | 200.600 uA |          any | 213.607 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |   0.494584 |          any |  0.4999495 |          any |   0.499981 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.417 MHz |          any |  1.905 MHz |          any |  2.613 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    1.083 V |          any |    1.953 V |          any |    2.346 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   71.402 ° |          any |   75.655 ° |          any |   78.975 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iio                  |             any | 213.685 uA |          any | 301.059 uA |          any | 435.479 uA |   Pass ✅    |
| Output-stage quiescent current, slot reference, 3.0 / 3.3 V | ngspice              | IqP                  |             any | 139.248 uA |          any | 203.168 uA |          any | 302.173 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |   0.495109 |          any |  0.4999555 |          any |    0.49998 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.503 MHz |          any |  1.910 MHz |          any |  2.522 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.849 V |          any |    2.186 V |          any |    2.469 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   71.178 ° |          any |   76.440 ° |          any |   80.694 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iio                  |             any | 321.229 uA |          any | 339.879 uA |          any | 363.489 uA |   Pass ✅    |
| Output-stage quiescent current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | IqP                  |             any | 216.341 uA |          any | 232.622 uA |          any | 250.272 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |   0.494686 |          any |  0.4999535 |          any |   0.499981 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.434 MHz |          any |  1.931 MHz |          any |  2.653 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    2.070 V |          any |    2.167 V |          any |    2.516 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   72.345 ° |          any |   76.481 ° |          any |   79.637 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iio                  |             any | 252.850 uA |          any | 342.632 uA |          any | 482.633 uA |   Pass ✅    |
| Output-stage quiescent current, slot reference, 5.0 / 5.5 V | ngspice              | IqP                  |             any | 168.788 uA |          any | 235.653 uA |          any | 342.947 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

