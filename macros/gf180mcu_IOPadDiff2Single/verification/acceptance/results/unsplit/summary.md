
# CACE Summary for gf180mcu_IOPadDiff2Single

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            0.49 |    0.49533 |          0.5 |   0.499953 |         0.51 |   0.499978 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.018 mV |          any |   0.039 mV |         5 mV |   1.314 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   0.147 mV |          any |   0.370 mV |        10 mV |   2.556 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any | 293.837 uA |          any | 300.761 uA |       400 uA | 311.030 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.013 nA |          any |   0.015 nA |       100 nA |   3.996 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 197.583 uA |          any | 203.769 uA |       300 uA | 213.599 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 197.237 uA |          any | 203.680 uA |       300 uA | 213.559 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  83.525 uA |          any |  90.066 uA |          any | 100.633 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            0.49 |   0.495261 |          0.5 |   0.499952 |         0.51 |   0.499978 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.018 mV |          any |   0.039 mV |         5 mV |   1.272 mV |   Pass ✅    |
| Integral nonlinearity (report at 3.0 V, as IHP) | ngspice              | INL                  |             any |   0.251 mV |          any |   0.843 mV |          any |   7.474 mV |   Pass ✅    |
| Ring current (report at 3.0 V, as IHP) | ngspice              | Iio                  |             any | 285.112 uA |          any | 292.613 uA |       400 uA | 301.835 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.013 nA |          any |   0.015 nA |       100 nA |   3.996 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 191.503 uA |          any | 197.393 uA |       300 uA | 205.692 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 191.481 uA |          any | 197.064 uA |       300 uA | 205.652 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  75.373 uA |          any |  85.739 uA |          any |  95.265 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            0.49 |   0.495157 |          0.5 |   0.499956 |         0.51 |    0.49998 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.019 mV |          any |   0.044 mV |         5 mV |   1.776 mV |   Pass ✅    |
| Integral nonlinearity (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | INL                  |             any |   0.109 mV |          any |   0.174 mV |        10 mV |   2.396 mV |   Pass ✅    |
| Ring current (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | Iio                  |             any | 317.216 uA |          any | 334.188 uA |       606 uA | 353.226 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.013 nA |          any |   0.015 nA |       100 nA |   3.996 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 216.333 uA |          any | 232.607 uA |       300 uA | 250.264 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 215.931 uA |          any | 232.577 uA |       300 uA | 250.623 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  97.284 uA |          any | 108.535 uA |          any | 121.397 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            0.49 |   0.499881 |          0.5 |  0.4999585 |         0.51 |   0.499974 |   Pass ✅    |
| IqP vs iref          | ngspice              | IqP                  |          120 uA | 139.927 uA |          any | 220.724 uA |       350 uA | 313.721 uA |   Pass ✅    |
| IqN vs iref          | ngspice              | IqN                  |          120 uA | 139.909 uA |          any | 220.712 uA |       350 uA | 313.700 uA |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any | 211.072 uA |          any | 319.679 uA |          any | 440.527 uA |   Pass ✅    |
| Gain vs vref (report) | ngspice              | Gain                 |             any |   0.295571 |          0.5 |   0.496637 |          any |    0.70842 |   Pass ✅    |
| Offset vs vref       | ngspice              | Vos_out              |             any |  -2.762 mV |          any |   0.010 mV |          any |   0.735 mV |   Pass ✅    |
| INL vs vref (report) | ngspice              | INL                  |             any |   0.050 mV |          any |   4.671 mV |          any | 1043.500 mV |   Pass ✅    |
| IqP vs vref          | ngspice              | IqP                  |             any | 228.759 uA |          any | 396.839 uA |          any | 643.642 uA |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |         -6.2 dB |  -6.107 dB |     -6.02 dB |  -6.021 dB |     -5.85 dB |  -6.021 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.503 MHz |          any |  1.913 MHz |          any |  2.530 MHz |   Pass ✅    |
| Closed-loop peaking above the 1 kHz value | ngspice              | Peak_dB              |             any |  -0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 1 kOhm and 100 pF | ngspice              | PM_eq                |            60 ° |   70.605 ° |          any |   76.175 ° |          any |   80.888 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz (-20 log |pad / DVDD|) | ngspice              | PSRR_1k              |           60 dB |  65.832 dB |          any |  71.034 dB |          any |  73.003 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz | ngspice              | PSRR_100k            |           25 dB |  29.345 dB |          any |  31.194 dB |          any |  33.007 dB |   Pass ✅    |
| CMRR at 1 kHz (Acl - Acm) | ngspice              | CMRR_1k              |           70 dB |  88.863 dB |          any | 114.180 dB |          any | 123.407 dB |   Pass ✅    |
| Output impedance at 1 kHz, closed loop, load included | ngspice              | Zout_1k              |             any |    0.104 Ω |          any |    0.178 Ω |         10 Ω |    9.419 Ω |   Pass ✅    |
| Output impedance at 1 MHz | ngspice              | Zout_1M              |             any |   82.669 Ω |          any |  131.857 Ω |        300 Ω |  201.790 Ω |   Pass ✅    |
| Bandwidth, 10 ... 300 pF | ngspice              | f3dB                 |           1 MHz |  1.503 MHz |          any |  2.082 MHz |          any |  2.877 MHz |   Pass ✅    |
| Peaking, 10 ... 300 pF | ngspice              | Peak_dB              |             any |  -0.000 dB |          any |   0.000 dB |         4 dB |   2.885 dB |   Pass ✅    |
| Phase margin (equivalent), 10 ... 300 pF (stated) | ngspice              | PM_eq                |             any |   42.030 ° |          any |   74.019 ° |          any |   87.145 ° |   Pass ✅    |
| Bandwidth, 1 nF (report) | ngspice              | f3dB                 |             any |  1.380 MHz |          any |  1.516 MHz |          any |  1.664 MHz |   Pass ✅    |
| Peaking, 1 nF (report) | ngspice              | Peak_dB              |             any |   3.574 dB |          any |   4.768 dB |          any |   6.615 dB |   Pass ✅    |
| Phase margin (equivalent), 1 nF (stated) | ngspice              | PM_eq                |             any |   26.980 ° |          any |   33.606 ° |          any |   38.688 ° |   Pass ✅    |
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Skip 🟧    |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | ngspice              | THD                  |             any |          ​ |          any |          ​ |       -35 dB |          ​ |   Skip 🟧    |
| Fundamental at the pad | ngspice              | Vout_amp             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output noise density at 1 kHz | ngspice              | En_1k                |             any | 513.339 nV/rtHz |          any | 591.122 nV/rtHz | 1000 nV/rtHz | 672.373 nV/rtHz |   Pass ✅    |
| Output noise density at 100 kHz | ngspice              | En_100k              |             any | 144.558 nV/rtHz |          any | 145.848 nV/rtHz |  200 nV/rtHz | 149.890 nV/rtHz |   Pass ✅    |
| Output noise, 10 Hz - 10 MHz | ngspice              | Vn_int               |             any | 226.313 uV |          any | 229.059 uV |       300 uV | 233.402 uV |   Pass ✅    |
| Output high, vd = +vdbig, 1 kOhm to vterm | ngspice              | Vout_max             |           3.0 V |    3.234 V |          any |    3.258 V |          any |    3.275 V |   Pass ✅    |
| Output low, vd = -vdbig, 1 kOhm to vterm | ngspice              | Vout_min             |             any |    0.654 V |          any |    0.727 V |        0.9 V |    0.783 V |   Pass ✅    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |  24.956 mA |          any |  38.381 mA |          any |  58.580 mA |   Pass ✅    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |  27.717 mA |          any |  41.753 mA |          any |  60.692 mA |   Pass ✅    |
| Output high, vd = +vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_max             |         4.545 V |    4.933 V |          any |    4.956 V |          any |    4.972 V |   Pass ✅    |
| Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_min             |             any |    1.277 V |          any |    1.322 V |      1.364 V |    1.349 V |   Pass ✅    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |  60.745 mA |          any |  88.576 mA |          any | 125.654 mA |   Pass ✅    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |  57.923 mA |          any |  83.509 mA |          any | 116.431 mA |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   0.223 nA |          any |   0.432 nA |      1000 nA |   4.078 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.021 nA |          any |   0.229 nA |       100 nA |   4.002 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -1.076 nA |          any |   0.104 nA |       100 nA |  12.464 nA |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   0.387 nA |          any |   0.701 nA |      1515 nA |   5.971 nA |   Pass ✅    |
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
| Output offset, mismatch | ngspice              | Vos_out              |          -20 mV | -12.987 mV |          any |  -0.236 mV |        20 mV |  21.264 mV |   Fail ❌    |
| Gain, mismatch       | ngspice              | Gain                 |            0.49 |    0.49959 |          any | 0.5000545000000001 |         0.51 |   0.500495 |   Pass ✅    |
| IqP, mismatch        | ngspice              | IqP                  |          100 uA | 181.894 uA |          any | 204.070 uA |       400 uA | 229.211 uA |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any | -138.289 mA |          any |   1.277 mA |          any | 120.080 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any |  -4.904 mA |          any |  -0.004 mA |          any | 137.468 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    3.300 V |          any |    5.500 V |   Pass ✅    |
| VDD current under fault | ngspice              | Ivdd_f               |             any |  -0.000 mA |          any |   0.000 mA |          any |   0.000 mA |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |   0.495261 |          any |   0.499953 |          any |   0.499978 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.506 MHz |          any |  1.903 MHz |          any |  2.496 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    1.058 V |          any |    1.820 V |          any |    2.320 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   70.605 ° |          any |   75.857 ° |          any |   80.254 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iio                  |             any | 285.112 uA |          any | 296.752 uA |          any | 311.030 uA |   Pass ✅    |
| Output-stage quiescent current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | IqP                  |             any | 191.502 uA |          any | 200.593 uA |          any | 213.599 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |   0.494698 |          any |  0.4999495 |          any |    0.49998 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.428 MHz |          any |  1.926 MHz |          any |  2.639 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    1.083 V |          any |    1.953 V |          any |    2.344 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   71.684 ° |          any |   75.859 ° |          any |   79.164 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iio                  |             any | 211.985 uA |          any | 299.008 uA |          any | 433.449 uA |   Pass ✅    |
| Output-stage quiescent current, slot reference, 3.0 / 3.3 V | ngspice              | IqP                  |             any | 139.244 uA |          any | 203.162 uA |          any | 302.044 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |   0.495157 |          any |   0.499956 |          any |    0.49998 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.511 MHz |          any |  1.924 MHz |          any |  2.535 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.849 V |          any |    2.186 V |          any |    2.468 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   71.403 ° |          any |   76.673 ° |          any |   80.888 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iio                  |             any | 317.216 uA |          any | 334.188 uA |          any | 353.226 uA |   Pass ✅    |
| Output-stage quiescent current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | IqP                  |             any | 216.333 uA |          any | 232.607 uA |          any | 250.264 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |   0.494745 |          any |  0.4999535 |          any |   0.499982 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.444 MHz |          any |  1.948 MHz |          any |  2.671 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    2.070 V |          any |    2.167 V |          any |    2.517 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   72.615 ° |          any |   76.711 ° |          any |   79.826 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iio                  |             any | 247.116 uA |          any | 337.294 uA |          any | 478.913 uA |   Pass ✅    |
| Output-stage quiescent current, slot reference, 5.0 / 5.5 V | ngspice              | IqP                  |             any | 168.784 uA |          any | 235.646 uA |          any | 342.888 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

