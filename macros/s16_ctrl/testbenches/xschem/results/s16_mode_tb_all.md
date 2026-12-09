# s16_mode: block testbench results

Testbench `macros/s16_ctrl/testbenches/xschem/s16_mode_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `all` (45: joint corners x -40 / 27 / 125 C x supplies v3 3.0, v3 3.3, v3 3.6); git 11839d6e.

Rerun: `python3 macros/s16_ctrl/testbenches/xschem/run_s16_mode_tb.py --corners all` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** none (ideal logic sources).

## spec rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| MOD-S1 | outputs in the wrong logic state (256 states x 8 outputs) | <= 0  | 0 .. 0 | 45 | **pass** | mode definition, s16_ctrl.spice header / CONTROL_PINLIST.md (IHP slot 7 modes) |
| MOD-S2 | output level error (high vs vdd3, low vs 0) | <= 0.1 V | 0.004631 .. 0.008487 | 45 | **pass** | deck en_ctrl (Verr <= 0.1 V) |
| MOD-S3 | static I(vdd3), worst of the 256 states (DC operating points) | <= 240 nA | 0.2243 .. 80.13 | 45 | **pass** | deck en_ctrl (I_vdd3 <= 240 nA) |
