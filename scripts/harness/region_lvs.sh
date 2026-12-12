#!/bin/bash
# region_lvs.sh <slot_16.gds> <package pads dir> <workdir>: LVS of slot 16 and its two pads as placed in harness run 11/12
# (interface_drc_assemble.py: top cell slot16_interface, chip coordinates) against the schematic side
# (region_lvs_ref.py) (session h-harness). Magic extraction (as view_lvs.sh), netgen with the PDK setup.
# Run from the repository root. PASS only with "Circuits match uniquely" and lvs_verdict.py accepting the property
# reports (none, or only the d_sab / s_sab exchange of _dss devices with the orientation check passing).
set -u
H=$(cd "$(dirname "$0")" && pwd)
SLOT=$(realpath "$1"); PADS=$(realpath "$2"); W=$3
PDK_ROOT=${PDK_ROOT:-/foss/pdks}; PDK=${PDK:-gf180mcuD}
mkdir -p "$W"; W=$(cd "$W" && pwd)
md5sum "$SLOT" "$PADS"/*/*.gds.gz | tee "$W/inputs_md5.txt"
python3 -I scripts/harness/interface_drc_assemble.py "$SLOT" "$PADS" "$W/slot16_interface.gds" > "$W/assemble.log" || exit 2
python3 -I scripts/harness/region_lvs_ref.py "$W/ref.spice" | tee "$W/ref.log" || exit 2
cd "$W" || exit 2
t0=$(date +%s)
magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc > extract.log 2>&1 <<EOT
locking disable
gds read $W/slot16_interface.gds
load slot16_interface
extract all
ext2spice lvs
ext2spice -o slot16_interface.ext.spice
quit -noprompt
EOT
# the output pad's gf180_cm_io__asig_out_gutted is flattened on both sides: compared as a subcell, its internal nets
# have different names in the extraction and the reference, and netgen pairs 5 symmetric drain-extended devices with
# source and drain swapped (s_sab / d_sab exchanged); in the pad's context (as in view_lvs.sh) they resolve
cat > lvs.tcl <<EOT
set c1 [readnet spice slot16_interface.ext.spice]
set c2 [readnet spice ref.spice]
flatten class "\$c1 gf180_cm_io__asig_out_gutted"
flatten class "\$c2 gf180_cm_io__asig_out_gutted"
lvs "\$c1 slot16_interface" "\$c2 slot16_interface" $PDK_ROOT/$PDK/libs.tech/netgen/${PDK}_setup.tcl comp.out
quit
EOT
netgen -batch source lvs.tcl > netgen.log 2>&1
dev=$(grep -E 'Number of devices' comp.out | tail -1 | tr -s ' '); nets=$(grep -E 'Number of nets' comp.out | tail -1 | tr -s ' ')
fin=$(grep 'Final result' comp.out | tail -1)
echo "seconds=$(( $(date +%s)-t0 ))" > run.txt
v=$(python3 -I "$H/lvs_verdict.py" comp.out slot16_interface.ext.spice ref.spice slot16_interface); rc=$?
echo "$v" > verdict.txt
if [ $rc -eq 0 ]; then echo "REGION_LVS PASS: $dev; $nets; $fin; ${v#LVS_VERDICT PASS | }" | tee -a run.txt; exit 0; fi
echo "REGION_LVS FAIL: $dev; $nets; $fin; ${v#LVS_VERDICT FAIL | }" | tee -a run.txt; exit 1
