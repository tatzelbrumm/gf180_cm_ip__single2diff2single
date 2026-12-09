# ESD deck of gf180mcu_IOPadSingle2Diff (task V row 8) - representative subset, owner 4 Dec

`gf180mcu_IOPadSingle2Diff_esd.yaml`: HBM and CDM transients of the delivered pad with the pad library's protection devices.
**Representative subset, owner 4 Dec** ("a few dozen, not 6000+"): 24 cases for this pad.

| Parameter | Stress | Cases |
| --- | --- | --- |
| `hbm_dvss`, `hbm_dvss_wc` | HBM +-2 kV, pad against DVSS | typical on views schematic and pexc (4); worst clamp corner ss / res_ff / 125 C on schematic (2) |
| `hbm_dvdd`, `hbm_dvdd_wc` | HBM +-2 kV, pad against DVDD | as above |
| `hbm_vss`, `hbm_vss_wc` | HBM +-2 kV, pad against VSS | as above |
| `cdm`, `cdm_wc` | field-induced CDM +-500 V, pad discharged | as above |

Files: testbench schematics `templates_esd/`; DUT netlists `netlist_esd/schematic/` (written by CACE from the
migration sheets) and `netlist_esd/pexc/` (C-only extraction of the delivered GDS, `scripts/esd/prep_pexc.py`);
results `results/gf180mcu_IOPadSingle2Diff_esd/summary.md` with the per-case files in `results/gf180mcu_IOPadSingle2Diff_esd/cases/`.

Rerun (from the repository root; runs the eight parameters one after another, stops any transient that runs
longer than 300 s, as for the committed results, then collects):

    scripts/esd/run_esd_deck.sh gf180mcu_IOPadSingle2Diff

The same deck without the time limit, from this folder (some transients then run for hours, ESD_V8.md section 6):

    PDK_ROOT=$PDK_ROOT PDK=gf180mcuD cace gf180mcu_IOPadSingle2Diff_esd.yaml -s schematic -p <parameter> --no-plot
    python3 -I ../../../../scripts/esd/esd_collect.py .   # keeps the latest run of each parameter

Bench, assumptions, ratings with their PDK sources, what the models cannot show (snapback, thermal failure, oxide
breakdown) and the results: `docs/migration/g1-pad-devices/ESD_V8.md`.
