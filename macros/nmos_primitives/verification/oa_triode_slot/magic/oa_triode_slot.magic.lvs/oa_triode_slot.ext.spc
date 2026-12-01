* NGSPICE file created from oa_triode_slot.ext - technology: gf180mcuD

.subckt oa_triode_slot vss vbr vres
X0 vss vbr vres vss nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=17.5u
X1 vbr vbr vbr vss nfet_06v0 ad=0.48p pd=2.96u as=2.16p ps=12.32u w=1u l=17.5u
X2 vss vbr vbr vss nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=17.5u
X3 vres vbr vss vss nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=17.5u
X4 vbr vbr vbr vss nfet_06v0 ad=0.3p pd=1.6u as=0 ps=0 w=1u l=17.5u
X5 vbr vbr vss vss nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=17.5u
.ends

