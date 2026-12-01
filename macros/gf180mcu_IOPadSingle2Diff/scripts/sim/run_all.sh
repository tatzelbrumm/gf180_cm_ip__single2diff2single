#!/bin/bash
# Reruns every simulation cited in docs/migration/g2-input-pad/SUMMARY.md. Usage: run_all.sh <output folder>
# Needs ngspice and the gf180mcuD PDK at /foss/pdks/gf180mcuD. About 15 minutes on 4 cores.
set -e
O=${1:?output folder}; mkdir -p "$O"; cd "$(dirname "$0")"
python3 char_devices.py                                   > "$O/char_devices.txt"
python3 devtable.py                                       > "$O/devtable.txt"
python3 loopsweep.py 3.0,3.3,5.0,5.5 0.001p,0.5p,2p       > "$O/loopsweep.txt"
python3 grid.py 3.0 typical,ss,ff,sf,fs -40,27,125 0.9,1.0,1.1,1.2 0.6,0.8,1.0 > "$O/grid_3v0.txt"
python3 grid.py 3.3 typical,ss,ff,sf,fs -40,27,125 1.1,1.2,1.3 0.8,1.0,1.2     > "$O/grid_3v3.txt"
python3 grid.py 5.0 typical,ss,ff,sf,fs -40,27,125 1.2,1.6,2.0,2.4 1.0,1.6,2.0 > "$O/grid_5v0.txt"
python3 grid.py 5.5 typical,ss,ff,sf,fs -40,27,125 1.2,1.6,2.0,2.4 1.0,1.6,2.0 > "$O/grid_5v5.txt"
python3 stress.py 5.5                                     > "$O/stress_5v5.txt"
python3 crit3.py                                          > "$O/crit3.txt"
python3 crit3_own.py                                      > "$O/crit3_own_devices.txt"
python3 mc.py 200 3.3                                     > "$O/mc200_3v3.txt"
python3 mc.py 200 3.0                                     > "$O/mc200_3v0.txt"
python3 accept.py 3.3 1.2 1.0 "$O/accept_3v3.json"        > "$O/accept_3v3.txt"
python3 accept.py 3.0 1.1 1.0 "$O/accept_3v0.json"        > "$O/accept_3v0.txt"
python3 accept.py 5.0 1.6 1.6 "$O/accept_5v0.json"        > "$O/accept_5v0.txt"
python3 accept.py 5.5 1.6 1.6 "$O/accept_5v5.json"        > "$O/accept_5v5.txt"
python3 track.py 3.3 1.2 1.0 "$O/track_3v3.json"          > "$O/track_3v3.txt"
python3 track.py 3.0 1.1 1.0 "$O/track_3v0.json"          > "$O/track_3v0.txt"
python3 track.py 5.5 1.6 1.6 "$O/track_5v5.json"          > "$O/track_5v5.txt"
python3 vcmscan.py 0.45,1.0                              > "$O/vcmscan.txt"
rm -rf run
echo "all done"
