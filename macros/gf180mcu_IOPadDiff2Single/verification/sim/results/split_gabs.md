# Split output pad, option (c), on this netlist (sim_split_cut benches, typical, 27 C)

Made by `python3 scripts/sim_split.py`: netlist/source split (pad part, d2s_slot, d2s_sys, checked by scripts/check_split.py) through the benches of `scripts/l2_output_pad/sim_split_cut.py`. Reference: its cut GABS rows in `docs/migration/l2-output-pad/results/split_cut_tt.txt`.

## 1. Slot powered and enabled (vd = 0, load 1 kOhm to vref = 1.0 V)

| netlist | DVDD (V) | gain | offset (mV) | I_Q out (uA) | I(DVDD) (uA) | T0 (dB) | fc (MHz) | PM (deg) | BW (MHz) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| this netlist | 3.0 | 0.5000 | -0.11 | 198.4 | 295.0 | 81.4 | 1.43 | 76.0 | 2.00 |
| this netlist | 5.5 | 0.5000 | -0.02 | 236.0 | 344.8 | 82.0 | 1.48 | 76.9 | 2.00 |

## 3. Slot unpowered (vdd_5v0 and vdd_3v3 gated off, ring up, VDD 3.3 V), pad forced through 1 kOhm

| netlist | rload | DVDD (V) | V source (V) | I into pad (uA) | V(OP gates ag) | V(b) | V(en_hvd) | V(slot vdd_5v0) | back-power (uA) | I(DVDD) (uA) | I_Q out (uA) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| this netlist | 10k | 3.0 | 0.0 | -0.00 | 3.000 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 10k | 3.0 | 1.0 | -0.00 | 3.000 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 10k | 3.0 | 3.0 | 0.00 | 3.000 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 10k | 5.5 | 0.0 | -0.00 | 5.500 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 10k | 5.5 | 1.0 | -0.00 | 5.500 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 10k | 5.5 | 5.5 | 0.00 | 5.500 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 1k | 3.0 | 0.0 | -0.00 | 3.000 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 1k | 3.0 | 1.0 | -0.00 | 3.000 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 1k | 3.0 | 3.0 | 0.00 | 3.000 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 1k | 5.5 | 0.0 | -0.00 | 5.500 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 1k | 5.5 | 1.0 | -0.00 | 5.500 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
| this netlist | 1k | 5.5 | 5.5 | 0.00 | 5.500 | 0.000 | 0.000 | 0.000 | 0.0 | 0.00 | 0.000 |
