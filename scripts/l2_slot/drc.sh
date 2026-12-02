#!/bin/bash
# KLayout DRC with the PDK deck as FLOW.md 2.1 (all rule decks but density and antenna): drc.sh <gds> <cell> <outdir>
G=$(readlink -f "$1"); C="$2"; O=$(mkdir -p "$3" && readlink -f "$3")
K=${PDK_ROOT:-/foss/pdks}/gf180mcuD/libs.tech/klayout/tech
cd "$O"
klayout -b -r $K/drc/gf180mcu.drc -rd input=$G -rd topcell=$C -rd report=$O/$C.drc.lyrdb -rd variant=gf180mcuD \
  -rd run_mode=deep -rd threads=4 -rd decks=${DECKS:-all,-density,-antenna} > $O/$C.drc.log 2>&1
echo "rules executed: $(grep -c 'Executing rule' $O/$C.drc.log)"
python3 -c "import klayout.rdb as r; d=r.ReportDatabase(''); d.load('$O/$C.drc.lyrdb'); print('violations:', {c.name(): c.num_items() for c in d.each_category() if c.num_items()})"
