* NGSPICE file created from pmos_s2d_load_cascodes.ext - technology: gf180mcuD

.subckt pmos_s2d_load_cascodes vdd vbpc lp ln dd voutp voutn vcmfb
X0 voutp vbpc lp vdd pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X1 vdd vbpc vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=1.76p ps=11.52u w=1u l=2u
X2 voutn vbpc ln vdd pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X3 vcmfb vbpc dd vdd pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X4 voutp vbpc lp vdd pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X5 vdd vbpc vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=2u
X6 vcmfb vbpc dd vdd pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X7 voutn vbpc ln vdd pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
.ends

