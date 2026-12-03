#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Output pad split (option (c) by default; SPLIT_CUT=g7 for the kept G7 configuration): build both parts and check each:
#   KLayout PDK DRC (all decks but antenna, then antenna), Magic DRC (drc(full)), Magic + netgen LVS against the
#   structural reference (lvs_ref_split.py), netgen LVS of the Magic extraction against the design netlists
#   (netlist/source/, lvs_split.py) and of both parts joined against d2s_sys, latch-up (lu_block.py for the pad part,
#   l2-slot's lu_check.py for d2s_slot), and l2-slot's d2s_slot pre-check p3d2s.py when L2SLOT points at a checkout of
#   claude/l2-slot (e.g. a detached worktree).
#     [L2SLOT=<checkout of claude/l2-slot>] bash scripts/l2_output_pad/check_split.sh [--no-build]
#     (repository root; outputs in macros/gf180mcu_IOPadDiff2Single/verification/split/{pad,slot,sys}/, the summary
#     in verification/split/check_split.txt)
set -u
export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD PDK_ROOT=/foss/pdks
M=macros/gf180mcu_IOPadDiff2Single; V=$PWD/$M/verification/split; K=$PDKPATH/libs.tech/klayout/tech
declare -A G=( [pad]=$M/layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz [slot]=$M/layout/klayout/d2s_slot.gds.gz )
declare -A T=( [pad]=gf180mcu_IOPadDiff2Single [slot]=d2s_slot )
mkdir -p $V/pad $V/slot $V/sys
exec > >(sed -u "s|$PWD/||g" | tee "$V/check_split.txt")   # the summary lines, also kept next to the reports
if [ "${1:-}" != "--no-build" ]; then
  python3 scripts/l2_output_pad/split_cells.py > $V/cells.log 2>&1 || { echo "cells failed"; exit 2; }
  python3 scripts/l2_output_pad/build_split_pad.py > $V/pad/build.log 2>&1 || { echo "pad build failed"; exit 2; }
  python3 scripts/l2_output_pad/build_d2s_slot.py > $V/slot/build.log 2>&1 || { echo "slot build failed"; exit 2; }
  grep -H "^pass\|wrote" $V/pad/build.log $V/slot/build.log
fi
for p in pad slot; do
  g=${G[$p]}; t=${T[$p]}; o=$V/$p
  klayout -b -r $K/drc/gf180mcu.drc -rd input=$g -rd topcell=$t -rd report=$o/$t.klayout.lyrdb -rd variant=gf180mcuD \
    -rd run_mode=deep -rd threads=4 -rd decks=all,-antenna > $o/drc.log 2>&1
  klayout -b -r $K/drc/gf180mcu.drc -rd input=$g -rd topcell=$t -rd report=$o/$t.antenna.lyrdb -rd variant=gf180mcuD \
    -rd run_mode=deep -rd threads=4 -rd decks=antenna > $o/antenna.log 2>&1
  python3 - "$o/$t.klayout.lyrdb" "$o/$t.antenna.lyrdb" <<'EOF'
import sys, klayout.rdb as r
for f in sys.argv[1:]:
    d = r.ReportDatabase(''); d.load(f)
    print('DRC', f.split('/')[-1], {c.name(): c.num_items() for c in d.each_category() if c.num_items()})
EOF
  gunzip -c $g > $o/$t.gds
  python3 - "$o" "$t" <<'EOF'
import sys
sys.path.insert(0, 'scripts/primitives/passives')
import checks
o, t = sys.argv[1:3]
r = checks.magic_drc(f'{o}/{t}.gds', t, o)
print('MAGIC DRC', t, r['magic_drc_total'], r['magic_drc_style'], r['magic_drc_rules'])
EOF
  rm -f $o/$t.gds
  python3 scripts/l2_output_pad/lvs_ref_split.py $p > /dev/null
  bash macros/gf180_cm_io/scripts/lvs_magic.sh $g $t $M/netlist/layout/${t}_struct.spice $t $o/lvs_struct | tail -1
done
PE=$V/pad/lvs_struct/gf180mcu_IOPadDiff2Single.ext.spc; SE=$V/slot/lvs_struct/d2s_slot.ext.spc
python3 scripts/l2_output_pad/lvs_split.py pad $PE $SE $V/pad/lvs_src
python3 scripts/l2_output_pad/lvs_split.py slot $PE $SE $V/slot/lvs_src
python3 scripts/l2_output_pad/lvs_split.py sys $PE $SE $V/sys
python3 scripts/l2_output_pad/lu_block.py ${G[pad]} gf180mcu_IOPadDiff2Single > $V/pad/lu_block.txt 2>&1
grep "^| [a-z]" $V/pad/lu_block.txt | sed "s/^/LU pad /"
python3 scripts/l2_slot/lu_check.py ${G[slot]} > $V/slot/lu_check.txt 2>&1
grep "^| " $V/slot/lu_check.txt | tail -n +3 | sed "s/^/LU slot /"
if [ -n "${L2SLOT:-}" ]; then
  G_ABS=$(realpath ${G[slot]})
  (cd "$L2SLOT" && python3 scripts/l2_slot/p3d2s.py "$G_ABS") > $V/slot/p3d2s.json 2>&1
  tail -1 $V/slot/p3d2s.json
fi
