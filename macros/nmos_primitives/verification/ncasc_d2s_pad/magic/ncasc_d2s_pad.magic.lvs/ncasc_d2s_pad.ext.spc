* NGSPICE file created from ncasc_d2s_pad.ext - technology: gf180mcuD

.subckt ncasc_d2s_pad vss x l1 y b vbnc
X0 l1 vbnc x vss nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X1 vss vss vss vss nfet_06v0 ad=3.6p pd=15.96u as=14.4p ps=63.84u w=7.5u l=3u
X2 vss vss vss vss nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X3 x vbnc l1 vss nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X4 b vbnc y vss nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X5 y vbnc b vss nfet_06v0 ad=2.25p pd=8.1u as=2.25p ps=8.1u w=7.5u l=3u
X6 b vbnc y vss nfet_06v0 ad=2.25p pd=8.1u as=2.25p ps=8.1u w=7.5u l=3u
X7 l1 vbnc x vss nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X8 y vbnc b vss nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X9 x vbnc l1 vss nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
.ends

