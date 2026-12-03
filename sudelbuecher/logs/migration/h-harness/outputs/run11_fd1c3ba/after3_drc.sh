# waits for chain3 (extract/lvs padframe), then runs drc-final (run 11)
R=/var/tmp/run11
until [ -e $R/logs/chain3.done ]; do sleep 30; done
bash $R/tools/step.sh drc-final make drc-final
echo DRC_DONE $(date -u +%T) > $R/logs/drc.done
