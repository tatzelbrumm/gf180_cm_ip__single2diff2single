
# CACE Summary for gf180mcu_IOPadSingle2Diff

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Gain                 | ngspice              | Gain                 |            1.99 |          ​ |            2 |          ​ |         2.01 |          ​ |   Skip 🟧    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |          ​ |         0 mV |          ​ |         1 mV |          ​ |   Skip 🟧    |
| Integral nonlinearity | ngspice              | INL                  |             any |          ​ |          any |          ​ |         2 mV |          ​ |   Skip 🟧    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |          ​ |          any |          ​ |        30 mV |          ​ |   Skip 🟧    |
| Ring current         | ngspice              | Iio                  |             any |          ​ |          any |          ​ |       135 uA |          ​ |   Skip 🟧    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain                 | ngspice              | Gain                 |            1.99 |          ​ |            2 |          ​ |         2.01 |          ​ |   Skip 🟧    |
| Input offset (systematic) | ngspice              | Vos_in               |           -1 mV |          ​ |         0 mV |          ​ |         1 mV |          ​ |   Skip 🟧    |
| Integral nonlinearity | ngspice              | INL                  |             any |          ​ |          any |          ​ |         2 mV |          ​ |   Skip 🟧    |
| Output common-mode error | ngspice              | Vcm_err              |          -30 mV |          ​ |          any |          ​ |        30 mV |          ​ |   Skip 🟧    |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | ngspice              | Iio                  |             any |          ​ |          any |          ​ |       205 uA |          ​ |   Skip 🟧    |
| Pad 3.3 V supply current | ngspice              | Icore                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain vs iref         | ngspice              | Gain                 |            1.99 |          ​ |            2 |          ​ |         2.01 |          ​ |   Skip 🟧    |
| Input offset vs iref | ngspice              | Vos_in               |           -1 mV |          ​ |         0 mV |          ​ |         1 mV |          ​ |   Skip 🟧    |
| INL vs iref          | ngspice              | INL                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output CM error vs iref | ngspice              | Vcm_err              |          -30 mV |          ​ |          any |          ​ |        30 mV |          ​ |   Skip 🟧    |
| Ring current vs iref | ngspice              | Iio                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| VDD current vs iref  | ngspice              | Icore                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain vs vref and vcm | ngspice              | Gain                 |             any |          ​ |            2 |          ​ |          any |          ​ |   Skip 🟧    |
| INL vs vref and vcm (report) | ngspice              | INL                  |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output CM error vs vref and vcm (report) | ngspice              | Vcm_err              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Input range, low end | ngspice              | Vin_min              |             any |          ​ |          any |          ​ |        0.1 V |          ​ |   Skip 🟧    |
| Input range, high end | ngspice              | Vin_max              |           1.0 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Input range, low end (PROPOSED 0.1 V x 5.0/3.3) | ngspice              | Vin_min              |             any |          ​ |          any |          ​ |      0.152 V |          ​ |   Skip 🟧    |
| Input range, high end (PROPOSED 1.0 V x 5.0/3.3) | ngspice              | Vin_max              |         1.515 V |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Closed-loop gain at 1 kHz | ngspice              | Acl_dB               |             any |          ​ |      6.02 dB |          ​ |          any |          ​ |   Skip 🟧    |
| Closed-loop -3 dB bandwidth | ngspice              | f3dB                 |           1 MHz |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin, differential (equivalent) | ngspice              | PM_eq                |            60 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin, common mode (equivalent) | ngspice              | PMcm_eq              |            55 ° |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| PSRR DVDD at 1 kHz, input-referred | ngspice              | PSRRp_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| PSRR DVDD at 100 kHz, input-referred | ngspice              | PSRRp_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| PSRR DVSS at 1 kHz, input-referred | ngspice              | PSRRn_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| PSRR DVSS at 100 kHz, input-referred | ngspice              | PSRRn_100k           |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| CMRR at 1 kHz (pad and vref together) | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Output CM response to DVDD at 1 kHz | ngspice              | CMvdd_1k             |             any |          ​ |          any |          ​ |       -30 dB |          ​ |   Skip 🟧    |
| PSRR DVDD at 1 kHz, mismatch | ngspice              | PSRRp_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| PSRR DVSS at 1 kHz, mismatch | ngspice              | PSRRn_1k             |           60 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| CMRR at 1 kHz, mismatch | ngspice              | CMRR_1k              |           70 dB |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Rise time 10-90 %    | ngspice              | t_rise               |             any |  44.269 ns |          any |  95.706 ns |          any | 155.849 ns |   Pass ✅    |
| Settling time to 1 % | ngspice              | t_settle             |             any |  94.718 ns |          any | 202.564 ns |      1000 ns | 328.155 ns |   Pass ✅    |
| Overshoot            | ngspice              | Overshoot            |             any |    0.000 % |          any |    0.000 % |          5 % |    0.000 % |   Pass ✅    |
| Largest output CM deviation during the step | ngspice              | Vcm_dev              |             any |   6.090 mV |          any |  21.007 mV |        50 mV |  46.174 mV |   Pass ✅    |
| Input noise density at 1 kHz | ngspice              | En_1k                |             any |          ​ |          any |          ​ | 1000 nV/rtHz |          ​ |   Skip 🟧    |
| Input noise density at 100 kHz | ngspice              | En_100k              |             any |          ​ |          any |          ​ |  250 nV/rtHz |          ​ |   Skip 🟧    |
| Differential output noise, 10 Hz - 10 MHz | ngspice              | Vn_out               |             any |          ​ |          any |          ​ |      1000 uV |          ​ |   Skip 🟧    |
| Ring current, off    | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1000 nA |          ​ |   Skip 🟧    |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | ngspice              | Iio_pd               |             any |          ​ |          any |          ​ |      1515 nA |          ​ |   Skip 🟧    |
| VDD current, off     | ngspice              | Icore_pd             |             any |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Pad leakage, off     | ngspice              | Ipad_pd              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Differential output, off | ngspice              | Vod_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| Output common mode - vcm, off | ngspice              | Voc_pd               |           -1 mV |          ​ |          any |          ​ |         1 mV |          ​ |   Skip 🟧    |
| Enable time          | ngspice              | t_on                 |             any |   0.958 us |          any |   1.092 us |         3 us |   1.269 us |   Pass ✅    |
| Output CM glitch, high | ngspice              | Vc_max               |             any |    0.135 V |          any |    0.309 V |          any |    0.485 V |   Pass ✅    |
| Output CM glitch, low | ngspice              | Vc_min               |             any |   -0.057 V |          any |   -0.007 V |          any |   -0.002 V |   Pass ✅    |
| Differential output at the end (ideal 0.5 V) | ngspice              | Vd_end               |             any |    0.500 V |        0.5 V |    0.500 V |          any |    0.501 V |   Pass ✅    |
| Ring current, enabled | ngspice              | Iio_on               |             any |  94.487 uA |          any |  98.999 uA |          any | 106.651 uA |   Pass ✅    |
| Input offset, mismatch | ngspice              | Vos_in               |          -20 mV |          ​ |          any |          ​ |        20 mV |          ​ |   Skip 🟧    |
| Gain, mismatch       | ngspice              | Gain                 |            1.93 |          ​ |          any |          ​ |         2.07 |          ​ |   Skip 🟧    |
| Output CM error, mismatch | ngspice              | Vcm_err              |          -60 mV |          ​ |          any |          ​ |        60 mV |          ​ |   Skip 🟧    |
| Pad current under fault (report: first criterion 3) | ngspice              | Ipad_f               |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current under fault | ngspice              | Iring_f              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| DVDD under fault     | ngspice              | Vdvdd_f              |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Higher output under fault | ngspice              | Vout_max             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Lower output under fault | ngspice              | Vout_min             |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iq                   |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, slot reference, 3.0 / 3.3 V | ngspice              | Iq                   |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iq                   |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ngspice              | PM_eq                |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Ring current, slot reference, 5.0 / 5.5 V | ngspice              | Iq                   |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |          ​ |          any |          ​ |          any |          ​ |   Skip 🟧    |

