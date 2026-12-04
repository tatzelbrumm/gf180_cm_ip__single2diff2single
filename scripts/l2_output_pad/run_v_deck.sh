#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Task V row 3: run the output pad deck (verification/cace, make_v_deck.py) in parts, one after the other, on all
# cores. Each part is one run_deck.py call; its results land in verification/cace/results/<model>_<tag>/.
#   schematic view: schq (tran thd enable: Miller caps in charge form) + design (all other groups, PDK caps)
#   rcx view:       rcxq (tran thd enable)                              + rcx    (all other groups, PDK caps)
#     bash scripts/l2_output_pad/run_v_deck.sh [part ...]     (default: all parts in the order below)
#     parts: <model>:<tag>, e.g. rcxq:tran; log in verification/cace/_work/run_v_deck.log
set -u
export PDK_ROOT=${PDK_ROOT:-/foss/pdks} PDK=${PDK:-gf180mcuD}
D=macros/gf180mcu_IOPadDiff2Single/verification/cace
J=${JOBS:-$(nproc)}
declare -A P=(
  [tran]="tran_params"
  [thd]="thd_params"
  [enable]="enable_3v3_params enable_5v0_params"
  [dc]="dc_3v3_params dc_3v0_params dc_5v0_params dc_iref_params range_params mm_params"
  [acload]="ac_params ac_load_params ac_1nF_params"
  [noise]="noise_params"
  [drive]="drive_3v3_params drive_5v0_params fault_params"
  [pd]="pd_3v3_params pd_5v0_params"
  [track]="track_ideal_3v3_params track_ref_3v3_params track_ideal_5v0_params track_ref_5v0_params"
)
# order: the load-stability groups on rcx right after the first transient part (coordinator, 4 Dec: design review)
PARTS=${*:-"rcxq:tran rcx:acload rcxq:thd schq:tran schq:thd rcxq:enable schq:enable rcx:dc rcx:noise rcx:drive rcx:track rcx:pd design:acload design:dc design:noise design:drive design:track design:pd"}
mkdir -p $D/_work
LOG=$D/_work/run_v_deck.log
for part in $PARTS; do
  m=${part%%:*}; t=${part#*:}
  echo "$(date -u +%FT%TZ) START $part (${P[$t]})" >> $LOG
  s=$(date +%s)
  python3 scripts/acceptance/run_deck.py $D/gf180mcu_IOPadDiff2Single.yaml --model $m --tag $t -j $J -p ${P[$t]} \
    > $D/_work/run_${m}_${t}.log 2>&1
  rc=$?
  n=$(grep -c "Pass\|Fail\|Error" $D/results/${m}_${t}/summary.md 2>/dev/null)
  echo "$(date -u +%FT%TZ) END $part rc=$rc $(( $(date +%s) - s )) s, rows $n: $(grep -c Pass $D/results/${m}_${t}/summary.md 2>/dev/null) pass, $(grep -c Fail $D/results/${m}_${t}/summary.md 2>/dev/null) fail, $(grep -c Error $D/results/${m}_${t}/summary.md 2>/dev/null) error" >> $LOG
done
echo "$(date -u +%FT%TZ) ALL DONE" >> $LOG
