* NGSPICE file created from ncasc_s2d_pad_c.ext - technology: gf180mcuD

.subckt ncasc_s2d_pad_c vss voutp voutn vbnc x y vdd vcmfb xc yc
X0 vss vbnc vss vss nfet_06v0 ad=2.4p pd=10.96u as=19.2p ps=87.68u w=5u l=2u
X1 vss vbnc vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X2 voutn vbnc y vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X3 vss vbnc vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X4 yc vbnc vdd vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X5 xc vbnc vcmfb vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X6 vss vbnc vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X7 voutp vbnc x vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
.ends

