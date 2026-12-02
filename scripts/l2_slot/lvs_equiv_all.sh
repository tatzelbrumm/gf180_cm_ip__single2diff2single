#!/bin/bash
# Equivalence of the LVS references with the design's netlists on migration, and five negative tests that must fail
# (session l2-slot). Writes macros/slot_16/verification/lvs_equiv/RESULTS.txt. Needs the git objects of origin/migration
# and of b6599cd (the earlier, wrong slot layout) in the clone.
#   bash scripts/l2_slot/lvs_equiv_all.sh
set -u
cd "$(dirname "$0")/../.."
E=macros/slot_16/verification/lvs_equiv; N=$E/negative; R=macros/slot_16/netlist/source/slot_16.cdl
mkdir -p $N
OLDJ=s16_an_1_en_3v3=s16_an_0_en_3v3,s16_an_1_en_3v3_b=s16_an_0_en_3v3_b,s16_an_1_vref=s16_an_0_vref,vss_3v3=vss_5v0
v() { python3 scripts/l2_slot/lvs_equiv_slot.py "$@" 2>&1 | tail -1; }
git show b6599cd:macros/slot_16/verification/lvs_slot_16/slot_16.lvsdb > $N/b6599cd_slot_16.lvsdb
git show b6599cd:macros/slot_16/netlist/source/slot_16.cdl > $N/b6599cd_slot_16.cdl
awk 'BEGIN{d=0} /^MXdo_/ && d==0 {d=1; next} {print}' $R > $N/drop_xdo.cdl
sed 's/^MXpd_0 \(.*\) W=1u$/MXpd_0 \1 W=2u/' $R > $N/w_xpdv.cdl
awk 'BEGIN{d=0} /^M/ && d==0 {d=1; next} {print}' macros/s16_ctrl/netlist/lvs/s16_ctrl.cdl > $N/ctrl_drop.cdl
{
echo "# lvs_equiv_all.sh, $(date -u +%F' '%H:%M) UTC, origin/migration $(git rev-parse --short origin/migration)"
echo "slot   (expect MATCH):    $(v slot)"
echo "ctrl   (expect MATCH):    $(v ctrl)"
echo "N1 slot, JOINED with s16_an_1_vref on vref (expect MISMATCH):  $(v slot --out $N/n1_joined --joined $OLDJ)"
echo "N2 slot, the earlier layout b6599cd, its LVS database and reference (expect MISMATCH):  $(v slot --ref $N/b6599cd_slot_16.cdl --lvsdb $N/b6599cd_slot_16.lvsdb --out $N/n2_b6599cd --joined $OLDJ)"
echo "N3 slot, one XDO dropped from the reference (expect MISMATCH):  $(v slot --ref $N/drop_xdo.cdl --out $N/n3_drop_xdo)"
echo "N4 slot, XPDV W 1 -> 2 um in the reference (expect MISMATCH, property):  $(v slot --ref $N/w_xpdv.cdl --out $N/n4_w)"
echo "N5 ctrl, one device dropped from the reference (expect MISMATCH):  $(v ctrl --ref $N/ctrl_drop.cdl --out $N/n5_ctrl_drop)"
} | tee $E/RESULTS.txt
