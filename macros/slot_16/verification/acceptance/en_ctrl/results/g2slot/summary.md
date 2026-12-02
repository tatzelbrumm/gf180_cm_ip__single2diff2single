
# CACE Summary for en_ctrl

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| en_3v3 error         | ngspice              | Verr_en              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| en_3v3_b error (cases 0-3) | ngspice              | Verr_enb             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| sel_bg error (cases 0-3) | ngspice              | Verr_sel             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| Static current, vdd_3v3 | ngspice              | I_vdd3               |             any |  -0.000 nA |          any |   0.386 nA |       240 nA |   3.679 nA |   Pass ✅    |
| Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | ngspice              | I_vdd5               |             any |  -0.000 nA |          any |   0.586 nA |       364 nA |   1.640 nA |   Pass ✅    |
| Current into the enable input | ngspice              | I_en                 |             any |  -0.000 nA |          any |  -0.000 nA |       0.3 nA |  -0.000 nA |   Pass ✅    |
| en_3v3 error         | ngspice              | Verr_en              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| en_3v3_b error (cases 0-3) | ngspice              | Verr_enb             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.002 V |   Pass ✅    |
| sel_bg error (cases 0-3) | ngspice              | Verr_sel             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| Static current, vdd_3v3 | ngspice              | I_vdd3               |             any |  -0.000 nA |          any |   0.394 nA |       240 nA | 923.146 nA |   Fail ❌    |
| Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | ngspice              | I_vdd5               |             any |  -0.000 nA |          any |   0.568 nA |       364 nA | 65938.000 nA |   Fail ❌    |
| Current into the enable input | ngspice              | I_en                 |             any |  -0.000 nA |          any |  -0.000 nA |       0.3 nA |  -0.000 nA |   Pass ✅    |
| Delay, enable rise to en_3v3 rise (50 %) | ngspice              | td_on                |             any |   1.073 ns |          any |   1.478 ns |        40 ns |   2.372 ns |   Pass ✅    |
| Delay, enable fall to en_3v3 fall (50 %) | ngspice              | td_off               |             any |   1.252 ns |          any |   1.441 ns |       410 ns |   1.692 ns |   Pass ✅    |
| en_3v3 3 us after vdd_5v0 went off (enable held high) | ngspice              | Ven_end              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |

