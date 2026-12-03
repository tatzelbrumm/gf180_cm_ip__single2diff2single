# run 11 drc-final, "scratch only, top-cell name corrected": the command of validate/run_klayout_drc_final.sh (fd1c3ba)
# with PROJECT=gf180mcu_ocd_chipalooza_final, but -rd topcell=gf180mcu_ocd_chipalooza (the cell really in the file)
R=/var/tmp/run11; source $R/tools/env.sh; cd $R/gf180mcu_ocd_chipalooza/validate; t0=$(date +%s)
PROJECT=gf180mcu_ocd_chipalooza_final
CMD="klayout -b -zz -r ${PDK_ROOT}/${PDK}/libs.tech/klayout/tech/drc/gf180mcu.drc -rd input=../gds/${PROJECT}.gds.gz -rd report=../validate/${PROJECT}.lyrdb -rd feol=True -rd beol=True -rd conn_drc=True -rd wedge=True -rd run_mode=deep -rd thr=16 -rd topcell=gf180mcu_ocd_chipalooza"
echo "== drc-final (manual) START $(date -u +%T) cmd: $CMD" > $R/logs/drc-final.log
$CMD >> $R/logs/drc-final.log 2>&1; rc=$?
echo "== drc-final: END $(date -u +%T) rc=$rc seconds=$(( $(date +%s)-t0 ))" | tee -a $R/logs/drc-final.log > $R/logs/drc-final.status
echo DRC_DONE $(date -u +%T) > $R/logs/drc.done
