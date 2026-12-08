#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Task R strip cell d2s_slot (build_strip.py): build and check.
#   - KLayout PDK DRC (all decks but antenna, then antenna) and Magic DRC (drc(full));
#   - Magic + netgen LVS against the structural reference (lvs_ref_split.py strip);
#   - netgen LVS of the Magic extraction against the design netlist d2s_slot (lvs_split.py slot, the primitives'
#     dummies from the strip's structural reference);
#   - the strip joined with the unchanged pad part (its extraction from the split check,
#     verification/split/pad/lvs_struct/) against d2s_sys;
#   - latch-up: l2-slot's lu_check.py (LU.3 / LU.4 distances, LU.7 per well);
#   - a negative test: the vinp track's Via2 at its pickup removed, LVS must fail.
#     bash scripts/l2_output_pad/check_strip.sh [--no-build]
#     (repository root; outputs in macros/gf180mcu_IOPadDiff2Single/verification/strip/, the summary in
#     verification/strip/check_strip.txt)
set -u
export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD PDK_ROOT=/foss/pdks
M=macros/gf180mcu_IOPadDiff2Single; V=$PWD/$M/verification/strip; K=$PDKPATH/libs.tech/klayout/tech
G=$M/layout/klayout/strip/d2s_slot.gds.gz; T=d2s_slot
mkdir -p $V
exec > >(sed -u "s|$PWD/||g" | tee "$V/check_strip.txt")
if [ "${1:-}" != "--no-build" ]; then
  python3 scripts/l2_output_pad/build_strip.py > $V/build.log 2>&1 || { echo "strip build failed"; exit 2; }
  grep -H "^pass\|^plan\|wrote\|failed" $V/build.log
fi
klayout -b -r $K/drc/gf180mcu.drc -rd input=$G -rd topcell=$T -rd report=$V/$T.klayout.lyrdb -rd variant=gf180mcuD \
  -rd run_mode=deep -rd threads=4 -rd decks=all,-antenna > $V/drc.log 2>&1
klayout -b -r $K/drc/gf180mcu.drc -rd input=$G -rd topcell=$T -rd report=$V/$T.antenna.lyrdb -rd variant=gf180mcuD \
  -rd run_mode=deep -rd threads=4 -rd decks=antenna > $V/antenna.log 2>&1
python3 - "$V/$T.klayout.lyrdb" "$V/$T.antenna.lyrdb" <<'EOF'
import sys, klayout.rdb as r
for f in sys.argv[1:]:
    d = r.ReportDatabase(''); d.load(f)
    print('DRC', f.split('/')[-1], {c.name(): c.num_items() for c in d.each_category() if c.num_items()})
EOF
gunzip -c $G > $V/$T.gds
python3 - "$V" "$T" <<'EOF'
import sys
sys.path.insert(0, 'scripts/primitives/passives')
import checks
o, t = sys.argv[1:3]
r = checks.magic_drc(f'{o}/{t}.gds', t, o)
print('MAGIC DRC', t, r['magic_drc_total'], r['magic_drc_style'], r['magic_drc_rules'])
EOF
python3 scripts/l2_output_pad/lvs_ref_split.py strip > /dev/null
bash macros/gf180_cm_io/scripts/lvs_magic.sh $G $T $M/netlist/layout/strip/${T}_struct.spice $T $V/lvs_struct | tail -1
PE=$PWD/$M/verification/split/pad/lvs_struct/gf180mcu_IOPadDiff2Single.ext.spc; SE=$V/lvs_struct/$T.ext.spc
LVS_STRUCT_SLOT=$PWD/$M/netlist/layout/strip python3 scripts/l2_output_pad/lvs_split.py slot $PE $SE $V/lvs_src
LVS_STRUCT_SLOT=$PWD/$M/netlist/layout/strip python3 scripts/l2_output_pad/lvs_split.py sys $PE $SE $V/sys
python3 scripts/l2_slot/lu_check.py $G > $V/lu_check.txt 2>&1
grep "^| " $V/lu_check.txt | tail -n +3 | sed "s/^/LU strip /"
# negative test: the Via2 of the vinp pickup removed -> the extraction must not match
python3 - "$V/$T.gds" "$V/neg_$T.gds" <<'EOF'
import json, sys, klayout.db as db
src, dst = sys.argv[1:3]
pl = json.load(open('macros/gf180mcu_IOPadDiff2Single/layout/klayout/strip/d2s_slot.place.json'))
ly = db.Layout(); ly.read(src); top = ly.top_cells()[0]
yv = dict(pl['east_pins'])['vinp']
xp = pl['pickups']['vinp']
win = db.Box(int((xp - 0.3) * 1000), int((yv - 0.3) * 1000), int((xp + 0.3) * 1000), int((yv + 0.3) * 1000))
li = ly.layer(38, 0)
gone = [s for s in top.shapes(li).each_overlapping(win)]
for s in gone:
    top.shapes(li).erase(s)
ly.write(dst)
print(f'NEGATIVE: removed {len(gone)} Via2 at the vinp pickup ({xp}, {yv})')
EOF
bash macros/gf180_cm_io/scripts/lvs_magic.sh $V/neg_$T.gds $T $M/netlist/layout/strip/${T}_struct.spice $T $V/lvs_negative \
  | tail -1 | sed "s/^/NEGATIVE (must be MISMATCH): /"
rm -f $V/$T.gds $V/neg_$T.gds
