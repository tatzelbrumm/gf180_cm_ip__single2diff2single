* NGSPICE file created from l2s_pd.ext - technology: gf180mcuD

.subckt l2s_pd vss vcm vref en_b
X0 vss en_b vcm vss nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X1 vref en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
.ends

