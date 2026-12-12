#!/bin/bash
# make_package.sh [<workdir>]: the slot 16 hand-off package handoff/gf180_cm_slot16 from a clean checkout of this
# repository, with every check (session h-harness). Needs: Magic, netgen, KLayout (+ its Python module), PDK gf180mcuD
# (PDK_ROOT, default /foss/pdks). <workdir> (default: a new temporary folder) gets the round-trip GDS, LVS and DRC
# outputs; nothing outside the repository is read except the PDK.
#   1. pad views: scripts/harness/build_pad_views.py handoff/pad_views.json -> macros/<pad>/harness/gf180_cm_io/
#      (must reproduce the committed views; a difference stops the script: commit the views first, then rebuild)
#   2. package: scripts/harness/build_handoff.py (slot = macros/slot_16/layout/slot_16.gds, byte copy; both pads absorb 0;
#      runs check_slot16), then make_readme_table.py
#   3. checks: view_lvs.sh on both packaged pads (verdict: lvs_verdict.py, which since 4 Dec also catches netgen's
#      "match ... with property errors" and accepts only exact d_sab/s_sab exchanges with the orientation check passing);
#      interface_drc.sh on slot + pads as placed in harness run 11
# Exit 0 only if every step passes; the package must then show no git difference (git status handoff/).
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
export PDK_ROOT=${PDK_ROOT:-/foss/pdks} PDK=${PDK:-gf180mcuD} USER=${USER:-root}
W=${1:-$(mktemp -d)}; mkdir -p "$W"; W=$(cd "$W" && pwd); echo "workdir $W"
P=handoff/gf180_cm_slot16; I=gf180mcu_IOPadSingle2Diff; O=gf180mcu_IOPadDiff2Single

echo "== 1 pad views"; python3 -I scripts/harness/build_pad_views.py handoff/pad_views.json "$W/rt" > "$W/pad_views.log" 2>&1 \
  || { tail -5 "$W/pad_views.log"; exit 1; }
grep -E "^\+|pins along" "$W/pad_views.log" | cut -c1-160
git diff --quiet -- macros/$I/harness macros/$O/harness && [ -z "$(git status --porcelain -- macros/$I/harness macros/$O/harness)" ] \
  || { echo "pad views differ from the committed ones:"; git status --short -- macros/$I/harness macros/$O/harness; exit 1; }
echo "views = committed views"

echo "== 2 package"
python3 -I scripts/harness/build_handoff.py --slot-src macros/slot_16/layout/slot_16.gds \
  --pads-src macros/$I/harness/gf180_cm_io --pads-src macros/$O/harness/gf180_cm_io --pad-views handoff/pad_views.json \
  --blocks handoff/slot_blocks.json --pad "$I:s16_an[0]:0" --pad "$O:s16_an[1]:0" --out $P | tee "$W/build_handoff.txt"
grep -q "BUILD_HANDOFF ok" "$W/build_handoff.txt"
python3 -I scripts/harness/make_readme_table.py $P

echo "== 3 checks"
for c in $I $O; do
  zcat $P/pads/$c/$c.gds.gz > "$W/$c.gds"
  bash scripts/harness/view_lvs.sh "$W/$c.gds" $c $P/pads/$c/$c.spice "$W/lvs_$c" | tail -1 | tee -a "$W/checks.txt"
done
scripts/harness/interface_drc.sh $P/final/gds/slot_16.gds $P/pads "$W/interface_drc" > "$W/interface_drc.log" 2>&1
sed -n '/^total/,/^## fill/p' "$W/interface_drc/summary.txt" | head -3 | tee -a "$W/checks.txt"
grep -c "VIEW_LVS PASS" "$W/checks.txt" | grep -qx 2
grep -q "^## design rules: 0 items" "$W/interface_drc/summary.txt"
md5sum $P/final/gds/slot_16.gds $P/pads/*/* | tee "$W/md5.txt"
echo "MAKE_PACKAGE ok"; git status --short -- $P
