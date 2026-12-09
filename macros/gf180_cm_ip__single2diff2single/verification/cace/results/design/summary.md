
# CACE Summary for gf180_cm_ip__single2diff2single

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.996492 |            1 | 0.9980450000000001 |        1.025 | 9990000000.0 |   Fail ❌    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.016 mV |          any |   0.043 mV |         6 mV | 9990000000000.000 mV |   Fail ❌    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |   0.593 mV |          any |   3.316 mV |       6.5 mV | 9990000000000.000 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.019 mV |          any |   0.217 mV |          any | 9990000000000.000 mV |   Pass ✅    |
| Ring current vdd5v0, both pads | ngspice              | Iring                |             any | 139.706 uA |          any | 256.205 uA |       535 uA | 9990000000000000.000 uA |   Fail ❌    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any | 9990000000000000.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any |   6.995 uA |          any | 189.263 uA |          any | 9990000000000000.000 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   0.715 uA |          any |   1.255 uA |          any | 9990000000000000.000 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    0.109 V |          any |    1.101 V |          any | 9990000000.000 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.025 V |          any |    0.596 V |          any | 9990000000.000 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |       -2.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |    0.99742 |            1 |   0.998275 |        1.025 |    0.99881 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.017 mV |          any |   0.044 mV |         6 mV |   3.212 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  34.066 mV |          any |  47.093 mV |       6.5 mV | 188.928 mV |   Fail ❌    |
| Round-trip INL over u = +-0.35 V (no SPEC limit) | ngspice              | INL                  |             any |   0.031 mV |          any |   0.100 mV |          any |   0.576 mV |   Pass ✅    |
| Ring current vdd5v0, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 227.014 uA |          any | 282.370 uA |       811 uA | 358.893 uA |   Pass ✅    |
| Pads' 3.3 V current vddd (no SPEC limit) | ngspice              | Ivddd                |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Slot 5 V current vdd_5v0 (no SPEC limit) | ngspice              | Islot5               |             any | 166.955 uA |          any | 203.452 uA |          any | 247.891 uA |   Pass ✅    |
| Slot 3.3 V current vdd_3v3 (no SPEC limit) | ngspice              | Islot3               |             any |   0.715 uA |          any |   1.255 uA |          any |   2.178 uA |   Pass ✅    |
| vcm made by the slot (no limit here) | ngspice              | Vcm                  |             any |    1.120 V |          any |    1.134 V |          any |    1.149 V |   Pass ✅    |
| vref made by the slot (no limit here) | ngspice              | Vref                 |             any |    0.486 V |          any |    0.611 V |          any |    0.806 V |   Pass ✅    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |        1.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |
| Round-trip gain at 1 kHz (no limit) | ngspice              | Acl_dB               |             any | -289.805 dB |         0 dB |  -0.018 dB |          any | 9990000000.000 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  0.000 MHz |          any |  1.778 MHz |          any |  2.378 MHz |   Fail ❌    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB | 9990000000.000 dB |   Fail ❌    |
| Operating point (1 working, -1 zero-current state, -2 working op but the analysis left it, 0 none; no limit) | ngspice              | OPok                 |             any |       -2.0 |          any |        1.0 |          any |        1.0 |   Pass ✅    |

