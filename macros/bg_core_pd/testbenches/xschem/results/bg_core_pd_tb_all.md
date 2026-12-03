# bg_core_pd: block testbench results

Testbench `macros/bg_core_pd/testbenches/xschem/bg_core_pd_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `all` (60: joint corners x -40 / 27 / 125 C x supplies vdd 3.0, vdd 3.3, vdd 5.0, vdd 5.5); git 454f3bd9-dirty (the working tree committed right after 454f3bd9).

Rerun: `python3 macros/bg_core_pd/testbenches/xschem/run_bg_core_pd_tb.py --corners all` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** [N1] readout: copies of PB (24 / 4 um nf 4) and PBC (12 / 1 um nf 2) on vpg / vpc into R_unit, the pads' unit resistor (4 x 36.3 um stripes of ppolyf_u_1k_6p0): v(rd) = I x R_unit.

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| BG-P1 | disabled: supply current of the core | <= 10 nA | 0.01934 .. 0.1442 | 60 | **pass** | INTERFACE.md section 3 (disabled = 0); number proposed |

## regression (not a spec) rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| BG-R1 | I x R_unit, every run (0.754 .. 0.802 V) | 0.73 .. 0.83 V | 0.7539 .. 0.8029 | 60 | **pass** | results/tracking.txt @ cd9e1fb1 (I x R_unit 0.7538 .. 0.8021 V) and dist_corners_bg.txt @ cd9e1fb1 |
| BG-R2 | I x R_unit over temperature (-40 / 125 C vs 27 C), per corner and supply (source -1.56 .. +0.82 %) | -2 .. 1.5 % | -1.543 .. 0.8038 | 40 | **pass** | results/tracking.txt @ cd9e1fb1 (I x R_unit 0.7538 .. 0.8021 V) and dist_corners_bg.txt @ cd9e1fb1; window from its V_bg column over all corners (-1.56 .. +0.82 %); the plan's 1.5 % came from the typical corner only |
| BG-R3 | I x R_unit, supply 3.0 -> 5.5 V | -5 .. 5 % | 3.73 .. 3.879 | 15 | **pass** | results/tracking.txt @ cd9e1fb1 (I x R_unit 0.7538 .. 0.8021 V) and dist_corners_bg.txt @ cd9e1fb1; +3.6 .. +3.8 % there |
| BG-R4 | start-up: 90 % of the final I x R_unit after the 1 us ramp ends | <= 2 us | -0.4944 .. 1.37 | 60 | **pass** | results/startup_psrr.txt @ 02a1852d (90 % within -0.41 .. +0.58 us of the ramp end) |
