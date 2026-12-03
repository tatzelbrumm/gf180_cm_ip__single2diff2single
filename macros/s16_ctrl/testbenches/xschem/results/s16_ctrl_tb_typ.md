# s16_ctrl: block testbench results

Testbench `macros/s16_ctrl/testbenches/xschem/s16_ctrl_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `typ` (5: typical 27 C x supplies v3 3.0/vdd 3.0, v3 3.3/vdd 3.3, v3 3.3/vdd 5.0, v3 3.6/vdd 5.5, v3 3.0/vdd 5.5); git 454f3bd9-dirty (the working tree committed right after 454f3bd9).

Rerun: `python3 macros/s16_ctrl/testbenches/xschem/run_s16_ctrl_tb.py --corners typ` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** none (ideal sources; the switch nets are held by sources at two voltage patterns).

## spec rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| CT-S1 | per mode, net current not explained by the switches the mode table closes (an unexpectedly closed switch leaves microamps) | <= 100 nA | 0.002688 .. 0.1333 | 45 | **pass** | mode table (s16_ctrl.spice header; slot_modes.py modes) |
| CT-S2 | logic outputs (en_3v3 .. bs5_b) vs expected rail, every mode | <= 0.1 V | 8.633e-09 .. 1.051e-08 | 45 | **pass** | deck en_ctrl (Verr <= 0.1 V) |
| CT-S3 | static I(vdd3), every mode | <= 240 nA | 0.2357 .. 0.3696 | 45 | **pass** | deck en_ctrl (I_vdd3 <= 240 nA) |
| CT-S4 | static I(vdd5), every mode | <= 364 nA | 0.3179 .. 0.6053 | 45 | **pass** | deck en_ctrl (I_vdd5 <= 364 nA) |
| CT-S5 | enable -> en_3v3 rising delay | <= 40 ns | 0.3489 .. 0.7149 | 5 | **pass** | deck en_ctrl (td_on <= 40 ns) |
| CT-S6 | enable -> en_3v3 falling delay | <= 410 ns | 0.7905 .. 1.094 | 5 | **pass** | deck en_ctrl (disable <= 410 ns) |
| CT-S7 | enable rule: en_3v3 with vdd3 off or vdd5 off | <= 0.1 V | -2.962e-12 .. 8.903e-09 | 10 | **pass** | INTERFACE.md section 2 (enable rule) |

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| CT-P1 | on-resistance of the closed switches (near 1.1 / 1.15 / 0.6 V) | <= 10 kOhm | 1 .. 3.203 | 160 | **pass** | proposed; 10 kOhm accepted by the coordinator (loads are gates and the 50 kOhm bus resistors); was 5 kOhm |
| CT-P2 | all switches open (disabled), >= 1 V across each: largest net current | <= 1 nA | 0.006568 .. 0.01467 | 5 | **pass** | proposed |
