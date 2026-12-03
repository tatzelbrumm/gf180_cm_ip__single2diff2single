#!/bin/bash
# build every pad form of g1-pad-devices into $1 (run from macros/gf180_cm_io)
set -eu
O=$1; mkdir -p "$O/tmp" "$O/variants"
G=../../layout/klayout/custom_pads
python3 -I scripts/make_pad_layouts.py $G/gf180_cm_io__asig_in.gds.gz gf180_cm_io__asig_in "$O/gf180_cm_io__asig_in.gds.gz" > "$O/build_in.log"
python3 -I scripts/make_pad_layouts.py $G/gf180_cm_io__asig_out.gds.gz gf180_cm_io__asig_out "$O/gf180_cm_io__asig_out.gds.gz" 1 2 > "$O/build_out.log"
python3 -I scripts/make_pad_layouts.py $G/gf180_cm_io__asig_in.gds.gz gf180_cm_io__asig_in "$O/gf180_cm_io__asig_in_w4_4.gds.gz" --wide 4 > "$O/build_in_w4_4.log"
python3 -I scripts/make_pad_layouts.py $G/gf180_cm_io__asig_out.gds.gz gf180_cm_io__asig_out "$O/gf180_cm_io__asig_out_w4_4.gds.gz" 1 2 --wide 4 > "$O/build_out_w4_4.log"
for p in in out; do c=gf180_cm_io__asig_$p
  python3 -I scripts/move_cdm.py "$O/$c.gds.gz" $c "$O/tmp/$c.gds.gz" 19.6 > "$O/$c.move_cdm.txt"
  python3 -I scripts/rename_variant_cells.py "$O/$c.gds.gz" "$O/tmp/$c.gds.gz" "$O/variants" > "$O/rename_$p.txt"
done
echo built "$O"
