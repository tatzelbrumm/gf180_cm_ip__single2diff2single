
# CACE Summary for matched_slot

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Reference current [matched] | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| I x R_unit at the pads' corner [matched] | ngspice              | IR                   |             any |    0.760 V |          any |    0.760 V |          any |    0.760 V |   Pass ✅    |
| Replica vcm [matched] | ngspice              | Vcm                  |             any |    1.244 V |          any |    1.250 V |          any |    1.258 V |   Pass ✅    |
| Replica vref [matched] | ngspice              | Vref                 |             any |    0.405 V |          any |    0.490 V |          any |    0.618 V |   Pass ✅    |
| Input pad gain (SPEC) [matched] | ngspice              | Gain_s2d             |            1.99 |        2.0 |            2 |    2.00001 |         2.01 |    2.00001 |   Pass ✅    |
| Input pad bandwidth (SPEC) [matched] | ngspice              | f3dB_s2d             |           1 MHz |  4.243 MHz |          any |  4.243 MHz |          any |  4.243 MHz |   Pass ✅    |
| Input pad usable swing in the 0-1 V window [matched] | ngspice              | Swing_s2d            |             any |    0.396 V |          any |    1.000 V |          any |    1.000 V |   Pass ✅    |
| Input pad phase margin, equivalent (SPEC) [matched] | ngspice              | PM_s2d               |            60 ° |   65.509 ° |          any |   65.509 ° |          any |   65.509 ° |   Pass ✅    |
| Input pad ring current [matched] | ngspice              | Iq_s2d               |             any |  62.085 uA |          any |  80.004 uA |          any | 107.203 uA |   Pass ✅    |
| Output pad gain (SPEC) [matched] | ngspice              | Gain_d2s             |            0.49 |   0.499999 |          0.5 |   0.500001 |         0.51 |   0.500001 |   Pass ✅    |
| Output pad phase margin, equivalent (SPEC) [matched] | ngspice              | PM_d2s               |            60 ° |   65.488 ° |          any |   65.488 ° |          any |   65.488 ° |   Pass ✅    |
| Output-stage quiescent current (SPEC) [matched] | ngspice              | IqP                  |          150 uA | 155.212 uA |          any | 200.009 uA |       300 uA | 268.005 uA |   Pass ✅    |
| Output pad ring current [matched] | ngspice              | Iq_d2s               |             any | 217.298 uA |          any | 280.013 uA |          any | 375.208 uA |   Pass ✅    |
| Round-trip gain (SPEC) [matched] | ngspice              | Gain_rt              |           0.975 |        1.0 |            1 |        1.0 |        1.025 |    1.00001 |   Pass ✅    |
| Round-trip bandwidth (SPEC) [matched] | ngspice              | f3dB_rt              |        0.64 MHz |  3.403 MHz |          any |  3.403 MHz |          any |  3.403 MHz |   Pass ✅    |
| Round-trip error max, pad_in 0-1 V (SPEC) [matched] | ngspice              | Err_rt               |             any |   0.076 mV |          any |   0.126 mV |       6.5 mV |  43.433 mV |   Fail ❌    |
| Input pad: supply minus its highest output in the window [matched] | ngspice              | Hdrm_s2d             |             any |    1.150 V |          any |    2.337 V |          any |    3.735 V |   Pass ✅    |
| Reference current [constant 5 uA] | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| I x R_unit at the pads' corner [constant 5 uA] | ngspice              | IR                   |             any |    0.567 V |          any |    0.760 V |          any |    0.980 V |   Pass ✅    |
| Replica vcm [constant 5 uA] | ngspice              | Vcm                  |             any |    1.250 V |          any |    1.250 V |          any |    1.250 V |   Pass ✅    |
| Replica vref [constant 5 uA] | ngspice              | Vref                 |             any |    0.410 V |          any |    0.490 V |          any |    0.608 V |   Pass ✅    |
| Input pad gain (SPEC) [constant 5 uA] | ngspice              | Gain_s2d             |            1.99 |        2.0 |            2 |    2.00001 |         2.01 |    2.00001 |   Pass ✅    |
| Input pad bandwidth (SPEC) [constant 5 uA] | ngspice              | f3dB_s2d             |           1 MHz |  3.166 MHz |          any |  4.243 MHz |          any |  5.467 MHz |   Pass ✅    |
| Input pad usable swing in the 0-1 V window [constant 5 uA] | ngspice              | Swing_s2d            |             any |    0.841 V |          any |    1.000 V |          any |    1.000 V |   Pass ✅    |
| Input pad phase margin, equivalent (SPEC) [constant 5 uA] | ngspice              | PM_s2d               |            60 ° |   65.508 ° |          any |   65.510 ° |          any |   65.515 ° |   Pass ✅    |
| Input pad ring current [constant 5 uA] | ngspice              | Iq_s2d               |             any |  80.001 uA |          any |  80.001 uA |          any |  80.003 uA |   Pass ✅    |
| Output pad gain (SPEC) [constant 5 uA] | ngspice              | Gain_d2s             |            0.49 |   0.499999 |          0.5 |   0.500001 |         0.51 |   0.500001 |   Pass ✅    |
| Output pad phase margin, equivalent (SPEC) [constant 5 uA] | ngspice              | PM_d2s               |            60 ° |   65.482 ° |          any |   65.488 ° |          any |   65.496 ° |   Pass ✅    |
| Output-stage quiescent current (SPEC) [constant 5 uA] | ngspice              | IqP                  |          150 uA | 200.001 uA |          any | 200.002 uA |       300 uA | 200.005 uA |   Pass ✅    |
| Output pad ring current [constant 5 uA] | ngspice              | Iq_d2s               |             any | 280.002 uA |          any | 280.003 uA |          any | 280.007 uA |   Pass ✅    |
| Round-trip gain (SPEC) [constant 5 uA] | ngspice              | Gain_rt              |           0.975 |        1.0 |            1 |        1.0 |        1.025 |    1.00001 |   Pass ✅    |
| Round-trip bandwidth (SPEC) [constant 5 uA] | ngspice              | f3dB_rt              |        0.64 MHz |  2.540 MHz |          any |  3.403 MHz |          any |  4.385 MHz |   Pass ✅    |
| Round-trip error max, pad_in 0-1 V (SPEC) [constant 5 uA] | ngspice              | Err_rt               |             any |   0.076 mV |          any |   0.126 mV |       6.5 mV | 159.955 mV |   Fail ❌    |
| Input pad: supply minus its highest output in the window [constant 5 uA] | ngspice              | Hdrm_s2d             |             any |    1.150 V |          any |    2.368 V |          any |    3.797 V |   Pass ✅    |
| Reference current [matched, 3.0 V] | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| I x R_unit at the pads' corner [matched, 3.0 V] | ngspice              | IR                   |             any |    0.760 V |          any |    0.760 V |          any |    0.760 V |   Pass ✅    |
| Replica vcm [matched, 3.0 V] | ngspice              | Vcm                  |             any |    1.244 V |          any |    1.250 V |          any |    1.258 V |   Pass ✅    |
| Replica vref [matched, 3.0 V] | ngspice              | Vref                 |             any |    0.405 V |          any |    0.490 V |          any |    0.618 V |   Pass ✅    |
| Input pad gain (SPEC) [matched, 3.0 V] | ngspice              | Gain_s2d             |            1.99 |        2.0 |            2 |    2.00001 |         2.01 |    2.00001 |   Pass ✅    |
| Input pad bandwidth (SPEC) [matched, 3.0 V] | ngspice              | f3dB_s2d             |           1 MHz |  4.243 MHz |          any |  4.243 MHz |          any |  4.243 MHz |   Pass ✅    |
| Input pad usable swing in the 0-1 V window [matched, 3.0 V] | ngspice              | Swing_s2d            |             any |    0.396 V |          any |    1.000 V |          any |    1.000 V |   Pass ✅    |
| Input pad phase margin, equivalent (SPEC) [matched, 3.0 V] | ngspice              | PM_s2d               |            60 ° |   65.509 ° |          any |   65.509 ° |          any |   65.509 ° |   Pass ✅    |
| Input pad ring current [matched, 3.0 V] | ngspice              | Iq_s2d               |             any |  62.085 uA |          any |  80.004 uA |          any | 107.203 uA |   Pass ✅    |
| Output pad gain (SPEC) [matched, 3.0 V] | ngspice              | Gain_d2s             |            0.49 |   0.499999 |          0.5 |   0.500001 |         0.51 |   0.500001 |   Pass ✅    |
| Output pad phase margin, equivalent (SPEC) [matched, 3.0 V] | ngspice              | PM_d2s               |            60 ° |   65.488 ° |          any |   65.488 ° |          any |   65.488 ° |   Pass ✅    |
| Output-stage quiescent current (SPEC) [matched, 3.0 V] | ngspice              | IqP                  |          150 uA | 155.212 uA |          any | 200.009 uA |       300 uA | 268.005 uA |   Pass ✅    |
| Output pad ring current [matched, 3.0 V] | ngspice              | Iq_d2s               |             any | 217.298 uA |          any | 280.013 uA |          any | 375.208 uA |   Pass ✅    |
| Round-trip gain (SPEC) [matched, 3.0 V] | ngspice              | Gain_rt              |           0.975 |        1.0 |            1 |        1.0 |        1.025 |    1.00001 |   Pass ✅    |
| Round-trip bandwidth (SPEC) [matched, 3.0 V] | ngspice              | f3dB_rt              |        0.64 MHz |  3.403 MHz |          any |  3.403 MHz |          any |  3.403 MHz |   Pass ✅    |
| Round-trip error max, pad_in 0-1 V (SPEC) [matched, 3.0 V] | ngspice              | Err_rt               |             any |   0.076 mV |          any |   0.076 mV |       6.5 mV |  43.433 mV |   Fail ❌    |
| Input pad: supply minus its highest output in the window [matched, 3.0 V] | ngspice              | Hdrm_s2d             |             any |    1.150 V |          any |    1.170 V |          any |    1.237 V |   Pass ✅    |
| Reference current [matched, mismatch] | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| I x R_unit at the pads' corner [matched, mismatch] | ngspice              | IR                   |             any |    0.760 V |          any |    0.760 V |          any |    0.760 V |   Pass ✅    |
| Replica vcm [matched, mismatch] | ngspice              | Vcm                  |             any |    1.250 V |          any |    1.250 V |          any |    1.250 V |   Pass ✅    |
| Replica vref [matched, mismatch] | ngspice              | Vref                 |             any |    0.490 V |          any |    0.490 V |          any |    0.490 V |   Pass ✅    |
| Input pad gain (SPEC) [matched, mismatch] | ngspice              | Gain_s2d             |            1.99 |    2.00001 |            2 |    2.00001 |         2.01 |    2.00001 |   Pass ✅    |
| Input pad bandwidth (SPEC) [matched, mismatch] | ngspice              | f3dB_s2d             |           1 MHz |  4.243 MHz |          any |  4.243 MHz |          any |  4.243 MHz |   Pass ✅    |
| Input pad usable swing in the 0-1 V window [matched, mismatch] | ngspice              | Swing_s2d            |             any |    1.000 V |          any |    1.000 V |          any |    1.000 V |   Pass ✅    |
| Input pad phase margin, equivalent (SPEC) [matched, mismatch] | ngspice              | PM_s2d               |            60 ° |   65.509 ° |          any |   65.509 ° |          any |   65.509 ° |   Pass ✅    |
| Input pad ring current [matched, mismatch] | ngspice              | Iq_s2d               |             any |  80.004 uA |          any |  80.004 uA |          any |  80.004 uA |   Pass ✅    |
| Output pad gain (SPEC) [matched, mismatch] | ngspice              | Gain_d2s             |            0.49 |   0.499999 |          0.5 |   0.499999 |         0.51 |   0.499999 |   Pass ✅    |
| Output pad phase margin, equivalent (SPEC) [matched, mismatch] | ngspice              | PM_d2s               |            60 ° |   65.488 ° |          any |   65.488 ° |          any |   65.488 ° |   Pass ✅    |
| Output-stage quiescent current (SPEC) [matched, mismatch] | ngspice              | IqP                  |          150 uA | 200.009 uA |          any | 200.009 uA |       300 uA | 200.009 uA |   Pass ✅    |
| Output pad ring current [matched, mismatch] | ngspice              | Iq_d2s               |             any | 280.013 uA |          any | 280.013 uA |          any | 280.013 uA |   Pass ✅    |
| Round-trip gain (SPEC) [matched, mismatch] | ngspice              | Gain_rt              |           0.975 |        1.0 |            1 |        1.0 |        1.025 |        1.0 |   Pass ✅    |
| Round-trip bandwidth (SPEC) [matched, mismatch] | ngspice              | f3dB_rt              |        0.64 MHz |  3.403 MHz |          any |  3.403 MHz |          any |  3.403 MHz |   Pass ✅    |
| Round-trip error max, pad_in 0-1 V (SPEC) [matched, mismatch] | ngspice              | Err_rt               |             any |   0.082 mV |          any |   0.082 mV |       6.5 mV |   0.082 mV |   Pass ✅    |
| Input pad: supply minus its highest output in the window [matched, mismatch] | ngspice              | Hdrm_s2d             |             any |    1.537 V |          any |    1.537 V |          any |    1.537 V |   Pass ✅    |
| Reference current [broken: ref ss, pads ff] | ngspice              | Iref                 |             any |   3.881 uA |          any |   4.167 uA |          any |   4.466 uA |   Pass ✅    |
| I x R_unit at the pads' corner [broken: ref ss, pads ff] | ngspice              | IR                   |             any |    0.440 V |          any |    0.507 V |          any |    0.584 V |   Pass ✅    |
| Replica vcm [broken: ref ss, pads ff] | ngspice              | Vcm                  |             any |    1.244 V |          any |    1.246 V |          any |    1.247 V |   Pass ✅    |
| Replica vref [broken: ref ss, pads ff] | ngspice              | Vref                 |             any |    0.405 V |          any |    0.486 V |          any |    0.604 V |   Pass ✅    |
| Input pad gain (SPEC) [broken: ref ss, pads ff] | ngspice              | Gain_s2d             |            1.99 |        2.0 |            2 |    2.00001 |         2.01 |    2.00001 |   Pass ✅    |
| Input pad bandwidth (SPEC) [broken: ref ss, pads ff] | ngspice              | f3dB_s2d             |           1 MHz |  2.458 MHz |          any |  2.829 MHz |          any |  3.257 MHz |   Pass ✅    |
| Input pad usable swing in the 0-1 V window [broken: ref ss, pads ff] | ngspice              | Swing_s2d            |             any |    0.401 V |          any |    0.796 V |          any |    0.868 V |   Pass ✅    |
| Input pad phase margin, equivalent (SPEC) [broken: ref ss, pads ff] | ngspice              | PM_s2d               |            60 ° |   65.511 ° |          any |   65.512 ° |          any |   65.524 ° |   Pass ✅    |
| Input pad ring current [broken: ref ss, pads ff] | ngspice              | Iq_s2d               |             any |  62.099 uA |          any |  66.672 uA |          any |  71.466 uA |   Pass ✅    |
| Output pad gain (SPEC) [broken: ref ss, pads ff] | ngspice              | Gain_d2s             |            0.49 |   0.499999 |          0.5 |   0.500001 |         0.51 |   0.500001 |   Pass ✅    |
| Output pad phase margin, equivalent (SPEC) [broken: ref ss, pads ff] | ngspice              | PM_d2s               |            60 ° |   65.496 ° |          any |   65.498 ° |          any |   65.511 ° |   Pass ✅    |
| Output-stage quiescent current (SPEC) [broken: ref ss, pads ff] | ngspice              | IqP                  |          150 uA | 155.246 uA |          any | 166.679 uA |       300 uA | 178.663 uA |   Pass ✅    |
| Output pad ring current [broken: ref ss, pads ff] | ngspice              | Iq_d2s               |             any | 217.345 uA |          any | 233.351 uA |          any | 250.129 uA |   Pass ✅    |
| Round-trip gain (SPEC) [broken: ref ss, pads ff] | ngspice              | Gain_rt              |           0.975 |        1.0 |            1 |        1.0 |        1.025 |    1.00001 |   Pass ✅    |
| Round-trip bandwidth (SPEC) [broken: ref ss, pads ff] | ngspice              | f3dB_rt              |        0.64 MHz |  1.971 MHz |          any |  2.269 MHz |          any |  2.612 MHz |   Pass ✅    |
| Round-trip error max, pad_in 0-1 V (SPEC) [broken: ref ss, pads ff] | ngspice              | Err_rt               |             any |  83.723 mV |          any | 164.044 mV |       6.5 mV | 253.356 mV |   Fail ❌    |
| Input pad: supply minus its highest output in the window [broken: ref ss, pads ff] | ngspice              | Hdrm_s2d             |             any |    1.289 V |          any |    2.596 V |          any |    3.902 V |   Pass ✅    |
| Reference current [broken: ref ff, pads ss] | ngspice              | Iref                 |             any |   5.822 uA |          any |   6.250 uA |          any |   6.700 uA |   Pass ✅    |
| I x R_unit at the pads' corner [broken: ref ff, pads ss] | ngspice              | IR                   |             any |    0.991 V |          any |    1.140 V |          any |    1.313 V |   Pass ✅    |
| Replica vcm [broken: ref ff, pads ss] | ngspice              | Vcm                  |             any |    1.254 V |          any |    1.256 V |          any |    1.258 V |   Pass ✅    |
| Replica vref [broken: ref ff, pads ss] | ngspice              | Vref                 |             any |    0.413 V |          any |    0.496 V |          any |    0.618 V |   Pass ✅    |
| Input pad gain (SPEC) [broken: ref ff, pads ss] | ngspice              | Gain_s2d             |            1.99 |        2.0 |            2 |   2.000005 |         2.01 |    2.00001 |   Pass ✅    |
| Input pad bandwidth (SPEC) [broken: ref ff, pads ss] | ngspice              | f3dB_s2d             |           1 MHz |  5.529 MHz |          any |  6.364 MHz |          any |  7.325 MHz |   Pass ✅    |
| Input pad usable swing in the 0-1 V window [broken: ref ff, pads ss] | ngspice              | Swing_s2d            |             any |    0.933 V |          any |    1.000 V |          any |    1.000 V |   Pass ✅    |
| Input pad phase margin, equivalent (SPEC) [broken: ref ff, pads ss] | ngspice              | PM_s2d               |            60 ° |   65.505 ° |          any |   65.507 ° |          any |   65.518 ° |   Pass ✅    |
| Input pad ring current [broken: ref ff, pads ss] | ngspice              | Iq_s2d               |             any |  93.148 uA |          any | 100.008 uA |          any | 107.197 uA |   Pass ✅    |
| Output pad gain (SPEC) [broken: ref ff, pads ss] | ngspice              | Gain_d2s             |            0.49 |   0.499999 |          0.5 |   0.499999 |         0.51 |   0.500001 |   Pass ✅    |
| Output pad phase margin, equivalent (SPEC) [broken: ref ff, pads ss] | ngspice              | PM_d2s               |            60 ° |   65.472 ° |          any |   65.473 ° |          any |   65.492 ° |   Pass ✅    |
| Output-stage quiescent current (SPEC) [broken: ref ff, pads ss] | ngspice              | IqP                  |          150 uA | 232.868 uA |          any | 250.018 uA |       300 uA | 267.992 uA |   Pass ✅    |
| Output pad ring current [broken: ref ff, pads ss] | ngspice              | Iq_d2s               |             any | 326.016 uA |          any | 350.026 uA |          any | 375.189 uA |   Pass ✅    |
| Round-trip gain (SPEC) [broken: ref ff, pads ss] | ngspice              | Gain_rt              |           0.975 |        1.0 |            1 |        1.0 |        1.025 |    1.00001 |   Pass ✅    |
| Round-trip bandwidth (SPEC) [broken: ref ff, pads ss] | ngspice              | f3dB_rt              |        0.64 MHz |  4.435 MHz |          any |  5.104 MHz |          any |  5.875 MHz |   Pass ✅    |
| Round-trip error max, pad_in 0-1 V (SPEC) [broken: ref ff, pads ss] | ngspice              | Err_rt               |             any |   0.076 mV |          any |   0.127 mV |       6.5 mV |  34.467 mV |   Fail ❌    |
| Input pad: supply minus its highest output in the window [broken: ref ff, pads ss] | ngspice              | Hdrm_s2d             |             any |    1.170 V |          any |    2.428 V |          any |    3.734 V |   Pass ✅    |
| Reference current [broken: ref temp != pad temp, typical] | ngspice              | Iref                 |             any |   4.657 uA |          any |   5.009 uA |          any |   5.360 uA |   Pass ✅    |
| I x R_unit at the pads' corner [broken: ref temp != pad temp, typical] | ngspice              | IR                   |             any |    0.661 V |          any |    0.760 V |          any |    0.875 V |   Pass ✅    |
| Replica vcm [broken: ref temp != pad temp, typical] | ngspice              | Vcm                  |             any |    1.248 V |          any |    1.250 V |          any |    1.252 V |   Pass ✅    |
| Replica vref [broken: ref temp != pad temp, typical] | ngspice              | Vref                 |             any |    0.408 V |          any |    0.508 V |          any |    0.610 V |   Pass ✅    |
| Input pad gain (SPEC) [broken: ref temp != pad temp, typical] | ngspice              | Gain_s2d             |            1.99 |        2.0 |            2 |   2.000005 |         2.01 |    2.00001 |   Pass ✅    |
| Input pad bandwidth (SPEC) [broken: ref temp != pad temp, typical] | ngspice              | f3dB_s2d             |           1 MHz |  3.686 MHz |          any |  4.243 MHz |          any |  4.884 MHz |   Pass ✅    |
| Input pad usable swing in the 0-1 V window [broken: ref temp != pad temp, typical] | ngspice              | Swing_s2d            |             any |    0.916 V |          any |    0.995 V |          any |    1.000 V |   Pass ✅    |
| Input pad phase margin, equivalent (SPEC) [broken: ref temp != pad temp, typical] | ngspice              | PM_s2d               |            60 ° |   65.509 ° |          any |   65.513 ° |          any |   65.524 ° |   Pass ✅    |
| Input pad ring current [broken: ref temp != pad temp, typical] | ngspice              | Iq_s2d               |             any |  74.518 uA |          any |  80.138 uA |          any |  85.758 uA |   Pass ✅    |
| Output pad gain (SPEC) [broken: ref temp != pad temp, typical] | ngspice              | Gain_d2s             |            0.49 |   0.499999 |          0.5 |   0.499999 |         0.51 |   0.500001 |   Pass ✅    |
| Output pad phase margin, equivalent (SPEC) [broken: ref temp != pad temp, typical] | ngspice              | PM_d2s               |            60 ° |   65.487 ° |          any |   65.489 ° |          any |   65.505 ° |   Pass ✅    |
| Output-stage quiescent current (SPEC) [broken: ref temp != pad temp, typical] | ngspice              | IqP                  |          150 uA | 186.295 uA |          any | 200.344 uA |       300 uA | 214.394 uA |   Pass ✅    |
| Output pad ring current [broken: ref temp != pad temp, typical] | ngspice              | Iq_d2s               |             any | 260.813 uA |          any | 280.483 uA |          any | 300.153 uA |   Pass ✅    |
| Round-trip gain (SPEC) [broken: ref temp != pad temp, typical] | ngspice              | Gain_rt              |           0.975 |        1.0 |            1 |        1.0 |        1.025 |    1.00001 |   Pass ✅    |
| Round-trip bandwidth (SPEC) [broken: ref temp != pad temp, typical] | ngspice              | f3dB_rt              |        0.64 MHz |  2.957 MHz |          any |  3.403 MHz |          any |  3.917 MHz |   Pass ✅    |
| Round-trip error max, pad_in 0-1 V (SPEC) [broken: ref temp != pad temp, typical] | ngspice              | Err_rt               |             any |   0.076 mV |          any |   5.605 mV |       6.5 mV |  84.339 mV |   Fail ❌    |
| Input pad: supply minus its highest output in the window [broken: ref temp != pad temp, typical] | ngspice              | Hdrm_s2d             |             any |    1.157 V |          any |    2.435 V |          any |    3.725 V |   Pass ✅    |
| Reference current [broken: replica supply != ring] | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| I x R_unit at the pads' corner [broken: replica supply != ring] | ngspice              | IR                   |             any |    0.760 V |          any |    0.760 V |          any |    0.760 V |   Pass ✅    |
| Replica vcm [broken: replica supply != ring] | ngspice              | Vcm                  |             any |    1.250 V |          any |    1.250 V |          any |    1.250 V |   Pass ✅    |
| Replica vref [broken: replica supply != ring] | ngspice              | Vref                 |             any |    0.490 V |          any |    0.490 V |          any |    0.490 V |   Pass ✅    |
| Input pad gain (SPEC) [broken: replica supply != ring] | ngspice              | Gain_s2d             |            1.99 |        2.0 |            2 |   2.000005 |         2.01 |    2.00001 |   Pass ✅    |
| Input pad bandwidth (SPEC) [broken: replica supply != ring] | ngspice              | f3dB_s2d             |           1 MHz |  4.243 MHz |          any |  4.243 MHz |          any |  4.243 MHz |   Pass ✅    |
| Input pad usable swing in the 0-1 V window [broken: replica supply != ring] | ngspice              | Swing_s2d            |             any |    1.000 V |          any |    1.000 V |          any |    1.000 V |   Pass ✅    |
| Input pad phase margin, equivalent (SPEC) [broken: replica supply != ring] | ngspice              | PM_s2d               |            60 ° |   65.509 ° |          any |   65.509 ° |          any |   65.509 ° |   Pass ✅    |
| Input pad ring current [broken: replica supply != ring] | ngspice              | Iq_s2d               |             any |  80.004 uA |          any |  80.004 uA |          any |  80.004 uA |   Pass ✅    |
| Output pad gain (SPEC) [broken: replica supply != ring] | ngspice              | Gain_d2s             |            0.49 |   0.499999 |          0.5 |   0.499999 |         0.51 |   0.499999 |   Pass ✅    |
| Output pad phase margin, equivalent (SPEC) [broken: replica supply != ring] | ngspice              | PM_d2s               |            60 ° |   65.488 ° |          any |   65.488 ° |          any |   65.488 ° |   Pass ✅    |
| Output-stage quiescent current (SPEC) [broken: replica supply != ring] | ngspice              | IqP                  |          150 uA | 200.009 uA |          any | 200.009 uA |       300 uA | 200.009 uA |   Pass ✅    |
| Output pad ring current [broken: replica supply != ring] | ngspice              | Iq_d2s               |             any | 280.013 uA |          any | 280.013 uA |          any | 280.013 uA |   Pass ✅    |
| Round-trip gain (SPEC) [broken: replica supply != ring] | ngspice              | Gain_rt              |           0.975 |        1.0 |            1 |        1.0 |        1.025 |        1.0 |   Pass ✅    |
| Round-trip bandwidth (SPEC) [broken: replica supply != ring] | ngspice              | f3dB_rt              |        0.64 MHz |  3.403 MHz |          any |  3.403 MHz |          any |  3.403 MHz |   Pass ✅    |
| Round-trip error max, pad_in 0-1 V (SPEC) [broken: replica supply != ring] | ngspice              | Err_rt               |             any |   0.076 mV |          any |   0.101 mV |       6.5 mV |   0.126 mV |   Pass ✅    |
| Input pad: supply minus its highest output in the window [broken: replica supply != ring] | ngspice              | Hdrm_s2d             |             any |    1.237 V |          any |    2.486 V |          any |    3.734 V |   Pass ✅    |

