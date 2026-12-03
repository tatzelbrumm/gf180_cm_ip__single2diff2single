R=/var/tmp/run10; S=$R/tools/step.sh
$S submodules git submodule update --init
for st in projects setup-custom check clean-config config padframe wrappers symbols gds-slots user-id projects-gds gds-prefill; do $S $st make $st; done
echo CHAIN_DONE $(date -u +%T) > $R/logs/chain.done
