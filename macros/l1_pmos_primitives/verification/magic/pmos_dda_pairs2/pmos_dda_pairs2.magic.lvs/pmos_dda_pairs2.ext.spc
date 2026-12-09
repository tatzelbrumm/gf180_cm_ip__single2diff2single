* NGSPICE file created from pmos_dda_pairs2.ext - technology: gf180mcuD

.subckt pmos_dda_pairs2 u0_gp u0_y u0_sa u1_gn u1_x u1_sb u1_gp u1_y u1_sa u0_gn u0_x
+ u0_sb
X0 u1_sb u1_gn u1_x u1_sb pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X1 u0_y u0_gp u0_sa u0_sa pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X2 u0_sb u0_gn u0_x u0_sb pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X3 u0_sa u0_gp u0_y u0_sa pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X4 u1_x u1_gn u1_sb u1_sb pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X5 u0_x u0_gn u0_sb u0_sb pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X6 u1_sa u1_gp u1_y u1_sa pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X7 u1_y u1_gp u1_sa u1_sa pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
.ends

