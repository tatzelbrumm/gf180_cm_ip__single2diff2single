#!/bin/bash
# KLayout LVS with the PDK deck as FLOW.md 2.2 (combine=true, check_ports=true): lvs.sh <gds> <cell> <cdl> <outdir>
set -e
G=$(readlink -f "$1"); C="$2"; N=$(readlink -f "$3"); O=$(mkdir -p "$4" && readlink -f "$4")
K=${PDK_ROOT:-/foss/pdks}/gf180mcuD/libs.tech/klayout/tech
cd "$O"
klayout -b -r $K/lvs/gf180mcu.lvs -rd input=$G -rd topcell=$C -rd schematic=$N -rd report=$O/$C.lvsdb \
  -rd target_netlist=$O/${C}_extracted.cir -rd run_mode=deep -rd metal_top=11K -rd mim_option=B -rd metal_level=5LM \
  -rd poly_res=1k -rd mim_cap=2 -rd spice_net_names=true -rd spice_comments=false -rd check_ports=true -rd combine=true \
  > $O/$C.lvs.log 2>&1 || true
grep -E "Congratulations|Netlists don't match" $O/$C.lvs.log | tail -1
