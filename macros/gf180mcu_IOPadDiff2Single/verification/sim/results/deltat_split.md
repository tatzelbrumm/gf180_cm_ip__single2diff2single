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
| isothermal 27 C (flat netlist) | 0.49996 | -0.109 | 198.4 | 295.1 | 81.1 | 1.441 | 76.14 | 2.00 |
| uniform -20 K, TRUE (.temp 7) | 0.49997 | -0.123 | 198.6 | 295.2 | 82.3 | 1.446 | 76.69 | 2.00 |
| uniform -20 K, equivalent (method) | 0.49997 | -0.119 | 198.1 | 294.7 | 82.0 | 1.445 | 76.69 | 2.00 |
| pad part -20 K vs slot (slot 27 C) | 0.49997 | -0.118 | 197.5 | 294.3 | 82.1 | 1.458 | 76.38 | 2.00 |
| uniform +10 K, TRUE (.temp 37) | 0.49996 | -0.103 | 198.2 | 294.9 | 80.2 | 1.438 | 75.86 | 2.00 |
| uniform +10 K, equivalent (method) | 0.49996 | -0.105 | 198.7 | 295.4 | 80.4 | 1.439 | 75.88 | 2.00 |
| pad part +10 K vs slot (slot 27 C) | 0.49996 | -0.105 | 199.0 | 295.6 | 80.6 | 1.433 | 76.03 | 2.00 |
| uniform +20 K, TRUE (.temp 47) | 0.49995 | -0.096 | 197.9 | 294.6 | 79.1 | 1.434 | 75.59 | 2.00 |
| uniform +20 K, equivalent (method) | 0.49995 | -0.098 | 199.1 | 295.8 | 79.4 | 1.438 | 75.62 | 2.00 |
| pad part +20 K vs slot (slot 27 C) | 0.49996 | -0.100 | 199.6 | 296.2 | 80.1 | 1.426 | 75.94 | 2.00 |
| uniform +40 K, TRUE (.temp 67) | 0.49993 | -0.078 | 197.1 | 293.8 | 75.8 | 1.424 | 75.05 | 2.00 |
| uniform +40 K, equivalent (method) | 0.49994 | -0.084 | 200.2 | 296.9 | 76.6 | 1.436 | 75.14 | 2.00 |
| pad part +40 K vs slot (slot 27 C) | 0.49995 | -0.089 | 201.2 | 297.6 | 78.9 | 1.414 | 75.77 | 2.00 |

## DVDD 5.5 V: validation (uniform dT, true vs equivalent) and pad part vs slot

| case | gain | offset (mV) | I_Q out (uA) | I(DVDD) (uA) | T0 (dB) | fc (MHz) | PM (deg) | BW (MHz) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| isothermal 27 C (flat netlist) | 0.49996 | -0.023 | 236.0 | 344.8 | 81.9 | 1.489 | 77.06 | 2.00 |
| uniform -20 K, TRUE (.temp 7) | 0.49997 | -0.022 | 237.8 | 347.3 | 83.0 | 1.493 | 77.65 | 2.00 |
| uniform -20 K, equivalent (method) | 0.49997 | -0.014 | 237.9 | 347.4 | 82.8 | 1.493 | 77.67 | 2.00 |
| pad part -20 K vs slot (slot 27 C) | 0.49997 | -0.031 | 236.3 | 345.8 | 82.9 | 1.507 | 77.36 | 2.00 |
| uniform +10 K, TRUE (.temp 37) | 0.49996 | -0.023 | 235.0 | 343.5 | 81.1 | 1.486 | 76.77 | 2.00 |
| uniform +10 K, equivalent (method) | 0.49996 | -0.024 | 235.4 | 343.9 | 81.2 | 1.487 | 76.77 | 2.00 |
| pad part +10 K vs slot (slot 27 C) | 0.49996 | -0.018 | 236.1 | 344.6 | 81.4 | 1.481 | 76.93 | 2.00 |
| uniform +20 K, TRUE (.temp 47) | 0.49996 | -0.021 | 233.9 | 342.2 | 80.0 | 1.483 | 76.47 | 2.00 |
| uniform +20 K, equivalent (method) | 0.49996 | -0.023 | 234.9 | 343.2 | 80.3 | 1.486 | 76.50 | 2.00 |
| pad part +20 K vs slot (slot 27 C) | 0.49996 | -0.013 | 236.3 | 344.6 | 80.9 | 1.474 | 76.81 | 2.00 |
| uniform +40 K, TRUE (.temp 67) | 0.49994 | -0.015 | 231.6 | 339.3 | 76.9 | 1.474 | 75.90 | 2.00 |
| uniform +40 K, equivalent (method) | 0.49994 | -0.020 | 234.5 | 342.3 | 77.6 | 1.483 | 75.97 | 2.11 |
| pad part +40 K vs slot (slot 27 C) | 0.49995 | -0.002 | 237.1 | 345.0 | 79.8 | 1.462 | 76.60 | 2.00 |
