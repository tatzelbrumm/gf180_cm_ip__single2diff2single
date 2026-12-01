* NGSPICE file created from ncasc_s2d_pad.ext - technology: gf180mcuD

.subckt ncasc_s2d_pad vss xc vcmfb x voutp voutn y yc vdd vbnc
X0 vss vss vss vss nfet_06v0 ad=4.8p pd=20.96u as=19.2p ps=83.84u w=10u l=2u
X1 vss vss vss vss nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=2u
X2 y vbnc voutn vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X3 vdd vbnc yc vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X4 voutp vbnc x vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X5 vcmfb vbnc xc vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
.ends

