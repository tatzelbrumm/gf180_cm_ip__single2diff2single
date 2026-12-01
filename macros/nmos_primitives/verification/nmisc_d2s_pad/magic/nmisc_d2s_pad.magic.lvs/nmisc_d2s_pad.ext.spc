* NGSPICE file created from nmisc_d2s_pad.ext - technology: gf180mcuD

.subckt nmisc_d2s_pad vss iref ni vabn en_b vbnc dc1 dc2 vcn2 en_hv pde en_3v3
X0 en_3v3 en_3v3 pde vss nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X1 vcn2 vcn2 dc2 vss nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=2u
X2 ni en_hv iref vss nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.7u
X3 dc1 dc1 vss vss nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=2u
X4 pde en_3v3 vss vss nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X5 vabn en_b vss vss nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.7u
X6 en_b en_hv vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X7 dc2 dc2 dc1 vss nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=2u
X8 vbnc vbnc vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=12u
X9 vss en_b ni vss nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.7u
.ends

