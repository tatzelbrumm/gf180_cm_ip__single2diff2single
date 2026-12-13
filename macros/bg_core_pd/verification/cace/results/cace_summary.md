
# CACE Summary for bg_core_pd

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| I x R_unit           | ngspice              | VIR                  |             any |    0.748 V |          any |    0.775 V |          any |    0.803 V |   Pass ✅    |
| core supply current  | ngspice              | Idut                 |             any |  11.890 uA |          any |  16.193 uA |          any |  22.370 uA |   Pass ✅    |
| vpg - vpc            | ngspice              | Vcas                 |             any |    0.377 V |          any |    0.387 V |          any |    0.398 V |   Pass ✅    |
| disabled supply current | ngspice              | Idut                 |             any |   0.019 nA |          any |   0.036 nA |        10 nA |   0.144 nA |   Pass ✅    |
| start-up             | ngspice              | T90                  |             any |  -0.509 us |          any |  -0.227 us |         2 us |   0.496 us |   Pass ✅    |
| final I x R_unit (8 us) | ngspice              | Fin                  |             any |    0.748 V |          any |    0.775 V |          any |    0.803 V |   Pass ✅    |

