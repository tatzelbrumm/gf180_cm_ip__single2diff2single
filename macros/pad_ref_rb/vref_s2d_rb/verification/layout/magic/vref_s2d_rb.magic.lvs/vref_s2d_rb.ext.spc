* NGSPICE file created from vref_s2d_rb.ext - technology: gf180mcuD

.subckt vref_s2d_rb vss vref en_b ni vbnc vdd
X0 vss ni vref vss nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X1 vref ni vss vss nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X2 vdd vbnc vref vss nfet_06v0 ad=19.2p pd=80.95999u as=19.2p ps=80.95999u w=40u l=2u
X3 vref en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
.ends

