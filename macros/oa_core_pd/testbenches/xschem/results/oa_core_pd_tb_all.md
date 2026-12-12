# oa_core_pd: block testbench results

Testbench `macros/oa_core_pd/testbenches/xschem/oa_core_pd_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `all` (60: joint corners x -40 / 27 / 125 C x supplies vdd 3.0, vdd 3.3, vdd 5.0, vdd 5.5); git 454f3bd9-dirty (the working tree committed right after 454f3bd9).

Rerun: `python3 macros/oa_core_pd/testbenches/xschem/run_oa_core_pd_tb.py --corners all` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** [N1] readout: copies of P0 (pfet 4 / 4 um) and P0C (1 / 1 um) on vpg / vpc into an ammeter at 2.0 V (the unit current a bias_dist_pd leg copies 20 x).

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| OA-P1 | disabled: supply current of the core | <= 10 nA | 0.01496 .. 0.07655 | 60 | **pass** | INTERFACE.md section 3 (disabled = 0); number proposed |
| OA-P2 | disabled: vdd - vpg (SVPG holds the mirror off) | <= 50 mV | 8.65e-05 .. 0.0008806 | 60 | **pass** | sheet note (SVPG pulls vpg to vdd); number proposed |

## regression (not a spec) rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| OA-R1 | unit current, typical 27 C 3.3 V (4.879 uA / 20 = 0.2440 uA) +- 5 % | 0.2318 .. 0.2562 uA | 0.244 .. 0.244 | 1 | **pass** | results/dist_corners_oa.txt @ cd9e1fb1 (legs 4.099 .. 6.035 uA, typical 27 C 3.3 V 4.879 uA, 20 units each) |
| OA-R2 | unit current, every run (0.205 .. 0.302 uA, 5 % margin) | 0.195 .. 0.317 uA | 0.2045 .. 0.3018 | 60 | **pass** | results/dist_corners_oa.txt @ cd9e1fb1 (legs 4.099 .. 6.035 uA, typical 27 C 3.3 V 4.879 uA, 20 units each) |
| OA-R3 | unit current, supply 3.0 -> 5.5 V (per corner / temperature) | -2.5 .. 2.5 % | 0.4293 .. 1.346 | 15 | **pass** | results/dist_corners_oa.txt @ cd9e1fb1 (legs 4.099 .. 6.035 uA, typical 27 C 3.3 V 4.879 uA, 20 units each); +0.3 .. +1.4 % there |
| OA-R4 | start-up: 90 % of the final unit current, after the 1 us ramp ends | <= 2 us | -0.4344 .. 0.19 | 60 | **pass** | results/startup_psrr.txt @ 02a1852d (90 % within -0.41 .. +0.58 us of the ramp end) |
