
# CACE Summary for gf180_cm_ip__single2diff2single

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99815 |            1 |    0.99815 |        1.025 |    0.99815 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.034 mV |          any |   0.034 mV |         6 mV |   0.034 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   2.859 mV |          any |   2.859 mV |       6.5 mV |   2.859 mV |   Pass ✅    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.071 mV |          any |   0.071 mV |          any |   0.071 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 249.273 uA |          any | 249.273 uA |       535 uA | 249.273 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 184.120 uA |          any | 184.120 uA |          any | 184.120 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.255 uA |          any |   1.255 uA |          any |   1.255 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.104 V |          any |    1.104 V |          any |    1.104 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.591 V |          any |    0.591 V |          any |    0.591 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99784 |            1 |    0.99784 |        1.025 |    0.99784 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.034 mV |          any |   0.034 mV |         6 mV |   0.034 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   2.915 mV |          any |   2.915 mV |       6.5 mV |   2.915 mV |   Pass ✅    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.061 mV |          any |   0.061 mV |          any |   0.061 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 241.760 uA |          any | 241.760 uA |       535 uA | 241.760 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 181.981 uA |          any | 181.981 uA |          any | 181.981 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.255 uA |          any |   1.255 uA |          any |   1.255 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.098 V |          any |    1.098 V |          any |    1.098 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.588 V |          any |    0.588 V |          any |    0.588 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.997345 |            1 |   0.997345 |        1.025 |   0.997345 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   2.516 mV |          any |   2.516 mV |         6 mV |   2.516 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |  43.837 mV |          any |  43.837 mV |       6.5 mV |  43.837 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.531 mV |          any |   0.531 mV |          any |   0.531 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 320.333 uA |          any | 320.333 uA |       535 uA | 320.333 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 223.795 uA |          any | 223.795 uA |          any | 223.795 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.210 uA |          any |   1.210 uA |          any |   1.210 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.101 V |          any |    1.101 V |          any |    1.101 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.755 V |          any |    0.755 V |          any |    0.755 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.996492 |            1 |   0.996492 |        1.025 |   0.996492 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.030 mV |          any |   0.030 mV |         6 mV |   0.030 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   6.692 mV |          any |   6.692 mV |       6.5 mV |   6.692 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.615 mV |          any |   0.615 mV |          any |   0.615 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 237.219 uA |          any | 237.219 uA |       535 uA | 237.219 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 178.538 uA |          any | 178.538 uA |          any | 178.538 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   2.030 uA |          any |   2.030 uA |          any |   2.030 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.094 V |          any |    1.094 V |          any |    1.094 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.469 V |          any |    0.469 V |          any |    0.469 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.998556 |            1 |   0.998556 |        1.025 |   0.998556 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.058 mV |          any |   0.058 mV |         6 mV |   0.058 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |  43.627 mV |          any |  43.627 mV |       6.5 mV |  43.627 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.711 mV |          any |   0.711 mV |          any |   0.711 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 248.566 uA |          any | 248.566 uA |       535 uA | 248.566 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 184.598 uA |          any | 184.598 uA |          any | 184.598 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   0.715 uA |          any |   0.715 uA |          any |   0.715 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.093 V |          any |    1.093 V |          any |    1.093 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.779 V |          any |    0.779 V |          any |    0.779 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99754 |            1 |    0.99754 |        1.025 |    0.99754 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   2.171 mV |          any |   2.171 mV |         6 mV |   2.171 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |  40.442 mV |          any |  40.442 mV |       6.5 mV |  40.442 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.471 mV |          any |   0.471 mV |          any |   0.471 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 320.369 uA |          any | 320.369 uA |       535 uA | 320.369 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 226.596 uA |          any | 226.596 uA |          any | 226.596 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.210 uA |          any |   1.210 uA |          any |   1.210 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.106 V |          any |    1.106 V |          any |    1.106 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.755 V |          any |    0.755 V |          any |    0.755 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.998475 |            1 |   0.998475 |        1.025 |   0.998475 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.016 mV |          any |   0.016 mV |         6 mV |   0.016 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   0.593 mV |          any |   0.593 mV |       6.5 mV |   0.593 mV |   Pass ✅    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.106 mV |          any |   0.106 mV |          any |   0.106 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 199.010 uA |          any | 199.010 uA |       535 uA | 199.010 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 159.024 uA |          any | 159.024 uA |          any | 159.024 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.319 uA |          any |   1.319 uA |          any |   1.319 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.100 V |          any |    1.100 V |          any |    1.100 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.482 V |          any |    0.482 V |          any |    0.482 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 | 9990000000.0 |            1 | 9990000000.0 |        1.025 | 9990000000.0 |   Fail ❌    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV | 9990000000000.000 mV |          any | 9990000000000.000 mV |         6 mV | 9990000000000.000 mV |   Fail ❌    |
| Round-trip error max over the window | ngspice              | Err_max              |             any | 9990000000000.000 mV |          any | 9990000000000.000 mV |       6.5 mV | 9990000000000.000 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any | 9990000000000.000 mV |          any | 9990000000000.000 mV |          any | 9990000000000.000 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 9990000000000000.000 uA |          any | 9990000000000000.000 uA |       535 uA | 9990000000000000.000 uA |   Fail ❌    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any | 9990000000000000.000 uA |          any | 9990000000000000.000 uA |          any | 9990000000000000.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 9990000000000000.000 uA |          any | 9990000000000000.000 uA |          any | 9990000000000000.000 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any | 9990000000000000.000 uA |          any | 9990000000000000.000 uA |          any | 9990000000000000.000 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any | 9990000000.000 V |          any | 9990000000.000 V |          any | 9990000000.000 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any | 9990000000.000 V |          any | 9990000000.000 V |          any | 9990000000.000 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        0.0 |          any |        0.0 |          any |        0.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.997772 |            1 |   0.997772 |        1.025 |   0.997772 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.031 mV |          any |   0.031 mV |         6 mV |   0.031 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   1.162 mV |          any |   1.162 mV |       6.5 mV |   1.162 mV |   Pass ✅    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.019 mV |          any |   0.019 mV |          any |   0.019 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 206.094 uA |          any | 206.094 uA |       535 uA | 206.094 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 159.158 uA |          any | 159.158 uA |          any | 159.158 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.421 uA |          any |   1.421 uA |          any |   1.421 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.097 V |          any |    1.097 V |          any |    1.097 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.479 V |          any |    0.479 V |          any |    0.479 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99822 |            1 |    0.99822 |        1.025 |    0.99822 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.033 mV |          any |   0.033 mV |         6 mV |   0.033 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any | 1089.390 mV |          any | 1089.390 mV |       6.5 mV | 1089.390 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.111 mV |          any |   0.111 mV |          any |   0.111 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 226.904 uA |          any | 226.904 uA |       535 uA | 226.904 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 175.244 uA |          any | 175.244 uA |          any | 175.244 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.055 uA |          any |   1.055 uA |          any |   1.055 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.102 V |          any |    1.102 V |          any |    1.102 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.596 V |          any |    0.596 V |          any |    0.596 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |       -2.0 |          any |       -2.0 |          any |       -2.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99839 |            1 |    0.99839 |        1.025 |    0.99839 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.037 mV |          any |   0.037 mV |         6 mV |   0.037 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  46.150 mV |          any |  46.150 mV |       6.5 mV |  46.150 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.106 mV |          any |   0.106 mV |          any |   0.106 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 277.742 uA |          any | 277.742 uA |       811 uA | 277.742 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 196.928 uA |          any | 196.928 uA |          any | 196.928 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.255 uA |          any |   1.255 uA |          any |   1.255 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.130 V |          any |    1.130 V |          any |    1.130 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.607 V |          any |    0.607 V |          any |    0.607 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99839 |            1 |    0.99839 |        1.025 |    0.99839 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.028 mV |          any |   0.028 mV |         6 mV |   0.028 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any | 188.928 mV |          any | 188.928 mV |       6.5 mV | 188.928 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.117 mV |          any |   0.117 mV |          any |   0.117 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 245.931 uA |          any | 245.931 uA |       811 uA | 245.931 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 179.620 uA |          any | 179.620 uA |          any | 179.620 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.421 uA |          any |   1.421 uA |          any |   1.421 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.132 V |          any |    1.132 V |          any |    1.132 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.497 V |          any |    0.497 V |          any |    0.497 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99742 |            1 |    0.99742 |        1.025 |    0.99742 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   3.212 mV |          any |   3.212 mV |         6 mV |   3.212 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  47.207 mV |          any |  47.207 mV |       6.5 mV |  47.207 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.446 mV |          any |   0.446 mV |          any |   0.446 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 358.775 uA |          any | 358.775 uA |       811 uA | 358.775 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 240.661 uA |          any | 240.661 uA |          any | 240.661 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.210 uA |          any |   1.210 uA |          any |   1.210 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.137 V |          any |    1.137 V |          any |    1.137 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.783 V |          any |    0.783 V |          any |    0.783 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.997655 |            1 |   0.997655 |        1.025 |   0.997655 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   2.326 mV |          any |   2.326 mV |         6 mV |   2.326 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  40.519 mV |          any |  40.519 mV |       6.5 mV |  40.519 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.373 mV |          any |   0.373 mV |          any |   0.373 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 358.893 uA |          any | 358.893 uA |       811 uA | 358.893 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 247.891 uA |          any | 247.891 uA |          any | 247.891 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.210 uA |          any |   1.210 uA |          any |   1.210 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.149 V |          any |    1.149 V |          any |    1.149 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.783 V |          any |    0.783 V |          any |    0.783 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.998045 |            1 |   0.998045 |        1.025 |   0.998045 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.052 mV |          any |   0.052 mV |         6 mV |   0.052 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  61.743 mV |          any |  61.743 mV |       6.5 mV |  61.743 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.045 mV |          any |   0.045 mV |          any |   0.045 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 306.459 uA |          any | 306.459 uA |       811 uA | 306.459 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 214.554 uA |          any | 214.554 uA |          any | 214.554 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   2.178 uA |          any |   2.178 uA |          any |   2.178 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.140 V |          any |    1.140 V |          any |    1.140 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.494 V |          any |    0.494 V |          any |    0.494 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.998335 |            1 |   0.998335 |        1.025 |   0.998335 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.641 mV |          any |   0.641 mV |         6 mV |   0.641 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  34.066 mV |          any |  34.066 mV |       6.5 mV |  34.066 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.329 mV |          any |   0.329 mV |          any |   0.329 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 326.197 uA |          any | 326.197 uA |       811 uA | 326.197 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 233.864 uA |          any | 233.864 uA |          any | 233.864 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.106 uA |          any |   1.106 uA |          any |   1.106 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.136 V |          any |    1.136 V |          any |    1.136 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.774 V |          any |    0.774 V |          any |    0.774 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.017 dB |         0 dB |  -0.017 dB |          any |  -0.017 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.790 MHz |          any |  1.790 MHz |          any |  1.790 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.015 dB |         0 dB |  -0.015 dB |          any |  -0.015 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.807 MHz |          any |  1.807 MHz |          any |  1.807 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.018 dB |         0 dB |  -0.018 dB |          any |  -0.018 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.365 MHz |          any |  1.365 MHz |          any |  1.365 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.099 dB |         0 dB |  -0.099 dB |          any |  -0.099 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  2.378 MHz |          any |  2.378 MHz |          any |  2.378 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.016 dB |         0 dB |  -0.016 dB |          any |  -0.016 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.403 MHz |          any |  1.403 MHz |          any |  1.403 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.015 dB |         0 dB |  -0.015 dB |          any |  -0.015 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.779 MHz |          any |  1.779 MHz |          any |  1.779 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any | -289.805 dB |         0 dB | -289.805 dB |          any | -289.805 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  0.000 MHz |          any |  0.000 MHz |          any |  0.000 MHz |   Fail ❌    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any | 122.175 dB |          any | 122.175 dB |         1 dB | 122.175 dB |   Fail ❌    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |       -1.0 |          any |       -1.0 |          any |       -1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.022 dB |         0 dB |  -0.022 dB |          any |  -0.022 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.523 MHz |          any |  1.523 MHz |          any |  1.523 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |

