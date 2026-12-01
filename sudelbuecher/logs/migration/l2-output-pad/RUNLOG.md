# RUNLOG l2-output-pad (gf180mcuD migration)

Design branch `claude/l2-output-pad` of `tatzelbrumm/gf180_cm_ip__single2diff2single`.

## 2026-12-01

- 17:48 started; container had SRC_APT_FAILED / MAGIC_FAILED / NETGEN_FAILED: ran `scripts/env/repair_setup.sh` (KLayout 0.30.12,
  Magic 8.3.706, netgen 1.5.332, CACE 2.11.0, `magic+PDK tech: ok`).
- 18:15 area budget (`scripts/l2_output_pad/area_budget.py`): 13910 um2 of primitives against 7960 um2 free in the 75 um gutted pad
  (1.75 x): does not fit. Assumption A1 (split at the fold nodes x / y, pad part about 4900 um2, slot-side `d2s_frontend`
  about 9000 um2, 10 core-side nets). Coordinator informed; A1 accepted as working assumption at 17:55.
- 18:40 split netlists `netlist/split/` simulated against the source netlist at typical, 3.0 / 3.3 / 5.0 / 5.5 V: identical gain
  0.5000, INL, I_Q, PM 76.2-77.1 deg, BW 2.00 MHz (`sim_split_vs_source_tt.txt` here, `scripts/l2_output_pad/sim_split.py --ref`).
- 19:00-20:00 extra cells from the l1 generators (`scripts/l2_output_pad/cells.py`), a two-layer grid router (`router.py`) and a
  placement/routing builder (`build_pad.py`) on the cdm_right pad. First runs: 18 of 21 nets routed; failures were congestion
  around the switch cells and the ports; not finished before the pause.
- (pause: session worker restarted; account usage limit)
- 22:32 coordinator's new plan: wide pads 155 x 350 um (`gf180_cm_io__asig_out_w4_4`), whole amplifier in the pad, split dropped,
  pins as in the task file. 22:50 new floorplan (FLOORPLAN.md): about 15100 um2 of cells in EL / D / EH, fits. Glue
  `level_shift_5v` uses Metal3 (rails): replaced by glue `std_inv_2` + own 4-transistor latch (to back-annotate).
