* NGSPICE file created from bg_npair_slot.ext - technology: gf180mcuD

.subckt bg_npair_slot vss g vpc ea eb
X0 vss g vss vss nfet_06v0 ad=2.4p pd=10.96u as=9.6p ps=43.84u w=5u l=10u
X1 vpc g eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X2 vpc g eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X3 g g ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X4 vss g vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X5 g g ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
.ends

