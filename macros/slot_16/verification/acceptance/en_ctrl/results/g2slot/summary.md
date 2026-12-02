
# CACE Summary for en_ctrl

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| en_3v3 error         | ngspice              | Verr_en              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| en_3v3_b error (cases 0-3) | ngspice              | Verr_enb             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| sel_bg error (cases 0-3) | ngspice              | Verr_sel             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| Static current, vdd_3v3 | ngspice              | I_vdd3               |             any |  -0.000 nA |          any |   0.325 nA |       240 nA |   3.630 nA |   Pass ✅    |
| Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | ngspice              | I_vdd5               |             any |  -0.000 nA |          any |   0.226 nA |       364 nA | 1186.540 nA |   Fail ❌    |
| Current into the enable input | ngspice              | I_en                 |             any |  -0.000 nA |          any |  -0.000 nA |       0.3 nA |  -0.000 nA |   Pass ✅    |
| en_3v3 error         | ngspice              | Verr_en              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| en_3v3_b error (cases 0-3) | ngspice              | Verr_enb             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.002 V |   Pass ✅    |
| sel_bg error (cases 0-3) | ngspice              | Verr_sel             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| Static current, vdd_3v3 | ngspice              | I_vdd3               |             any |  -0.000 nA |          any |   0.337 nA |       240 nA | 1158.550 nA |   Fail ❌    |
| Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | ngspice              | I_vdd5               |             any |  -0.000 nA |          any |   0.296 nA |       364 nA | 2324.750 nA |   Fail ❌    |
| Current into the enable input | ngspice              | I_en                 |             any |  -0.000 nA |          any |  -0.000 nA |       0.3 nA |  -0.000 nA |   Pass ✅    |
| Delay, enable rise to en_3v3 rise (50 %) | ngspice              | td_on                |             any |   2.266 ns |          any |   3.556 ns |        40 ns |   6.000 ns |   Pass ✅    |
| Delay, enable fall to en_3v3 fall (50 %) | ngspice              | td_off               |             any |   1.345 ns |          any |   1.986 ns |       410 ns |   3.029 ns |   Pass ✅    |
| en_3v3 3 us after vdd_5v0 went off (enable held high) | ngspice              | Ven_end              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |

