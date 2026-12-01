#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Generate every passive primitive of the session l1-passives and run its checks (Magic DRC, Magic + netgen LVS,
# PDK KLayout DRC deck), then draw its picture. Run from the repository root:
#   source .designinit && bash scripts/primitives/passives/run_all.sh [cell ...]
# Outputs: macros/passives/layout/gds/<cell>.{gds,json}, macros/passives/netlist/source/<cell>.spice,
#          macros/passives/verification/<cell>/{summary.json,magic_drc.txt,netgen_lvs.out,klayout_drc.lyrdb,...},
#          docs/migration/l1-passives/img/<cell>.png
set -u
cd "$(dirname "$0")/../../.."
export USER=${USER:-root} PYTHONPATH=scripts/primitives${PYTHONPATH:+:$PYTHONPATH}
OUT=macros/passives
IMG=docs/migration/l1-passives/img
mkdir -p $OUT $IMG

gen() {   # gen <cell> <python module> <args...>
  local cell=$1 mod=$2; shift 2
  python3 -m passives.$mod --out $OUT --name $cell "$@" || { echo "$cell: GENERATION FAILED"; return 1; }
  rm -rf $OUT/verification/$cell
  python3 -m passives.checks $OUT/layout/gds/$cell.gds $cell $OUT/netlist/source/$cell.spice \
      $OUT/verification/$cell > /dev/null
  python3 -m passives.render $OUT/layout/gds/$cell.gds $cell $IMG/$cell.png 1400 > /dev/null
  python3 - "$OUT/verification/$cell/summary.json" <<'PY'
import json, sys
s = json.load(open(sys.argv[1]))
real = {k: v for k, v in s.get("klayout_drc_rules", {}).items()
        if k not in {"PL.8", "M1.4", "M2.4", "M3.4", "M4.4", "M5.4", "MT.3", "DCF.1a", "DCF.1b", "CO.12"}}
print(f"{s['cell']}: magic_drc {s['magic_drc_total']} | netgen lvs {s['lvs_final']} | klayout_drc beyond die rules {real or 0}"
      f" | klayout lvs {s.get('klayout_lvs_result', s.get('klayout_lvs'))}")
print("  shared flow (FLOW.md): " + str(s.get("flow_summary", s.get("flow"))).replace("\n", "; "))
PY
}

CELLS=("$@")
sel() { [ ${#CELLS[@]} -eq 0 ] && return 0; for c in "${CELLS[@]}"; do [ "$c" = "$1" ] && return 0; done; return 1; }

# degeneration resistors of the unit cell: 6 units (input pad), 4 units (output pad); 150 kOhm in 4 stripes each
sel deg_r6 && gen deg_r6 deg_r --units 6
sel deg_r4 && gen deg_r4 deg_r --units 4
exit 0
