#!/bin/bash
# view_lvs.sh <view gds> <cell> <view spice> <workdir>: Magic extraction of a pad's harness view GDS, netgen LVS
# against its view spice plus the PDK's gf180mcu_as_sc_mcu7t3v3 netlist (which the view spice leaves to the harness).
# PASS only if netgen says "Circuits match uniquely" AND reports no property errors (session h-harness).
set -u
gds=$(realpath "$1"); cell=$2; spice=$(realpath "$3"); w=$4
PDK_ROOT=${PDK_ROOT:?}; PDK=${PDK:-gf180mcuD}
mkdir -p "$w"; cd "$w" || exit 2
magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc > extract.log 2>&1 <<EOT
locking disable
gds read $gds
load $cell
extract all
ext2spice lvs
ext2spice -o $cell.ext.spice
quit -noprompt
EOT
cat $PDK_ROOT/$PDK/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice "$spice" > ref.spice
netgen -batch lvs "$cell.ext.spice $cell" "ref.spice $cell" $PDK_ROOT/$PDK/libs.tech/netgen/${PDK}_setup.tcl comp.out > netgen.log 2>&1
dev=$(grep -E 'Number of devices' comp.out | tail -1 | tr -s ' ')
match=$(grep -c 'Circuits match uniquely' comp.out)
prop=$(grep -c 'Property errors were found' comp.out)
if [ "$match" -ge 1 ] && [ "$prop" -eq 0 ]; then echo "VIEW_LVS PASS $cell: $dev; Circuits match uniquely; no property errors"; exit 0; fi
echo "VIEW_LVS FAIL $cell: $dev; match uniquely: $match; property-error reports: $prop"
grep -A6 'Property errors were found' comp.out | head -20
exit 1
