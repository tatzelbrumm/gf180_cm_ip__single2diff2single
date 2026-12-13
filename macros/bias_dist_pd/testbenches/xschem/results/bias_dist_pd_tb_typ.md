# bias_dist_pd: block testbench results

Testbench `macros/bias_dist_pd/testbenches/xschem/bias_dist_pd_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `typ` (4: typical 27 C x supplies vdd 3.0, vdd 3.3, vdd 5.0, vdd 5.5); git migration-20261202T2113-979-gd86fbc7b-dirty.

Rerun: `python3 macros/bias_dist_pd/testbenches/xschem/run_bias_dist_pd_tb.py --corners typ` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** [N1] OA core: diode-connected copies of P0 (4 / 4 um) and P0C (1 / 1 um) fed by the unit current 0.244 uA; [N2] bandgap core: copies of PB (24 / 4 um nf 4) and PBC (12 / 1 um nf 2) fed by 5 uA, vpc_bg = vpg_bg - 0.38 V.

## spec rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| DI-S3 | ivcm = the bandgap leg in every case (owner 13 Dec): i / 5 uA - 1 | -3 .. 3 % | 0.015 .. 0.0986 | 32 | **pass** | owner 13 Dec 07:55: the bandgap runs whenever the replica runs; vcm from the bandgap |
| DI-S2 | mixed codes: each channel equals its source's value from the on_* cases, +-0.5 % | -0.5 .. 0.5 % | 0 .. 0.005125 | 28 | **pass** | S16_SWITCH_MATRIX_MODES section 4 (each channel its own leg; no sharing) |

## IHP original rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| DI-I1 | off: output switches open (irb, s2d_iref, d2s_iref), IREF none, receivers disabled | <= 1 nA | 0.0022 .. 0.02927 | 28 | **pass** | IHP macros/bias_dist_pd/testbenches/spice/tb_truth.spice (function); 1 nA proposed |

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| DI-P1 | OA legs (all channels on OA, IREF on OA; ivcm excluded): i / (20 x unit) - 1 | -3 .. 3 % | -0.03443 .. -0.01352 | 16 | **pass** | proposed (PO = 20 x P0) |
| DI-P2 | BG legs (all channels on BG, IREF on BG): i / 5 uA - 1 | -3 .. 3 % | 0.0032 .. 0.0988 | 20 | **pass** | proposed (1 : 1 copy of PB / PBC) |
| DI-P5 | receiver legs (harness h0 / h1, external e; 5 uA in): i / 5 uA - 1 | -3 .. 3 % | -2.3 .. 2.294 | 24 | **pass** | proposed (MPR / MPRC 1 : 1 with the leg) |
| DI-P3 | compliance: i(1.4 V) / i(0.7 V) - 1, OA / BG / harness legs and ivcm | -1 .. 1 % | -0.1459 .. 0 | 24 | **pass** | INTERFACE.md (iref pin 0.7 .. 1.4 V); 1 % proposed |

## regression (not a spec) rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| DI-R1 | supply 3.0 -> 5.5 V, OA / BG / harness legs (ideal stand-in inputs) | -2 .. 2 % | 0.01455 .. 4.702 | 3 | **FAIL** (1 of 3) | results/dist_corners_oa.txt @ cd9e1fb1 (legs 4.099 .. 6.035 uA, typical 27 C 3.3 V 4.879 uA, 20 units each) (+0.3 .. +1.4 % with the core) |

## Failing runs (first 40)

| id | corner | temp | supplies | value |
| --- | --- | --- | --- | --- |
| DI-R1 | typical | 27 | vdd=5.5 | 0.04702 |
