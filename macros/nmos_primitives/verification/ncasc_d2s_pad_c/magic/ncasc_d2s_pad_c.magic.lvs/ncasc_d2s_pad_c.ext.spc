* NGSPICE file created from ncasc_d2s_pad_c.ext - technology: gf180mcuD

.subckt ncasc_d2s_pad_c vss l1 b vbnc x y
X0 vss vbnc vss vss nfet_06v0 ad=1.8p pd=8.46u as=14.4p ps=67.68u w=3.75u l=3u
X1 x vbnc l1 vss nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X2 vss vbnc vss vss nfet_06v0 ad=1.8p pd=8.46u as=0 ps=0 w=3.75u l=3u
X3 y vbnc b vss nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X4 l1 vbnc x vss nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X5 y vbnc b vss nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X6 vss vbnc vss vss nfet_06v0 ad=1.8p pd=8.46u as=0 ps=0 w=3.75u l=3u
X7 b vbnc y vss nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X8 x vbnc l1 vss nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X9 b vbnc y vss nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X10 l1 vbnc x vss nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X11 vss vbnc vss vss nfet_06v0 ad=1.8p pd=8.46u as=0 ps=0 w=3.75u l=3u
.ends

