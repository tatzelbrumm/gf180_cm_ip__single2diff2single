#!/bin/sh
# g1-devices: rerun every table (about 5 minutes on 4 cores). Needs ngspice, python3 with numpy, the PDK under $PDK_ROOT (default /foss/pdks).
# Output: docs/migration/g1-devices/data/*.csv
set -e
cd "$(dirname "$0")"
python3 run_mos.py            # item 1
python3 run_limits_check.py   # item 2 (model against the manual's spec table)
python3 run_dss.py            # item 3
python3 run_moscap.py         # item 4
python3 run_res.py            # item 5
python3 run_mismatch.py       # item 6
