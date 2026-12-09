* NGSPICE file created from nsw_s2d_pad_fixture.ext - technology: gf180mcuD

.subckt nsw_s2d_pad_fixture ni vcm en_3v3_b vss voutp voutn
X0 ni en_3v3_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X1 vcm en_3v3_b voutn vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X2 vcm en_3v3_b voutp vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
.ends

