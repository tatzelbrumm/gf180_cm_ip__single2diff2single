#!/bin/bash
# make_pdk_overlay.sh <overlay dir> [<PDK_ROOT> [<gf180mcu_ocd_io clone> [<gf180mcu_ocd_alpha clone>]]] (session h-harness, run 13)
# A PDK overlay for Tim's harness main cce0874 when the installed PDK (open_pdks e7a6777) lacks
#  - the new analog pads gf180mcu_ocd_io__asig_3p3, __asig_5p0_minesd, __asig_noesd (slots 1 7 8 9 10 14 15 17):
#    8 Magic cells and 3 schematic netlists from RTimothyEdwards/gf180mcu_ocd_io (run 13: fead0c4);
#  - libs.ref/gf180mcu_ocd_alpha_misc/mag (scripts/gen_padframe.tcl): RTimothyEdwards/gf180mcu_ocd_alpha (0597ebd), misc/magic.
# Everything else is a symlink to the installed PDK. Then: export PDK_ROOT=<overlay dir> PDK=gf180mcuD
set -e
O=$1/gf180mcuD; P=${2:-/foss/pdks}/gf180mcuD; G=${3:-$PWD/gf180mcu_ocd_io}; A=${4:-$PWD/gf180mcu_ocd_alpha}
[ -d $G ] || git clone -q https://github.com/RTimothyEdwards/gf180mcu_ocd_io $G
[ -d $A ] || git clone -q https://github.com/RTimothyEdwards/gf180mcu_ocd_alpha $A
mkdir -p $O/libs.ref; ln -sfn $P/libs.tech $O/libs.tech
for d in $P/libs.ref/*; do n=$(basename $d); [ $n = gf180mcu_ocd_io ] || ln -sfn $d $O/libs.ref/$n; done
mkdir -p $O/libs.ref/gf180mcu_ocd_alpha_misc; ln -sfn $A/misc/magic $O/libs.ref/gf180mcu_ocd_alpha_misc/mag
I=$O/libs.ref/gf180mcu_ocd_io; mkdir -p $I/mag $I/spice
for d in $P/libs.ref/gf180mcu_ocd_io/*; do n=$(basename $d); case $n in mag|spice) ;; *) ln -sfn $d $I/$n;; esac; done
for f in $P/libs.ref/gf180mcu_ocd_io/mag/*; do ln -sfn $f $I/mag/; done
for c in gf180mcu_ocd_io__asig_5p0_minesd GF_NI_ASIG_5P0_MINESD_BASE comp018green_minesd_hbm gf180mcu_ocd_io__asig_noesd \
         GF_NI_ASIG_BASE comp018green_noesd gf180mcu_ocd_io__asig_3p3 GF_NI_ASIG_3P3_BASE; do
  [ -e $P/libs.ref/gf180mcu_ocd_io/mag/$c.mag ] || cp $G/magic/$c.mag $I/mag/
done
for f in $P/libs.ref/gf180mcu_ocd_io/spice/*; do [ "$(basename $f)" = gf180mcu_ocd_io.spice ] || ln -sfn $f $I/spice/; done
{ cat $P/libs.ref/gf180mcu_ocd_io/spice/gf180mcu_ocd_io.spice
  for c in gf180mcu_ocd_io__asig_3p3 gf180mcu_ocd_io__asig_noesd gf180mcu_ocd_io__asig_5p0_minesd; do
    grep -qi "^.subckt $c " $P/libs.ref/gf180mcu_ocd_io/spice/gf180mcu_ocd_io.spice || cat $G/netlist/schematic/$c.spice; done
} > $I/spice/gf180mcu_ocd_io.spice
echo "overlay: export PDK_ROOT=$1 PDK=gf180mcuD   (ocd_io from $(git -C $G rev-parse --short HEAD))"
