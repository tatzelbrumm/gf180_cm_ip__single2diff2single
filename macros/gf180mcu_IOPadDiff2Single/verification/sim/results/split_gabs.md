# Split output pad, cut G7, on this netlist (sim_split_cut benches, typical, 27 C)

Made by `python3 scripts/sim_split.py`: netlist/source split (pad part, d2s_slot, d2s_sys, checked by scripts/check_split.py) through the benches of `scripts/l2_output_pad/sim_split_cut.py`. Reference: its cut G7 rows in `docs/migration/l2-output-pad/results/split_cut_tt.txt`. As there, each core-edge net is two nodes (slot side, pad side) joined by 1 mOhm. Section 3 also without those links (one net): with the slot dead, en_hvd / en_bd are undriven in G7 and set by leakage only, so the dead-slot operating point is ill-conditioned and need not be unique (1 kOhm, 5.5 V: see the second table).

## 1. Slot powered and enabled (vd = 0, load 1 kOhm to vref = 1.0 V)

| netlist | DVDD (V) | gain | offset (mV) | I_Q out (uA) | I(DVDD) (uA) | T0 (dB) | fc (MHz) | PM (deg) | BW (MHz) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| this netlist | 3.0 | 0.5000 | -0.12 | 198.4 | 293.3 | 81.4 | 1.44 | 76.2 | 2.00 |
| this netlist | 5.5 | 0.5000 | -0.02 | 236.0 | 338.7 | 82.0 | 1.49 | 77.1 | 2.00 |

## 3. Slot unpowered (vdd_5v0 and vdd_3v3 gated off, ring up, VDD 3.3 V), pad forced through 1 kOhm

| netlist | rload | DVDD (V) | V source (V) | I into pad (uA) | V(OP gates a) | V(b) | V(en_hvd) | V(slot vdd_5v0) | back-power (uA) | I(DVDD) (uA) | I_Q out (uA) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| this netlist | 10k | 3.0 | 0.0 | -0.02 | 2.325 | 2.304 | 0.000 | 0.744 | 74.4 | 76.72 | 0.836 |
| this netlist | 10k | 3.0 | 1.0 | 977.60 | 2.325 | 2.304 | 0.000 | 0.744 | 74.4 | 76.74 | 0.839 |
| this netlist | 10k | 3.0 | 3.0 | 2930.85 | 2.325 | 2.303 | 0.000 | 0.744 | 74.4 | 76.77 | 0.841 |
| this netlist | 10k | 5.5 | 0.0 | -718.50 | 4.428 | 0.134 | 0.000 | 2.018 | 201.8 | 969.96 | 715.868 |
| this netlist | 10k | 5.5 | 1.0 | -694.11 | 4.428 | 0.134 | 0.000 | 2.018 | 201.8 | 945.57 | 694.009 |
| this netlist | 10k | 5.5 | 5.5 | 0.00 | 4.428 | 0.134 | 0.000 | 2.018 | 201.8 | 251.46 | 0.000 |
| this netlist | 1k | 3.0 | 0.0 | -1.65 | 2.114 | 2.114 | 0.037 | 0.092 | 91.6 | 159.36 | 67.784 |
| this netlist | 1k | 3.0 | 1.0 | 973.58 | 2.114 | 2.114 | 0.038 | 0.092 | 91.6 | 159.32 | 67.750 |
| this netlist | 1k | 3.0 | 3.0 | 2921.36 | 2.114 | 2.114 | 0.038 | 0.092 | 91.6 | 159.13 | 67.559 |
| this netlist | 1k | 5.5 | 0.0 | -0.00 | 4.765 | 4.765 | 0.461 | 0.182 | 182.0 | 77.53 | 3.923 |
| this netlist | 1k | 5.5 | 1.0 | 987.57 | 4.765 | 4.765 | 0.461 | 0.182 | 182.0 | 71.56 | 3.922 |
| this netlist | 1k | 5.5 | 5.5 | 5430.44 | 4.765 | 4.765 | 0.462 | 0.182 | 182.0 | 57.37 | 3.915 |
| this netlist, one net (no 1 mOhm links) | 10k | 3.0 | 0.0 | -0.02 | 2.325 | 2.304 | 0.000 | 0.744 | 74.4 | 76.72 | 0.836 |
| this netlist, one net (no 1 mOhm links) | 10k | 3.0 | 1.0 | 977.60 | 2.325 | 2.304 | 0.000 | 0.744 | 74.4 | 76.74 | 0.839 |
| this netlist, one net (no 1 mOhm links) | 10k | 3.0 | 3.0 | 2930.85 | 2.325 | 2.303 | 0.000 | 0.744 | 74.4 | 76.77 | 0.841 |
| this netlist, one net (no 1 mOhm links) | 10k | 5.5 | 0.0 | -718.50 | 4.428 | 0.134 | 0.000 | 2.018 | 201.8 | 969.96 | 715.869 |
| this netlist, one net (no 1 mOhm links) | 10k | 5.5 | 1.0 | -694.11 | 4.428 | 0.134 | 0.000 | 2.018 | 201.8 | 945.57 | 694.010 |
| this netlist, one net (no 1 mOhm links) | 10k | 5.5 | 5.5 | 0.00 | 4.428 | 0.134 | 0.000 | 2.018 | 201.8 | 251.46 | 0.000 |
| this netlist, one net (no 1 mOhm links) | 1k | 3.0 | 0.0 | -1.64 | 2.115 | 2.115 | 0.037 | 0.092 | 91.6 | 159.13 | 67.529 |
| this netlist, one net (no 1 mOhm links) | 1k | 3.0 | 1.0 | 973.59 | 2.115 | 2.115 | 0.037 | 0.092 | 91.6 | 159.05 | 67.448 |
| this netlist, one net (no 1 mOhm links) | 1k | 3.0 | 3.0 | 2921.38 | 2.115 | 2.115 | 0.037 | 0.092 | 91.6 | 158.86 | 67.257 |
| this netlist, one net (no 1 mOhm links) | 1k | 5.5 | 0.0 | -96.61 | 3.886 | 3.886 | 0.001 | 0.328 | 328.2 | 6996.51 | 6625.194 |
| this netlist, one net (no 1 mOhm links) | 1k | 5.5 | 1.0 | 888.31 | 3.886 | 3.886 | 0.001 | 0.328 | 328.2 | 6993.65 | 6623.877 |
| this netlist, one net (no 1 mOhm links) | 1k | 5.5 | 5.5 | 5318.21 | 3.886 | 3.886 | 0.001 | 0.328 | 328.2 | 6979.48 | 6616.323 |
