* NGSPICE file created from pmos_rb_tubs.ext - technology: gf180mcuD

.subckt pmos_rb_tubs BA_g BA_d BA_s BB_d BB_s
X0 BA_s BA_g BA_d BA_s pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X1 BB_d BB_d BB_s BB_s pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X2 BA_d BA_g BA_s BA_s pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X3 BB_s BB_d BB_d BB_s pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
.ends

