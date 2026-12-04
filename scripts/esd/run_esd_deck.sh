#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Run the ESD deck (task V row 8) of one pad, parameter by parameter, then collect the results.
#
# The deck is macros/<pad>/verification/cace/<pad>_esd.yaml; this script only runs it. Some transients stall or crawl
# at sub-fs steps (docs/migration/g1-pad-devices/ESD_V8.md section 6), so a watchdog stops any ngspice of this pad that
# has run longer than <limit> seconds; CACE then records the case with the data written so far, and the collector
# marks it incomplete (its tend is short of the stop time). This is how the committed results were made (limit 300 s).
#
# usage: scripts/esd/run_esd_deck.sh <pad> [limit_s (300)] [parameter ...]   (default: all eight parameters)
#   e.g. scripts/esd/run_esd_deck.sh gf180mcu_IOPadSingle2Diff
#        scripts/esd/run_esd_deck.sh gf180mcu_IOPadDiff2Single 300 hbm_dvss cdm
# needs: PDK_ROOT (default /foss/pdks), cace, ngspice, xschem. Logs: macros/<pad>/verification/cace/_runs_esd/*.log
set -u
root=$(cd "$(dirname "$0")/../.." && pwd)
pad=${1:?usage: run_esd_deck.sh <pad> [limit_s] [parameter ...]}
lim=${2:-300}
shift $(( $# < 2 ? $# : 2 ))
params=("$@")
[ ${#params[@]} -eq 0 ] && params=(hbm_dvss hbm_dvss_wc hbm_dvdd hbm_dvdd_wc hbm_vss hbm_vss_wc cdm cdm_wc)
cace_dir="$root/macros/$pad/verification/cace"
cd "$cace_dir" || exit 1
mkdir -p _runs_esd
wlog="_runs_esd/watchdog.log"

# watchdog: stop this pad's ngspice runs that exceed the limit
(
  while :; do
    for pid in $(pgrep -f "ngspice --batch ${pad}_tb_esd"); do
      et=$(ps -o etimes= -p "$pid" 2>/dev/null | tr -d ' ')
      if [ -n "$et" ] && [ "$et" -gt "$lim" ]; then
        cwd=$(readlink "/proc/$pid/cwd" 2>/dev/null)
        kill "$pid" 2>/dev/null && echo "$(date -u +%T) stopped ngspice pid $pid after $et s (cwd $cwd)" >> "$wlog"
      fi
    done
    sleep 10
  done
) &
wd=$!
trap 'kill $wd 2>/dev/null' EXIT

for p in "${params[@]}"; do
  t0=$(date +%s)
  PDK_ROOT=${PDK_ROOT:-/foss/pdks} PDK=gf180mcuD cace "${pad}_esd.yaml" -s schematic -p "$p" -j 2 --no-plot \
    --no-progress-bar > "_runs_esd/$p.log" 2>&1
  echo "$pad $p: cace exit $? after $(( $(date +%s) - t0 )) s"
done
python3 -I "$root/scripts/esd/esd_collect.py" "$cace_dir"
