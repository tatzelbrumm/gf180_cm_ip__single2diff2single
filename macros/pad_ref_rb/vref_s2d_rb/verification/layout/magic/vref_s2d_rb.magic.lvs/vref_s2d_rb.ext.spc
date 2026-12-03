* NGSPICE file created from vref_s2d_rb.ext - technology: gf180mcuD

.subckt vref_s2d_rb vss vref en_b ni vbnc vdd
X0 vdd vbnc vref vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X1 vss ni vref vss nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X2 vdd vbnc vref vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X3 vdd vbnc vref vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X4 vref ni vss vss nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X5 vref en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X6 vdd vbnc vref vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
.ends

