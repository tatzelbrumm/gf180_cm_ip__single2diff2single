#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Magic extraction with parasitic capacitances (no wire resistance) of the output pad layout, flat.
#   bash scripts/l2_output_pad/pex_magic.sh   ->  macros/gf180mcu_IOPadDiff2Single/verification/pex/gf180mcu_IOPadDiff2Single.pex.spice
set -u
export PDK_ROOT=${PDK_ROOT:-/foss/pdks} PDK=${PDK:-gf180mcuD}
R=$(pwd); T=gf180mcu_IOPadDiff2Single; G=$R/macros/$T/layout/klayout/$T.gds.gz; O=$R/macros/$T/verification/pex
mkdir -p $O; cd $O
case "$G" in *.gz) gunzip -c "$G" > $T.pextmp.gds; G=$O/$T.pextmp.gds ;; esac
cat > pex.tcl <<TCL
crashbackups stop
drc off
gds read $G
load $T
select top cell
flatten ${T}_flat
load ${T}_flat
cellname delete $T
cellname rename ${T}_flat $T
select top cell
extract path .
extract do capacitance
extract no resistance
extract unique notopports
extract all
ext2spice lvs
ext2spice cthresh 0.01
ext2spice -o $T.pex.spice
quit -noprompt
TCL
magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc pex.tcl > pex.log 2>&1
rm -f ./*.ext ./$T.pextmp.gds
ls -la $T.pex.spice && grep -c "^C" $T.pex.spice && head -3 $T.pex.spice
