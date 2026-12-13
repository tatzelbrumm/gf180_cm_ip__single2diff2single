* NGSPICE file created from bd_rx_nmos.ext - technology: gf180mcuD

.subckt bd_rx_nmos vss iin n2
X0 n2 iin vss vss nfet_06v0 ad=1.44p pd=6.96u as=1.44p ps=6.96u w=3u l=6u
X1 vss iin vss vss nfet_06v0 ad=0.48p pd=2.96u as=7.68p ps=39.68u w=1u l=6u
X2 iin iin vss vss nfet_06v0 ad=1.44p pd=6.96u as=1.44p ps=6.96u w=3u l=6u
X3 vss iin vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X4 n2 iin vss vss nfet_06v0 ad=1.44p pd=6.96u as=1.44p ps=6.96u w=3u l=6u
X5 iin iin vss vss nfet_06v0 ad=1.44p pd=6.96u as=1.44p ps=6.96u w=3u l=6u
.ends

