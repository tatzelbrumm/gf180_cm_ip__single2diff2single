# Pad part and slot at different temperatures (split option (c), typical models)

Pad part and slot part at different temperatures (split option (c)): what a temperature difference between the
75 um pad and slot_16 does to gain, offset, I_Q, I(DVDD), loop phase margin and closed-loop bandwidth.

Flat netlist: 139 devices, 107 MOS (34 in the pad part). I_Q = sum of the 10 OP fingers. Method and its validation: see the docstring of `scripts/sim_deltat.py`.

## Fit quality (rms error of ln Id over the Vgs sweep, i.e. relative current error)

| DVDD (V) | dT (K) | all MOS: max | all MOS: median | pad part MOS: max | dvt / mu of the OP fingers |
| --- | --- | --- | --- | --- | --- |
| 3.0 | -20 | 0.0655 | 0.0012 | 0.0577 | -34.37 mV / 1.1386 |
| 3.0 | +10 | 0.0237 | 0.0003 | 0.0209 | +16.12 mV / 0.9471 |
| 3.0 | +20 | 0.0425 | 0.0005 | 0.0376 | +31.63 mV / 0.9020 |
| 3.0 | +40 | 0.0680 | 0.0011 | 0.0604 | +61.08 mV / 0.8292 |
| 5.5 | -20 | 0.0667 | 0.0011 | 0.0566 | -33.92 mV / 1.1342 |
| 5.5 | +10 | 0.0242 | 0.0003 | 0.0205 | +15.94 mV / 0.9483 |
| 5.5 | +20 | 0.0434 | 0.0005 | 0.0368 | +31.29 mV / 0.9041 |
| 5.5 | +40 | 0.0696 | 0.0011 | 0.0591 | +60.52 mV / 0.8323 |

## DVDD 3.0 V: validation (uniform dT, true vs equivalent) and pad part vs slot

| case | gain | offset (mV) | I_Q out (uA) | I(DVDD) (uA) | T0 (dB) | fc (MHz) | PM (deg) | BW (MHz) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| isothermal 27 C (flat netlist) | 0.49996 | -0.114 | 198.4 | 295.1 | 81.4 | 1.429 | 76.04 | 2.00 |
| uniform -20 K, TRUE (.temp 7) | 0.49997 | -0.127 | 198.6 | 295.2 | 82.4 | 1.434 | 76.59 | 2.00 |
| uniform -20 K, equivalent (method) | 0.49997 | -0.123 | 198.1 | 294.7 | 82.2 | 1.434 | 76.58 | 2.00 |
| pad part -20 K vs slot (slot 27 C) | 0.49997 | -0.122 | 197.5 | 294.3 | 82.3 | 1.447 | 76.28 | 2.00 |
| uniform +10 K, TRUE (.temp 37) | 0.49996 | -0.108 | 198.2 | 294.9 | 80.6 | 1.426 | 75.77 | 2.00 |
| uniform +10 K, equivalent (method) | 0.49996 | -0.110 | 198.7 | 295.4 | 80.8 | 1.427 | 75.79 | 2.00 |
| pad part +10 K vs slot (slot 27 C) | 0.49996 | -0.110 | 199.0 | 295.6 | 80.9 | 1.421 | 75.94 | 2.00 |
| uniform +20 K, TRUE (.temp 47) | 0.49996 | -0.102 | 197.9 | 294.6 | 79.7 | 1.422 | 75.50 | 2.00 |
| uniform +20 K, equivalent (method) | 0.49996 | -0.104 | 199.1 | 295.8 | 80.0 | 1.426 | 75.54 | 2.00 |
| pad part +20 K vs slot (slot 27 C) | 0.49996 | -0.105 | 199.6 | 296.2 | 80.5 | 1.414 | 75.85 | 2.00 |
| uniform +40 K, TRUE (.temp 67) | 0.49994 | -0.089 | 197.1 | 293.8 | 76.9 | 1.412 | 74.98 | 2.00 |
| uniform +40 K, equivalent (method) | 0.49994 | -0.094 | 200.2 | 296.9 | 77.7 | 1.424 | 75.08 | 2.00 |
| pad part +40 K vs slot (slot 27 C) | 0.49995 | -0.095 | 201.2 | 297.6 | 79.5 | 1.402 | 75.68 | 2.00 |

## DVDD 5.5 V: validation (uniform dT, true vs equivalent) and pad part vs slot

| case | gain | offset (mV) | I_Q out (uA) | I(DVDD) (uA) | T0 (dB) | fc (MHz) | PM (deg) | BW (MHz) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| isothermal 27 C (flat netlist) | 0.49996 | -0.025 | 236.0 | 344.8 | 82.0 | 1.478 | 76.94 | 2.00 |
| uniform -20 K, TRUE (.temp 7) | 0.49997 | -0.023 | 237.8 | 347.3 | 83.1 | 1.482 | 77.53 | 2.00 |
| uniform -20 K, equivalent (method) | 0.49997 | -0.015 | 237.9 | 347.4 | 82.9 | 1.483 | 77.55 | 2.00 |
| pad part -20 K vs slot (slot 27 C) | 0.49997 | -0.033 | 236.3 | 345.8 | 83.0 | 1.496 | 77.24 | 2.00 |
| uniform +10 K, TRUE (.temp 37) | 0.49996 | -0.025 | 235.0 | 343.5 | 81.2 | 1.475 | 76.65 | 2.00 |
| uniform +10 K, equivalent (method) | 0.49996 | -0.026 | 235.4 | 343.9 | 81.3 | 1.476 | 76.66 | 2.00 |
| pad part +10 K vs slot (slot 27 C) | 0.49996 | -0.020 | 236.1 | 344.6 | 81.5 | 1.470 | 76.81 | 2.00 |
| uniform +20 K, TRUE (.temp 47) | 0.49996 | -0.024 | 233.9 | 342.2 | 80.2 | 1.472 | 76.36 | 2.00 |
| uniform +20 K, equivalent (method) | 0.49996 | -0.028 | 234.9 | 343.2 | 80.5 | 1.475 | 76.39 | 2.00 |
| pad part +20 K vs slot (slot 27 C) | 0.49996 | -0.015 | 236.3 | 344.6 | 81.0 | 1.463 | 76.70 | 2.00 |
| uniform +40 K, TRUE (.temp 67) | 0.49994 | -0.019 | 231.6 | 339.3 | 77.3 | 1.463 | 75.79 | 2.00 |
| uniform +40 K, equivalent (method) | 0.49994 | -0.023 | 234.5 | 342.3 | 78.0 | 1.472 | 75.87 | 2.00 |
| pad part +40 K vs slot (slot 27 C) | 0.49996 | -0.004 | 237.1 | 345.0 | 80.0 | 1.450 | 76.49 | 2.00 |
