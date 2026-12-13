#!/bin/bash
# v6 (floor redesign) verification battery; outputs in /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6. From the macro's scripts/sim.
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/scripts/sim
export PDK_ROOT=/foss/pdks PDK=gf180mcuD USER=root
python3 /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/rangecheck_v6.py                              > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/window_vcm1p12.txt
python3 accept.py 3.0 1.12 0.65 /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/accept_3v0.json       > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/accept_3v0.txt
python3 accept.py 3.3 1.12 0.65 /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/accept_3v3.json       > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/accept_3v3.txt
python3 accept.py 5.0 1.12 0.65 /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/accept_5v0.json       > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/accept_5v0.txt
python3 accept.py 5.5 1.12 0.65 /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/accept_5v5.json       > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/accept_5v5.txt
python3 loopsweep.py 3.0,3.3,5.0,5.5 0.001p,0.5p,2p      > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/loopsweep.txt
python3 mc.py 200 3.3                                    > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/mc200_3v3.txt
python3 mc.py 200 3.0                                    > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/mc200_3v0.txt
python3 stress.py 5.5                                    > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/stress_5v5.txt
python3 crit3_own.py                                     > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/crit3_own_devices.txt
python3 vrefscan_inl.py 1.12 0.10 1.60 0.02              > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/vrefscan_inl_vcm1p12.txt
python3 devtable.py                                      > /home/user/sudel/sudelbuecher/logs/migration/g2-input-pad/floor/v6/devtable.txt
echo "v6 done"
