* NGSPICE file created from pmos_dist_bg_cascodes.ext - technology: gf180mcuD

.subckt pmos_dist_bg_cascodes vdd cb0 cb1 cb2 d0 d1 d2 vpcl
X0 cb2 vpcl d2 vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X1 d0 vpcl cb0 vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X2 d1 vpcl cb1 vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X3 cb1 vpcl d1 vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X4 d2 vpcl cb2 vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X5 cb0 vpcl d0 vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
.ends

