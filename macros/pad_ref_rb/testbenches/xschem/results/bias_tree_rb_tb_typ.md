# bias_tree_rb: block testbench results

Testbench `macros/pad_ref_rb/testbenches/xschem/bias_tree_rb_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `typ` (4: typical 27 C x supplies vdd 3.0, vdd 3.3, vdd 5.0, vdd 5.5); git 454f3bd9-dirty (the working tree committed right after 454f3bd9).

Rerun: `python3 macros/pad_ref_rb/testbenches/xschem/run_bias_tree_rb_tb.py --corners typ` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** none (iref is an ideal 5 uA source).

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| TR-P1 | disabled: ni (TDN pulls it to vss) | <= 10 mV | 1.418e-05 .. 1.674e-05 | 4 | **pass** | proposed |
| TR-P2 | disabled: supply current | <= 10 nA | 0.01256 .. 0.02448 | 4 | **pass** | INTERFACE.md section 3 (disabled = 0); number proposed |
| TR-P3 | disabled: vdd - vbp and vbnc (information: the tree has no pull on them; vcm / vref have their own pull-downs, VCM-S2 / VRF-S3) | information V | 0.3476 .. 0.4373 | 8 | **pass** | information; the plan's proposed 10 mV rail check on vbp / vbnc is dropped (no pull in the design) |

## regression (not a spec) rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| TR-R1 | ni (0.795 .. 1.170 V in the source run) | 0.75 .. 1.23 V | 1.001 .. 1.001 | 4 | **pass** | bias_tree_rb_tb, its first all-corner run @ 11839d6e (sheet = the block as committed there) |
| TR-R2 | vdd - vbp (0.982 .. 1.383 V) | 0.93 .. 1.45 V | 1.196 .. 1.202 | 4 | **pass** | bias_tree_rb_tb, its first all-corner run @ 11839d6e (sheet = the block as committed there) |
| TR-R3 | vbnc (1.299 .. 1.811 V) | 1.23 .. 1.9 V | 1.524 .. 1.551 | 4 | **pass** | bias_tree_rb_tb, its first all-corner run @ 11839d6e (sheet = the block as committed there) |
| TR-R4 | supply current, enabled (4.03 .. 4.33 uA) | 3.8 .. 4.6 uA | 4.049 .. 4.249 | 4 | **pass** | bias_tree_rb_tb, its first all-corner run @ 11839d6e (sheet = the block as committed there) |
