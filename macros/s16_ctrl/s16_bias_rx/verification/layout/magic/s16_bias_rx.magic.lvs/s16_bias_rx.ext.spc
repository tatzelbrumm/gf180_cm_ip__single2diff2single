* NGSPICE file created from s16_bias_rx.ext - technology: gf180mcuD

.subckt s16_bias_rx vdd vss iin en iout
X0 iout l2s_p_w1l1_0.d vdd vdd pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=4u
X1 iin iin vss vss nfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=6u
X2 vdd l2s_p_w1l1_0.d iout vdd pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=4u
X3 l2s_p_w1l1_0.d en l2s_n_w1l1_0.s vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X4 vdd l2s_p_w1l1_0.d l2s_p_w1l1_0.d vdd pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=4u
X5 l2s_n_w1l1_0.s iin vss vss nfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=6u
X6 l2s_p_w1l1_0.d en vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X7 l2s_p_w1l1_0.d l2s_p_w1l1_0.d vdd vdd pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=4u
.ends

