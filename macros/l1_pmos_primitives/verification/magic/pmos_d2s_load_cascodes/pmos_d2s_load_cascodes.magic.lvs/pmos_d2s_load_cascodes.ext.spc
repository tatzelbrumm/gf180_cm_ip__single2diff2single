* NGSPICE file created from pmos_d2s_load_cascodes.ext - technology: gf180mcuD

.subckt pmos_d2s_load_cascodes vdd l2 pl a pr vbpc
X0 pl vbpc l2 vdd pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X1 pr vbpc a vdd pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X2 l2 vbpc pl vdd pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X3 a vbpc pr vdd pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
.ends

