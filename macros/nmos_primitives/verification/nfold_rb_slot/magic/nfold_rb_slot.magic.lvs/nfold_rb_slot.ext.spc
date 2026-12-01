* NGSPICE file created from nfold_rb_slot.ext - technology: gf180mcuD

.subckt nfold_rb_slot vss vref vdd xp vbnc
X0 vref vbnc vref vss nfet_06v0 ad=4.8p pd=20.96u as=21.6p ps=84.32u w=10u l=2u
X1 vref vbnc vdd vss nfet_06v0 ad=4.8p pd=20.96u as=3p ps=10.6u w=10u l=2u
X2 vbnc vbnc vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X3 vdd vbnc xp vss nfet_06v0 ad=3p pd=10.6u as=4.8p ps=20.96u w=10u l=2u
X4 vdd vbnc vref vss nfet_06v0 ad=3p pd=10.6u as=3p ps=10.6u w=10u l=2u
X5 vref vbnc vdd vss nfet_06v0 ad=3p pd=10.6u as=3p ps=10.6u w=10u l=2u
X6 vdd vbnc vref vss nfet_06v0 ad=3p pd=10.6u as=3p ps=10.6u w=10u l=2u
X7 vdd vbnc vdd vss nfet_06v0 ad=3p pd=10.6u as=22.8p ps=84.56u w=10u l=2u
.ends

