#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Four checks on one GDS + netlists, with the commands of the glue library's common.mk (KLayout deck called as in
# docs/migration/g1-klayout-flow/FLOW.md 2.1 / 2.2, Magic and netgen through sak-drc.sh / sak-lvs.sh):
#   check_cell.sh <dir> <cell>     expects <dir>/<cell>.gds, <cell>.spice (netgen) and <cell>.cdl (KLayout)
# Reports in <dir>/verification/; prints one line per check. Needs PDK, PDKPATH (source .designinit) and USER.
set -u
D=$(cd "$1" && pwd); C=$2; V=$D/verification; K=$PDKPATH/libs.tech/klayout/tech
mkdir -p $V/drc $V/lvs/$C.klayout.lvs
sak-drc.sh -m -f "*" -w $V/drc $D/$C.gds > $V/drc/$C.magic.stdout 2>&1
sak-drc.sh -k -l macro -w $V/drc $D/$C.gds > $V/drc/$C.klayout.stdout 2>&1
STD_CELL_LIBRARY=gf180mcu_as_sc_mcu7t3v3 sak-lvs.sh -w $V/lvs -s $D/$C.spice -l $D/$C.gds -c $C > $V/lvs/$C.magic.stdout 2>&1
# KLayout LVS on a flat copy without subcell labels (scripts/flatten_gds.py; see common.mk KLAYOUT_LVS_FLAT)
python3 $(dirname $0)/flatten_gds.py $D/$C.gds $V/lvs/$C.klayout.lvs/${C}_flat.gds
klayout -b -r $K/lvs/gf180mcu.lvs -rd input=$V/lvs/$C.klayout.lvs/${C}_flat.gds -rd topcell=$C -rd schematic=$D/$C.cdl \
  -rd report=$V/lvs/$C.klayout.lvs/$C.lvsdb -rd target_netlist=$V/lvs/$C.klayout.lvs/${C}_extracted.cir \
  -rd run_mode=deep -rd metal_top=11K -rd mim_option=B -rd metal_level=5LM -rd poly_res=1k -rd mim_cap=2 \
  -rd spice_net_names=true -rd spice_comments=false -rd check_ports=true -rd combine=true \
  > $V/lvs/$C.klayout.lvs/$C.lvs.log 2>&1
echo "magic DRC:   $(grep -h COUNT $V/drc/$C.magic.drc/$C.magic.drc.rpt 2>/dev/null)  ($V/drc/$C.magic.drc/$C.magic.drc.rpt)"
echo "KLayout DRC: $(grep -h 'DRC RESULT' $V/drc/$C.klayout.drc/*.log 2>/dev/null | tail -1 | sed 's/.*DRC RESULT/DRC RESULT/')  ($V/drc/$C.klayout.drc/)"
echo "netgen LVS:  $(grep -h 'Final result' $V/lvs/$C.magic.lvs/$C.lvs.out 2>/dev/null)  ($V/lvs/$C.magic.lvs/$C.lvs.out)"
echo "KLayout LVS: $(grep -o "Congratulations! Netlists match.\|ERROR : Netlists don't match" $V/lvs/$C.klayout.lvs/$C.lvs.log | tail -1)  ($V/lvs/$C.klayout.lvs/$C.lvs.log)"
