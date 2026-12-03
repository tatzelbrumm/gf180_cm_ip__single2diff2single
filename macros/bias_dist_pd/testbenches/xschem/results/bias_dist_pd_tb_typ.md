# bias_dist_pd: block testbench results

Testbench `macros/bias_dist_pd/testbenches/xschem/bias_dist_pd_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `typ` (4: typical 27 C x supplies vdd 3.0, vdd 3.3, vdd 5.0, vdd 5.5); git 11839d6e.

Rerun: `python3 macros/bias_dist_pd/testbenches/xschem/run_bias_dist_pd_tb.py --corners typ` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** [N1] OA core: diode-connected copies of P0 (4 / 4 um) and P0C (1 / 1 um) fed by the unit current 0.244 uA, SVPG as a resistor to vdd (1 TOhm on / 1 kOhm off); [N2] bandgap core: copies of PB (24 / 4 um nf 4) and PBC (12 / 1 um nf 2) fed by 5 uA, vpc_bg = vpg_bg - 0.38 V.

## spec rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| DI-S1 | ivcm from the bandgap leg in every state (both selections, all enables): >= 4 uA | >= 4 uA | 5.001 .. 5.005 | 64 | **pass** | SUMMARY section 0 item 2 (the bandgap makes vcm whenever the slot is enabled) |

## IHP original rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| DI-I1 | truth table: a leg with enk_b = 1 is off (16 states x 3 legs) | <= 1 nA | 0.002199 .. 0.004977 | 96 | **pass** | IHP macros/bias_dist_pd/testbenches/spice/tb_truth.spice (function); 1 nA proposed |
| DI-I2 | truth table: a leg with enk_b = 0 carries its full current (vs all on), +-1 % | -1 .. 1 % | 0 .. 0 | 96 | **pass** | IHP tb_truth.spice (function); 1 % proposed |

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| DI-P1 | OA legs: iout / (20 x unit) - 1 | -3 .. 3 % | -0.0252 .. -0.01885 | 12 | **pass** | proposed (PO = 20 x P0) |
| DI-P2 | BG legs: iout / 5 uA - 1 (PB0..2 = PB) | -3 .. 3 % | 0.0034 .. 0.0304 | 12 | **pass** | proposed (1 : 1 copy) |
| DI-P3 | compliance: i(1.4 V) / i(0.7 V) - 1, OA and BG legs and ivcm | -1 .. 1 % | -0.1461 .. 0 | 12 | **pass** | INTERFACE.md (iref pin 0.7 .. 1.4 V); 1 % proposed |
| DI-P4 | leg to leg (systematic): max / min - 1 of iout0..2 | <= 0.5 % | 0 .. 0 | 8 | **pass** | proposed |

## regression (not a spec) rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| DI-R1 | supply 3.0 -> 5.5 V, OA and BG legs (with ideal stand-in inputs) | -2 .. 2 % | 0.006354 .. 0.027 | 2 | **pass** | results/dist_corners_oa.txt @ cd9e1fb1 (legs 4.099 .. 6.035 uA, typical 27 C 3.3 V 4.879 uA, 20 units each) (+0.3 .. +1.4 % with the core) |
