#!/bin/bash
# all LVS runs of g1-pad-devices' pad layouts (run from macros/gf180_cm_io); $1 = norep layout
L=scripts/lvs_magic.sh; N=netlist/schematic
for c in gf180_cm_io__asig_in gf180_cm_io__asig_out; do
  bash $L layout/$c.gds.gz $c $N/$c.spice $c verification/lvs/$c.magic.lvs | tail -1
  NOTOPPORTS=0 bash $L layout/$c.gds.gz $c $N/$c.spice $c verification/lvs/$c.plain.magic.lvs | tail -1
  bash $L layout/$c.gds.gz $c $N/${c}_magic.spice $c verification/lvs/$c.sch.magic.lvs | tail -1
  bash $L layout/variants/cdm_right/${c}_cdmr.gds.gz ${c}_cdmr $N/$c.spice $c verification/variants/cdm_right/${c}_cdmr.magic.lvs | tail -1
  NOTOPPORTS=0 bash $L layout/variants/cdm_right/${c}_cdmr.gds.gz ${c}_cdmr $N/$c.spice $c verification/variants/cdm_right/${c}_cdmr.plain.magic.lvs | tail -1
  bash $L layout/${c}_w4_4.gds.gz ${c}_w4_4 $N/$c.spice $c verification/wide/${c}_w4_4.magic.lvs | tail -1
  NOTOPPORTS=0 bash $L layout/${c}_w4_4.gds.gz ${c}_w4_4 $N/$c.spice $c verification/wide/${c}_w4_4.plain.magic.lvs | tail -1
done
c=gf180_cm_io__asig_out
bash $L "$1" $c $N/${c}_norep.spice ${c}_norep verification/lvs/${c}_norep.magic.lvs | tail -1
bash $L "$1" $c $N/${c}_norep_magic.spice ${c}_norep verification/lvs/${c}_norep.sch.magic.lvs | tail -1
