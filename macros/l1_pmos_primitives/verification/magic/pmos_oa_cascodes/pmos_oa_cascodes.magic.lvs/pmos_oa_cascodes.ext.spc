* NGSPICE file created from pmos_oa_cascodes.ext - technology: gf180mcuD

.subckt pmos_oa_cascodes vdd co0 co1 c8 co2 d0 d1 vnc d2 vpc
X0 d0 vpc co0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X1 c8 vpc vnc vdd pfet_06v0 ad=0.416p pd=2.12u as=0.416p ps=2.12u w=1.6u l=1u
X2 vnc vpc c8 vdd pfet_06v0 ad=0.416p pd=2.12u as=0.704p ps=4.08u w=1.6u l=1u
X3 d1 vpc co1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X4 d2 vpc co2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X5 vnc vpc c8 vdd pfet_06v0 ad=0.704p pd=4.08u as=0.416p ps=2.12u w=1.6u l=1u
X6 d0 vpc co0 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X7 c8 vpc vnc vdd pfet_06v0 ad=0.416p pd=2.12u as=0.416p ps=2.12u w=1.6u l=1u
X8 co1 vpc d1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X9 d1 vpc co1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X10 co0 vpc d0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X11 d2 vpc co2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X12 co2 vpc d2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X13 d0 vpc co0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X14 d1 vpc co1 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X15 co1 vpc d1 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X16 co2 vpc d2 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X17 d2 vpc co2 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X18 vnc vpc c8 vdd pfet_06v0 ad=0.416p pd=2.12u as=0.416p ps=2.12u w=1.6u l=1u
X19 co0 vpc d0 vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
.ends

