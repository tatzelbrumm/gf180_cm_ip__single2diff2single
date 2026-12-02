
# CACE Summary for pad_ref_rb

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Vcm, 3.3 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.064 V |          any |    1.064 V |       1.25 V |    1.064 V |   Pass ✅    |
| Vref, 3.3 V (coordinator interface value, owner may override) | ngspice              | Vref                 |             any |    0.389 V |          any |    0.466 V |          any |    0.577 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |        25 uA |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, 3.0 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.064 V |          any |    1.064 V |       1.15 V |    1.064 V |   Pass ✅    |
| Vref, 3.0 V (coordinator interface value, owner may override) | ngspice              | Vref                 |             any |    0.389 V |          any |    0.466 V |          any |    0.577 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |        25 uA |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, 5.0 / 5.5 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.064 V |          any |    1.064 V |       1.25 V |    1.064 V |   Pass ✅    |
| Vref, 5.0 / 5.5 V (coordinator interface value, owner may override) | ngspice              | Vref                 |             any |    0.389 V |          any |    0.466 V |          any |    0.577 V |   Pass ✅    |
| Supply current, without the reference (PROPOSED 25 uA x 5.0/3.3) | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |        38 uA |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at 27 C          | ngspice              | Vcm                  |             any |    1.064 V |          any |    1.064 V |          any |    1.064 V |   Pass ✅    |
| Vref at 27 C         | ngspice              | Vref                 |          0.47 V |    0.466 V |          any |    0.466 V |       0.51 V |    0.466 V |   Fail ❌    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |          any |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at 125 C         | ngspice              | Vcm                  |             any |    1.064 V |          any |    1.064 V |          any |    1.064 V |   Pass ✅    |
| Vref at 125 C        | ngspice              | Vref                 |          0.55 V |    0.577 V |          any |    0.577 V |        0.7 V |    0.577 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |          any |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at -40 C         | ngspice              | Vcm                  |             any |    1.064 V |          any |    1.064 V |          any |    1.064 V |   Pass ✅    |
| Vref at -40 C        | ngspice              | Vref                 |          0.35 V |    0.389 V |          any |    0.389 V |        0.5 V |    0.389 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |          any |  20.000 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, disabled        | ngspice              | Vcm                  |             any |    0.000 V |          any |    0.000 V |      0.001 V |    0.000 V |   Pass ✅    |
| Vref, disabled       | ngspice              | Vref                 |             any |    0.000 V |          any |    0.000 V |      0.001 V |    0.000 V |   Pass ✅    |
| Supply current, disabled | ngspice              | Ib                   |             any |   0.000 uA |          any |   0.000 uA |       0.1 uA |   0.000 uA |   Pass ✅    |
| Vcm, mismatch, 3.3 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.064 V |          any |    1.064 V |       1.25 V |    1.064 V |   Pass ✅    |
| Vref, mismatch       | ngspice              | Vref                 |          0.47 V |    0.466 V |          any |    0.466 V |       0.52 V |    0.466 V |   Fail ❌    |
| Vcm, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Vcm                  |             any |    1.064 V |          any |    1.064 V |          any |    1.064 V |   Pass ✅    |
| Vref, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Vref                 |             any |    0.389 V |          any |    0.466 V |          any |    0.577 V |   Pass ✅    |
| Supply current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |          any |  20.000 uA |   Pass ✅    |
| Reference current, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, slot reference, 3.0 / 3.3 V | ngspice              | Vcm                  |             any |    1.059 V |          any |    1.064 V |          any |    1.071 V |   Pass ✅    |
| Vref, slot reference, 3.0 / 3.3 V | ngspice              | Vref                 |             any |    0.385 V |          any |    0.466 V |          any |    0.587 V |   Pass ✅    |
| Supply current, slot reference, 3.0 / 3.3 V | ngspice              | Ib                   |             any |  15.521 uA |          any |  20.001 uA |          any |  26.800 uA |   Pass ✅    |
| Reference current, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Vcm, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Vcm                  |             any |    1.064 V |          any |    1.064 V |          any |    1.064 V |   Pass ✅    |
| Vref, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Vref                 |             any |    0.389 V |          any |    0.466 V |          any |    0.577 V |   Pass ✅    |
| Supply current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Ib                   |             any |  20.000 uA |          any |  20.000 uA |          any |  20.000 uA |   Pass ✅    |
| Reference current, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, slot reference, 5.0 / 5.5 V | ngspice              | Vcm                  |             any |    1.059 V |          any |    1.064 V |          any |    1.071 V |   Pass ✅    |
| Vref, slot reference, 5.0 / 5.5 V | ngspice              | Vref                 |             any |    0.385 V |          any |    0.466 V |          any |    0.587 V |   Pass ✅    |
| Supply current, slot reference, 5.0 / 5.5 V | ngspice              | Ib                   |             any |  15.521 uA |          any |  20.001 uA |          any |  26.800 uA |   Pass ✅    |
| Reference current, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

