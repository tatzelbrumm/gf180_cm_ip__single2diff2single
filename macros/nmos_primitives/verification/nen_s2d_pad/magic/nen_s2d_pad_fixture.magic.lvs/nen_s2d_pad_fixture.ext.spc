* NGSPICE file created from nen_s2d_pad_fixture.ext - technology: gf180mcuD

.subckt nen_s2d_pad_fixture vss en_b en_3v3 kpm
X0 vss en_b kpm vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X1 kpm en_b en_3v3 vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X2 en_b en_3v3 vss vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
.ends

