
# CACE Summary for roundtrip_s2d_d2s

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |          ​ |            1 |          ​ |        1.025 |          ​ |   Skip 🟧    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |          ​ |          any |          ​ |         6 mV |          ​ |   Skip 🟧    |
| Round-trip error max over the window | ngspice              | Err_max              |             any |          ​ |          any |          ​ |       6.5 mV |          ​ |   Skip 🟧    |
| Ring current, both pads | ngspice              | Iring                |             any |          ​ |          any |          ​ |       535 uA |          ​ |   Skip 🟧    |
| Round-trip gain      | ngspice              | Gain_rt              |           0.975 |          ​ |            1 |          ​ |        1.025 |          ​ |   Skip 🟧    |
| Round-trip offset at pad_in = vref | ngspice              | Offset               |           -6 mV |          ​ |          any |          ​ |         6 mV |          ​ |   Skip 🟧    |
| Round-trip error max over the window (window PROPOSED x 5.0/3.3) | ngspice              | Err_max              |             any |          ​ |          any |          ​ |       6.5 mV |          ​ |   Skip 🟧    |
| Ring current, both pads (PROPOSED x 5.0/3.3) | ngspice              | Iring                |             any |          ​ |          any |          ​ |       811 uA |          ​ |   Skip 🟧    |
| Round-trip gain at 1 kHz | ngspice              | Acl_dB               |             any |  -0.108 dB |         0 dB |  -0.019 dB |          any |  -0.012 dB |   Pass ✅    |
| Round-trip bandwidth | ngspice              | f3dB                 |        0.64 MHz |  1.384 MHz |          any |  1.855 MHz |          any |  2.531 MHz |   Pass ✅    |
| Round-trip peaking   | ngspice              | Peak_dB              |             any |   0.000 dB |          any |   0.000 dB |         1 dB |   0.000 dB |   Pass ✅    |
| Round-trip settling to 1 %, 0.5 V step | ngspice              | t_settle             |             any |          ​ |          any |          ​ |         2 us |          ​ |   Skip 🟧    |
| Round-trip overshoot | ngspice              | Overshoot            |             any |          ​ |          any |          ​ |         15 % |          ​ |   Skip 🟧    |
| Ring current, both pads off | ngspice              | Iring_pd             |             any |          ​ |          any |          ​ |      2000 nA |          ​ |   Skip 🟧    |
| Input pad leakage, off | ngspice              | Ipad_in              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Output pad leakage, off | ngspice              | Ipad_out             |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Ring current, both pads off (PROPOSED x 5.0/3.3) | ngspice              | Iring_pd             |             any |          ​ |          any |          ​ |      3030 nA |          ​ |   Skip 🟧    |
| Input pad leakage, off | ngspice              | Ipad_in              |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Output pad leakage, off | ngspice              | Ipad_out             |         -100 nA |          ​ |          any |          ​ |       100 nA |          ​ |   Skip 🟧    |
| Round-trip gain, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Gain_rt              |             any |   0.985305 |          any | 0.9976339999999999 |          any |   0.998635 |   Pass ✅    |
| Round-trip bandwidth, ideal 5 uA, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.384 MHz |          any |  1.845 MHz |          any |  2.514 MHz |   Pass ✅    |
| Usable input swing (within 2 mV of the line), ideal 5 uA, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.822 V |          any |    1.145 V |          any |    1.269 V |   Pass ✅    |
| Ring current, both pads, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Iring                |             any | 333.319 uA |          any | 395.823 uA |          any | 473.634 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Round-trip gain, slot reference, 3.0 / 3.3 V | ngspice              | Gain_rt              |             any |   0.985305 |          any | 0.9976339999999999 |          any |   0.998635 |   Pass ✅    |
| Round-trip bandwidth, slot reference, 3.0 / 3.3 V | ngspice              | f3dB                 |             any |  1.384 MHz |          any |  1.845 MHz |          any |  2.514 MHz |   Pass ✅    |
| Usable input swing (within 2 mV of the line), slot reference, 3.0 / 3.3 V | ngspice              | Swing                |             any |    0.822 V |          any |    1.145 V |          any |    1.269 V |   Pass ✅    |
| Ring current, both pads, slot reference, 3.0 / 3.3 V | ngspice              | Iring                |             any | 333.319 uA |          any | 395.823 uA |          any | 473.634 uA |   Pass ✅    |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Round-trip gain, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Gain_rt              |             any |    0.98551 |          any | 0.9980975000000001 |          any |    0.99864 |   Pass ✅    |
| Round-trip bandwidth, ideal 5 uA, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.399 MHz |          any |  1.866 MHz |          any |  2.531 MHz |   Pass ✅    |
| Usable input swing (within 2 mV of the line), ideal 5 uA, 5.0 / 5.5 V | ngspice              | Swing                |             any |    0.868 V |          any |    1.218 V |          any |    1.272 V |   Pass ✅    |
| Ring current, both pads, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Iring                |             any | 369.750 uA |          any | 435.267 uA |          any | 520.759 uA |   Pass ✅    |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |
| Round-trip gain, slot reference, 5.0 / 5.5 V | ngspice              | Gain_rt              |             any |    0.98551 |          any | 0.9980975000000001 |          any |    0.99864 |   Pass ✅    |
| Round-trip bandwidth, slot reference, 5.0 / 5.5 V | ngspice              | f3dB                 |             any |  1.399 MHz |          any |  1.866 MHz |          any |  2.531 MHz |   Pass ✅    |
| Usable input swing (within 2 mV of the line), slot reference, 5.0 / 5.5 V | ngspice              | Swing                |             any |    0.868 V |          any |    1.218 V |          any |    1.272 V |   Pass ✅    |
| Ring current, both pads, slot reference, 5.0 / 5.5 V | ngspice              | Iring                |             any | 369.750 uA |          any | 435.267 uA |          any | 520.759 uA |   Pass ✅    |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   0.000 uA |          any |   0.000 uA |          any |   0.000 uA |   Pass ✅    |

