* NGSPICE file created from pmos_bg_cascodes.ext - technology: gf180mcuD

.subckt pmos_bg_cascodes vdd g ca vpg_bg cb ivcm cbv vpc_bg
X0 cb vpc_bg vpg_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X1 ca vpc_bg g vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X2 vpg_bg vpc_bg cb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X3 g vpc_bg ca vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X4 cbv vpc_bg ivcm vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X5 ivcm vpc_bg cbv vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
.ends

