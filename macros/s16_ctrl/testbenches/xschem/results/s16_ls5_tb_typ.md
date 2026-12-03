# s16_ls5: block testbench results

Testbench `macros/s16_ctrl/testbenches/xschem/s16_ls5_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `typ` (5: typical 27 C x supplies v3 3.0/vdd 3.0, v3 3.3/vdd 3.3, v3 3.3/vdd 5.0, v3 3.6/vdd 5.5, v3 3.0/vdd 5.5); git 454f3bd9-dirty (the working tree committed right after 454f3bd9).

Rerun: `python3 macros/s16_ctrl/testbenches/xschem/run_s16_ls5_tb.py --corners typ` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** none (ideal logic source).

## spec rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| LS-S1 | output levels, in = 0 and in = vdd3 (error vs the rail) | <= 0.1 V | 0 .. 1.051e-08 | 20 | **pass** | deck en_ctrl (Verr <= 0.1 V) |
| LS-S2 | power-up with vdd3 off: out low and out_b high (error vs the rail) | <= 0.1 V | 0 .. 1.051e-08 | 10 | **pass** | owner decision 2026-12-02 (power-up means off); schematic only |

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| LS-P1 | input threshold / vdd3 | 0.2 .. 0.8  | 0.3614 .. 0.4375 | 5 | **pass** | proposed; 0.2 .. 0.8 accepted by the coordinator (the driver is s16_mode's CMOS output); was 0.3 .. 0.7 |
| LS-P2 | static I(vdd5), both states | <= 45 nA | 0.03467 .. 0.06404 | 10 | **pass** | deck en_ctrl I_vdd5 364 nA / 8 shifters (split proposed) |
