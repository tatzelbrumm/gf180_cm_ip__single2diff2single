# Harness views of the 75 um output pad part (option (c)), from claude/l2-output-pad 16c69ca0

python3 -I scripts/harness/make_pad_views.py <16c69ca0: macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz> gf180mcu_IOPadDiff2Single <16c69ca0: macros/gf180mcu_IOPadDiff2Single/verification/split/pad/lvs_src/gf180mcu_IOPadDiff2Single_sch_lvs.spice> macros/gf180mcu_IOPadDiff2Single/harness/gf180_cm_io <rt> gf180_cm_io__asig_out=gf180_cm_io__asig_out_gutted --exclude=gf180mcu_as_sc_mcu7t3v3__
view_checks.txt: round trip XOR 0, 36/10 non-text 0, view vs source pad XOR 0. view_lvs.txt / lvs_view_*.out: 24 = 24 devices, 20 = 20 nets, Circuits match uniquely (with the PDK standard-cell netlist).
