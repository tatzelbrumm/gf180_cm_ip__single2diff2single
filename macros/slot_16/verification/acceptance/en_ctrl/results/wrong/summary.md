
# CACE Summary for en_ctrl

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| en_3v3 error         | ngspice              | Verr_en              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    3.300 V |   Fail ❌    |
| en_3v3_b error (cases 0-3) | ngspice              | Verr_enb             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| sel_bg error (cases 0-3) | ngspice              | Verr_sel             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| Static current, vdd_3v3 | ngspice              | I_vdd3               |             any |  10.000 nA |          any |  10.000 nA |       240 nA |  10.000 nA |   Pass ✅    |
| Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | ngspice              | I_vdd5               |             any |  10.000 nA |          any |  10.000 nA |       364 nA |  10.000 nA |   Pass ✅    |
| Current into the enable input | ngspice              | I_en                 |             any |  -0.000 nA |          any |   0.003 nA |       0.3 nA |   0.003 nA |   Pass ✅    |
| en_3v3 error         | ngspice              | Verr_en              |             any |    0.000 V |          any |    0.000 V |        0.1 V |    3.600 V |   Fail ❌    |
| en_3v3_b error (cases 0-3) | ngspice              | Verr_enb             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| sel_bg error (cases 0-3) | ngspice              | Verr_sel             |             any |    0.000 V |          any |    0.000 V |        0.1 V |    0.000 V |   Pass ✅    |
| Static current, vdd_3v3 | ngspice              | I_vdd3               |             any |  10.000 nA |          any |  10.000 nA |       240 nA |  10.000 nA |   Pass ✅    |
| Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | ngspice              | I_vdd5               |             any |  10.000 nA |          any |  10.000 nA |       364 nA |  10.000 nA |   Pass ✅    |
| Current into the enable input | ngspice              | I_en                 |             any |  -0.000 nA |          any |   0.003 nA |       0.3 nA |   0.003 nA |   Pass ✅    |
| Delay, enable rise to en_3v3 rise (50 %) | ngspice              | td_on                |             any |   6.973 ns |          any |   6.973 ns |        40 ns |   6.973 ns |   Pass ✅    |
| Delay, enable fall to en_3v3 fall (50 %) | ngspice              | td_off               |             any |   6.969 ns |          any |   6.969 ns |       410 ns |   6.969 ns |   Pass ✅    |
| en_3v3 3 us after vdd_5v0 went off (enable held high) | ngspice              | Ven_end              |             any |    3.300 V |          any |    3.300 V |        0.1 V |    3.300 V |   Fail ❌    |

