* NGSPICE file created from nsw_rb_slot.ext - technology: gf180mcuD

.subckt nsw_rb_slot vss iref en vcm vref ni en_b
X0 vcm en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=1u
X1 vss en_b ni vss nfet_06v0 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=1u
X2 ni en iref vss nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=1u
X3 vref en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
.ends

