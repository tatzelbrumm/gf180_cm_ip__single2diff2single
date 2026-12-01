* NGSPICE file created from oa_nsmall_slot.ext - technology: gf180mcuD

.subckt oa_nsmall_slot vss d10 vpc ks vbr en_b
X0 vpc vbr d10 vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=1u
X1 ks vbr vss vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=1u
X2 ks en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X3 vpc ks vss vss nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=2u
.ends

