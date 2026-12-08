* NGSPICE file created from pmos_rb_tubs.ext - technology: gf180mcuD

.subckt pmos_rb_tubs bt BA_d BA_g BB_d
X0 BA_d BA_g bt bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X1 bt BB_d BB_d bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X2 BB_d BB_d bt bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X3 bt BA_g BA_d bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
.ends

