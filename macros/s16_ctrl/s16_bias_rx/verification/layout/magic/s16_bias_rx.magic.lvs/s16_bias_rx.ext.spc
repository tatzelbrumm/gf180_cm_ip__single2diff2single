* NGSPICE file created from s16_bias_rx.ext - technology: gf180mcuD

.subckt s16_bias_rx vdd vss vpg iin vpc en
X0 vdd vpg vpg vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X1 vpg vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X2 iin iin vss vss nfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=6u
X3 vpg vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X4 vpg en vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X5 vpg vpc vpc vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X6 vpc en l2s_n_w1l1_0.s vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X7 vdd vpg vpg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X8 l2s_n_w1l1_0.s iin vss vss nfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=6u
X9 vpc vpc vpg vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
.ends

