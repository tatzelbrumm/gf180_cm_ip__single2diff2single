* NGSPICE file created from pmos_dist_bgv_cascode.ext - technology: gf180mcuD

.subckt pmos_dist_bgv_cascode vdd cbv ivcm vpc_bg
X0 ivcm vpc_bg cbv vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X1 cbv vpc_bg ivcm vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
.ends

