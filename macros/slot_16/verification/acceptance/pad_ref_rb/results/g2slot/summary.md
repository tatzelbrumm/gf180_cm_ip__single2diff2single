
# CACE Summary for pad_ref_rb

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Vcm, 3.3 V           | ngspice              | Vcm                  |         1.031 V |    1.125 V |          any |    1.133 V |       1.53 V |    1.145 V |   Pass ✅    |
| Vref, 3.3 V          | ngspice              | Vref                 |             any |    0.479 V |          any |    0.604 V |          any |    0.782 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  22.869 uA |          any |  26.600 uA |        25 uA |  32.212 uA |   Fail ❌    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, 3.0 V           | ngspice              | Vcm                  |         1.031 V |    1.119 V |          any |    1.127 V |      1.262 V |    1.139 V |   Pass ✅    |
| Vref, 3.0 V          | ngspice              | Vref                 |             any |    0.476 V |          any |    0.601 V |          any |    0.779 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  22.665 uA |          any |  26.400 uA |        25 uA |  32.002 uA |   Fail ❌    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, 5.0 / 5.5 V (IHP band, not scaled) | ngspice              | Vcm                  |         1.031 V |    1.152 V |          any |    1.166 V |       1.53 V |    1.182 V |   Pass ✅    |
| Vref, 5.0 / 5.5 V (IHP band, not scaled) | ngspice              | Vref                 |             any |    0.493 V |          any |    0.622 V |          any |    0.806 V |   Pass ✅    |
| Supply current, without the reference (PROPOSED 25 uA x 5.0/3.3) | ngspice              | Ib                   |             any |  24.095 uA |          any |  28.199 uA |        38 uA |  34.045 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at 27 C          | ngspice              | Vcm                  |             any |    1.122 V |          any |    1.149 V |          any |    1.179 V |   Pass ✅    |
| Vref at 27 C         | ngspice              | Vref                 |          0.47 V |    0.570 V |          any |    0.611 V |       0.51 V |    0.657 V |   Fail ❌    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  23.531 uA |          any |  27.177 uA |          any |  32.871 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at 125 C         | ngspice              | Vcm                  |             any |    1.121 V |          any |    1.149 V |          any |    1.182 V |   Pass ✅    |
| Vref at 125 C        | ngspice              | Vref                 |          0.55 V |    0.698 V |          any |    0.749 V |        0.7 V |    0.806 V |   Fail ❌    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  24.420 uA |          any |  28.175 uA |          any |  34.045 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at -40 C         | ngspice              | Vcm                  |             any |    1.119 V |          any |    1.144 V |          any |    1.173 V |   Pass ✅    |
| Vref at -40 C        | ngspice              | Vref                 |          0.35 V |    0.476 V |          any |    0.511 V |        0.5 V |    0.549 V |   Fail ❌    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  22.665 uA |          any |  26.239 uA |          any |  31.833 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, disabled        | ngspice              | Vcm                  |             any |    0.000 V |          any |    0.000 V |      0.001 V |    0.000 V |   Pass ✅    |
| Vref, disabled       | ngspice              | Vref                 |             any |    0.000 V |          any |    0.000 V |      0.001 V |    0.000 V |   Pass ✅    |
| Supply current, disabled | ngspice              | Ib                   |             any |   0.001 uA |          any |   0.002 uA |       0.1 uA |   0.010 uA |   Pass ✅    |
| Vcm, mismatch        | ngspice              | Vcm                  |           1.2 V |    1.082 V |          any |    1.134 V |       1.32 V |    1.164 V |   Fail ❌    |
| Vref, mismatch       | ngspice              | Vref                 |          0.47 V |    0.589 V |          any |    0.603 V |       0.52 V |    0.612 V |   Fail ❌    |
| Vcm, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Vcm                  |             any |    1.119 V |          any |    1.130 V |          any |    1.145 V |   Pass ✅    |
| Vref, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Vref                 |             any |    0.476 V |          any |    0.602 V |          any |    0.782 V |   Pass ✅    |
| Supply current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Ib                   |             any |  22.665 uA |          any |  26.506 uA |          any |  32.212 uA |   Pass ✅    |
| Reference current, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, slot reference, 3.0 / 3.3 V | ngspice              | Vcm                  |             any |    1.118 V |          any |    1.130 V |          any |    1.145 V |   Pass ✅    |
| Vref, slot reference, 3.0 / 3.3 V | ngspice              | Vref                 |             any |    0.424 V |          any |    0.602 V |          any |    0.905 V |   Pass ✅    |
| Supply current, slot reference, 3.0 / 3.3 V | ngspice              | Ib                   |             any |  20.308 uA |          any |  26.507 uA |          any |  35.934 uA |   Pass ✅    |
| Reference current, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Vcm, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Vcm                  |             any |    1.152 V |          any |    1.166 V |          any |    1.182 V |   Pass ✅    |
| Vref, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Vref                 |             any |    0.493 V |          any |    0.622 V |          any |    0.806 V |   Pass ✅    |
| Supply current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Ib                   |             any |  24.095 uA |          any |  28.199 uA |          any |  34.045 uA |   Pass ✅    |
| Reference current, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, slot reference, 5.0 / 5.5 V | ngspice              | Vcm                  |             any |    1.152 V |          any |    1.166 V |          any |    1.183 V |   Pass ✅    |
| Vref, slot reference, 5.0 / 5.5 V | ngspice              | Vref                 |             any |    0.440 V |          any |    0.622 V |          any |    0.931 V |   Pass ✅    |
| Supply current, slot reference, 5.0 / 5.5 V | ngspice              | Ib                   |             any |  21.666 uA |          any |  28.065 uA |          any |  37.857 uA |   Pass ✅    |
| Reference current, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

