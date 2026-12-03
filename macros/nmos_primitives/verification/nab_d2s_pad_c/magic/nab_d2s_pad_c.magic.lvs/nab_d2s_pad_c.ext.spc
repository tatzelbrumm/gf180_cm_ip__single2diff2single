* NGSPICE file created from nab_d2s_pad_c.ext - technology: gf180mcuD

.subckt nab_d2s_pad_c vss l2 a vcn2 ndl nda vabn l1 b dabn
X0 ndl vcn2 l2 vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X1 nda vcn2 a vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X2 vss vabn vss vss nfet_06v0 ad=1.92p pd=8.96u as=10.8p ps=52.68u w=4u l=1u
X3 vss vabn vss vss nfet_06v0 ad=1.56p pd=7.46u as=0 ps=0 w=3.25u l=1u
X4 ndl vcn2 l2 vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X5 l1 vabn ndl vss nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X6 nda vcn2 a vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X7 vss vcn2 vss vss nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X8 dabn vabn vabn vss nfet_06v0 ad=1.56p pd=7.46u as=1.56p ps=7.46u w=3.25u l=1u
X9 l1 vabn ndl vss nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X10 nda vcn2 a vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X11 vss vcn2 vss vss nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X12 ndl vcn2 l2 vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X13 nda vcn2 a vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X14 ndl vcn2 l2 vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X15 l1 vabn ndl vss nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X16 b vabn nda vss nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
.ends

