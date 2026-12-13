#!/bin/bash
# run13.sh: harness run 13 (h-harness), resumable. Base Tim's main cce0874 as committed; slot 16 = gf180_cm_slot16
# main a3e981e (pinned in s16_version). A workaround is applied only where a step stops (logged in logs/*.applied).
R=/var/tmp/run13; S=$R/tools/step.sh; C=$R/gf180mcu_ocd_chipalooza; F=$R/fixes; L=$R/logs
once () { [ -e $L/$1.applied ] || { eval "$2" > $L/$1.applied.log 2>&1 && date -u +%FT%T > $L/$1.applied; }; }
echo "== run13 (re)start $(date -u +%FT%T) uptime $(cut -d. -f1 /proc/uptime)s" >> $L/run13.out
$S submodules git submodule update --init
for st in projects setup-custom check clean-config config padframe wrappers symbols gds-slots user-id projects-gds gds-prefill; do $S $st make $st; done
# Tim's bf693ae strips KLayout CONTEXT_INFO cells with Magic 8.3.711's `gds stripglob`; this container has 8.3.706, so
# the pre-fill GDS keeps two such top cells (slots 1 and 12) and fill_all.rb stops ("multiple top cells"): strip them
once strip_context "python3 -I $R/tools/strip_context.py $C/gds/gf180mcu_ocd_chipalooza.gds.gz"
$S gds-final make gds-final
[ -s $C/gds/gf180mcu_ocd_chipalooza_final.gds.gz ] || { echo "no final GDS: stop" >> $L/run13.out; exit 1; }
echo GDSFINAL_DONE $(date -u +%T) > $L/gdsfinal.done
pgrep -f run13/tools/drc_chunks.sh >/dev/null || [ -e $R/validate/drc.done ] || setsid nohup $R/tools/drc_chunks.sh >> $R/validate/chunks/runner.log 2>&1 < /dev/null &
# extract-top as committed; only if it fails, the run 11/12 locking patch and a second try
$S extract-top make extract-top
if ! grep -q " rc=0 " $L/extract-top.status || grep -qiE "too many open files|couldn't open|can't open" $L/extract-top.log; then
  once locking "cd $C && git apply $F/PATCH_extract_top_locking.patch && git diff -- magic/run_extract_chipalooza_top.sh > $L/locking_patch_applied.diff"
  $S extract-top_locking make extract-top
fi
$S lvs-top make lvs-top
# with the delivered pads' spice read in as well (scratch only; run 12's A+), one run, then back
P=$C/dependencies/slot_16/pads
once padspice "cd $C && cp validate/run_lvs_ocd_chipalooza.sh $L/run_lvs_ocd_chipalooza.sh.orig && python3 -I $R/tools/padspice.py validate/run_lvs_ocd_chipalooza.sh $P/gf180mcu_IOPadSingle2Diff/gf180mcu_IOPadSingle2Diff.spice $P/gf180mcu_IOPadDiff2Single/gf180mcu_IOPadDiff2Single.spice && (diff $L/run_lvs_ocd_chipalooza.sh.orig validate/run_lvs_ocd_chipalooza.sh > $L/padspice_applied.diff; true)"
$S lvs-top.padspice make lvs-top
once backtoorig "cp $L/run_lvs_ocd_chipalooza.sh.orig $C/validate/run_lvs_ocd_chipalooza.sh"
for st in extract-padframe lvs-padframe; do $S $st make $st; done
echo CHAIN_DONE $(date -u +%T) > $L/chain.done
