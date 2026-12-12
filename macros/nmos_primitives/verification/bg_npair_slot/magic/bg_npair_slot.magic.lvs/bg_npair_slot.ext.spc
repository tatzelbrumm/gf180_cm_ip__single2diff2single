* NGSPICE file created from bg_npair_slot.ext - technology: gf180mcuD

.subckt bg_npair_slot vss g vpc ea eb
X0 vss g vss vss nfet_06v0 ad=0.48p pd=2.96u as=1.92p ps=11.84u w=1u l=10u
X1 vss g vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=10u
X2 g g ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X3 g g ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X4 vpc g eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X5 vpc g eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
.ends

