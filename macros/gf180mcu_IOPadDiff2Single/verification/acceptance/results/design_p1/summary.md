
# CACE Summary for gf180mcu_IOPadDiff2Single

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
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
| Gain vs vref (report) | ngspice              | Gain                 |             any |          ​ |          0.5 |          ​ |          any |          ​ |   Skip 🟧    |
| Offset vs vref       | ngspice              | Vos_out              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| INL vs vref (report) | ngspice              | INL                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| IqP vs vref          | ngspice              | IqP                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |         -6.2 dB |  -6.107 dB |     -6.02 dB |  -6.021 dB |     -5.85 dB |  -6.021 dB |   Pass ✅    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |  1.502 MHz |          any |  1.914 MHz |          any |  2.533 MHz |   Pass ✅    |
| Closed-loop peaking above the 1 kHz value | ngspice              | Peak_dB              |             any |  -0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Phase margin (equivalent), 1 kOhm and 100 pF | ngspice              | PM_eq                |            60 ° |   70.509 ° |          any |   76.121 ° |          any |   80.865 ° |   Pass ✅    |
| PSRR DVDD at 1 kHz (-20 log |pad / DVDD|) | ngspice              | PSRR_1k              |           60 dB |  65.832 dB |          any |  71.041 dB |          any |  73.007 dB |   Pass ✅    |
| PSRR DVDD at 100 kHz | ngspice              | PSRR_100k            |           25 dB |  29.345 dB |          any |  31.194 dB |          any |  33.011 dB |   Pass ✅    |
| CMRR at 1 kHz (Acl - Acm) | ngspice              | CMRR_1k              |           70 dB |  88.863 dB |          any | 114.177 dB |          any | 123.396 dB |   Pass ✅    |
| Output impedance at 1 kHz, closed loop, load included | ngspice              | Zout_1k              |             any |    0.104 Ω |          any |    0.178 Ω |         10 Ω |    9.419 Ω |   Pass ✅    |
| Output impedance at 1 MHz | ngspice              | Zout_1M              |             any |   82.977 Ω |          any |  132.438 Ω |        300 Ω |  202.652 Ω |   Pass ✅    |
| Bandwidth, 10 ... 300 pF | ngspice              | f3dB                 |           1 MHz |  1.503 MHz |          any |  2.080 MHz |          any |  2.880 MHz |   Pass ✅    |
| Peaking, 10 ... 300 pF | ngspice              | Peak_dB              |             any |  -0.000 dB |          any |   0.000 dB |         4 dB |   2.911 dB |   Pass ✅    |
| Phase margin (equivalent), 10 ... 300 pF (stated) | ngspice              | PM_eq                |             any |   41.900 ° |          any |   73.954 ° |          any |   87.129 ° |   Pass ✅    |
| Bandwidth, 1 nF (report) | ngspice              | f3dB                 |             any |  1.378 MHz |          any |  1.513 MHz |          any |  1.661 MHz |   Pass ✅    |
| Peaking, 1 nF (report) | ngspice              | Peak_dB              |             any |   3.586 dB |          any |   4.783 dB |          any |   6.636 dB |   Pass ✅    |
| Phase margin (equivalent), 1 nF (stated) | ngspice              | PM_eq                |             any |   26.909 ° |          any |   33.541 ° |          any |   38.627 ° |   Pass ✅    |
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
| Output offset, mismatch | ngspice              | Vos_out              |          -20 mV |          ​ |          any |          ​ |        20 mV |          ​ |   Skip 🟧    |
| Gain, mismatch       | ngspice              | Gain                 |            0.49 |          ​ |          any |          ​ |         0.51 |          ​ |   Skip 🟧    |
| IqP, mismatch        | ngspice              | IqP                  |          100 uA |          ​ |          any |          ​ |       400 uA |          ​ |   Skip 🟧    |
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

