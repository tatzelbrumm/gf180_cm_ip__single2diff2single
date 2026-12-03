# vcm_rb: block testbench results

Testbench `macros/pad_ref_rb/testbenches/xschem/vcm_rb_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `all` (60: joint corners x -40 / 27 / 125 C x supplies vdd 3.0, vdd 3.3, vdd 5.0, vdd 5.5); git 454f3bd9-dirty (the working tree committed right after 454f3bd9).

Rerun: `python3 macros/pad_ref_rb/testbenches/xschem/run_vcm_rb_tb.py --corners all` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** [N-vbp] tree: a diode-connected copy of BP (8 / 4 um) fed by 2 uA; [N-ivcm] bandgap leg: the bandgap's typical I x R_unit at the run's supply (0.7644 V at 3.0 V + 11.16 mV/V; bg_core_pd_tb, tracking.txt @ cd9e1fb1) across a copy of R_unit (4 x 36.3 um stripes of ppolyf_u_1k_6p0), its current mirrored into ivcm by a CCCS (keeps the 1 / R tracking vcm relies on).

## spec rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| VCM-S1 | vcm with the tracking ivcm (1.03 .. 1.15 V at 3.0 V, 1.03 .. 1.25 V above) (reported: margin to the nearer window edge) | >= 0 V | 0.03394 .. 0.1089 | 60 | **pass** | coordinator, docs/migration/coordinator/LIMIT_CHANGES.md; deck pad_ref_rb (vcm_3v0 / 3v3 / 5v0) |
| VCM-S2 | disabled: vcm | <= 1 mV | 5.734e-06 .. 4.001e-05 | 60 | **pass** | deck pad_ref_rb, pd_params (Vcm <= 0.001 V) |

## proposed limit rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| VCM-P1 | follower error vcm - v(ivcm) | -5 .. 5 mV | -1.967 .. -0.08613 | 60 | **pass** | proposed |
| VCM-P2 | load +-0.1 uA (an upper bound of the switch and pad leakage on vcm): vcm change | -5 .. 5 mV | -3.41 .. 3.42 | 120 | **pass** | proposed; changed from the plan's +-10 uA: vcm drives gates only and the follower is not built for a DC load |
| VCM-P3 | output resistance of the follower, from the +-0.1 uA load (information) | information kOhm | 21.9 .. 34.15 | 60 | **pass** | information |
