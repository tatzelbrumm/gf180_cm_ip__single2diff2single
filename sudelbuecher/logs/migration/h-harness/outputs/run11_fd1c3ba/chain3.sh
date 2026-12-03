# step 3 of run 11: gds-final, then the extraction and LVS steps (with the scratch-only locking patch); drc-final
# is started separately afterwards
R=/var/tmp/run11; S=$R/tools/step.sh; C=$R/gf180mcu_ocd_chipalooza
$S gds-final make gds-final
echo GDSFINAL_DONE $(date -u +%T) > $R/logs/gdsfinal.done
( cd $C && git apply $R/logs/PATCH_extract_top_locking.patch && git diff -- magic/run_extract_chipalooza_top.sh > $R/logs/locking_patch_applied.diff )
for st in extract-top lvs-top; do $S $st make $st; done
echo TOP_DONE $(date -u +%T) > $R/logs/top.done
for st in extract-padframe lvs-padframe; do $S $st make $st; done
echo CHAIN3_DONE $(date -u +%T) > $R/logs/chain3.done
