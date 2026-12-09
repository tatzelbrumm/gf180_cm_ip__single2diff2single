
# CACE Summary for en_ctrl

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| en_3v3 error         | ngspice              | Verr_en              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| en_3v3_b error (cases 0-3) | ngspice              | Verr_enb             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| sel_bg error (cases 0-3) | ngspice              | Verr_sel             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| Static current, vdd_3v3 | ngspice              | I_vdd3               |             any |   0.000 nA |          any |   0.325 nA |       240 nA |   3.630 nA |   Pass ✅    |
| Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | ngspice              | I_vdd5               |             any |  -0.000 nA |          any |   0.371 nA |       364 nA |   0.989 nA |   Pass ✅    |
| Current into the enable input | ngspice              | I_en                 |             any |  -0.000 nA |          any |  -0.000 nA |       0.3 nA |  -0.000 nA |   Pass ✅    |
| en_3v3 error         | ngspice              | Verr_en              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| en_3v3_b error (cases 0-3) | ngspice              | Verr_enb             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.002 V |   Pass ✅    |
| sel_bg error (cases 0-3) | ngspice              | Verr_sel             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| Static current, vdd_3v3 | ngspice              | I_vdd3               |             any |  -0.000 nA |          any |   0.337 nA |       240 nA | 1158.570 nA |   Fail ❌    |
| Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | ngspice              | I_vdd5               |             any |  -0.000 nA |          any |   0.433 nA |       364 nA | 4117200.000 nA |   Fail ❌    |
| Current into the enable input | ngspice              | I_en                 |             any |  -0.000 nA |          any |  -0.000 nA |       0.3 nA |  -0.000 nA |   Pass ✅    |
| Delay, enable rise to en_3v3 rise (50 %) | ngspice              | td_on                |             any |   0.885 ns |          any |   1.527 ns |        40 ns |   2.780 ns |   Pass ✅    |
| Delay, enable fall to en_3v3 fall (50 %) | ngspice              | td_off               |             any |   1.337 ns |          any |   2.038 ns |       410 ns |   3.291 ns |   Pass ✅    |
| en_3v3 3 us after vdd_5v0 went off (enable held high) | ngspice              | Ven_end              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |

