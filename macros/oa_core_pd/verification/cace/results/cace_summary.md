
# CACE Summary for oa_core_pd

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| unit current         | ngspice              | Iunit                |             any |   0.204 uA |          any |   0.250 uA |          any |   0.302 uA |   Pass ✅    |
| core supply current  | ngspice              | Idut                 |             any |   2.423 uA |          any |   3.189 uA |          any |   3.993 uA |   Pass ✅    |
| vpg                  | ngspice              | Vpg                  |             any |    1.793 V |          any |    3.143 V |          any |    4.692 V |   Pass ✅    |
| vpc                  | ngspice              | Vpc                  |             any |    0.192 V |          any |    1.800 V |          any |    3.607 V |   Pass ✅    |
| disabled supply current | ngspice              | Idut                 |             any |   0.015 nA |          any |   0.029 nA |        10 nA |   0.077 nA |   Pass ✅    |
| disabled vdd - vpg   | ngspice              | Vgap                 |             any |   0.000 mV |          any |   0.000 mV |        50 mV |   0.001 mV |   Pass ✅    |
| start-up             | ngspice              | T90                  |             any |  -0.448 us |          any |  -0.196 us |         2 us |   0.171 us |   Pass ✅    |
| final unit current (8 us) | ngspice              | Fin                  |             any |   0.200 uA |          any |   0.250 uA |          any |   0.302 uA |   Pass ✅    |

