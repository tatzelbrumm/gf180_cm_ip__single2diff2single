#!/bin/bash
# v8 (floor redesign, BNK, BN 12.15u CM trim) verification battery; outputs in /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8. From the macro's scripts/sim.
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/scripts/sim
export PDK_ROOT=/foss/pdks PDK=gf180mcuD USER=root
python3 /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/rangecheck_v6.py                              > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/window_vcm1p12.txt
python3 accept.py 3.0 1.12 0.65 /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/accept_3v0.json       > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/accept_3v0.txt
python3 accept.py 3.3 1.12 0.65 /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/accept_3v3.json       > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/accept_3v3.txt
python3 accept.py 5.0 1.12 0.65 /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/accept_5v0.json       > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/accept_5v0.txt
python3 accept.py 5.5 1.12 0.65 /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/accept_5v5.json       > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/accept_5v5.txt
python3 loopsweep.py 3.0,3.3,5.0,5.5 0.001p,0.5p,2p      > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/loopsweep.txt
python3 mc.py 200 3.3                                    > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/mc200_3v3.txt
python3 mc.py 200 3.0                                    > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/mc200_3v0.txt
python3 stress.py 5.5                                    > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/stress_5v5.txt
python3 crit3_own.py                                     > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/crit3_own_devices.txt
python3 vrefscan_inl.py 1.12 0.10 1.60 0.02              > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/vrefscan_inl_vcm1p12.txt
python3 devtable.py                                      > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/devtable.txt
cd /home/user/gf180_cm_ip__single2diff2single; export USER=root; python3 scripts/acceptance/run_deck.py macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml --model lincap -p dc_3v3_params dc_5v0_params dc_iref_params range_params window_3v3_params window_5v0_params ac_params ac_mm_params noise_params pd_3v3_params pd_5v0_params mm_params fault_params track_ideal_3v3_params track_ref_3v3_params track_ideal_5v0_params track_ref_5v0_params enable_params tran_params -j 4 > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/deck_lincap.log 2>&1
python3 scripts/acceptance/run_deck.py macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml --model lincap --cases /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/tranop_cases.yaml --tag tranop -j 4 > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v8/deck_tranop.log 2>&1
echo "v8 done"
