#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Magic + netgen layout-versus-schematic of a pad cell, with the PDK's Magic tech and netgen setup.
# Same steps as sak-lvs.sh (read GDS, flatten, extract without parasitics, ext2spice lvs, netgen lvs), with one
# difference: "extract unique notopports". The pad's supply rails (DVDD, DVSS, VDD, VSS) are several Metal3-5 bands
# that are joined only outside the cell, by the pad ring; with the default, Magic renames all but one of them
# (DVDD_uq0, ...) and the cell no longer has one DVDD pin. The PDK pad netlist declares them .GLOBAL for the same
# reason. With notopports, same-named top-level ports stay one net. netgen setup: netgen_setup_pads.tcl next to this
# script (the PDK setup without parallel merging of *_dss devices; reason in that file), or $NETGEN_SETUP.
# MATCH requires "Circuits match uniquely" and no property errors. NOTOPPORTS=0 in the environment runs without
# "extract unique notopports" (the harness's way; the pads with rail straps pass both ways).
#
# usage: lvs_magic.sh <layout.gds[.gz]> <layout top cell> <schematic.spice> <schematic subckt> <outdir>
# result: <outdir>/<top>.lvs.out (netgen report), <outdir>/<top>.ext.spc (extracted netlist); last line printed:
#         "LVS <top> vs <subckt>: MATCH" or "... MISMATCH"
set -u
HERE=$(dirname "$(realpath "$0")")
GDS=$(realpath "$1"); TOP=$2; SCH=$(realpath "$3"); SUB=$4; OUT=$(realpath -m "$5")
PDKT=${PDK_ROOT:-/foss/pdks}/${PDK:-gf180mcuD}/libs.tech
# NOTOPPORTS=0: plain extraction as the harness does it (same-named labels on separate nets become <name>_uq<n>);
# since the rail straps (make_pad_layouts.py step 4) the pads must pass this way too
if [ "${NOTOPPORTS:-1}" = "0" ]; then UNIQ="# extract unique notopports not used"; else UNIQ="extract unique notopports"; fi
mkdir -p "$OUT"; cd "$OUT" || exit 2
case "$GDS" in *.gz) gunzip -c "$GDS" > "$TOP.lvstmp.gds" ;; *) cp "$GDS" "$TOP.lvstmp.gds" ;; esac
cat > "ext_$TOP.tcl" <<EOF
crashbackups stop
drc off
gds read $TOP.lvstmp.gds
load $TOP
select top cell
flatten ${TOP}_flat
load ${TOP}_flat
cellname delete $TOP
cellname rename ${TOP}_flat $TOP
select top cell
extract path .
extract no capacitance
extract no coupling
extract no resistance
extract no length
$UNIQ
extract all
ext2spice lvs
ext2spice -o $TOP.ext.spc
quit -noprompt
EOF
magic -dnull -noconsole -rcfile "$PDKT/magic/${PDK:-gf180mcuD}.magicrc" "ext_$TOP.tcl" > "$TOP.magic.log" 2>&1
[ -s "$TOP.ext.spc" ] || { echo "LVS $TOP: extraction failed, see $OUT/$TOP.magic.log"; exit 2; }
SETUP=${NETGEN_SETUP:-$HERE/netgen_setup_pads.tcl}
export PDK_ROOT=${PDK_ROOT:-/foss/pdks} PDK=${PDK:-gf180mcuD}
netgen -batch lvs "$TOP.ext.spc $TOP" "$SCH $SUB" "$SETUP" "$TOP.lvs.out" \
    > "$TOP.netgen.log" 2>&1
rm -f "$TOP.lvstmp.gds" ./*.ext
if grep -q "Final result: Circuits match uniquely" "$TOP.lvs.out" && ! grep -qi "Netlists do not match\|property errors" "$TOP.lvs.out"; then
  echo "LVS $TOP vs $SUB: MATCH ($OUT/$TOP.lvs.out)"; exit 0
else
  echo "LVS $TOP vs $SUB: MISMATCH ($OUT/$TOP.lvs.out)"; exit 1
fi
