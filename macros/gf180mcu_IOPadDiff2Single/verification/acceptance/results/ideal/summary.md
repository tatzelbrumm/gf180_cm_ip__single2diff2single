
# CACE Summary for gf180mcu_IOPadDiff2Single

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            0.49 |   0.499501 |          0.5 |   0.499501 |         0.51 |   0.499501 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.049 mV |          any |   0.049 mV |         5 mV |   0.049 mV |   Pass ✅    |
| Integral nonlinearity | ngspice              | INL                  |             any |   0.000 mV |          any |   0.000 mV |        10 mV |   0.000 mV |   Pass ✅    |
| Ring current         | ngspice              | Iio                  |             any | 280.051 uA |          any | 280.051 uA |       400 uA | 280.051 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 200.050 uA |          any | 200.050 uA |       300 uA | 200.050 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 200.000 uA |          any | 200.000 uA |       300 uA | 200.000 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA | 200.000 uA |          any | 200.000 uA |          any | 200.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            0.49 |     0.4995 |          0.5 |     0.4995 |         0.51 |     0.4995 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.046 mV |          any |   0.046 mV |         5 mV |   0.046 mV |   Pass ✅    |
| Integral nonlinearity (report at 3.0 V, as IHP) | ngspice              | INL                  |             any |   0.000 mV |          any |   0.000 mV |          any |   0.000 mV |   Pass ✅    |
| Ring current (report at 3.0 V, as IHP) | ngspice              | Iio                  |             any | 280.048 uA |          any | 280.048 uA |       400 uA | 280.048 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 200.047 uA |          any | 200.047 uA |       300 uA | 200.047 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 200.000 uA |          any | 200.000 uA |       300 uA | 200.000 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA | 200.000 uA |          any | 200.000 uA |          any | 200.000 uA |   Pass ✅    |
| Gain                 | ngspice              | Gain                 |            0.49 |     0.4995 |          0.5 |  0.4995005 |         0.51 |   0.499501 |   Pass ✅    |
| Output offset (systematic) | ngspice              | Vos_out              |           -5 mV |   0.066 mV |          any |   0.069 mV |         5 mV |   0.071 mV |   Pass ✅    |
| Integral nonlinearity (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | INL                  |             any |   0.000 mV |          any |   0.000 mV |        10 mV |   0.000 mV |   Pass ✅    |
| Ring current (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | ngspice              | Iio                  |             any | 280.067 uA |          any | 280.070 uA |       606 uA | 280.072 uA |   Pass ✅    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Quiescent current, PMOS output device | ngspice              | IqP                  |          150 uA | 200.066 uA |          any | 200.068 uA |       300 uA | 200.071 uA |   Pass ✅    |
| Quiescent current, NMOS output device | ngspice              | IqN                  |          150 uA | 200.000 uA |          any | 200.000 uA |       300 uA | 200.000 uA |   Pass ✅    |
| Class-AB floor       | ngspice              | Imin                 |           30 uA | 200.000 uA |          any | 200.000 uA |          any | 200.000 uA |   Pass ✅    |
| Gain vs iref         | ngspice              | Gain                 |            0.49 |     0.4995 |          0.5 |  0.4995005 |         0.51 |   0.499501 |   Pass ✅    |
| IqP vs iref          | ngspice              | IqP                  |          120 uA | 150.050 uA |          any | 200.058 uA |       350 uA | 250.066 uA |   Pass ✅    |
| IqN vs iref          | ngspice              | IqN                  |          120 uA | 150.000 uA |          any | 200.000 uA |       350 uA | 250.000 uA |   Pass ✅    |
| Ring current vs iref | ngspice              | Iio                  |             any | 210.051 uA |          any | 280.059 uA |          any | 350.067 uA |   Pass ✅    |
| Gain vs vref (report) | ngspice              | Gain                 |             any |     0.4995 |          0.5 |     0.4995 |          any |   0.499501 |   Pass ✅    |
| Offset vs vref       | ngspice              | Vos_out              |             any |   0.042 mV |          any |   0.297 mV |          any |   0.516 mV |   Pass ✅    |
| INL vs vref (report) | ngspice              | INL                  |             any |   0.000 mV |          any |   0.000 mV |          any |   0.000 mV |   Pass ✅    |
| IqP vs vref          | ngspice              | IqP                  |             any | 200.000 uA |          any | 200.000 uA |          any | 200.066 uA |   Pass ✅    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |         -6.2 dB |  -6.029 dB |     -6.02 dB |  -6.029 dB |     -5.85 dB |  -6.029 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  4.237 MHz |          any |  4.237 MHz |          any |  4.237 MHz |   Pass ✅    |
| Closed-loop peaking above the 1 kHz value | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 1 kOhm and 100 pF | ngspice              | PM_eq                |            60 ° |   65.558 ° |          any |   65.558 ° |          any |   65.558 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz (-20 log |pad / DVDD|) | ngspice              | PSRR_1k              |           60 dB | 100.009 dB |          any | 100.009 dB |          any | 100.009 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz | ngspice              | PSRR_100k            |           25 dB | 100.009 dB |          any | 100.009 dB |          any | 100.009 dB |   Pass ✅    |
| CMRR at 1 kHz (Acl - Acm) | ngspice              | CMRR_1k              |           70 dB |  93.980 dB |          any |  93.980 dB |          any |  93.980 dB |   Pass ✅    |
| Output impedance at 1 kHz, closed loop, load included | ngspice              | Zout_1k              |             any |    0.999 Ω |          any |    0.999 Ω |         10 Ω |    0.999 Ω |   Pass ✅    |
| Output impedance at 1 MHz | ngspice              | Zout_1M              |             any |    0.999 Ω |          any |    0.999 Ω |        300 Ω |    0.999 Ω |   Pass ✅    |
| Bandwidth, 10 ... 300 pF | ngspice              | f3dB                 |           1 MHz |  4.236 MHz |          any |  4.237 MHz |          any |  4.237 MHz |   Pass ✅    |
| Peaking, 10 ... 300 pF | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         4 dB |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 10 ... 300 pF (stated) | ngspice              | PM_eq                |             any |   65.438 ° |          any |   65.511 ° |          any |   65.585 ° |   Pass ✅    |
| Bandwidth, 1 nF (report) | ngspice              | f3dB                 |             any |  4.235 MHz |          any |  4.235 MHz |          any |  4.235 MHz |   Pass ✅    |
| Peaking, 1 nF (report) | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |          any |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 1 nF (stated) | ngspice              | PM_eq                |             any |   65.250 ° |          any |   65.282 ° |          any |   65.314 ° |   Pass ✅    |
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us | 4.961 V/us |          any | 4.961 V/us |          any | 4.961 V/us |   Pass ✅    |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us | 4.961 V/us |          any | 4.961 V/us |          any | 4.962 V/us |   Pass ✅    |
| Overshoot            | ngspice              | Overshoot            |             any |    4.345 % |          any |    4.345 % |         15 % |    4.346 % |   Pass ✅    |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |   0.248 us |          any |   0.248 us |         1 us |   0.248 us |   Pass ✅    |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |   0.248 us |          any |   0.248 us |         1 us |   0.248 us |   Pass ✅    |
| THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | ngspice              | THD                  |             any | -96.195 dB |          any | -96.195 dB |       -35 dB | -96.195 dB |   Pass ✅    |
| Fundamental at the pad | ngspice              | Vout_amp             |             any |    0.250 V |          any |    0.499 V |          any |    0.749 V |   Pass ✅    |
| Output noise density at 1 kHz | ngspice              | En_1k                |             any | 0.004 nV/rtHz |          any | 0.005 nV/rtHz | 1000 nV/rtHz | 0.005 nV/rtHz |   Pass ✅    |
| Output noise density at 100 kHz | ngspice              | En_100k              |             any | 0.004 nV/rtHz |          any | 0.005 nV/rtHz |  200 nV/rtHz | 0.005 nV/rtHz |   Pass ✅    |
| Output noise, 10 Hz - 10 MHz | ngspice              | Vn_int               |             any |   0.012 uV |          any |   0.014 uV |       300 uV |   0.016 uV |   Pass ✅    |
| Output high, vd = +vdbig, 1 kOhm to vterm | ngspice              | Vout_max             |           3.0 V |    3.049 V |          any |    3.049 V |          any |    3.049 V |   Pass ✅    |
| Output low, vd = -vdbig, 1 kOhm to vterm | ngspice              | Vout_min             |             any |    0.251 V |          any |    0.251 V |        0.9 V |    0.251 V |   Pass ✅    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |  40.000 mA |          any |  40.000 mA |          any |  40.000 mA |   Pass ✅    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |  40.000 mA |          any |  40.000 mA |          any |  40.000 mA |   Pass ✅    |
| Output high, vd = +vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_max             |         4.545 V |    4.748 V |          any |    4.748 V |          any |    4.748 V |   Pass ✅    |
| Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_min             |             any |    0.252 V |          any |    0.252 V |      1.364 V |    0.252 V |   Pass ✅    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |  40.000 mA |          any |  40.000 mA |          any |  40.000 mA |   Pass ✅    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |  40.000 mA |          any |  40.000 mA |          any |  40.000 mA |   Pass ✅    |
| Ring current, off    | ngspice              | Iio_pd               |             any |   1.000 nA |          any |   1.002 nA |      1000 nA |   1.012 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.012 nA |          any |   0.000 nA |       100 nA |   0.012 nA |   Pass ✅    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |   1.000 nA |          any |   1.004 nA |      1515 nA |   1.015 nA |   Pass ✅    |
| VDD current, off     | ngspice              | Icore_pd             |             any |   0.000 nA |          any |   0.000 nA |       100 nA |   0.000 nA |   Pass ✅    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |  -0.015 nA |          any |   0.000 nA |       100 nA |   0.015 nA |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |   0.000 us |          any |   0.000 us |         5 us |   0.000 us |   Pass ✅    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |   0.047 mV |          any |   0.048 mV |       400 mV |   0.050 mV |   Pass ✅    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |  -0.000 mV |          any |  -0.000 mV |          any |   0.000 mV |   Pass ✅    |
| Ring current at the end | ngspice              | Iio_end              |          200 uA | 280.048 uA |          any | 280.050 uA |       400 uA | 280.051 uA |   Pass ✅    |
| Enable time          | ngspice              | t_on                 |             any |   0.000 us |          any |   0.000 us |         5 us |   0.000 us |   Pass ✅    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |   0.067 mV |          any |   0.069 mV |       400 mV |   0.072 mV |   Pass ✅    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |   0.000 mV |          any |   0.000 mV |          any |   0.000 mV |   Pass ✅    |
| Ring current at the end (PROPOSED max 400 uA x 5.0/3.3) | ngspice              | Iio_end              |          200 uA | 280.067 uA |          any | 280.070 uA |       606 uA | 280.072 uA |   Pass ✅    |
| Output offset, mismatch | ngspice              | Vos_out              |          -20 mV |   0.049 mV |          any |   0.049 mV |        20 mV |   0.049 mV |   Pass ✅    |
| Gain, mismatch       | ngspice              | Gain                 |            0.49 |   0.499501 |          any |   0.499501 |         0.51 |   0.499501 |   Pass ✅    |
| IqP, mismatch        | ngspice              | IqP                  |          100 uA | 200.050 uA |          any | 200.050 uA |       400 uA | 200.050 uA |   Pass ✅    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any | -40.019 mA |          any |  20.003 mA |          any | 925.839 mA |   Pass ✅    |
| Ring current under fault | ngspice              | Iring_f              |             any | -925.839 mA |          any |   0.129 mA |          any |  40.280 mA |   Pass ✅    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |    0.000 V |          any |    3.300 V |          any |    5.500 V |   Pass ✅    |
| VDD current under fault | ngspice              | Ivdd_f               |             any |  -0.000 mA |          any |   0.000 mA |          any |   0.000 mA |   Pass ✅    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |     0.4995 |          any |  0.4995005 |          any |   0.499501 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  4.243 MHz |          any |  4.243 MHz |          any |  4.243 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    2.518 V |          any |    2.667 V |          any |    2.817 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   65.558 ° |          any |   65.558 ° |          any |   65.558 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iio                  |             any | 280.047 uA |          any | 280.049 uA |          any | 280.050 uA |   Pass ✅    |
| Output-stage quiescent current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | IqP                  |             any | 200.046 uA |          any | 200.048 uA |          any | 200.049 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |     0.4995 |          any |  0.4995005 |          any |   0.499501 |   Pass ✅    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  3.292 MHz |          any |  4.243 MHz |          any |  5.685 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    2.518 V |          any |    2.667 V |          any |    2.817 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |   65.549 ° |          any |   65.558 ° |          any |   65.564 ° |   Pass ✅    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iio                  |             any | 217.343 uA |          any | 280.060 uA |          any | 375.251 uA |   Pass ✅    |
| Output-stage quiescent current, slot reference, 3.0 / 3.3 V | ngspice              | IqP                  |             any | 155.257 uA |          any | 200.055 uA |          any | 268.050 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |     0.4995 |          any |  0.4995005 |          any |   0.499501 |   Pass ✅    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  4.243 MHz |          any |  4.243 MHz |          any |  4.243 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    2.907 V |          any |    2.907 V |          any |    2.907 V |   Pass ✅    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   65.558 ° |          any |   65.558 ° |          any |   65.558 ° |   Pass ✅    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iio                  |             any | 280.067 uA |          any | 280.070 uA |          any | 280.072 uA |   Pass ✅    |
| Output-stage quiescent current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | IqP                  |             any | 200.066 uA |          any | 200.068 uA |          any | 200.071 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |     0.4995 |          any |  0.4995005 |          any |   0.499501 |   Pass ✅    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  3.292 MHz |          any |  4.243 MHz |          any |  5.685 MHz |   Pass ✅    |
| Usable output swing (within 10 mV of the line), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    2.907 V |          any |    2.907 V |          any |    2.907 V |   Pass ✅    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |   65.549 ° |          any |   65.558 ° |          any |   65.564 ° |   Pass ✅    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iio                  |             any | 217.363 uA |          any | 280.081 uA |          any | 375.273 uA |   Pass ✅    |
| Output-stage quiescent current, slot reference, 5.0 / 5.5 V | ngspice              | IqP                  |             any | 155.277 uA |          any | 200.077 uA |          any | 268.072 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

