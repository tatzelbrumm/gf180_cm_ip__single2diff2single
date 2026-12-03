* NGSPICE file created from bg_nsmall_slot.ext - technology: gf180mcuD

.subckt bg_nsmall_slot vss ks vpg g en_b
X0 ks g vss vss nfet_06v0 ad=2.9p pd=11.12u as=4.4p ps=20.88u w=10u l=1u
X1 vss en_b ks vss nfet_06v0 ad=0.335p pd=1.82u as=2.9p ps=11.12u w=1u l=1u
X2 vpg ks vss vss nfet_06v0 ad=0.22p pd=1.88u as=0.335p ps=1.82u w=0.5u l=2u
.ends

