* NGSPICE file created from ncasc_s2d_pad.ext - technology: gf180mcuD

.subckt ncasc_s2d_pad vss voutp voutn vbnc x y vdd vcmfb xc yc
X0 vss vbnc vss vss nfet_06v0 ad=0.48p pd=2.96u as=3.84p ps=23.68u w=1u l=2u
X1 xc vbnc vcmfb vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X2 vss vbnc vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X3 voutp vbnc x vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X4 vss vbnc vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X5 vss vbnc vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X6 yc vbnc vdd vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X7 voutn vbnc y vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
.ends

