* NGSPICE file created from hv_inv_1.ext - technology: gf180mcuD

.subckt hv_inv_1 vdd A X vss
X0 X A vss vss nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X1 X A vdd vdd pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
.ends

