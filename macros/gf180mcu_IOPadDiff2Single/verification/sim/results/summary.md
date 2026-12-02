### Corners (5 MOS x 3 resistor corners x -40 / 27 / 125 C, ideal iref 5 uA, vref 1.0 V, 1 kOhm || 100 pF)

Source: `verification/sim/results/corners.csv` (`accept.py corners`), 180 runs, 0 with errors.

| DVDD | gain | offset (mV) | INL +-1 V (mV) | I_Q (uA) | ring (uA) | T0 (dB) | f_c (MHz) | PM (deg) | BW (MHz) | peaking (dB) |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.0 | 0.4963 .. 0.5 | 0.018 .. 1.32 | 0.133 .. 1.22 | 191 .. 205 | 285 .. 301 | 40.2 .. 86.8 | 1.09 .. 1.92 | 68.7 .. 81.5 | 1.41 .. 2.99 | 0.00 .. 0.00 |
| 3.3 | 0.4963 .. 0.5 | 0.0179 .. 1.36 | 0.0872 .. 1.17 | 197 .. 212 | 293 .. 310 | 40.3 .. 87.1 | 1.09 .. 1.93 | 69.0 .. 81.6 | 1.41 .. 2.99 | 0.00 .. 0.00 |
| 5.0 | 0.4962 .. 0.5 | 0.0188 .. 1.68 | 0.0803 .. 1.13 | 215 .. 243 | 316 .. 344 | 40.4 .. 87.8 | 1.11 .. 1.98 | 69.5 .. 82.2 | 1.41 .. 2.99 | 0.00 .. 0.00 |
| 5.5 | 0.496 .. 0.5 | 0.0197 .. 1.83 | 0.072 .. 1.11 | 218 .. 249 | 321 .. 352 | 40.0 .. 87.8 | 1.12 .. 1.99 | 69.6 .. 82.3 | 1.41 .. 2.99 | 0.00 .. 0.00 |

Worst cases: INL 1.219 (ff / res ss, 125 C, 3 V) mV; PM 68.73 (ss / res ff, 125 C, 3 V) deg; BW 1.413 (typical / res ss, -40 C, 3 V) MHz; I_Q min 191.3 (ss / res ff, -40 C, 3 V) uA, max 249.2 (sf / res ss, -40 C, 5.5 V) uA; gain min 0.496 (ff / res ss, 125 C, 5.5 V).

### Load (3.3 V, 5 MOS corners x 3 temperatures, 1 kOhm to vref || C_L)

Source: `verification/sim/results/loads.csv`.

| C_L | PM (deg) | f_c (MHz) | gain margin (dB) | BW (MHz) | peaking (dB) |
|---|---|---|---|---|---|
| 10p | 85.3 .. 87.5 | 1.38 .. 1.51 | 36.4 .. 41.8 | 1.58 .. 1.68 | 0.00 .. 0.00 |
| 100p | 73.7 .. 78.8 | 1.34 .. 1.49 | 27.9 .. 32.6 | 1.88 .. 2.11 | 0.00 .. 0.00 |
| 300p | 55.9 .. 63.6 | 1.18 .. 1.36 | 27.0 .. 31.9 | 2.00 .. 2.24 | 0.05 .. 0.70 |
| 1n | 34.1 .. 40.5 | 0.81 .. 0.99 | 26.9 .. 31.9 | 1.33 .. 1.68 | 3.27 .. 4.70 |

### Drive and output range (5 MOS corners x 3 temperatures, typical resistors)

Source: `verification/sim/results/drive.csv`. Linear range: pad levels over which the output stays within 10 mV of 0.5 vd (vd swept to +-6 V, 1 kOhm to vref); "full swing": the extremes at full overdrive into 1 kOhm.

| DVDD | short-circuit source (mA) | sink (mA) | linear range, vref 1.0 V (V) | linear range, vref DVDD/2 (V) | full swing, vref 1.0 V (V) |
|---|---|---|---|---|---|
| 3.0 | 22.0 .. 52.1 | 25.1 .. 54.0 | 0.31 .. 1.69 | 1.37 .. 1.63 | 0.03 .. 2.90 |
| 3.3 | 27.6 .. 63.6 | 30.2 .. 63.6 | 0.05 .. 2.01 | 1.36 .. 1.94 | 0.03 .. 3.20 |
| 5.0 | 67.8 .. 136.0 | 60.9 .. 119.9 | 0.03 .. 2.05 | 1.55 .. 3.53 | 0.02 .. 2.36 |
| 5.5 | 81.7 .. 158.7 | 70.2 .. 136.8 | 0.03 .. 2.09 | 1.80 .. 3.80 | 0.02 .. 2.86 |

(ranges are the intersection over corners: every corner reaches at least this)

### Disabled (5 MOS corners x 3 temperatures x 4 supplies, pad held at 0, DVDD/2, DVDD)

Source: `verification/sim/results/off.csv`.

| DVDD | pad leakage at 0 V (nA) | at DVDD/2 (nA) | at DVDD (nA) | ring current, off (nA) |
|---|---|---|---|---|
| 3.0 | -1.04 .. -0.111 | -0.214 .. 7.51 | 0.048 .. 11.7 | 0.187 .. 2.25 |
| 3.3 | -1.08 .. -0.123 | -0.217 .. 7.83 | 0.0528 .. 12.3 | 0.21 .. 2.31 |
| 5.0 | -1.26 .. -0.187 | -0.234 .. 9.6 | 0.08 .. 17 | 0.338 .. 2.77 |
| 5.5 | -1.33 .. -0.205 | -0.239 .. 10.1 | 0.088 .. 19.3 | 0.376 .. 2.99 |

### Pad driven from outside (tt / ff / ss, -40 / 27 / 125 C)

Source: `verification/sim/results/stress.csv`. Current into the pad (mA; positive = into the pad).

- **on, DVDD 3.3 V**: pad -1.00 V: -299 .. -87.3; pad -0.50 V: -64.6 .. -28.1; pad 0.00 V: -63.2 .. -27.3; pad 1.00 V: -0.743 .. -0.145; pad 1.65 V: 27.1 .. 59.6; pad 3.30 V: 30 .. 63.5; pad 3.80 V: 30.6 .. 63.8; pad 4.30 V: 115 .. 380; `ana` -0.93 V .. 4.21
- **on, DVDD 5.5 V**: pad -1.00 V: -372 .. -164; pad -0.50 V: -160 .. -82.5; pad 0.00 V: -158 .. -81.3; pad 1.00 V: -1.04 .. -0.188; pad 2.75 V: 66.9 .. 133; pad 5.50 V: 70.1 .. 137; pad 6.00 V: 70.9 .. 138; pad 6.50 V: 178 .. 433; `ana` -0.93 V .. 6.41
- **off, DVDD 3.3 V**: pad -1.00 V: -254 .. -45.9; pad -0.50 V: -1.06 .. -0.00144; pad 0.00 V: -1.08e-06 .. -1.23e-07; pad 1.00 V: -7.28e-08 .. 6.3e-06; pad 1.65 V: -3.57e-08 .. 7.83e-06; pad 3.30 V: 5.28e-08 .. 1.23e-05; pad 3.80 V: 8.71e-06 .. 0.58; pad 4.30 V: 71.6 .. 334; `ana` -0.93 V .. 4.21
- **off, DVDD 5.5 V**: pad -1.00 V: -254 .. -45.9; pad -0.50 V: -1.06 .. -0.00144; pad 0.00 V: -1.33e-06 .. -2.05e-07; pad 1.00 V: -1.6e-07 .. 6.07e-06; pad 2.75 V: -6.28e-08 .. 1.01e-05; pad 5.50 V: 8.8e-08 .. 1.93e-05; pad 6.00 V: 8.75e-06 .. 0.58; pad 6.50 V: 71.6 .. 334; `ana` -0.93 V .. 6.41
- **unpowered, DVDD 0.0 V**: pad -1.00 V: -254 .. -45.9; pad -0.50 V: -1.06 .. -0.00144; pad 0.00 V: -6.29e-20 .. 4.04e-25; pad 1.00 V: 71.5 .. 334; pad 2.75 V: 1.32e+20 .. 1.3e+34; pad 5.50 V: 8.51e+54 .. 3.62e+93; pad 6.00 V: 1.82e+61 .. 2.33e+104; pad 6.50 V: 3.87e+67 .. 1.5e+115; `ana` -0.93 V .. 1.20

### Ring unpowered and floating (1 MOhm from DVDD to ground, DVSS = 0, pad driven through 1 kOhm; tt / ff / ss x 3 temperatures)

Source: `verification/sim/results/float.csv`. The pad back-powers the ring through the output PMOS drain diodes and the resistor-block diode:

| source (V) | pad (V) | DVDD (V) | source current (mA) |
|---|---|---|---|
| 1.0 | 1.00 .. 1.00 | 0.51 .. 0.76 | 0.000508 .. 0.00077 |
| 3.3 | 3.30 .. 3.30 | 2.67 .. 3.01 | 0.00267 .. 0.00302 |
| 5.5 | 5.49 .. 5.50 | 4.85 .. 5.19 | 0.00485 .. 0.00521 |
| 6.5 | 6.49 .. 6.49 | 5.84 .. 6.18 | 0.00584 .. 0.00621 |

### Device voltages at DVDD 5.5 V (enabled, vd = -3 / -1 / 0 / 1 / 3 V, tt / ff / ss, -40 / 125 C)

Source: `verification/sim/results/devvolt_5v5_enabled.csv`. The ten largest, by max(|Vgs|, |Vds|, |Vgd|):

| device | Vgs | Vds | Vgd | worst case |
|---|---|---|---|---|
| m.x1.xien.m0 | 5.50 | 0.00 | 5.50 | typical -40 en vd=-3 |
| m.x1.xiep.m0 | 0.00 | 5.50 | -5.50 | typical -40 en vd=-3 |
| m.x1.xpad.xmp11.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp10.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp9.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp8.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp7.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp6.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp3.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp2.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |

Largest terminal voltage of any device: 5.50 V (77 devices).

### Device voltages at DVDD 5.5 V (disabled, pad open (1 kOhm to vref), held at 0 V and at 5.5 V, tt 27 C)

Source: `verification/sim/results/devvolt_5v5_disabled.csv`. The ten largest, by max(|Vgs|, |Vds|, |Vgd|):

| device | Vgs | Vds | Vgd | worst case |
|---|---|---|---|---|
| m.x1.xd.xabp.m0 | -0.00 | 5.50 | -5.50 | disabled pad=0.0 |
| m.x1.xpad.xmn7.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xpad.xmn6.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xpad.xmn5.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xpad.xmn4.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xpad.xmn1.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xpad.xmn0.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xt.xnabp.m0 | 0.00 | 5.50 | -5.50 | disabled pad=0.0 |
| m.x1.xd.xsabn.m0 | 5.50 | 0.00 | 5.50 | disabled pad=0.0 |
| m.x1.xd.xsb.m0 | 5.50 | 0.00 | 5.50 | disabled pad=0.0 |

Largest terminal voltage of any device: 5.50 V (77 devices).

### Supply rejection from DVDD (5 MOS corners x 3 temperatures, 1 kOhm || 100 pF; PSRR = signal gain / DVDD gain)

Source: `verification/sim/results/psrr.csv`.

| DVDD | PSRR 1 kHz (dB) | 100 kHz (dB) | 1 MHz (dB) |
|---|---|---|---|
| 3.0 | 64.9 .. 65.5 | 24.9 .. 25.5 | 5.9 .. 6.3 |
| 3.3 | 64.2 .. 65.4 | 24.8 .. 25.4 | 5.8 .. 6.2 |
| 5.0 | 63.5 .. 65.3 | 24.7 .. 25.4 | 5.6 .. 6.2 |
| 5.5 | 61.0 .. 65.2 | 24.7 .. 25.4 | 5.6 .. 6.2 |

### vref window (= input common mode; tt 27 C, ss and ff at -40 and 125 C, typical resistors, vd +-1 V; grid 0.1 V at 3.x V, 0.25 V at 5.x V)

Source: `verification/sim/results/vref.csv`. vref values (grid as stated) at which every corner meets the limit.

| DVDD | INL <= 10 mV and gain 0.49 .. 0.51 | INL <= 2 mV |
|---|---|---|
| 3.0 | 0.6 .. 1.1 V | 0.6 .. 1.0 V |
| 3.3 | 0.6 .. 1.4 V | 0.6 .. 1.3 V |
| 5.0 | 0.7 .. 3.0 V | 0.7 .. 3.0 V |
| 5.5 | 0.7 .. 3.5 V | 0.7 .. 3.5 V |

### Mismatch Monte Carlo (tt, 27 C, MOS mismatch of the PDK; no resistor mismatch model for ppolyf_u_1k_6p0)

Source: `verification/sim/results/mc.csv`.

| DVDD | runs | gain mean / sigma / min..max | offset mean / sigma (mV) / min..max | I_Q mean / sigma / min..max (uA) |
|---|---|---|---|---|
| 3.3 | 60 | 0.5000 / 0.0003 / 0.4994..0.5008 | -1.70 / 8.19 / -21.1..15.9 | 202 / 15.1 / 174..241 |
| 3.0 | 60 | 0.5000 / 0.0003 / 0.4994..0.5005 | 0.98 / 7.99 / -18.4..24.2 | 198 / 14.7 / 153..243 |

### Tracking comparison (joint corners: 5 MOS x 3 resistor corners x 3 temperatures, per supply)

Source: `verification/sim/results/track.csv` (`accept.py track`). "track": iref = 0.75 V across a 150 kOhm ppolyf_u_1k_6p0 of the same corner and temperature; "ideal": 5 uA. Range over the 45 joint corners, and the spread (max - min) / mean.

| DVDD | iref | gain | BW (MHz) | PM (deg) | I_Q (uA) | linear range, vref 1.0 V (V) | spread BW / PM / I_Q |
|---|---|---|---|---|---|---|---|
| 3.0 | track | 0.4951 .. 0.5 | 1.33 .. 2.99 | 69.7 .. 80.4 | 139 .. 295 | 0.31 .. 1.69 | 78 % / 14 % / 75 % |
| 3.0 | ideal | 0.4963 .. 0.5 | 1.41 .. 2.99 | 68.7 .. 81.5 | 191 .. 205 | 0.35 .. 1.65 | 76 % / 17 % / 7 % |
| 3.3 | track | 0.4952 .. 0.5 | 1.33 .. 2.99 | 70.0 .. 80.6 | 146 .. 302 | 0.05 .. 1.89 | 78 % / 14 % / 73 % |
| 3.3 | ideal | 0.4963 .. 0.5 | 1.41 .. 2.99 | 69.0 .. 81.6 | 197 .. 212 | 0.17 .. 1.87 | 76 % / 17 % / 8 % |

### Tracking with three references (joint corners: 5 MOS x 3 resistor corners x 3 temperatures, vref 1.0 V)

Sources: `track_oa.csv` (oa: the slot's Oguey-Aebischer core + bias_dist_pd leg, g2-slot, its own supply current not counted), `track.csv` (stand-in: 0.75 V across a 150 kOhm unit resistor; ideal: 5 uA). Limits at 3.3 V: I_Q 150 .. 300 uA, ring <= 400 uA, gain 0.49 .. 0.51, BW >= 1 MHz, PM >= 60 deg.

| DVDD | iref | I_Q (uA) | ring (uA) | class-AB floor (uA) | gain | BW (MHz) | PM (deg) |
|---|---|---|---|---|---|---|---|
| 3.0 | oa | 160 .. 246 | 241 .. 360 | 59 .. 121 | 0.4948 .. 0.5 | 1.41 .. 2.99 | n/a |
| 3.0 | stand-in | 139 .. 295 | 212 .. 425 | 49 .. 157 | 0.4951 .. 0.5 | 1.33 .. 2.99 | 69.7 .. 80.4 |
| 3.0 | ideal | 191 .. 205 | 285 .. 301 | 77 .. 94 | 0.4963 .. 0.5 | 1.41 .. 2.99 | 68.7 .. 81.5 |
| 3.3 | oa | 169 .. 252 | 252 .. 367 | 65 .. 125 | 0.4949 .. 0.5 | 1.41 .. 2.99 | n/a |
| 3.3 | stand-in | 146 .. 302 | 219 .. 434 | 53 .. 163 | 0.4952 .. 0.5 | 1.33 .. 2.99 | 70.0 .. 80.6 |
| 3.3 | ideal | 197 .. 212 | 293 .. 310 | 83 .. 99 | 0.4963 .. 0.5 | 1.41 .. 2.99 | 69.0 .. 81.6 |
| 5.0 | oa | 197 .. 278 | 285 .. 397 | 82 .. 141 | 0.4948 .. 0.5 | 1.41 .. 2.99 | n/a |

### Miller capacitors over the linear output range (tt, 27 C, vref 1.0 V; `scripts/cmiller.py`, `results/cmiller.json`)

| DVDD | pad range (V) | CMA min / at vd = 0 / max (pF) | CMB min / at vd = 0 / max (pF) |
|---|---|---|---|
| 3.0 | 0.04 .. 1.97 | 0.707 / 0.845 / 0.860 | 0.263 / 0.771 / 0.851 |
| 3.3 | 0.02 .. 2.01 | 0.763 / 0.853 / 0.862 | 0.183 / 0.770 / 0.852 |
| 5.0 | 0.01 .. 2.00 | 0.859 / 0.862 / 0.862 | 0.173 / 0.769 / 0.852 |
| 5.5 | 0.01 .. 2.00 | 0.861 / 0.862 / 0.862 | 0.172 / 0.769 / 0.851 |

