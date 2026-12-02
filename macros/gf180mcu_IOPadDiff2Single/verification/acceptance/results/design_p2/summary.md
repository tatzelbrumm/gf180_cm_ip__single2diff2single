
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
| Slew rate rising, 10-90 % | ngspice              | SR_rise              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Slew rate falling, 90-10 % | ngspice              | SR_fall              |          1 V/us |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Overshoot            | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Error ❗   |
| Settling to 1 %, rising | ngspice              | ts_rise              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Error ❗   |
| Settling to 1 %, falling | ngspice              | ts_fall              |             any |          ​ |          any |          ​ |         1 us |          ​ |   Error ❗   |
| THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | ngspice              | THD                  |             any |          ​ |          any |          ​ |       -35 dB |          ​ |   Error ❗   |
| Fundamental at the pad | ngspice              | Vout_amp             |             any |          ​ |          any |          ​ |          any |          ​ |   Error ❗   |
| Output noise density at 1 kHz | ngspice              | En_1k                |             any | 513.331 nV/rtHz |          any | 591.118 nV/rtHz | 1000 nV/rtHz | 672.368 nV/rtHz |   Pass ✅    |
| Output noise density at 100 kHz | ngspice              | En_100k              |             any | 144.558 nV/rtHz |          any | 145.849 nV/rtHz |  200 nV/rtHz | 149.890 nV/rtHz |   Pass ✅    |
| Output noise, 10 Hz - 10 MHz | ngspice              | Vn_int               |             any | 226.517 uV |          any | 229.264 uV |       300 uV | 233.560 uV |   Pass ✅    |
| Output high, vd = +vdbig, 1 kOhm to vterm | ngspice              | Vout_max             |           3.0 V |    0.057 V |          any |    3.229 V |          any |    3.265 V |   Fail ❌    |
| Output low, vd = -vdbig, 1 kOhm to vterm | ngspice              | Vout_min             |             any |   -0.006 V |          any |    0.028 V |        0.9 V |    0.069 V |   Pass ✅    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |  26.448 mA |          any |  39.228 mA |          any |  61.260 mA |   Pass ✅    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |  -3.910 mA |          any |  31.588 mA |          any |  58.004 mA |   Fail ❌    |
| Output high, vd = +vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_max             |         4.545 V |    4.933 V |          any |    4.956 V |          any |    4.972 V |   Pass ✅    |
| Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | ngspice              | Vout_min             |             any |    1.277 V |          any |    1.322 V |      1.364 V |    1.349 V |   Pass ✅    |
| Short-circuit current, sourcing | ngspice              | Isc_src              |           20 mA |  60.745 mA |          any |  88.576 mA |          any | 125.654 mA |   Pass ✅    |
| Short-circuit current, sinking | ngspice              | Isc_snk              |           20 mA |  -0.335 mA |          any |  65.350 mA |          any | 116.432 mA |   Fail ❌    |
| Ring current, off    | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1000 nA |          ​ |   Error ❗   |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Error ❗   |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Error ❗   |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1515 nA |          ​ |   Error ❗   |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Error ❗   |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Error ❗   |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         5 us |          ​ |   Skip 🟧    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |          ​ |          any |          ​ |       400 mV |          ​ |   Skip 🟧    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current at the end | ngspice              | Iio_end              |          200 uA |          ​ |          any |          ​ |       400 uA |          ​ |   Skip 🟧    |
| Enable time          | ngspice              | t_on                 |             any |          ​ |          any |          ​ |         5 us |          ​ |   Skip 🟧    |
| Max of pad - vref after enable | ngspice              | Glitch_max           |             any |          ​ |          any |          ​ |       400 mV |          ​ |   Skip 🟧    |
| Min of pad - vref after enable | ngspice              | Glitch_min           |         -400 mV |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current at the end (PROPOSED max 400 uA x 5.0/3.3) | ngspice              | Iio_end              |          200 uA |          ​ |          any |          ​ |       606 uA |          ​ |   Skip 🟧    |
| Output offset, mismatch | ngspice              | Vos_out              |          -20 mV | -14.810 mV |          any |   0.669 mV |        20 mV |  13.792 mV |   Pass ✅    |
| Gain, mismatch       | ngspice              | Gain                 |            0.49 |   0.499501 |          any |  0.4999885 |         0.51 |   0.500646 |   Pass ✅    |
| IqP, mismatch        | ngspice              | IqP                  |          100 uA |  17.615 uA |          any |  20.824 uA |       400 uA |  23.900 uA |   Fail ❌    |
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

