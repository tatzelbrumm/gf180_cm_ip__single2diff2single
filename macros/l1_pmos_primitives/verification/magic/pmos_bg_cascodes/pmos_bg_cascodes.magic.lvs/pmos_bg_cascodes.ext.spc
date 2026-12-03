* NGSPICE file created from pmos_bg_cascodes.ext - technology: gf180mcuD

.subckt pmos_bg_cascodes vdd cb ca vpg_bg g vpc_bg
X0 vpg_bg vpc_bg cb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X1 g vpc_bg ca vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X2 ca vpc_bg g vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X3 cb vpc_bg vpg_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
.ends

