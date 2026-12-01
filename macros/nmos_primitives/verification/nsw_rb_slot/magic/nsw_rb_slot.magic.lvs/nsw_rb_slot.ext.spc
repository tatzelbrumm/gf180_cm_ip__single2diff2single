* NGSPICE file created from nsw_rb_slot.ext - technology: gf180mcuD

.subckt nsw_rb_slot vss iref ni vcm vref en en_b
X0 ni en iref vss nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X1 vref en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X2 vcm en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X3 vss en_b ni vss nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
.ends

