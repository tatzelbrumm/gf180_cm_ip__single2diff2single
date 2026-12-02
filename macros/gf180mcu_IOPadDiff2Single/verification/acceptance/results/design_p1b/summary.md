
# CACE Summary for gf180mcu_IOPadDiff2Single

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            0.49 |    0.49533 |          0.5 |   0.499953 |         0.51 |   0.499978 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.018 mV |          any |   0.039 mV |         5 mV |   1.314 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   0.147 mV |          any |   0.370 mV |        10 mV |   2.556 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any | 293.841 uA |          any | 300.767 uA |       400 uA | 311.037 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 197.588 uA |          any | 203.774 uA |       300 uA | 213.607 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 197.242 uA |          any | 203.686 uA |       300 uA | 213.566 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  83.528 uA |          any |  90.069 uA |          any | 100.637 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            0.49 |   0.495261 |          0.5 |   0.499952 |         0.51 |   0.499978 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.018 mV |          any |   0.039 mV |         5 mV |   1.272 mV |   Pass ✅    |
| Integral nonlinearity (report at 3.0 V, as IHP) | ngspice              | INL                  |             any |   0.251 mV |          any |   0.843 mV |          any |   7.475 mV |   Pass ✅    |
| Ring current (report at 3.0 V, as IHP) | ngspice              | Iio                  |             any | 285.118 uA |          any | 292.617 uA |       400 uA | 301.841 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 191.508 uA |          any | 197.397 uA |       300 uA | 205.699 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 191.487 uA |          any | 197.068 uA |       300 uA | 205.659 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  75.376 uA |          any |  85.743 uA |          any |  95.269 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            0.49 |   0.495157 |          0.5 |   0.499956 |         0.51 |    0.49998 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.019 mV |          any |   0.044 mV |         5 mV |   1.776 mV |   Pass ✅    |
| Integral nonlinearity (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | INL                  |             any |   0.109 mV |          any |   0.174 mV |        10 mV |   2.395 mV |   Pass ✅    |
| Ring current (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | Iio                  |             any | 317.220 uA |          any | 334.193 uA |       606 uA | 353.234 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 216.338 uA |          any | 232.614 uA |       300 uA | 250.272 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 215.936 uA |          any | 232.582 uA |       300 uA | 250.631 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |  97.287 uA |          any | 108.539 uA |          any | 121.403 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            0.49 |   0.499881 |          0.5 |  0.4999585 |         0.51 |   0.499974 |   Pass ✅    |
| IqP vs iref          | ngspice              | IqP                  |          120 uA | 139.930 uA |          any | 220.730 uA |       350 uA | 313.732 uA |   Pass ✅    |
| IqN vs iref          | ngspice              | IqN                  |          120 uA | 139.912 uA |          any | 220.719 uA |       350 uA | 313.710 uA |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any | 211.075 uA |          any | 319.685 uA |          any | 440.537 uA |   Pass ✅    |
| Gain vs vref (report) | ngspice              | Gain                 |             any |    0.29557 |          0.5 |   0.496637 |          any |   0.708421 |   Pass ✅    |
| Offset vs vref       | ngspice              | Vos_out              |             any |  -2.762 mV |          any |   0.010 mV |          any |   0.735 mV |   Pass ✅    |
| INL vs vref (report) | ngspice              | INL                  |             any |   0.050 mV |          any |   4.671 mV |          any | 1043.510 mV |   Pass ✅    |
| IqP vs vref          | ngspice              | IqP                  |             any | 228.765 uA |          any | 396.844 uA |          any | 643.647 uA |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |         -6.2 dB |          ​ |     -6.02 dB |          ​ |     -5.85 dB |          ​ |   Skip 🟧    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Closed-loop peaking above the 1 kHz value | ngspice              | Peak_dB              |             any |          ​ |          any |          ​ |         1 dB |          ​ |   Skip 🟧    |
| Phase margin (equivalent), 1 kOhm and 100 pF | ngspice              | PM_eq                |            60 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| PSRR DVDD at 1 kHz (-20 log |pad / DVDD|) | ngspice              | PSRR_1k              |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| PSRR DVDD at 100 kHz | ngspice              | PSRR_100k            |           25 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| CMRR at 1 kHz (Acl - Acm) | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output impedance at 1 kHz, closed loop, load included | ngspice              | Zout_1k              |             any |          ​ |          any |          ​ |         10 Ω |          ​ |   Skip 🟧    |
| Output impedance at 1 MHz | ngspice              | Zout_1M              |             any |          ​ |          any |          ​ |        300 Ω |          ​ |   Skip 🟧    |
| Bandwidth, 10 ... 300 pF | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Peaking, 10 ... 300 pF | ngspice              | Peak_dB              |             any |          ​ |          any |          ​ |         4 dB |          ​ |   Skip 🟧    |
| Phase margin (equivalent), 10 ... 300 pF (stated) | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Bandwidth, 1 nF (report) | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Peaking, 1 nF (report) | ngspice              | Peak_dB              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin (equivalent), 1 nF (stated) | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Skip 🟧    |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | ngspice              | THD                  |             any |          ​ |          any |          ​ |       -35 dB |          ​ |   Skip 🟧    |
| Fundamental at the pad | ngspice              | Vout_amp             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output noise density at 1 kHz | ngspice              | En_1k                |             any |          ​ |          any |          ​ | 1000 nV/rtHz |          ​ |   Skip 🟧    |
| Output noise density at 100 kHz | ngspice              | En_100k              |             any |          ​ |          any |          ​ |  200 nV/rtHz |          ​ |   Skip 🟧    |
| Output noise, 10 Hz - 10 MHz | ngspice              | Vn_int               |             any |          ​ |          any |          ​ |       300 uV |          ​ |   Skip 🟧    |
| Output high, vd = +vdbig, 1 kOhm to vterm | ngspice              | Vout_max             |           3.0 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output low, vd = -vdbig, 1 kOhm to vterm | ngspice              | Vout_min             |             any |          ​ |          any |          ​ |        0.9 V |          ​ |   Skip 🟧    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output high, vd = +vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_max             |         4.545 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_min             |             any |          ​ |          any |          ​ |      1.364 V |          ​ |   Skip 🟧    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, off    | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1000 nA |          ​ |   Skip 🟧    |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1515 nA |          ​ |   Skip 🟧    |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         5 us |          ​ |   Skip 🟧    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |          ​ |          any |          ​ |       400 mV |          ​ |   Skip 🟧    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current at the end | ngspice              | Iio_end              |          200 uA |          ​ |          any |          ​ |       400 uA |          ​ |   Skip 🟧    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         5 us |          ​ |   Skip 🟧    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |          ​ |          any |          ​ |       400 mV |          ​ |   Skip 🟧    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current at the end (PROPOSED max 400 uA x 5.0/3.3) | ngspice              | Iio_end              |          200 uA |          ​ |          any |          ​ |       606 uA |          ​ |   Skip 🟧    |
| Output offset, mismatch | ngspice              | Vos_out              |          -20 mV |  -8.686 mV |          any |   0.924 mV |        20 mV |  13.223 mV |   Pass ✅    |
| Gain, mismatch       | ngspice              | Gain                 |            0.49 |   0.499494 |          any | 0.49994099999999997 |         0.51 |   0.500283 |   Pass ✅    |
| IqP, mismatch        | ngspice              | IqP                  |          100 uA | 184.368 uA |          any | 202.500 uA |       400 uA | 240.972 uA |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current under fault | ngspice              | Iring_f              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| VDD current under fault | ngspice              | Ivdd_f               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Usable output swing (within 10 mV of the line), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iio                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output-stage quiescent current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | IqP                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Usable output swing (within 10 mV of the line), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iio                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output-stage quiescent current, slot reference, 3.0 / 3.3 V | ngspice              | IqP                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Usable output swing (within 10 mV of the line), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iio                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output-stage quiescent current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | IqP                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Usable output swing (within 10 mV of the line), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iio                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output-stage quiescent current, slot reference, 5.0 / 5.5 V | ngspice              | IqP                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |

