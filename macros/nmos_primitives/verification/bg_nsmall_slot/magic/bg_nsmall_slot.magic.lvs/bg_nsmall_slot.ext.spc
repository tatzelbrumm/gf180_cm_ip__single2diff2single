* NGSPICE file created from bg_nsmall_slot.ext - technology: gf180mcuD

.subckt bg_nsmall_slot vss ks vpg g en_b
X0 ks g vss vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=1u
X1 ks en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X2 vpg ks vss vss nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=2u
.ends

