* NGSPICE file created from nmirror_rb_slot.ext - technology: gf180mcuD

.subckt nmirror_rb_slot vss ni vbp vref
X0 vss ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=5.568p ps=30.4u w=1.2u l=6u
X1 vss ni ni vss nfet_06v0 ad=0.36p pd=1.8u as=0.36p ps=1.8u w=1.2u l=6u
X2 vss ni ni vss nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X3 ni ni vss vss nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X4 vbp ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X5 vbp ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X6 vss ni ni vss nfet_06v0 ad=0.36p pd=1.8u as=0.36p ps=1.8u w=1.2u l=6u
X7 vref ni vss vss nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=6u
X8 ni ni vss vss nfet_06v0 ad=0.36p pd=1.8u as=0.36p ps=1.8u w=1.2u l=6u
X9 vss ni vref vss nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=6u
X10 vss ni vss vss nfet_06v0 ad=0.36p pd=1.8u as=0 ps=0 w=1.2u l=6u
.ends

