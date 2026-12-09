set c1 [readnet spice slot16_interface.ext.spice]
set c2 [readnet spice ref.spice]
flatten class "$c1 gf180_cm_io__asig_out_gutted"
flatten class "$c2 gf180_cm_io__asig_out_gutted"
lvs "$c1 slot16_interface" "$c2 slot16_interface" /foss/pdks/gf180mcuD/libs.tech/netgen/gf180mcuD_setup.tcl comp.out
quit
