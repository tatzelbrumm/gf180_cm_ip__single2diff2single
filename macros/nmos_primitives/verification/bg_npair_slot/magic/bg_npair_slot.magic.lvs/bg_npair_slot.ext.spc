* NGSPICE file created from bg_npair_slot.ext - technology: gf180mcuD

.subckt bg_npair_slot vss ea g eb vpc
X0 vss vss vss vss nfet_06v0 ad=2.4p pd=10.96u as=9.6p ps=43.84u w=5u l=10u
X1 ea g g vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X2 vss vss vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X3 vpc g eb vss nfet_06v0 ad=1.5p pd=5.6u as=2.4p ps=10.96u w=5u l=10u
X4 eb g vpc vss nfet_06v0 ad=2.4p pd=10.96u as=1.5p ps=5.6u w=5u l=10u
X5 g g ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
.ends

