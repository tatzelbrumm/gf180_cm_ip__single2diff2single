* NGSPICE file created from g1_pmos_pair_res_bad_short.ext - technology: gf180mcuD

.subckt g1_pmos_pair_res_bad_short G1 G2 D2 S1 S2 B SUB
X0 S1 a_5002_n3068# SUB ppolyf_u_1k_6p0 r_width=1u r_length=37.5u
X1 a_n2626_n2668# a_5002_n3068# SUB ppolyf_u_1k_6p0 r_width=1u r_length=37.5u
X2 S1 G1 D2 B pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X3 S2 G2 D2 B pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X4 D2 G1 S1 B pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X5 a_n2626_n2668# a_5002_n2268# SUB ppolyf_u_1k_6p0 r_width=1u r_length=37.5u
X6 B B S1 B pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X7 S1 B B B pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X8 D2 G2 S2 B pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X9 S2 a_5002_n2268# SUB ppolyf_u_1k_6p0 r_width=1u r_length=37.5u
X10 D2 B D2 B pfet_06v0 ad=2.6p pd=10.52u as=20.8p ps=84.16u w=10u l=1u
X11 D2 B D2 B pfet_06v0 ad=2.6p pd=10.52u as=0 ps=0 w=10u l=1u
.ends

