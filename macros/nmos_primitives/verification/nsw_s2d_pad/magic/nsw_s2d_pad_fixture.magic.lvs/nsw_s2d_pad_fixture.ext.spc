* NGSPICE file created from nsw_s2d_pad_fixture.ext - technology: gf180mcuD

.subckt nsw_s2d_pad_fixture iref ni vss voutp vcm voutn vbnc en_3v3 en_3v3_b
X0 vbnc vbnc vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X1 voutn en_3v3_b vcm vss nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X2 ni en_3v3 iref vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X3 vss en_3v3_b ni vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X4 vcm en_3v3_b voutp vss nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
.ends

