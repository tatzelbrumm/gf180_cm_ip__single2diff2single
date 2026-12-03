# s16_ctrl: block testbench results

Testbench `macros/s16_ctrl/testbenches/xschem/s16_ctrl_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `all` (75: joint corners x -40 / 27 / 125 C x supplies v3 3.0/vdd 3.0, v3 3.3/vdd 3.3, v3 3.3/vdd 5.0, v3 3.6/vdd 5.5, v3 3.0/vdd 5.5); git 11839d6e.

Rerun: `python3 macros/s16_ctrl/testbenches/xschem/run_s16_ctrl_tb.py --corners all` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** none (ideal sources; the switch nets are held by sources at two voltage patterns).

## spec rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| CT-S1 | per mode, net current not explained by the switches the mode table closes (an unexpectedly closed switch leaves microamps) | <= 100 nA | 1.355e-11 .. 0.1667 | 675 | **pass** | mode table (s16_ctrl.spice header; slot_modes.py modes) |
| CT-S2 | logic outputs (en_3v3 .. bs5_b) vs expected rail, every mode | <= 0.1 V | 5.671e-09 .. 6.634e-08 | 675 | **pass** | deck en_ctrl (Verr <= 0.1 V) |
| CT-S3 | static I(vdd3), every mode | <= 240 nA | 0.2197 .. 94.74 | 675 | **pass** | deck en_ctrl (I_vdd3 <= 240 nA) |
| CT-S4 | static I(vdd5), every mode | <= 364 nA | 0.3116 .. 69.2 | 675 | **pass** | deck en_ctrl (I_vdd5 <= 364 nA) |
| CT-S5 | enable -> en_3v3 rising delay | <= 40 ns | 0.1706 .. 1.15 | 75 | **pass** | deck en_ctrl (td_on <= 40 ns) |
| CT-S6 | enable -> en_3v3 falling delay | <= 410 ns | 0.332 .. 1.905 | 75 | **pass** | deck en_ctrl (disable <= 410 ns) |
| CT-S7 | enable rule: en_3v3 with vdd3 off or vdd5 off | <= 0.1 V | -1.424e-11 .. 4.886e-08 | 150 | **pass** | INTERFACE.md section 2 (enable rule) |

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| CT-P1 | on-resistance of the closed switches (near 1.1 / 1.15 / 0.6 V) | <= 5 kOhm | 0.6745 .. 5.982 | 2400 | **FAIL** (49 of 2400) | proposed (a closed switch reading open fails here) |
| CT-P2 | all switches open (disabled), >= 1 V across each: largest net current | <= 1 nA | 0.006247 .. 0.01484 | 75 | **pass** | proposed |

## Failing runs (first 40)

| id | corner | temp | supplies | value |
| --- | --- | --- | --- | --- |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5723.7 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5564.2 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5982.3 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5723.7 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5564.2 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5982.3 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5723.7 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5564.2 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5982.3 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5677.1 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5608.5 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5982.3 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5723.7 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5564.2 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5632.2 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5712.9 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5982.3 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5413.9 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5620.2 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5982.3 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5723.7 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5564.2 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5723.7 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5564.2 |
| CT-P1 | ss | 125 | v3=3.0 vdd=3.0 | 5982.3 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5130.1 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5000.3 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5333.1 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5130.1 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5000.3 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5333.1 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5130.1 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5000.3 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5333.1 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5095.8 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5033.7 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5333.1 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5130.1 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5000.3 |
| CT-P1 | sf | 125 | v3=3.0 vdd=3.0 | 5062.2 |
