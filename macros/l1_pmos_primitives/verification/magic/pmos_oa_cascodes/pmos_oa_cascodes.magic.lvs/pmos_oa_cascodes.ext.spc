* NGSPICE file created from pmos_oa_cascodes.ext - technology: gf180mcuD

.subckt pmos_oa_cascodes vdd d0 co0 d1 co1 vnc c8 vpg vbr c2 d2 co2 vpc
X0 d1 vpc co1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X1 d0 vpc co0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X2 vnc vpc c8 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X3 co0 vpc d0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X4 co1 vpc d1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X5 d2 vpc co2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X6 d1 vpc co1 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X7 d0 vpc co0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X8 vpc vpc vpg vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X9 d1 vpc co1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X10 co2 vpc d2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X11 co1 vpc d1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X12 d2 vpc co2 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X13 vbr vpc c2 vdd pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=1u
X14 d2 vpc co2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X15 d0 vpc co0 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X16 co2 vpc d2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X17 co0 vpc d0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X18 c8 vpc vnc vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
.ends

