#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Runs every acceptance deck on its ideal and its wrong model (g1-test-decks acceptance), then writes the
# tracking tables. From the repository root: bash scripts/acceptance/run_all_models.sh
set -e
cd "$(dirname "$0")/../.."
DECKS="macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml
macros/gf180mcu_IOPadDiff2Single/verification/acceptance/gf180mcu_IOPadDiff2Single.yaml
macros/slot_16/verification/acceptance/pad_ref_rb/pad_ref_rb.yaml
macros/slot_16/verification/acceptance/en_ctrl/en_ctrl.yaml
macros/slot_16/verification/acceptance/roundtrip/roundtrip_s2d_d2s.yaml"
for d in $DECKS; do
  python3 "$(dirname "$d")/gen_deck.py" > /dev/null
  python3 scripts/acceptance/make_templates.py "$(dirname "$d")/templates" > /dev/null
  for m in ideal wrong; do
    python3 scripts/acceptance/run_deck.py "$d" --model $m > /dev/null 2>&1 || true
    s="$(dirname "$d")/results/$m/summary.md"
    printf '%-75s %-6s pass %3d  fail %3d  error/skip %3d\n' "$d" $m \
      "$(grep -c 'Pass ✅' "$s")" "$(grep -c 'Fail' "$s")" "$(grep -c 'Error\|Skip' "$s")"
  done
done
python3 scripts/acceptance/tracking_table.py
