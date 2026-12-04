#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Runs the task V deck (representative subset, owner 4 Dec; gen_cace_deck.py) on both views (session l2-input-pad).
# From the repository root. Each step writes verification/cace/results/<model>[_<tag>]/ (run_deck.py).
# The transients (settling S27-S29, enable S30-S32) run with the load capacitors cap_nmos_06v0 in their charge form
# (models *_schq / *_rcxq, scripts/sim_l2/make_qcap_models.py): with the PDK's capacitance form ngspice stalls (an rcx
# enable case: no end after 16 min; the charge form: 17 s). All other cases use the unmodified netlists.
#   1. schematic, the 35 cases without a transient          -> results/design/
#   2. schematic, charge-form caps, the 6 transients        -> results/schq_tran/
#   3. rcx, the 35 cases without a transient                -> results/rcx/
#   4. rcx, charge-form caps, the 6 transients              -> results/rcxq_tran/
#   5. rcxpadc (C-only pad part), the AC cases S16-S23      -> results/rcxpadc_ac/   (PSRR DVSS: DVSS / VSS kept apart)
#   6. evidence for the substitution: schematic with the PDK caps, S27 and S30, at most 30 min -> results/design_tran/
# usage: run_subset.sh [steps, default "1 2 3 4 5 6"] [jobs, default 4]
set -u
D=macros/gf180mcu_IOPadSingle2Diff/verification/cace/gf180mcu_IOPadSingle2Diff.yaml
J=${2:-4}
mapfile -t ALL < <(python3 -c "import yaml,sys; print('\n'.join(yaml.safe_load(open(sys.argv[1]))['parameters']))" "$D")
TRAN=(); REST=(); AC=()
for p in "${ALL[@]}"; do
    case "$p" in tran_params__*|enable_params__*) TRAN+=("$p") ;; *) REST+=("$p") ;; esac
    case "$p" in ac_params__*) AC+=("$p") ;; esac
done
RD=scripts/acceptance/run_deck.py
for s in ${1:-1 2 3 4 5 6}; do
    echo "step $s started $(date -u +%FT%T)"
    case $s in
        1) python3 $RD "$D" --model design -p "${REST[@]}" -j "$J" > /dev/null ;;
        2) python3 $RD "$D" --model schq --tag tran -p "${TRAN[@]}" -j "$J" > /dev/null ;;
        3) python3 $RD "$D" --model rcx -p "${REST[@]}" -j "$J" > /dev/null ;;
        4) python3 $RD "$D" --model rcxq --tag tran -p "${TRAN[@]}" -j "$J" > /dev/null ;;
        5) python3 $RD "$D" --model rcxpadc --tag ac -p "${AC[@]}" -j "$J" > /dev/null ;;
        6) timeout 1800 python3 $RD "$D" --model design --tag tran -p tran_params__S27 enable_params__S30 -j "$J" > /dev/null ;;
    esac
    rc=$?
    echo "step $s finished $(date -u +%FT%T), exit $rc"
done
