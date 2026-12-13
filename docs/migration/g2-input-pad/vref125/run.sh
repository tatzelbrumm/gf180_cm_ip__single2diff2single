#!/bin/bash
# vref 0.81 / 0.83 / 0.85 V at 125 C, vcm 1.12 V, 3.0 / 3.3 / 5.0 / 5.5 V (coordinator 13 Dec, owner-approved; g2-slot's
# replica gives vref 0.787 .. 0.841 V at 125 C). Netlist v8 (claude/g2-input-pad 54a0d32e). No design change.
# Run from the repository root:  bash docs/migration/g2-input-pad/vref125/run.sh   (about 15 minutes on 4 cores)
# Outputs next to this script; accept.py's per-run JSON goes to $J (default: a temporary folder).
set -e
R=$(git rev-parse --show-toplevel); O=$R/docs/migration/g2-input-pad/vref125; J=${J:-$(mktemp -d)}
cd $R/macros/gf180mcu_IOPadSingle2Diff/scripts/sim
export PDK_ROOT=${PDK_ROOT:-/foss/pdks} PDK=gf180mcuD USER=${USER:-root}
python3 rangecheck.py --vdd 3.0,3.3,5.0,5.5 --vcm 1.12 --vref 0.81,0.83,0.85 --temps 125 > $O/window_125C.txt
for v in 3.0 3.3 5.0 5.5; do for r in 0.81 0.83 0.85; do
  python3 accept.py $v 1.12 $r $J/accept_${v}_${r}.json 125 > $O/accept_${v}_vref${r}_125C.txt
done; done
python3 $O/summary.py $J > $O/summary_125C.txt
