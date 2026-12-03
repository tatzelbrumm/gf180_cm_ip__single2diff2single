# pad_ref_rb: block testbench results

Testbench `macros/pad_ref_rb/testbenches/xschem/pad_ref_rb_tb.sch`; DUT: sheet (xschem netlist of the hierarchy); conditions: `all` (60: joint corners x -40 / 27 / 125 C x supplies vdd 3.0, vdd 3.3, vdd 5.0, vdd 5.5); git 11839d6e.

Rerun: `python3 macros/pad_ref_rb/testbenches/xschem/run_pad_ref_rb_tb.py --corners all` (add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).

**Stand-ins for the neighbours:** [N-ivcm] bandgap leg: the bandgap's typical I x R_unit at the run's supply (0.7644 V at 3.0 V + 11.16 mV/V; bg_core_pd_tb, tracking.txt @ cd9e1fb1) across a copy of R_unit (4 x 36.3 um stripes of ppolyf_u_1k_6p0), its current mirrored into ivcm by a CCCS (keeps the 1 / R tracking vcm relies on).

## spec rows

| id | check | limit | min .. max over the runs | runs | result | source |
| --- | --- | --- | --- | --- | --- | --- |
| PRB-S1 | vcm (1.03 .. 1.15 V at 3.0 V, 1.03 .. 1.25 V above) (reported: margin to the nearer window edge) | >= 0 V | 0.03394 .. 0.1089 | 60 | **pass** | coordinator, docs/migration/coordinator/LIMIT_CHANGES.md; deck pad_ref_rb (vcm_3v0 / 3v3 / 5v0) |
| PRB-S2 | vref in the deck's window (cold / room / hot) (reported: margin to the nearer window edge) | >= 0 V | 0.3175 .. 0.5255 | 60 | **pass** | deck pad_ref_rb |
| PRB-S3 | vref >= 0.45 V | >= 0.45 V | 0.4695 .. 0.8033 | 60 | **pass** | INTERFACE.md |
| PRB-S4 | Ib at 3.0 / 3.3 V | <= 25 uA | 10.68 .. 10.91 | 30 | **pass** | deck pad_ref_rb (vcm_3v0 / 3v3 Ib <= 25 uA); known fail in the slot run (32.0 uA, with the bandgap core), open owner item |
| PRB-S5 | Ib at 5.0 V | <= 38 uA | 11.06 .. 11.32 | 15 | **pass** | deck pad_ref_rb (vcm_5v0 Ib <= 38 uA) |
| PRB-S6 | power-down: vcm, vref | <= 1 mV | 1.186e-05 .. 0.03316 | 120 | **pass** | deck pad_ref_rb, pd_params |
| PRB-S7 | power-down: Ib | <= 0.1 uA | 0.0005064 .. 0.01048 | 60 | **pass** | deck pad_ref_rb, pd_params (Ib <= 0.1 uA) |
