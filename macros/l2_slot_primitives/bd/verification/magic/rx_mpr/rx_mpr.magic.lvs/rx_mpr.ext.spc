* NGSPICE file created from rx_mpr.ext - technology: gf180mcuD

.subckt rx_mpr vpg vpg_d vdd
X0 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=16.16p ps=86.72u w=1u l=4u
X1 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X2 vpg_d vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X3 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X4 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X5 vdd vpg vpg_d vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X6 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X7 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X8 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X9 vpg_d vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X10 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X11 vdd vpg vpg_d vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
.ends

