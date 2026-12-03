* NGSPICE file created from pmos_oa_cascodes.ext - technology: gf180mcuD

.subckt pmos_oa_cascodes vdd co0 co1 co2 d0 d1 d2 vpc_oa
X0 d0 vpc_oa co0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X1 co2 vpc_oa d2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X2 d2 vpc_oa co2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X3 d1 vpc_oa co1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X4 d2 vpc_oa co2 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X5 d0 vpc_oa co0 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X6 co2 vpc_oa d2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X7 co1 vpc_oa d1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X8 d1 vpc_oa co1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X9 co0 vpc_oa d0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X10 d0 vpc_oa co0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X11 d1 vpc_oa co1 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X12 co1 vpc_oa d1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X13 d2 vpc_oa co2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X14 co0 vpc_oa d0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
.ends

