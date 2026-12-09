# Evidence: transients with the PDK form of cap_nmos_06v0 (session l2-input-pad, task V, 4 Dec)

run_subset.sh step 6: run_deck.py gf180mcu_IOPadSingle2Diff.yaml --model design --tag tran -p tran_params__S27 enable_params__S30, timeout 1800 s, started 2026-12-04T16:21:07, killed by the timeout 16:51:07 (no summary written).

S30 (enable, schematic, typical / typical R / 27 C / 3.0 V): transient aborted; data line '0.999999 0 0' (the bench's failure markers). ngspice stderr:
```
doAnalyses: TRAN:  Timestep too small; time = 3.04366e-10, timestep = 6.25e-21: trouble with node "vcm#branch"
tran simulation(s) aborted
```

S27 (settling, schematic, typical / typical R / 27 C / 3.0 V, cload 0.5): no end within 30 min (killed by the timeout).

rcx, the enable case typical / typical R / -40 C / 3.0 V (the stopped full-grid probe's first enable case), ngspice run directly with the PDK form: no end in 40 min (started 16:11:27, stopped 16:51); the same case with the charge form: 17 s, enable time 0.976 us, vd_end 0.500 V.
