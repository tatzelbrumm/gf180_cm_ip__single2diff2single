* NGSPICE file created from rx_mn.ext - technology: gf180mcuD

.subckt rx_mn vss iin n2
X0 vss iin vss vss nfet_06v0 ad=0.48p pd=2.96u as=7.68p ps=37.76u w=1u l=6u
X1 n2 iin vss vss nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X2 vss iin vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X3 iin iin vss vss nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
.ends

