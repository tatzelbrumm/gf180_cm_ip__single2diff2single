* NGSPICE file created from xgate.ext - technology: gf180mcuD

.subckt xgate ena_b vdd in out vss ena
X0 out ena_b in vdd pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X1 out ena in vss nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
.ends

