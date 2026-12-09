* NGSPICE file created from pmos_d2s_load_cascodes.ext - technology: gf180mcuD

.subckt pmos_d2s_load_cascodes vdd vbpc pl pr l2 a
X0 vdd vbpc vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=3.52p ps=23.04u w=1u l=3u
X1 vdd vbpc vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=3u
X2 a vbpc pr vdd pfet_06v0 ad=6.6p pd=30.88u as=6.6p ps=30.88u w=15u l=3u
X3 l2 vbpc pl vdd pfet_06v0 ad=6.6p pd=30.88u as=6.6p ps=30.88u w=15u l=3u
X4 pl vbpc l2 vdd pfet_06v0 ad=6.6p pd=30.88u as=6.6p ps=30.88u w=15u l=3u
X5 pr vbpc a vdd pfet_06v0 ad=6.6p pd=30.88u as=6.6p ps=30.88u w=15u l=3u
X6 vdd vbpc vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=3u
X7 vdd vbpc vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=3u
.ends

