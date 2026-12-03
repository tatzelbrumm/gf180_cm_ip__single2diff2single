
# CACE Summary for pad_ref_rb

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Vcm, 3.3 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.120 V |          any |    1.120 V |       1.25 V |    1.120 V |   Pass ✅    |
| Vref, 3.3 V (coordinator interface value, owner may override) | ngspice              | Vref                 |             any |    0.410 V |          any |    0.490 V |          any |    0.608 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |        25 uA |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, 3.0 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.120 V |          any |    1.120 V |       1.15 V |    1.120 V |   Pass ✅    |
| Vref, 3.0 V (coordinator interface value, owner may override) | ngspice              | Vref                 |             any |    0.410 V |          any |    0.490 V |          any |    0.608 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |        25 uA |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, 5.0 / 5.5 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.120 V |          any |    1.120 V |       1.25 V |    1.120 V |   Pass ✅    |
| Vref, 5.0 / 5.5 V (coordinator interface value, owner may override) | ngspice              | Vref                 |             any |    0.410 V |          any |    0.490 V |          any |    0.608 V |   Pass ✅    |
| Supply current, without the reference (PROPOSED 25 uA x 5.0/3.3) | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |        38 uA |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at 27 C (coordinator interface value, owner may override) | ngspice              | Vcm                  |             any |    1.120 V |          any |    1.120 V |          any |    1.120 V |   Pass ✅    |
| Vref at 27 C (coordinator interface value, owner may override) | ngspice              | Vref                 |          0.13 V |    0.490 V |          any |    0.490 V |        1.2 V |    0.490 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |          any |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at 125 C (coordinator interface value, owner may override) | ngspice              | Vcm                  |             any |    1.120 V |          any |    1.120 V |          any |    1.120 V |   Pass ✅    |
| Vref at 125 C (coordinator interface value, owner may override) | ngspice              | Vref                 |          0.37 V |    0.608 V |          any |    0.608 V |       1.28 V |    0.608 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |          any |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at -40 C (coordinator interface value, owner may override) | ngspice              | Vcm                  |             any |    1.120 V |          any |    1.120 V |          any |    1.120 V |   Pass ✅    |
| Vref at -40 C (coordinator interface value, owner may override) | ngspice              | Vref                 |           0.1 V |    0.410 V |          any |    0.410 V |       1.15 V |    0.410 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |          any |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, disabled        | ngspice              | Vcm                  |             any |    0.000 V |          any |    0.000 V |      0.001 V |    0.000 V |   Pass ✅    |
| Vref, disabled       | ngspice              | Vref                 |             any |    0.000 V |          any |    0.000 V |      0.001 V |    0.000 V |   Pass ✅    |
| Supply current, disabled | ngspice              | Ib                   |             any |   0.000 uA |          any |   0.000 uA |       0.1 uA |   0.000 uA |   Pass ✅    |
| Vcm, mismatch, 3.3 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.120 V |          any |    1.120 V |       1.25 V |    1.120 V |   Pass ✅    |
| Vref, mismatch, 27 C band (coordinator interface value, owner may override) | ngspice              | Vref                 |          0.13 V |    0.490 V |          any |    0.490 V |        1.2 V |    0.490 V |   Pass ✅    |
| Vcm, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Vcm                  |             any |    1.120 V |          any |    1.120 V |          any |    1.120 V |   Pass ✅    |
| Vref, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Vref                 |             any |    0.410 V |          any |    0.490 V |          any |    0.608 V |   Pass ✅    |
| Supply current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |          any |  20.000 uA |   Pass ✅    |
| Reference current, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, slot reference, 3.0 / 3.3 V | ngspice              | Vcm                  |             any |    1.115 V |          any |    1.120 V |          any |    1.128 V |   Pass ✅    |
| Vref, slot reference, 3.0 / 3.3 V | ngspice              | Vref                 |             any |    0.405 V |          any |    0.490 V |          any |    0.618 V |   Pass ✅    |
| Supply current, slot reference, 3.0 / 3.3 V | ngspice              | Ib                   |             any |  15.521 uA |          any |  20.001 uA |          any |  26.800 uA |   Pass ✅    |
| Reference current, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Vcm, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Vcm                  |             any |    1.120 V |          any |    1.120 V |          any |    1.120 V |   Pass ✅    |
| Vref, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Vref                 |             any |    0.410 V |          any |    0.490 V |          any |    0.608 V |   Pass ✅    |
| Supply current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |          any |  20.000 uA |   Pass ✅    |
| Reference current, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, slot reference, 5.0 / 5.5 V | ngspice              | Vcm                  |             any |    1.115 V |          any |    1.120 V |          any |    1.128 V |   Pass ✅    |
| Vref, slot reference, 5.0 / 5.5 V | ngspice              | Vref                 |             any |    0.405 V |          any |    0.490 V |          any |    0.618 V |   Pass ✅    |
| Supply current, slot reference, 5.0 / 5.5 V | ngspice              | Ib                   |             any |  15.521 uA |          any |  20.001 uA |          any |  26.800 uA |   Pass ✅    |
| Reference current, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

