#!/bin/bash
# test_build.sh: the quick harness steps for slot 16 with the hand-off package of this repository (session h-harness).
#
#   bash scripts/harness/test_build.sh <scratch dir> [phases]      phases: any of A B C (default: A B C)
#
# Run from the repository root after scripts/env/repair_setup.sh. Nothing is pushed anywhere.
# Environment (pin-list variants): VIEWS = pad views folder (default macros/gf180_cm_io/harness/gf180_cm_io),
# PKG = package folder (default handoff/gf180_cm_slot16). The package is copied into the local s16_source repository
# at the start of phase B, so a variant package can be built from the wrapper of phase A in between.
# BRANCH = fork branch (default custom_padframe; wide pads: wide-custom-pads-cm). S16_AN0 / S16_AN1 = the config.txt
# fields after the pad position, e.g. "gf180_cm_io__asig_in_w4_4 s16_an_0 absorb=4" (default: as the branch has them).
#   setup  clone tatzelbrumm/gf180mcu_ocd_chipalooza, branch custom_padframe (read only), into <scratch>/harness;
#          PDK overlay with the logo library (handoff/MINESWEEPING_NOTES.md item 2 of the fork); replace
#          custom_pads/gf180_cm_io/ by macros/gf180_cm_io/harness/gf180_cm_io/; make a local git repository of
#          handoff/gf180_cm_slot16 (+ LICENSE) and point config.txt's s16_source at it (file transport allowed
#          for these steps only).
#   A      submodules, check, clean-config, config, padframe, wrappers, symbols, gds-slots
#   B      projects SLOTS=16, setup-custom, projects-gds SLOTS=16, gds-prefill, gds-final
#   C      check_chip.py on the final GDS, extract-padframe, lvs-padframe
# Logs: <scratch>/logs/<step>.log, exit codes in <step>.status. Exit codes are not the verdict: read the logs
# (docs/migration/h-harness/SUMMARY.md says what to look for).
set -u
REPO=$(pwd)
VIEWS=$(realpath ${VIEWS:-macros/gf180_cm_io/harness/gf180_cm_io})
PKG=$(realpath ${PKG:-handoff/gf180_cm_slot16})
S=$(realpath -m "${1:?scratch dir}")
PHASES=${2:-"A B C"}
H=$S/harness
mkdir -p $S/logs $S/tools

if [ ! -d $H ]; then
    git clone -q -b ${BRANCH:-custom_padframe} https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza $H
    git clone -q https://github.com/RTimothyEdwards/gf180mcu_ocd_alpha $S/alpha && git -C $S/alpha checkout -q 0597ebd
    O=$S/pdk_overlay
    mkdir -p $O/gf180mcuD/libs.ref/gf180mcu_ocd_alpha_misc
    for d in /foss/pdks/gf180mcuD/libs.tech /foss/pdks/gf180mcuD/SOURCES; do [ -e $d ] && ln -s $d $O/gf180mcuD/; done
    for d in /foss/pdks/gf180mcuD/libs.ref/*; do ln -s $d $O/gf180mcuD/libs.ref/; done
    ln -s $S/alpha/misc/magic $O/gf180mcuD/libs.ref/gf180mcu_ocd_alpha_misc/mag
    rm -rf $H/custom_pads/gf180_cm_io/*
    cp -r $VIEWS/* $H/custom_pads/gf180_cm_io/
    rm -f $H/custom_pads/gf180_cm_io/mag/*.log
    cp $H/config.txt $S/logs/config.txt.orig
    sed -i "s|^s16_source:.*|s16_source:\tfile://$S/pkgrepo|" $H/config.txt
    [ -n "${S16_AN0:-}" ] && sed -i "s|^s16_an\[0\]:.*|s16_an[0]:\t$S16_AN0|" $H/config.txt
    [ -n "${S16_AN1:-}" ] && sed -i "s|^s16_an\[1\]:.*|s16_an[1]:\t$S16_AN1|" $H/config.txt
    diff $S/logs/config.txt.orig $H/config.txt > $S/logs/config.diff
fi
make_pkgrepo() {
    local P=$S/pkgrepo
    rm -rf $P; mkdir -p $P && cp -r $PKG/. $P/ && cp $REPO/LICENSE $P/
    git -C $P init -q -b main && git -C $P add -A &&
        git -C $P -c user.name=test -c user.email=test@invalid commit -qm "test package"
}
cat > $S/tools/env.sh <<EOF
export PDK_ROOT=$S/pdk_overlay PDK=gf180mcuD PDKPATH=$S/pdk_overlay/gf180mcuD USER=root
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=protocol.file.allow GIT_CONFIG_VALUE_0=always
EOF

step() {   # step <name> <command...>
    local n=$1; shift; local t0=$(date +%s)
    ( source $S/tools/env.sh; cd $H; echo "== $n START $(date -u +%H:%M:%S) cmd: $*"; "$@"; echo "== rc=$?" ) \
        > $S/logs/$n.log 2>&1
    local rc=$(sed -n 's/^== rc=//p' $S/logs/$n.log)
    echo "== $n END $(date -u +%H:%M:%S) rc=$rc seconds=$(( $(date +%s) - t0 ))" | tee $S/logs/$n.status
}

for ph in $PHASES; do case $ph in
A)  step submodules git submodule update --init
    for st in check clean-config config padframe wrappers symbols gds-slots; do step $st make $st; done ;;
B)  make_pkgrepo
    step projects make projects SLOTS=16
    step setup-custom make setup-custom
    step projects-gds make projects-gds SLOTS=16
    step gds-prefill make gds-prefill
    step gds-final make gds-final ;;
C)  step check-chip-prefill python3 -I $REPO/scripts/harness/check_chip.py gds/gf180mcu_ocd_chipalooza.gds.gz \
        dependencies/slot_16 prefill
    step check-chip-final python3 -I $REPO/scripts/harness/check_chip.py gds/gf180mcu_ocd_chipalooza_final.gds.gz \
        dependencies/slot_16 final
    step extract-padframe make extract-padframe
    step lvs-padframe make lvs-padframe ;;
esac; done
