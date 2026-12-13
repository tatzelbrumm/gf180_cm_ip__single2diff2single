* NGSPICE file created from pmos_d2s_loads.ext - technology: gf180mcuD

.subckt pmos_d2s_loads vdd l2 pl pr
X0 vdd l2 pl vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X1 vdd l2 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=24.64p ps=0.12608m w=1u l=4u
X2 vdd l2 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X3 pr l2 vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X4 pl l2 vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X5 vdd l2 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X6 pl l2 vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X7 vdd l2 pr vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X8 pr l2 vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X9 vdd l2 pr vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X10 vdd l2 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X11 vdd l2 pl vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
.ends

