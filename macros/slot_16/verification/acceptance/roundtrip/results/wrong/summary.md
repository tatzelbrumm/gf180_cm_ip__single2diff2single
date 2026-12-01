
# CACE Summary for roundtrip_s2d_d2s

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |       0.98 |            1 |       0.98 |        1.025 |       0.98 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.075 mV |          any |   0.078 mV |         6 mV |   0.081 mV |   Pass ✅    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |  10.074 mV |          any |  10.077 mV |       6.5 mV |  10.080 mV |   Fail ❌    |
| Ring current, both pads | ngspice              | Iring                |             any | 360.002 uA |          any | 360.002 uA |       535 uA | 360.002 uA |   Pass ✅    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |   0.980005 |            1 |   0.980005 |        1.025 |   0.980005 |   Pass ✅    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |   0.116 mV |          any |   0.121 mV |         6 mV |   0.126 mV |   Pass ✅    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |  15.274 mV |          any |  15.279 mV |       6.5 mV |  15.284 mV |   Fail ❌    |
| Ring current, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any | 360.002 uA |          any | 360.002 uA |       811 uA | 360.002 uA |   Pass ✅    |
| Round-trip gain at 1 kHz | ngspice              | Acl_dB               |             any |  -0.184 dB |         0 dB |  -0.184 dB |          any |  -0.184 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  3.399 MHz |          any |  3.399 MHz |          any |  3.399 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |  -0.000 dB |          any |  -0.000 dB |         1 dB |  -0.000 dB |   Pass ✅    |
| Round-trip settling to 1 %, 0.5 V step | ngspice              | t_settle             |             any |   0.333 us |          any |   0.333 us |         2 us |   0.333 us |   Pass ✅    |
| Round-trip overshoot | ngspice              | Overshoot            |             any |    6.271 % |          any |    6.271 % |         15 % |    6.271 % |   Pass ✅    |
| Ring current, both pads off | ngspice              | Iring_pd             |             any |   2.004 nA |          any |   2.014 nA |      2000 nA |   2.023 nA |   Pass ✅    |
| Input pad leakage, off | ngspice              | Ipad_in              |         -100 nA |  -0.002 nA |          any |  -0.002 nA |       100 nA |  -0.002 nA |   Pass ✅    |
| Output pad leakage, off | ngspice              | Ipad_out             |         -100 nA |  -0.001 nA |          any |  -0.001 nA |       100 nA |  -0.001 nA |   Pass ✅    |
| Ring current, both pads off (PROPOSED x 5.0/3.3) | ngspice              | Iring_pd             |             any |   2.008 nA |          any |   2.018 nA |      3030 nA |   2.027 nA |   Pass ✅    |
| Input pad leakage, off | ngspice              | Ipad_in              |         -100 nA |  -0.004 nA |          any |  -0.004 nA |       100 nA |  -0.004 nA |   Pass ✅    |
| Output pad leakage, off | ngspice              | Ipad_out             |         -100 nA |  -0.003 nA |          any |  -0.003 nA |       100 nA |  -0.003 nA |   Pass ✅    |
| Round-trip gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain_rt              |             any |    0.97902 |          any |    0.97902 |          any |    0.97902 |   Pass ✅    |
| Round-trip bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  3.399 MHz |          any |  3.399 MHz |          any |  3.399 MHz |   Pass ✅    |
| Usable input swing (within 2 mV of the line), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    1.579 V |          any |    1.579 V |          any |    1.579 V |   Pass ✅    |
| Ring current, both pads, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iring                |             any | 360.077 uA |          any | 360.080 uA |          any | 360.083 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Round-trip gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain_rt              |             any |    0.97902 |          any |    0.97902 |          any |    0.97902 |   Pass ✅    |
| Round-trip bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  2.638 MHz |          any |  3.399 MHz |          any |  4.556 MHz |   Pass ✅    |
| Usable input swing (within 2 mV of the line), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    1.579 V |          any |    1.579 V |          any |    1.579 V |   Pass ✅    |
| Ring current, both pads, slot reference, 3.0 / 3.3 V | ngspice              | Iring                |             any | 279.457 uA |          any | 360.093 uA |          any | 482.483 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Round-trip gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain_rt              |             any |   0.979025 |          any |   0.979025 |          any |   0.979025 |   Pass ✅    |
| Round-trip bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  3.399 MHz |          any |  3.399 MHz |          any |  3.399 MHz |   Pass ✅    |
| Usable input swing (within 2 mV of the line), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.839 V |          any |    1.839 V |          any |    1.839 V |   Pass ✅    |
| Ring current, both pads, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iring                |             any | 360.002 uA |          any | 360.002 uA |          any | 360.002 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Round-trip gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain_rt              |             any |   0.979025 |          any |   0.979025 |          any |   0.979025 |   Pass ✅    |
| Round-trip bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  2.638 MHz |          any |  3.399 MHz |          any |  4.556 MHz |   Pass ✅    |
| Usable input swing (within 2 mV of the line), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    1.839 V |          any |    1.839 V |          any |    1.839 V |   Pass ✅    |
| Ring current, both pads, slot reference, 5.0 / 5.5 V | ngspice              | Iring                |             any | 279.382 uA |          any | 360.016 uA |          any | 482.402 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

