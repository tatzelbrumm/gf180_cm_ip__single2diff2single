* NGSPICE file created from pmos_bg_mirror.ext - technology: gf180mcuD

.subckt pmos_bg_mirror vpg_bg ca cb vdd
X0 vdd vpg_bg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=26.72p ps=0.13824m w=1u l=4u
X1 ca vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X2 vdd vpg_bg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X3 vdd vpg_bg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X4 cb vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X5 vdd vpg_bg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X6 ca vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X7 cb vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X8 vdd vpg_bg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X9 vdd vpg_bg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X10 vdd vpg_bg ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X11 vdd vpg_bg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X12 vdd vpg_bg cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X13 vdd vpg_bg cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X14 vdd vpg_bg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X15 vdd vpg_bg ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
.ends

