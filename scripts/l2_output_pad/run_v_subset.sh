#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Task V row 3, REPRESENTATIVE SUBSET (owner, 4 Dec): run gf180mcu_IOPadDiff2Single_subset.yaml (make_v_deck.py SUBSET)
# on both views in parts; results in verification/cace/results/<model>_<part>/.
#   schematic: design (ac, static) + schq (transients);  rcx: rcx (ac, static) + rcxq (transients)
#     bash scripts/l2_output_pad/run_v_subset.sh [part ...]   parts: sub_ac sub_tr sub_static (default: all, in that order)
set -u
export PDK_ROOT=${PDK_ROOT:-/foss/pdks} PDK=${PDK:-gf180mcuD}
D=macros/gf180mcu_IOPadDiff2Single/verification/cace; DECK=$D/gf180mcu_IOPadDiff2Single_subset.yaml
LOG=$D/_work/run_v_subset.log; mkdir -p $D/_work
names() { python3 -c "import yaml,sys; d=yaml.safe_load(open('$DECK')); print(' '.join(k for k in d['parameters'] if k.split('__')[0] in sys.argv[1:]))" "$@"; }
AC=$(names ac_load_params ac_1nF_params ac_params)
TR=$(names tran_params thd_params enable_3v3_params enable_5v0_params)
ST=$(names dc_3v3_params dc_3v0_params dc_5v0_params dc_iref_params noise_params drive_3v3_params drive_5v0_params pd_3v3_params pd_5v0_params range_params)
run() {  # model tag params...
  local m=$1 t=$2; shift 2
  echo "$(date -u +%FT%TZ) START $m:$t" >> $LOG
  python3 scripts/acceptance/run_deck.py $DECK --model $m --tag $t -j 2 -p "$@" > $D/_work/run_${m}_${t}.log 2>&1
  local S=$D/results/${m}_${t}/summary.md
  echo "$(date -u +%FT%TZ) END $m:$t rc=$? rows $(grep -c 'Pass\|Fail\|Error' $S 2>/dev/null): $(grep -c Pass $S 2>/dev/null) pass, $(grep -c Fail $S 2>/dev/null) fail, $(grep -c Error $S 2>/dev/null) error" >> $LOG
}
for part in ${*:-sub_ac sub_tr sub_static}; do
  case $part in
    sub_ac) run rcx sub_ac $AC & run design sub_ac $AC & wait ;;
    sub_tr) run rcxq sub_tr $TR & run schq sub_tr $TR & wait ;;
    sub_static) run rcx sub_static $ST & run design sub_static $ST & wait ;;
  esac
done
echo "$(date -u +%FT%TZ) ALL DONE" >> $LOG
