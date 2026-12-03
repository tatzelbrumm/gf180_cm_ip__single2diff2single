# bypass_rb: block testbench results

Testbench `macros/pad_ref_rb/testbenches/xschem/bypass_rb_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `all` (15: joint corners x -40 / 27 / 125 C x supplies vdd 0); git 11839d6e.

Rerun: `python3 macros/pad_ref_rb/testbenches/xschem/run_bypass_rb_tb.py --corners all` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** none.

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| BYP-P1 | C at vcm / design (1.220 pF) - 1 | -20 .. 20 % | -10 .. 10 | 15 | **pass** | proposed (design value from the PDK model, typical) |
| BYP-P2 | C at vref / design (2.658 pF) - 1 | -20 .. 20 % | -10 .. 10 | 15 | **pass** | proposed |
