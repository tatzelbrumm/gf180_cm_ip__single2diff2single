#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Runs the task V deck (representative subset, owner 4 Dec; gen_cace_deck.py) on both views (session l2-input-pad).
# From the repository root. Each step writes verification/cace/results/<model>[_<tag>]/ (run_deck.py).
#   1. schematic, all 41 cases                          -> results/design/
#   2. rcx, the 35 cases without a transient            -> results/rcx/
#   3. rcxpadc (C-only pad part), the AC cases S16-S23  -> results/rcxpadc_ac/   (PSRR DVSS: DVSS / VSS kept apart)
#   4. rcx, the transients S27-S32 (settling, enable)   -> results/rcx_tran/     (slow: R + C netlist, 10 us transients)
# usage: run_subset.sh [steps, default "1 2 3 4"] [jobs, default 4]
set -u
D=macros/gf180mcu_IOPadSingle2Diff/verification/cace/gf180mcu_IOPadSingle2Diff.yaml
J=${2:-4}
mapfile -t ALL < <(python3 -c "import yaml,sys; print('\n'.join(yaml.safe_load(open(sys.argv[1]))['parameters']))" "$D")
TRAN=(); REST=(); AC=()
for p in "${ALL[@]}"; do
    case "$p" in tran_params__*|enable_params__*) TRAN+=("$p") ;; *) REST+=("$p") ;; esac
    case "$p" in ac_params__*) AC+=("$p") ;; esac
done
for s in ${1:-1 2 3 4}; do
    echo "step $s started $(date -u +%FT%T)"
    case $s in
        1) python3 scripts/acceptance/run_deck.py "$D" --model design -j "$J" > /dev/null ;;
        2) python3 scripts/acceptance/run_deck.py "$D" --model rcx -p "${REST[@]}" -j "$J" > /dev/null ;;
        3) python3 scripts/acceptance/run_deck.py "$D" --model rcxpadc --tag ac -p "${AC[@]}" -j "$J" > /dev/null ;;
        4) python3 scripts/acceptance/run_deck.py "$D" --model rcx --tag tran -p "${TRAN[@]}" -j "$J" > /dev/null ;;
    esac
    echo "step $s finished $(date -u +%FT%T), exit $?"
done
