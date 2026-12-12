# vref_s2d_rb: block testbench results

Testbench `macros/pad_ref_rb/testbenches/xschem/vref_s2d_rb_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `all` (60: joint corners x -40 / 27 / 125 C x supplies vdd 3.0, vdd 3.3, vdd 5.0, vdd 5.5); git 11839d6e.

Rerun: `python3 macros/pad_ref_rb/testbenches/xschem/run_vref_s2d_rb_tb.py --corners all` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** [N-ni] a diode-connected copy of NI (6 / 6 um nf 5) fed by 5 uA; [N-vbnc] a diode-connected copy of BNC (1 / 15 um) fed by 2 uA.

## spec rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| VRF-S1 | vref in the deck's window (cold 0.10 .. 1.15, room 0.13 .. 1.2, hot 0.37 .. 1.28 V) (reported: margin to the nearer window edge) | >= 0 V | 0.3093 .. 0.5038 | 60 | **pass** | deck pad_ref_rb (vref_cold / room / hot) |
| VRF-S2 | vref >= 0.45 V (the input pad's need) | >= 0.45 V | 0.4637 .. 0.7785 | 60 | **pass** | INTERFACE.md (accepted by g2-input-pad) |
| VRF-S3 | disabled: vref | <= 1 mV | 5.032e-12 .. 0.003811 | 60 | **pass** | deck pad_ref_rb, pd_params (Vref <= 0.001 V) |
