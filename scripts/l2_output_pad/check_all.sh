#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Build the output pad layout and check it: KLayout PDK DRC, connectivity against the router's terminals (KLayout),
# Magic + netgen LVS against the structural reference (DVSS and VSS separate: the DVSS cells stand in ISOSUB regions).
#   bash scripts/l2_output_pad/check_all.sh [--no-build]     (repository root; outputs in macros/gf180mcu_IOPadDiff2Single/verification/)
set -u
export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD PDK_ROOT=/foss/pdks
M=macros/gf180mcu_IOPadDiff2Single; T=gf180mcu_IOPadDiff2Single; G=$M/layout/klayout/$T.gds.gz; V=$M/verification
mkdir -p $V/drc $V/lvs
if [ "${1:-}" != "--no-build" ]; then
  python3 scripts/l2_output_pad/build_wide.py > $V/build.log 2>&1 || { echo "build failed"; tail $V/build.log; exit 2; }
  grep -i "pass\|wrote" $V/build.log
fi
python3 scripts/l2_output_pad/lvs_ref.py > /dev/null
K=$PDKPATH/libs.tech/klayout/tech
klayout -b -r $K/drc/gf180mcu.drc -rd input=$G -rd topcell=$T -rd report=$V/drc/$T.klayout.lyrdb -rd variant=gf180mcuD \
  -rd run_mode=deep -rd threads=4 -rd decks=all,-antenna > $V/drc/$T.drc.log 2>&1
python3 -c "
import klayout.rdb as r; d=r.ReportDatabase(''); d.load('$V/drc/$T.klayout.lyrdb')
print('DRC', {c.name(): c.num_items() for c in d.each_category() if c.num_items()})"
python3 scripts/l2_output_pad/conn_check.py 2>&1 | grep "^OPEN\|^SHORT\|not probed" | sed "s/^/CONN /"
bash macros/gf180_cm_io/scripts/lvs_magic.sh $G $T $M/netlist/layout/${T}_struct.spice $T $V/lvs/$T.magic.lvs | tail -1
