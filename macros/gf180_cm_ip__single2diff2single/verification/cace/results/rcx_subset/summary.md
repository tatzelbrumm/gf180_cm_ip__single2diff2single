
# CACE Summary for gf180_cm_ip__single2diff2single

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.998085 |            1 |   0.998085 |        1.025 |   0.998085 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.070 mV |          any |   0.070 mV |         6 mV |   0.070 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   2.014 mV |          any |   2.014 mV |       6.5 mV |   2.014 mV |   Pass ✅    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.088 mV |          any |   0.088 mV |          any |   0.088 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 251.001 uA |          any | 251.001 uA |       535 uA | 251.001 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 181.976 uA |          any | 181.976 uA |          any | 181.976 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.252 uA |          any |   1.252 uA |          any |   1.252 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.104 V |          any |    1.104 V |          any |    1.104 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.592 V |          any |    0.592 V |          any |    0.592 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.997755 |            1 |   0.997755 |        1.025 |   0.997755 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.071 mV |          any |   0.071 mV |         6 mV |   0.071 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   2.180 mV |          any |   2.180 mV |       6.5 mV |   2.180 mV |   Pass ✅    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.061 mV |          any |   0.061 mV |          any |   0.061 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 243.248 uA |          any | 243.248 uA |       535 uA | 243.248 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 179.783 uA |          any | 179.783 uA |          any | 179.783 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.252 uA |          any |   1.252 uA |          any |   1.252 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.099 V |          any |    1.099 V |          any |    1.099 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.589 V |          any |    0.589 V |          any |    0.589 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.997285 |            1 |   0.997285 |        1.025 |   0.997285 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   2.561 mV |          any |   2.561 mV |         6 mV |   2.561 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |  32.700 mV |          any |  32.700 mV |       6.5 mV |  32.700 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.274 mV |          any |   0.274 mV |          any |   0.274 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 322.108 uA |          any | 322.108 uA |       535 uA | 322.108 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 221.333 uA |          any | 221.333 uA |          any | 221.333 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.205 uA |          any |   1.205 uA |          any |   1.205 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.101 V |          any |    1.101 V |          any |    1.101 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.756 V |          any |    0.756 V |          any |    0.756 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.996335 |            1 |   0.996335 |        1.025 |   0.996335 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.107 mV |          any |   0.107 mV |         6 mV |   0.107 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   7.483 mV |          any |   7.483 mV |       6.5 mV |   7.483 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.653 mV |          any |   0.653 mV |          any |   0.653 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 239.157 uA |          any | 239.157 uA |       535 uA | 239.157 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 176.087 uA |          any | 176.087 uA |          any | 176.087 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   2.023 uA |          any |   2.023 uA |          any |   2.023 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.092 V |          any |    1.092 V |          any |    1.092 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.470 V |          any |    0.470 V |          any |    0.470 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.998584 |            1 |   0.998584 |        1.025 |   0.998584 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.081 mV |          any |   0.081 mV |         6 mV |   0.081 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |  28.771 mV |          any |  28.771 mV |       6.5 mV |  28.771 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.190 mV |          any |   0.190 mV |          any |   0.190 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 252.320 uA |          any | 252.320 uA |       535 uA | 252.320 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 182.700 uA |          any | 182.700 uA |          any | 182.700 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   0.714 uA |          any |   0.714 uA |          any |   0.714 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.094 V |          any |    1.094 V |          any |    1.094 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.781 V |          any |    0.781 V |          any |    0.781 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.997465 |            1 |   0.997465 |        1.025 |   0.997465 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   2.206 mV |          any |   2.206 mV |         6 mV |   2.206 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |  31.175 mV |          any |  31.175 mV |       6.5 mV |  31.175 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.287 mV |          any |   0.287 mV |          any |   0.287 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 321.992 uA |          any | 321.992 uA |       535 uA | 321.992 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 224.041 uA |          any | 224.041 uA |          any | 224.041 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.205 uA |          any |   1.205 uA |          any |   1.205 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.107 V |          any |    1.107 V |          any |    1.107 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.756 V |          any |    0.756 V |          any |    0.756 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99837 |            1 |    0.99837 |        1.025 |    0.99837 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.049 mV |          any |   0.049 mV |         6 mV |   0.049 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   0.907 mV |          any |   0.907 mV |       6.5 mV |   0.907 mV |   Pass ✅    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.082 mV |          any |   0.082 mV |          any |   0.082 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 200.797 uA |          any | 200.797 uA |       535 uA | 200.797 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 157.076 uA |          any | 157.076 uA |          any | 157.076 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.316 uA |          any |   1.316 uA |          any |   1.316 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.102 V |          any |    1.102 V |          any |    1.102 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.483 V |          any |    0.483 V |          any |    0.483 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.997003 |            1 |   0.997003 |        1.025 |   0.997003 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.067 mV |          any |   0.067 mV |         6 mV |   0.067 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   5.992 mV |          any |   5.992 mV |       6.5 mV |   5.992 mV |   Pass ✅    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.556 mV |          any |   0.556 mV |          any |   0.556 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 191.645 uA |          any | 191.645 uA |       535 uA | 191.645 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 148.731 uA |          any | 148.731 uA |          any | 148.731 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.316 uA |          any |   1.316 uA |          any |   1.316 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.089 V |          any |    1.089 V |          any |    1.089 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.478 V |          any |    0.478 V |          any |    0.478 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99766 |            1 |    0.99766 |        1.025 |    0.99766 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.069 mV |          any |   0.069 mV |         6 mV |   0.069 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   1.358 mV |          any |   1.358 mV |       6.5 mV |   1.358 mV |   Pass ✅    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.051 mV |          any |   0.051 mV |          any |   0.051 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 206.166 uA |          any | 206.166 uA |       535 uA | 206.166 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 157.277 uA |          any | 157.277 uA |          any | 157.277 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.417 uA |          any |   1.417 uA |          any |   1.417 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.097 V |          any |    1.097 V |          any |    1.097 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.480 V |          any |    0.480 V |          any |    0.480 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99812 |            1 |    0.99812 |        1.025 |    0.99812 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.056 mV |          any |   0.056 mV |         6 mV |   0.056 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   2.458 mV |          any |   2.458 mV |       6.5 mV |   2.458 mV |   Pass ✅    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.102 mV |          any |   0.102 mV |          any |   0.102 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 227.270 uA |          any | 227.270 uA |       535 uA | 227.270 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 173.228 uA |          any | 173.228 uA |          any | 173.228 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.053 uA |          any |   1.053 uA |          any |   1.053 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.104 V |          any |    1.104 V |          any |    1.104 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.597 V |          any |    0.597 V |          any |    0.597 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99836 |            1 |    0.99836 |        1.025 |    0.99836 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.073 mV |          any |   0.073 mV |         6 mV |   0.073 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  28.604 mV |          any |  28.604 mV |       6.5 mV |  28.604 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.118 mV |          any |   0.118 mV |          any |   0.118 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 280.897 uA |          any | 280.897 uA |       811 uA | 280.897 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 195.168 uA |          any | 195.168 uA |          any | 195.168 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.252 uA |          any |   1.252 uA |          any |   1.252 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.131 V |          any |    1.131 V |          any |    1.131 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.609 V |          any |    0.609 V |          any |    0.609 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.998305 |            1 |   0.998305 |        1.025 |   0.998305 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.059 mV |          any |   0.059 mV |         6 mV |   0.059 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any | 244.184 mV |          any | 244.184 mV |       6.5 mV | 244.184 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.134 mV |          any |   0.134 mV |          any |   0.134 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 247.318 uA |          any | 247.318 uA |       811 uA | 247.318 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 178.062 uA |          any | 178.062 uA |          any | 178.062 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.416 uA |          any |   1.416 uA |          any |   1.416 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.133 V |          any |    1.133 V |          any |    1.133 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.499 V |          any |    0.499 V |          any |    0.499 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.997485 |            1 |   0.997485 |        1.025 |   0.997485 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   3.318 mV |          any |   3.318 mV |         6 mV |   3.318 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  36.497 mV |          any |  36.497 mV |       6.5 mV |  36.497 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.228 mV |          any |   0.228 mV |          any |   0.228 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 362.569 uA |          any | 362.569 uA |       811 uA | 362.569 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 238.623 uA |          any | 238.623 uA |          any | 238.623 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.205 uA |          any |   1.205 uA |          any |   1.205 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.137 V |          any |    1.137 V |          any |    1.137 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.786 V |          any |    0.786 V |          any |    0.786 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.997635 |            1 |   0.997635 |        1.025 |   0.997635 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   2.393 mV |          any |   2.393 mV |         6 mV |   2.393 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  33.561 mV |          any |  33.561 mV |       6.5 mV |  33.561 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.275 mV |          any |   0.275 mV |          any |   0.275 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 362.229 uA |          any | 362.229 uA |       811 uA | 362.229 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 245.610 uA |          any | 245.610 uA |          any | 245.610 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.205 uA |          any |   1.205 uA |          any |   1.205 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.151 V |          any |    1.151 V |          any |    1.151 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.785 V |          any |    0.785 V |          any |    0.785 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |     0.9982 |            1 |     0.9982 |        1.025 |     0.9982 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.120 mV |          any |   0.120 mV |         6 mV |   0.120 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  55.737 mV |          any |  55.737 mV |       6.5 mV |  55.737 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.053 mV |          any |   0.053 mV |          any |   0.053 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 308.670 uA |          any | 308.670 uA |       811 uA | 308.670 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 212.558 uA |          any | 212.558 uA |          any | 212.558 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   2.170 uA |          any |   2.170 uA |          any |   2.170 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.140 V |          any |    1.140 V |          any |    1.140 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.496 V |          any |    0.496 V |          any |    0.496 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.998325 |            1 |   0.998325 |        1.025 |   0.998325 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.585 mV |          any |   0.585 mV |         6 mV |   0.585 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  22.026 mV |          any |  22.026 mV |       6.5 mV |  22.026 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.170 mV |          any |   0.170 mV |          any |   0.170 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 331.440 uA |          any | 331.440 uA |       811 uA | 331.440 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 231.512 uA |          any | 231.512 uA |          any | 231.512 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   1.102 uA |          any |   1.102 uA |          any |   1.102 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.138 V |          any |    1.138 V |          any |    1.138 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.775 V |          any |    0.775 V |          any |    0.775 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.017 dB |         0 dB |  -0.017 dB |          any |  -0.017 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.500 MHz |          any |  1.500 MHz |          any |  1.500 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.015 dB |         0 dB |  -0.015 dB |          any |  -0.015 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.517 MHz |          any |  1.517 MHz |          any |  1.517 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.019 dB |         0 dB |  -0.019 dB |          any |  -0.019 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.139 MHz |          any |  1.139 MHz |          any |  1.139 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.104 dB |         0 dB |  -0.104 dB |          any |  -0.104 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  2.018 MHz |          any |  2.018 MHz |          any |  2.018 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.016 dB |         0 dB |  -0.016 dB |          any |  -0.016 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.175 MHz |          any |  1.175 MHz |          any |  1.175 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.015 dB |         0 dB |  -0.015 dB |          any |  -0.015 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.500 MHz |          any |  1.500 MHz |          any |  1.500 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.016 dB |         0 dB |  -0.016 dB |          any |  -0.016 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.817 MHz |          any |  1.817 MHz |          any |  1.817 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any |  -0.022 dB |         0 dB |  -0.022 dB |          any |  -0.022 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.273 MHz |          any |  1.273 MHz |          any |  1.273 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |

