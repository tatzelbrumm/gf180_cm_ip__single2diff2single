
# CACE Summary for gf180mcu_IOPadDiff2Single

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            0.49 |    0.49491 |          0.5 |   0.499953 |         0.51 |   0.499978 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.021 mV |          any |   0.043 mV |         5 mV |   1.678 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   0.148 mV |          any |   0.370 mV |        10 mV |   2.706 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any | 295.039 uA |          any | 303.725 uA |       400 uA | 314.636 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.013 nA |          any |   0.015 nA |       100 nA |   3.996 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 197.620 uA |          any | 204.022 uA |       300 uA | 213.609 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 197.229 uA |          any | 203.686 uA |       300 uA | 213.566 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  83.528 uA |          any |  90.070 uA |          any | 100.637 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            0.49 |   0.494763 |          0.5 |   0.499951 |         0.51 |   0.499979 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.023 mV |          any |   0.044 mV |         5 mV |   1.701 mV |   Pass ✅    |
| Integral nonlinearity (report at 3.0 V, as IHP) | ngspice              | INL                  |             any |   0.252 mV |          any |   0.869 mV |          any |   7.474 mV |   Pass ✅    |
| Ring current (report at 3.0 V, as IHP) | ngspice              | Iio                  |             any | 286.818 uA |          any | 294.448 uA |       400 uA | 304.548 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.013 nA |          any |   0.015 nA |       100 nA |   3.996 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 191.512 uA |          any | 197.576 uA |       300 uA | 205.702 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 191.485 uA |          any | 197.017 uA |       300 uA | 205.658 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  75.377 uA |          any |  85.743 uA |          any |  95.269 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            0.49 |   0.494905 |          0.5 |  0.4999555 |         0.51 |    0.49998 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.020 mV |          any |   0.047 mV |         5 mV |   2.015 mV |   Pass ✅    |
| Integral nonlinearity (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | INL                  |             any |   0.109 mV |          any |   0.174 mV |        10 mV |   2.484 mV |   Pass ✅    |
| Ring current (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | Iio                  |             any | 321.241 uA |          any | 339.880 uA |       606 uA | 363.491 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.013 nA |          any |   0.015 nA |       100 nA |   3.996 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 216.353 uA |          any | 232.643 uA |       300 uA | 250.273 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 215.930 uA |          any | 232.575 uA |       300 uA | 250.631 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  97.288 uA |          any | 108.540 uA |          any | 121.403 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            0.49 |    0.49986 |          0.5 |   0.499957 |         0.51 |   0.499973 |   Pass ✅    |
| IqP vs iref          | ngspice              | IqP                  |          120 uA | 139.932 uA |          any | 220.733 uA |       350 uA | 313.743 uA |   Pass ✅    |
| IqN vs iref          | ngspice              | IqN                  |          120 uA | 139.911 uA |          any | 220.717 uA |       350 uA | 313.708 uA |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any | 212.698 uA |          any | 323.078 uA |          any | 446.694 uA |   Pass ✅    |
| Gain vs vref (report) | ngspice              | Gain                 |             any |   0.295573 |          0.5 | 0.49661350000000004 |          any |   0.708423 |   Pass ✅    |
| Offset vs vref       | ngspice              | Vos_out              |             any |  -2.688 mV |          any |   0.013 mV |          any |   0.905 mV |   Pass ✅    |
| INL vs vref (report) | ngspice              | INL                  |             any |   0.021 mV |          any |   4.657 mV |          any | 1044.230 mV |   Pass ✅    |
| IqP vs vref          | ngspice              | IqP                  |             any | 228.771 uA |          any | 396.918 uA |          any | 643.649 uA |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |         -6.2 dB |  -6.115 dB |     -6.02 dB |  -6.021 dB |     -5.85 dB |  -6.021 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.501 MHz |          any |  1.911 MHz |          any |  2.530 MHz |   Pass ✅    |
| Closed-loop peaking above the 1 kHz value | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 1 kOhm and 100 pF | ngspice              | PM_eq                |            60 ° |   70.427 ° |          any |   76.090 ° |          any |   80.822 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz (-20 log |pad / DVDD|) | ngspice              | PSRR_1k              |           60 dB |  65.301 dB |          any |  70.903 dB |          any |  72.796 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz | ngspice              | PSRR_100k            |           25 dB |  29.209 dB |          any |  31.062 dB |          any |  32.892 dB |   Pass ✅    |
| CMRR at 1 kHz (Acl - Acm) | ngspice              | CMRR_1k              |           70 dB |  83.115 dB |          any | 113.067 dB |          any | 122.927 dB |   Pass ✅    |
| Output impedance at 1 kHz, closed loop, load included | ngspice              | Zout_1k              |             any |    0.105 Ω |          any |    0.181 Ω |         10 Ω |   10.305 Ω |   Fail ❌    |
| Output impedance at 1 MHz | ngspice              | Zout_1M              |             any |   83.715 Ω |          any |  133.812 Ω |        300 Ω |  204.930 Ω |   Pass ✅    |
| Bandwidth, 10 ... 300 pF | ngspice              | f3dB                 |           1 MHz |  1.499 MHz |          any |  2.067 MHz |          any |  2.872 MHz |   Pass ✅    |
| Peaking, 10 ... 300 pF | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         4 dB |   2.951 dB |   Pass ✅    |
| Phase margin (equivalent), 10 ... 300 pF (stated) | ngspice              | PM_eq                |             any |   41.701 ° |          any |   73.875 ° |          any |   87.122 ° |   Pass ✅    |
| Bandwidth, 1 nF (report) | ngspice              | f3dB                 |             any |  1.373 MHz |          any |  1.507 MHz |          any |  1.655 MHz |   Pass ✅    |
| Peaking, 1 nF (report) | ngspice              | Peak_dB              |             any |   3.601 dB |          any |   4.806 dB |          any |   6.667 dB |   Pass ✅    |
| Phase margin (equivalent), 1 nF (stated) | ngspice              | PM_eq                |             any |   26.793 ° |          any |   33.439 ° |          any |   38.540 ° |   Pass ✅    |
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Skip 🟧    |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | ngspice              | THD                  |             any |          ​ |          any |          ​ |       -35 dB |          ​ |   Skip 🟧    |
| Fundamental at the pad | ngspice              | Vout_amp             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output noise density at 1 kHz | ngspice              | En_1k                |             any | 512.977 nV/rtHz |          any | 591.115 nV/rtHz | 1000 nV/rtHz | 672.367 nV/rtHz |   Pass ✅    |
| Output noise density at 100 kHz | ngspice              | En_100k              |             any | 144.481 nV/rtHz |          any | 145.850 nV/rtHz |  200 nV/rtHz | 149.891 nV/rtHz |   Pass ✅    |
| Output noise, 10 Hz - 10 MHz | ngspice              | Vn_int               |             any | 226.933 uV |          any | 229.447 uV |       300 uV | 233.822 uV |   Pass ✅    |
| Output high, vd = +vdbig, 1 kOhm to vterm | ngspice              | Vout_max             |           3.0 V |    3.234 V |          any |    3.258 V |          any |    3.275 V |   Pass ✅    |
| Output low, vd = -vdbig, 1 kOhm to vterm | ngspice              | Vout_min             |             any |    0.656 V |          any |    0.727 V |        0.9 V |    0.783 V |   Pass ✅    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |  24.955 mA |          any |  38.381 mA |          any |  58.580 mA |   Pass ✅    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |  27.631 mA |          any |  41.682 mA |          any |  60.636 mA |   Pass ✅    |
| Output high, vd = +vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_max             |         4.545 V |    4.933 V |          any |    4.956 V |          any |    4.972 V |   Pass ✅    |
| Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_min             |             any |    1.278 V |          any |    1.322 V |      1.364 V |    1.354 V |   Pass ✅    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |  60.745 mA |          any |  88.576 mA |          any | 125.655 mA |   Pass ✅    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |  57.911 mA |          any |  83.498 mA |          any | 116.420 mA |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   0.456 nA |          any |   0.700 nA |      1000 nA |   4.514 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.021 nA |          any |   0.229 nA |       100 nA |   4.002 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -1.076 nA |          any |   0.104 nA |       100 nA |  12.464 nA |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   0.795 nA |          any |   1.153 nA |      1515 nA |   6.699 nA |   Pass ✅    |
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
| Output offset, mismatch | ngspice              | Vos_out              |          -20 mV | -24.217 mV |          any |   3.249 mV |        20 mV |  21.153 mV |   Fail ❌    |
| Gain, mismatch       | ngspice              | Gain                 |            0.49 |    0.49927 |          any |  0.4999745 |         0.51 |    0.50031 |   Pass ✅    |
| IqP, mismatch        | ngspice              | IqP                  |          100 uA | 175.218 uA |          any | 208.131 uA |       400 uA | 233.357 uA |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any | -138.289 mA |          any |   1.277 mA |          any | 120.070 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any |  -4.904 mA |          any |  -0.004 mA |          any | 137.475 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    3.300 V |          any |    5.500 V |   Pass ✅    |
| VDD current under fault | ngspice              | Ivdd_f               |             any |  -0.000 mA |          any |   0.000 mA |          any |   0.000 mA |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |   0.494763 |          any |   0.499952 |          any |   0.499978 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.504 MHz |          any |  1.901 MHz |          any |  2.495 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    1.058 V |          any |    1.815 V |          any |    2.314 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   70.427 ° |          any |   75.736 ° |          any |   80.189 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iio                  |             any | 286.818 uA |          any | 298.299 uA |          any | 314.636 uA |   Pass ✅    |
| Output-stage quiescent current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | IqP                  |             any | 191.512 uA |          any | 200.602 uA |          any | 213.609 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |   0.494028 |          any |  0.4999495 |          any |   0.499982 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.426 MHz |          any |  1.917 MHz |          any |  2.618 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    1.083 V |          any |    1.953 V |          any |    2.360 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   71.518 ° |          any |   75.748 ° |          any |   79.094 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iio                  |             any | 213.687 uA |          any | 301.061 uA |          any | 436.046 uA |   Pass ✅    |
| Output-stage quiescent current, slot reference, 3.0 / 3.3 V | ngspice              | IqP                  |             any | 139.250 uA |          any | 203.170 uA |          any | 302.739 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |   0.494905 |          any |  0.4999555 |          any |    0.49998 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.509 MHz |          any |  1.922 MHz |          any |  2.535 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.846 V |          any |    2.186 V |          any |    2.471 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   71.259 ° |          any |   76.567 ° |          any |   80.822 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iio                  |             any | 321.241 uA |          any | 339.880 uA |          any | 363.491 uA |   Pass ✅    |
| Output-stage quiescent current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | IqP                  |             any | 216.352 uA |          any | 232.643 uA |          any | 250.273 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |    0.49442 |          any |  0.4999535 |          any |   0.499982 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.442 MHz |          any |  1.945 MHz |          any |  2.658 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    2.070 V |          any |    2.167 V |          any |    2.514 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   72.470 ° |          any |   76.608 ° |          any |   79.755 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iio                  |             any | 252.850 uA |          any | 342.633 uA |          any | 482.854 uA |   Pass ✅    |
| Output-stage quiescent current, slot reference, 5.0 / 5.5 V | ngspice              | IqP                  |             any | 168.789 uA |          any | 235.655 uA |          any | 343.169 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

