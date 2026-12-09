
# CACE Summary for gf180mcu_IOPadDiff2Single

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Bandwidth, 10 ... 300 pF | ngspice              | f3dB                 |           1 MHz |  1.559 MHz |          any |  2.085 MHz |          any |  2.751 MHz |   Pass ✅    |
| Peaking, 10 ... 300 pF | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         4 dB |   1.754 dB |   Pass ✅    |
| Phase margin (equivalent), 10 ... 300 pF (stated) | ngspice              | PM_eq                |             any |   48.373 ° |          any |   76.301 ° |          any |   86.171 ° |   Pass ✅    |
| Bandwidth, 10 ... 300 pF | ngspice              | f3dB                 |           1 MHz |  1.483 MHz |          any |  2.029 MHz |          any |  2.846 MHz |   Pass ✅    |
| Peaking, 10 ... 300 pF | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         4 dB |   3.039 dB |   Pass ✅    |
| Phase margin (equivalent), 10 ... 300 pF (stated) | ngspice              | PM_eq                |             any |   41.269 ° |          any |   72.478 ° |          any |   85.164 ° |   Pass ✅    |
| Bandwidth, 10 ... 300 pF | ngspice              | f3dB                 |           1 MHz |  1.786 MHz |          any |  2.357 MHz |          any |  3.350 MHz |   Pass ✅    |
| Peaking, 10 ... 300 pF | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         4 dB |   3.763 dB |   Pass ✅    |
| Phase margin (equivalent), 10 ... 300 pF (stated) | ngspice              | PM_eq                |             any |   37.776 ° |          any |   69.489 ° |          any |   84.118 ° |   Pass ✅    |
| Bandwidth, 1 nF (report) | ngspice              | f3dB                 |             any |  1.436 MHz |          any |  1.463 MHz |          any |  1.489 MHz |   Pass ✅    |
| Peaking, 1 nF (report) | ngspice              | Peak_dB              |             any |   4.053 dB |          any |   5.114 dB |          any |   6.175 dB |   Pass ✅    |
| Phase margin (equivalent), 1 nF (stated) | ngspice              | PM_eq                |             any |   28.364 ° |          any |   32.438 ° |          any |   36.512 ° |   Pass ✅    |
| Bandwidth, 1 nF (report) | ngspice              | f3dB                 |             any |  1.249 MHz |          any |  1.272 MHz |          any |  1.295 MHz |   Pass ✅    |
| Peaking, 1 nF (report) | ngspice              | Peak_dB              |             any |   4.780 dB |          any |   6.247 dB |          any |   7.713 dB |   Pass ✅    |
| Phase margin (equivalent), 1 nF (stated) | ngspice              | PM_eq                |             any |   23.706 ° |          any |   28.584 ° |          any |   33.461 ° |   Pass ✅    |
| Bandwidth, 1 nF (report) | ngspice              | f3dB                 |             any |  1.373 MHz |          any |  1.394 MHz |          any |  1.415 MHz |   Pass ✅    |
| Peaking, 1 nF (report) | ngspice              | Peak_dB              |             any |   5.537 dB |          any |   7.038 dB |          any |   8.539 dB |   Pass ✅    |
| Phase margin (equivalent), 1 nF (stated) | ngspice              | PM_eq                |             any |   21.521 ° |          any |   26.076 ° |          any |   30.631 ° |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |         -6.2 dB |  -6.021 dB |     -6.02 dB |  -6.021 dB |     -5.85 dB |  -6.021 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.914 MHz |          any |  1.914 MHz |          any |  1.914 MHz |   Pass ✅    |
| Closed-loop peaking above the 1 kHz value | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 1 kOhm and 100 pF | ngspice              | PM_eq                |            60 ° |   75.885 ° |          any |   75.885 ° |          any |   75.885 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz (-20 log |pad / DVDD|) | ngspice              | PSRR_1k              |           60 dB |  70.570 dB |          any |  70.570 dB |          any |  70.570 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz | ngspice              | PSRR_100k            |           25 dB |  30.580 dB |          any |  30.580 dB |          any |  30.580 dB |   Pass ✅    |
| CMRR at 1 kHz (Acl - Acm) | ngspice              | CMRR_1k              |           70 dB | 114.609 dB |          any | 114.609 dB |          any | 114.609 dB |   Pass ✅    |
| Output impedance at 1 kHz, closed loop, load included | ngspice              | Zout_1k              |             any |    0.176 Ω |          any |    0.176 Ω |         10 Ω |    0.176 Ω |   Pass ✅    |
| Output impedance at 1 MHz | ngspice              | Zout_1M              |             any |  140.892 Ω |          any |  140.892 Ω |        300 Ω |  140.892 Ω |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |         -6.2 dB |  -6.022 dB |     -6.02 dB |  -6.022 dB |     -5.85 dB |  -6.022 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  2.314 MHz |          any |  2.314 MHz |          any |  2.314 MHz |   Pass ✅    |
| Closed-loop peaking above the 1 kHz value | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 1 kOhm and 100 pF | ngspice              | PM_eq                |            60 ° |   70.374 ° |          any |   70.374 ° |          any |   70.374 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz (-20 log |pad / DVDD|) | ngspice              | PSRR_1k              |           60 dB |  72.203 dB |          any |  72.203 dB |          any |  72.203 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz | ngspice              | PSRR_100k            |           25 dB |  32.210 dB |          any |  32.210 dB |          any |  32.210 dB |   Pass ✅    |
| CMRR at 1 kHz (Acl - Acm) | ngspice              | CMRR_1k              |           70 dB | 111.787 dB |          any | 111.787 dB |          any | 111.787 dB |   Pass ✅    |
| Output impedance at 1 kHz, closed loop, load included | ngspice              | Zout_1k              |             any |    0.256 Ω |          any |    0.256 Ω |         10 Ω |    0.256 Ω |   Pass ✅    |
| Output impedance at 1 MHz | ngspice              | Zout_1M              |             any |  171.167 Ω |          any |  171.167 Ω |        300 Ω |  171.167 Ω |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |         -6.2 dB |  -6.108 dB |     -6.02 dB |  -6.108 dB |     -5.85 dB |  -6.108 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.626 MHz |          any |  1.626 MHz |          any |  1.626 MHz |   Pass ✅    |
| Closed-loop peaking above the 1 kHz value | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 1 kOhm and 100 pF | ngspice              | PM_eq                |            60 ° |   77.342 ° |          any |   77.342 ° |          any |   77.342 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz (-20 log |pad / DVDD|) | ngspice              | PSRR_1k              |           60 dB |  65.495 dB |          any |  65.495 dB |          any |  65.495 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz | ngspice              | PSRR_100k            |           25 dB |  29.526 dB |          any |  29.526 dB |          any |  29.526 dB |   Pass ✅    |
| CMRR at 1 kHz (Acl - Acm) | ngspice              | CMRR_1k              |           70 dB |  90.266 dB |          any |  90.266 dB |          any |  90.266 dB |   Pass ✅    |
| Output impedance at 1 kHz, closed loop, load included | ngspice              | Zout_1k              |             any |    9.514 Ω |          any |    9.514 Ω |         10 Ω |    9.514 Ω |   Pass ✅    |
| Output impedance at 1 MHz | ngspice              | Zout_1M              |             any |  166.949 Ω |          any |  166.949 Ω |        300 Ω |  166.949 Ω |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |         -6.2 dB |  -6.021 dB |     -6.02 dB |  -6.021 dB |     -5.85 dB |  -6.021 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.493 MHz |          any |  1.493 MHz |          any |  1.493 MHz |   Pass ✅    |
| Closed-loop peaking above the 1 kHz value | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 1 kOhm and 100 pF | ngspice              | PM_eq                |            60 ° |   79.501 ° |          any |   79.501 ° |          any |   79.501 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz (-20 log |pad / DVDD|) | ngspice              | PSRR_1k              |           60 dB |  68.899 dB |          any |  68.899 dB |          any |  68.899 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz | ngspice              | PSRR_100k            |           25 dB |  28.917 dB |          any |  28.917 dB |          any |  28.917 dB |   Pass ✅    |
| CMRR at 1 kHz (Acl - Acm) | ngspice              | CMRR_1k              |           70 dB | 115.113 dB |          any | 115.113 dB |          any | 115.113 dB |   Pass ✅    |
| Output impedance at 1 kHz, closed loop, load included | ngspice              | Zout_1k              |             any |    0.189 Ω |          any |    0.189 Ω |         10 Ω |    0.189 Ω |   Pass ✅    |
| Output impedance at 1 MHz | ngspice              | Zout_1M              |             any |  142.540 Ω |          any |  142.540 Ω |        300 Ω |  142.540 Ω |   Pass ✅    |
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Skip 🟧    |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Skip 🟧    |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Skip 🟧    |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Skip 🟧    |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Skip 🟧    |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Skip 🟧    |
| THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | ngspice              | THD                  |             any |          ​ |          any |          ​ |       -35 dB |          ​ |   Skip 🟧    |
| Fundamental at the pad | ngspice              | Vout_amp             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | ngspice              | THD                  |             any |          ​ |          any |          ​ |       -35 dB |          ​ |   Skip 🟧    |
| Fundamental at the pad | ngspice              | Vout_amp             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | ngspice              | THD                  |             any |          ​ |          any |          ​ |       -35 dB |          ​ |   Skip 🟧    |
| Fundamental at the pad | ngspice              | Vout_amp             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         5 us |          ​ |   Skip 🟧    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |          ​ |          any |          ​ |       400 mV |          ​ |   Skip 🟧    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current at the end | ngspice              | Iio_end              |          200 uA |          ​ |          any |          ​ |       400 uA |          ​ |   Skip 🟧    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         5 us |          ​ |   Skip 🟧    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |          ​ |          any |          ​ |       400 mV |          ​ |   Skip 🟧    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current at the end | ngspice              | Iio_end              |          200 uA |          ​ |          any |          ​ |       400 uA |          ​ |   Skip 🟧    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         5 us |          ​ |   Skip 🟧    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |          ​ |          any |          ​ |       400 mV |          ​ |   Skip 🟧    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current at the end (PROPOSED max 400 uA x 5.0/3.3) | ngspice              | Iio_end              |          200 uA |          ​ |          any |          ​ |       606 uA |          ​ |   Skip 🟧    |
| Gain                 | ngspice              | Gain                 |            0.49 |          ​ |          0.5 |          ​ |         0.51 |          ​ |   Skip 🟧    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |          ​ |          any |          ​ |         5 mV |          ​ |   Skip 🟧    |
| Integral nonlinearity | ngspice              | INL                  |             any |          ​ |          any |          ​ |        10 mV |          ​ |   Skip 🟧    |
| Ring current         | ngspice              | Iio                  |             any |          ​ |          any |          ​ |       400 uA |          ​ |   Skip 🟧    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA |          ​ |          any |          ​ |       300 uA |          ​ |   Skip 🟧    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA |          ​ |          any |          ​ |       300 uA |          ​ |   Skip 🟧    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain                 | ngspice              | Gain                 |            0.49 |          ​ |          0.5 |          ​ |         0.51 |          ​ |   Skip 🟧    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |          ​ |          any |          ​ |         5 mV |          ​ |   Skip 🟧    |
| Integral nonlinearity | ngspice              | INL                  |             any |          ​ |          any |          ​ |        10 mV |          ​ |   Skip 🟧    |
| Ring current         | ngspice              | Iio                  |             any |          ​ |          any |          ​ |       400 uA |          ​ |   Skip 🟧    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA |          ​ |          any |          ​ |       300 uA |          ​ |   Skip 🟧    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA |          ​ |          any |          ​ |       300 uA |          ​ |   Skip 🟧    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain                 | ngspice              | Gain                 |            0.49 |          ​ |          0.5 |          ​ |         0.51 |          ​ |   Skip 🟧    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |          ​ |          any |          ​ |         5 mV |          ​ |   Skip 🟧    |
| Integral nonlinearity (report at 3.0 V, as IHP) | ngspice              | INL                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current (report at 3.0 V, as IHP) | ngspice              | Iio                  |             any |          ​ |          any |          ​ |       400 uA |          ​ |   Skip 🟧    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA |          ​ |          any |          ​ |       300 uA |          ​ |   Skip 🟧    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA |          ​ |          any |          ​ |       300 uA |          ​ |   Skip 🟧    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain                 | ngspice              | Gain                 |            0.49 |          ​ |          0.5 |          ​ |         0.51 |          ​ |   Skip 🟧    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |          ​ |          any |          ​ |         5 mV |          ​ |   Skip 🟧    |
| Integral nonlinearity (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | INL                  |             any |          ​ |          any |          ​ |        10 mV |          ​ |   Skip 🟧    |
| Ring current (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | Iio                  |             any |          ​ |          any |          ​ |       606 uA |          ​ |   Skip 🟧    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA |          ​ |          any |          ​ |       300 uA |          ​ |   Skip 🟧    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA |          ​ |          any |          ​ |       300 uA |          ​ |   Skip 🟧    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain vs iref         | ngspice              | Gain                 |            0.49 |          ​ |          0.5 |          ​ |         0.51 |          ​ |   Skip 🟧    |
| IqP vs iref          | ngspice              | IqP                  |          120 uA |          ​ |          any |          ​ |       350 uA |          ​ |   Skip 🟧    |
| IqN vs iref          | ngspice              | IqN                  |          120 uA |          ​ |          any |          ​ |       350 uA |          ​ |   Skip 🟧    |
| Ring current vs iref | ngspice              | Iio                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output noise density at 1 kHz | ngspice              | En_1k                |             any |          ​ |          any |          ​ | 1000 nV/rtHz |          ​ |   Skip 🟧    |
| Output noise density at 100 kHz | ngspice              | En_100k              |             any |          ​ |          any |          ​ |  200 nV/rtHz |          ​ |   Skip 🟧    |
| Output noise, 10 Hz - 10 MHz | ngspice              | Vn_int               |             any |          ​ |          any |          ​ |       300 uV |          ​ |   Skip 🟧    |
| Output noise density at 1 kHz | ngspice              | En_1k                |             any |          ​ |          any |          ​ | 1000 nV/rtHz |          ​ |   Skip 🟧    |
| Output noise density at 100 kHz | ngspice              | En_100k              |             any |          ​ |          any |          ​ |  200 nV/rtHz |          ​ |   Skip 🟧    |
| Output noise, 10 Hz - 10 MHz | ngspice              | Vn_int               |             any |          ​ |          any |          ​ |       300 uV |          ​ |   Skip 🟧    |
| Output high, vd = +vdbig, 1 kOhm to vterm | ngspice              | Vout_max             |           3.0 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output low, vd = -vdbig, 1 kOhm to vterm | ngspice              | Vout_min             |             any |          ​ |          any |          ​ |        0.9 V |          ​ |   Skip 🟧    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output high, vd = +vdbig, 1 kOhm to vterm | ngspice              | Vout_max             |           3.0 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output low, vd = -vdbig, 1 kOhm to vterm | ngspice              | Vout_min             |             any |          ​ |          any |          ​ |        0.9 V |          ​ |   Skip 🟧    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output high, vd = +vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_max             |         4.545 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_min             |             any |          ​ |          any |          ​ |      1.364 V |          ​ |   Skip 🟧    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output high, vd = +vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_max             |         4.545 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_min             |             any |          ​ |          any |          ​ |      1.364 V |          ​ |   Skip 🟧    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1515 nA |          ​ |   Skip 🟧    |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Ring current, off    | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1000 nA |          ​ |   Skip 🟧    |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Gain vs vref (report) | ngspice              | Gain                 |             any |          ​ |          0.5 |          ​ |          any |          ​ |   Skip 🟧    |
| Offset vs vref       | ngspice              | Vos_out              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| INL vs vref (report) | ngspice              | INL                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| IqP vs vref          | ngspice              | IqP                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |

