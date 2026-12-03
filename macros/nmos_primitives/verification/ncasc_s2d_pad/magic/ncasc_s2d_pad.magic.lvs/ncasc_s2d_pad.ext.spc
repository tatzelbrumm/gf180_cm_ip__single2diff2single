* NGSPICE file created from ncasc_s2d_pad.ext - technology: gf180mcuD

.subckt ncasc_s2d_pad vss voutp voutn vbnc x y vcmfb vdd xc yc
X0 voutp vbnc x vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X1 vss vbnc vss vss nfet_06v0 ad=4.8p pd=20.96u as=38.4p ps=0.16768m w=10u l=2u
X2 vss vbnc vss vss nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=2u
X3 xc vbnc vcmfb vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X4 voutn vbnc y vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X5 vss vbnc vss vss nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=2u
X6 yc vbnc vdd vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X7 vss vbnc vss vss nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=2u
.ends

