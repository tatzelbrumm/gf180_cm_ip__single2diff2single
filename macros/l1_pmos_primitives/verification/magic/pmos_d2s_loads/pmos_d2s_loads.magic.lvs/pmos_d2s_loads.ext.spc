* NGSPICE file created from pmos_d2s_loads.ext - technology: gf180mcuD

.subckt pmos_d2s_loads vdd l2 pl pr
X0 vdd vdd vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=29.28p ps=0.12976m w=6u l=4u
X1 pl l2 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X2 vdd l2 pl vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X3 vdd l2 pl vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X4 vdd vdd vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X5 pl l2 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X6 vdd vdd vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X7 pr l2 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X8 vdd l2 pr vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X9 vdd l2 pr vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X10 vdd vdd vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X11 pr l2 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
.ends

