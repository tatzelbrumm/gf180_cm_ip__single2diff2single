
# CACE Summary for pad_ref_rb

**netlist source**: schematic

|      Parameter       |         Tool         |     Result      | Min Limit  |  Min Value   | Typ Target |  Typ Value   | Max Limit  |  Max Value   |  Status  |
| :------------------- | :------------------- | :-------------- | ---------: | -----------: | ---------: | -----------: | ---------: | -----------: | :------: |
| Vcm, 3.3 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.094 V |          any |    1.103 V |       1.25 V |    1.112 V |   Pass ✅    |
| Vref, 3.3 V (coordinator interface value, owner may override) | ngspice              | Vref                 |             any |    0.472 V |          any |    0.599 V |          any |    0.780 V |   Pass ✅    |
| Supply current, without the reference (owner: <= 46 uA over all joint corners, LIMIT_CHANGES 95f8bf7a) | ngspice              | Ib                   |             any |  22.770 uA |          any |  26.463 uA |        46 uA |  31.996 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, 3.0 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.088 V |          any |    1.097 V |       1.15 V |    1.107 V |   Pass ✅    |
| Vref, 3.0 V (coordinator interface value, owner may override) | ngspice              | Vref                 |             any |    0.470 V |          any |    0.596 V |          any |    0.776 V |   Pass ✅    |
| Supply current, without the reference (owner: <= 46 uA over all joint corners, LIMIT_CHANGES 95f8bf7a) | ngspice              | Ib                   |             any |  22.571 uA |          any |  26.267 uA |        46 uA |  31.789 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, 5.0 / 5.5 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.120 V |          any |    1.134 V |       1.25 V |    1.149 V |   Pass ✅    |
| Vref, 5.0 / 5.5 V (coordinator interface value, owner may override) | ngspice              | Vref                 |             any |    0.486 V |          any |    0.617 V |          any |    0.803 V |   Pass ✅    |
| Supply current, without the reference (owner: <= 46 uA over all joint corners, LIMIT_CHANGES 95f8bf7a) | ngspice              | Ib                   |             any |  23.963 uA |          any |  27.896 uA |        46 uA |  33.796 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Supply current, typical 27 C, 3.0 .. 5.5 V (owner: <= 35 uA, LIMIT_CHANGES 95f8bf7a) | ngspice              | Ib                   |             any |  26.267 uA |          any |  27.060 uA |        35 uA |  28.144 uA |   Pass ✅    |
| Vcm, typical (reported) | ngspice              | Vcm                  |             any |    1.099 V |          any |    1.117 V |          any |    1.139 V |   Pass ✅    |
| Vref, typical (reported) | ngspice              | Vref                 |             any |    0.596 V |          any |    0.606 V |          any |    0.620 V |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at 27 C (coordinator interface value, owner may override) | ngspice              | Vcm                  |             any |    1.091 V |          any |    1.118 V |          any |    1.148 V |   Pass ✅    |
| Vref at 27 C (coordinator interface value, owner may override) | ngspice              | Vref                 |          0.13 V |    0.562 V |          any |    0.606 V |        1.2 V |    0.655 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  23.549 uA |          any |  27.028 uA |          any |  32.496 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at 125 C (coordinator interface value, owner may override) | ngspice              | Vcm                  |             any |    1.088 V |          any |    1.116 V |          any |    1.149 V |   Pass ✅    |
| Vref at 125 C (coordinator interface value, owner may override) | ngspice              | Vref                 |          0.37 V |    0.688 V |          any |    0.742 V |       1.28 V |    0.803 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  24.488 uA |          any |  28.103 uA |          any |  33.796 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm at -40 C (coordinator interface value, owner may override) | ngspice              | Vcm                  |             any |    1.090 V |          any |    1.116 V |          any |    1.144 V |   Pass ✅    |
| Vref at -40 C (coordinator interface value, owner may override) | ngspice              | Vref                 |           0.1 V |    0.470 V |          any |    0.506 V |       1.15 V |    0.548 V |   Pass ✅    |
| Supply current, without the reference | ngspice              | Ib                   |             any |  22.571 uA |          any |  25.927 uA |          any |  31.209 uA |   Pass ✅    |
| Reference current (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, disabled        | ngspice              | Vcm                  |             any |    0.000 V |          any |    0.000 V |      0.001 V |    0.000 V |   Pass ✅    |
| Vref, disabled       | ngspice              | Vref                 |             any |    0.000 V |          any |    0.000 V |      0.001 V |    0.000 V |   Pass ✅    |
| Supply current, disabled | ngspice              | Ib                   |             any |   0.001 uA |          any |   0.002 uA |       0.1 uA |   0.011 uA |   Pass ✅    |
| Vcm, mismatch, 3.3 V (coordinator interface value, owner may override) | ngspice              | Vcm                  |          1.03 V |    1.058 V |          any |    1.104 V |       1.25 V |    1.142 V |   Pass ✅    |
| Vref, mismatch, 27 C band (coordinator interface value, owner may override) | ngspice              | Vref                 |          0.13 V |    0.587 V |          any |    0.598 V |        1.2 V |    0.609 V |   Pass ✅    |
| Vcm, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Vcm                  |             any |    1.088 V |          any |    1.100 V |          any |    1.112 V |   Pass ✅    |
| Vref, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Vref                 |             any |    0.470 V |          any |    0.597 V |          any |    0.780 V |   Pass ✅    |
| Supply current, ideal 5 uA, 3.0 / 3.3 V | ngspice              | Ib                   |             any |  22.571 uA |          any |  26.368 uA |          any |  31.996 uA |   Pass ✅    |
| Reference current, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, slot reference, 3.0 / 3.3 V | ngspice              | Vcm                  |             any |    1.088 V |          any |    1.100 V |          any |    1.113 V |   Pass ✅    |
| Vref, slot reference, 3.0 / 3.3 V | ngspice              | Vref                 |             any |    0.417 V |          any |    0.597 V |          any |    0.904 V |   Pass ✅    |
| Supply current, slot reference, 3.0 / 3.3 V | ngspice              | Ib                   |             any |  20.198 uA |          any |  26.368 uA |          any |  35.654 uA |   Pass ✅    |
| Reference current, slot reference, 3.0 / 3.3 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |
| Vcm, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Vcm                  |             any |    1.120 V |          any |    1.134 V |          any |    1.149 V |   Pass ✅    |
| Vref, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Vref                 |             any |    0.486 V |          any |    0.617 V |          any |    0.803 V |   Pass ✅    |
| Supply current, ideal 5 uA, 5.0 / 5.5 V | ngspice              | Ib                   |             any |  23.963 uA |          any |  27.896 uA |          any |  33.796 uA |   Pass ✅    |
| Reference current, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   5.000 uA |          any |   5.000 uA |          any |   5.000 uA |   Pass ✅    |
| Vcm, slot reference, 5.0 / 5.5 V | ngspice              | Vcm                  |             any |    1.120 V |          any |    1.134 V |          any |    1.149 V |   Pass ✅    |
| Vref, slot reference, 5.0 / 5.5 V | ngspice              | Vref                 |             any |    0.433 V |          any |    0.617 V |          any |    0.929 V |   Pass ✅    |
| Supply current, slot reference, 5.0 / 5.5 V | ngspice              | Ib                   |             any |  21.519 uA |          any |  27.896 uA |          any |  37.544 uA |   Pass ✅    |
| Reference current, slot reference, 5.0 / 5.5 V (reported, never limited) | ngspice              | Iref                 |             any |   3.880 uA |          any |   5.000 uA |          any |   6.700 uA |   Pass ✅    |

