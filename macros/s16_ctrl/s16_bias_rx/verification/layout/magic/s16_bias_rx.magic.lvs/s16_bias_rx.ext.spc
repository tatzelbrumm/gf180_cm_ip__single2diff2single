* NGSPICE file created from s16_bias_rx.ext - technology: gf180mcuD

.subckt s16_bias_rx vdd vpg vpc en vss iin
X0 vpg vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X1 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=16.6p ps=89.6u w=1u l=4u
X2 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X3 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X4 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X5 vdd vpg vpg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X6 vpg vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X7 vpc vpc vpg vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X8 vpg en vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X9 vpc en rx_mn_0.n2 vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X10 rx_mn_0.n2 iin vss vss nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X11 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X12 vpg vpc vpc vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X13 vdd vpg vpg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X14 vss iin vss vss nfet_06v0 ad=0.48p pd=2.96u as=7.68p ps=37.76u w=1u l=6u
X15 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X16 iin iin vss vss nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X17 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X18 vss iin vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X19 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
.ends

