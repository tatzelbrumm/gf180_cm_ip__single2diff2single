# s16_ls5: block testbench results

Testbench `macros/s16_ctrl/testbenches/xschem/s16_ls5_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `all` (75: joint corners x -40 / 27 / 125 C x supplies v3 3.0/vdd 3.0, v3 3.3/vdd 3.3, v3 3.3/vdd 5.0, v3 3.6/vdd 5.5, v3 3.0/vdd 5.5); git 11839d6e.

Rerun: `python3 macros/s16_ctrl/testbenches/xschem/run_s16_ls5_tb.py --corners all` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** none (ideal logic source).

## spec rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| LS-S1 | output levels, in = 0 and in = vdd3 (error vs the rail) | <= 0.1 V | 0 .. 6.634e-08 | 300 | **pass** | deck en_ctrl (Verr <= 0.1 V) |
| LS-S2 | power-up with vdd3 off: out low and out_b high (error vs the rail) | <= 0.1 V | 0 .. 6.634e-08 | 150 | **pass** | owner decision 2026-12-02 (power-up means off); schematic only |

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| LS-P1 | input threshold / vdd3 | 0.3 .. 0.7  | 0.2826 .. 0.4825 | 75 | **FAIL** (2 of 75) | proposed |
| LS-P2 | static I(vdd5), both states | <= 45 nA | 0.03387 .. 8.638 | 150 | **pass** | deck en_ctrl I_vdd5 364 nA / 8 shifters (split proposed) |

## Failing runs (first 40)

| id | corner | temp | supplies | value |
| --- | --- | --- | --- | --- |
| LS-P1 | fs | 125 | v3=3.0 vdd=3.0 | 0.29455 |
| LS-P1 | fs | 125 | v3=3.3 vdd=3.3 | 0.28258 |
