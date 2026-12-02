#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Checks of one layout of session l2-input-pad, with the PDK decks:
#   1. KLayout DRC, gf180mcu.drc, variant gf180mcuD, deep, decks all except density and antenna (FLOW.md 2.1)
#   2. KLayout DRC, all decks (die coverage rules such as PL.8 / DCF.1a are expected there)
#   3. Magic extraction + netgen (macros/gf180_cm_io/scripts/lvs_magic.sh: flatten, "extract unique notopports",
#      netgen setup without parallel merging of the pad's *_dss devices)
#   4. optional: KLayout LVS, PDK deck, combine=true, check_ports=true (FLOW.md 2.2), only with a CDL netlist
#      (not for cells that contain the pad library's *_dss devices)
# usage: run_checks.sh <gds[.gz]> <cell> <netgen spice> <outdir> [klayout cdl]
# prints one line per check; details in <outdir>
set -u
GDS=$(realpath "$1"); C=$2; SP=$(realpath "$3"); OUT=$(realpath -m "$4"); CDL=${5:-}
HERE=$(dirname "$(realpath "$0")"); ROOT=$(realpath "$HERE/../../../..")
export PDK=${PDK:-gf180mcuD} PDK_ROOT=${PDK_ROOT:-/foss/pdks} USER=${USER:-root}
export PDKPATH=${PDKPATH:-$PDK_ROOT/$PDK}
K=$PDKPATH/libs.tech/klayout/tech
mkdir -p "$OUT"
cnt() { python3 -c "
import klayout.rdb as r,sys; d=r.ReportDatabase(''); d.load(sys.argv[1]); c={x.name(): x.num_items() for x in d.each_category() if x.num_items()}; print(sum(c.values()), c)" "$1"; }
klayout -b -r $K/drc/gf180mcu.drc -rd input="$GDS" -rd topcell=$C -rd report="$OUT/$C.drc.lyrdb" -rd variant=gf180mcuD \
  -rd run_mode=deep -rd threads=4 -rd decks=all,-density,-antenna > "$OUT/$C.drc.log" 2>&1
echo "drc (all but density/antenna): rules $(grep -c 'Executing rule' "$OUT/$C.drc.log"), items $(cnt "$OUT/$C.drc.lyrdb")"
klayout -b -r $K/drc/gf180mcu.drc -rd input="$GDS" -rd topcell=$C -rd report="$OUT/$C.drc_all.lyrdb" -rd variant=gf180mcuD \
  -rd run_mode=deep -rd threads=4 -rd decks=all > "$OUT/$C.drc_all.log" 2>&1
echo "drc (all decks): items $(cnt "$OUT/$C.drc_all.lyrdb")"
bash "$ROOT/macros/gf180_cm_io/scripts/lvs_magic.sh" "$GDS" $C "$SP" $C "$OUT/magic_lvs" | sed 's/^/magic+netgen: /'
if [ -n "$CDL" ]; then
  CDL=$(realpath "$CDL"); mkdir -p "$OUT/klayout_lvs"
  (cd "$OUT/klayout_lvs" && klayout -b -r $K/lvs/gf180mcu.lvs -rd input="$GDS" -rd topcell=$C -rd schematic="$CDL" \
    -rd report="$OUT/klayout_lvs/$C.lvsdb" -rd target_netlist="$OUT/klayout_lvs/${C}_extracted.cir" -rd run_mode=deep \
    -rd metal_top=11K -rd mim_option=B -rd metal_level=5LM -rd poly_res=1k -rd mim_cap=2 \
    -rd spice_net_names=true -rd spice_comments=false -rd check_ports=true -rd combine=true > "$OUT/klayout_lvs/$C.lvs.log" 2>&1)
  if grep -q "Congratulations! Netlists match" "$OUT/klayout_lvs/$C.lvs.log"; then echo "klayout lvs: MATCH"; else echo "klayout lvs: MISMATCH ($OUT/klayout_lvs/$C.lvs.log)"; fi
fi
