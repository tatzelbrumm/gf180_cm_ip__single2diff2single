#!/bin/bash
# interface_drc.sh <slot_16.gds> <package pads dir> <outdir> [<decks spec>]: DRC of slot 16 and its two pads as placed in
# harness run 11 (interface_drc_assemble.py), with the PDK KLayout deck and run 11's options (run_mode deep, thr 16;
# metal_level, metal_top and MIM option at the deck's defaults, as run 11 logged them: 5LM, 11K, B) (session h-harness).
# Default decks: all (about 1 min on 4 cores). The fill / density rules (DCF, DPF, PL.8, M*.4, MT.3) fire on this unfilled
# cut-out by construction and are listed apart in summary.txt; the design rules are the result.
# Output in <outdir>: interface.gds, interface.lyrdb, drc.log, summary.txt (scripts/harness/drc_summary.py, chip
# coordinates: counts inside slot 16's box and the two pad boxes). Exit 0 = ran; read summary.txt for the result.
set -e
H=$(cd "$(dirname "$0")" && pwd)
SLOT=$1; PADS=$2; O=$3; DECKS=${4:-all}
: "${PDK_ROOT:=/foss/pdks}" "${PDK:=gf180mcuD}"
mkdir -p "$O"; O=$(cd "$O" && pwd)
python3 -I "$H/interface_drc_assemble.py" "$SLOT" "$PADS" "$O/interface.gds" | tee "$O/assemble.log"
t0=$(date +%s)
klayout -b -zz -r "$PDK_ROOT/$PDK/libs.tech/klayout/tech/drc/gf180mcu.drc" -rd input="$O/interface.gds" \
  -rd report="$O/interface.lyrdb" -rd run_mode=deep -rd thr=16 -rd topcell=slot16_interface -rd decks="$DECKS" > "$O/drc.log" 2>&1
echo "klayout rc=$? seconds=$(( $(date +%s)-t0 )) decks=$DECKS deck=$PDK_ROOT/$PDK/libs.tech/klayout/tech/drc/gf180mcu.drc" | tee "$O/run.txt"
grep -E "Selected decks|metal_level|metal_top|MIM Option|DRC RESULT" "$O/drc.log" | sed 's/^.*) : //' | tee -a "$O/run.txt"
python3 -I "$H/drc_summary.py" "$O/interface.lyrdb" | tee "$O/summary.txt"
