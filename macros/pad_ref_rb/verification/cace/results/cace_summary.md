
# CACE Summary for pad_ref_rb

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| vcm                  | ngspice              | Vcm                  |          1.03 V |    1.088 V |          any |    1.097 V |       1.15 V |    1.107 V |   Pass ✅    |
| vref                 | ngspice              | Vref                 |          0.47 V |    0.443 V |          any |    0.617 V |       0.81 V |    0.945 V |   Fail ❌    |
| replica current      | ngspice              | Ib                   |             any |   8.337 uA |          any |  10.840 uA |        46 uA |  14.940 uA |   Pass ✅    |
| iref                 | ngspice              | Iref                 |             any |   3.893 uA |          any |   5.002 uA |          any |   6.905 uA |   Pass ✅    |
| start-up vcm         | ngspice              | Tcm                  |             any |   0.110 us |          any |   0.620 us |          any |   2.897 us |   Pass ✅    |
| start-up vref        | ngspice              | Tref                 |             any |   0.075 us |          any |   0.397 us |          any |   2.855 us |   Pass ✅    |
| vcm                  | ngspice              | Vcm                  |          1.03 V |    1.094 V |          any |    1.129 V |       1.25 V |    1.150 V |   Pass ✅    |
| vref                 | ngspice              | Vref                 |          0.47 V |    0.446 V |          any |    0.635 V |       0.81 V |    0.994 V |   Fail ❌    |
| replica current      | ngspice              | Ib                   |             any |   8.437 uA |          any |  11.153 uA |        46 uA |  16.203 uA |   Pass ✅    |
| iref                 | ngspice              | Iref                 |             any |   3.914 uA |          any |   5.017 uA |          any |   7.167 uA |   Pass ✅    |
| start-up vcm         | ngspice              | Tcm                  |             any |  -0.287 us |          any |   0.086 us |          any |   1.954 us |   Pass ✅    |
| start-up vref        | ngspice              | Tref                 |             any |  -0.306 us |          any |  -0.002 us |          any |   1.813 us |   Pass ✅    |
| replica current      | ngspice              | Ib                   |             any |  10.504 uA |          any |  11.027 uA |        35 uA |  11.980 uA |   Pass ✅    |
| iref                 | ngspice              | Iref                 |             any |   4.876 uA |          any |   4.996 uA |          any |   5.281 uA |   Pass ✅    |

