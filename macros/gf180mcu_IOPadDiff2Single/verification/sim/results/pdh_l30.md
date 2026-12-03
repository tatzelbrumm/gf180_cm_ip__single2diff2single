# XPDH1 / XPDH2 at L 30 um (pull-down on en_hvd in the pad part)

Made by `python3 scripts/sim_pdh.py`. W 0.5 um each, two in series, the upper one diode-connected. Reason for L 30: l2-output-pad FLOORPLAN_SPLIT.md (the L 50 cell does not fit the 75 um pad part).

## Enabled: current from the en_hvd driver

Stack alone = gate and drain at DVDD. In d2s_sys = the split pad enabled (vd = 0, 1 kOhm to vref = 1.0 V, iref 5 uA), I(XPDH2) and V(en_hvd) (driven by en_delay in the slot).

| DVDD (V) | mos | T (C) | stack L 50 (uA) | stack L 30 (uA) | d2s_sys I(XPDH) (uA) | d2s_sys DVDD - V(en_hvd) (mV) | V(pad) (V) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.0 | typical | -40 | 1.35 | 2.24 | 2.22 | 12.323 | 1.0000 |
| 3.0 | typical | 27 | 1.01 | 1.67 | 1.66 | 12.065 | 1.0000 |
| 3.0 | typical | 125 | 0.74 | 1.23 | 1.21 | 11.727 | 1.0003 |
| 3.0 | ff | -40 | 1.75 | 2.91 | 2.88 | 13.184 | 1.0000 |
| 3.0 | ff | 27 | 1.30 | 2.16 | 2.14 | 12.806 | 1.0001 |
| 3.0 | ff | 125 | 0.94 | 1.57 | 1.56 | 12.328 | 1.0015 |
| 3.0 | ss | -40 | 1.03 | 1.71 | 1.70 | 11.845 | 1.0000 |
| 3.0 | ss | 27 | 0.78 | 1.29 | 1.28 | 11.687 | 1.0000 |
| 3.0 | ss | 125 | 0.57 | 0.95 | 0.94 | 11.468 | 1.0001 |
| 3.0 | fs | -40 | 1.63 | 2.71 | 2.67 | 17.205 | 1.0000 |
| 3.0 | fs | 27 | 1.21 | 2.02 | 1.99 | 16.766 | 1.0000 |
| 3.0 | fs | 125 | 0.88 | 1.47 | 1.45 | 16.213 | 1.0004 |
| 3.0 | sf | -40 | 1.11 | 1.85 | 1.84 | 8.956 | 1.0000 |
| 3.0 | sf | 27 | 0.84 | 1.39 | 1.38 | 8.808 | 1.0000 |
| 3.0 | sf | 125 | 0.62 | 1.02 | 1.02 | 8.604 | 1.0006 |
| 5.5 | typical | -40 | 5.18 | 8.57 | 8.49 | 28.433 | 1.0000 |
| 5.5 | typical | 27 | 3.70 | 6.13 | 6.07 | 26.214 | 1.0000 |
| 5.5 | typical | 125 | 2.54 | 4.21 | 4.17 | 23.311 | 1.0003 |
| 5.5 | ff | -40 | 6.25 | 10.36 | 10.26 | 29.688 | 1.0001 |
| 5.5 | ff | 27 | 4.45 | 7.38 | 7.32 | 27.163 | 1.0001 |
| 5.5 | ff | 125 | 3.05 | 5.06 | 5.02 | 23.890 | 1.0018 |
| 5.5 | ss | -40 | 4.26 | 7.05 | 6.98 | 27.804 | 1.0000 |
| 5.5 | ss | 27 | 3.05 | 5.06 | 5.01 | 25.839 | 1.0000 |
| 5.5 | ss | 125 | 2.10 | 3.48 | 3.45 | 23.232 | 1.0001 |
| 5.5 | fs | -40 | 5.92 | 9.81 | 9.69 | 36.277 | 1.0000 |
| 5.5 | fs | 27 | 4.22 | 7.00 | 6.92 | 33.485 | 1.0000 |
| 5.5 | fs | 125 | 2.89 | 4.80 | 4.75 | 29.887 | 1.0005 |
| 5.5 | sf | -40 | 4.52 | 7.48 | 7.42 | 22.500 | 1.0000 |
| 5.5 | sf | 27 | 3.23 | 5.36 | 5.32 | 20.722 | 1.0001 |
| 5.5 | sf | 125 | 2.22 | 3.68 | 3.66 | 18.358 | 1.0005 |

DVDD 3.0 V, L 30: typical 27 C 1.67 uA; over corners and temperatures 0.95 .. 2.91 uA (stack alone), en_hvd at most 17.205 mV below DVDD in d2s_sys.

DVDD 5.5 V, L 30: typical 27 C 6.13 uA; over corners and temperatures 3.48 .. 10.36 uA (stack alone), en_hvd at most 36.277 mV below DVDD in d2s_sys.
