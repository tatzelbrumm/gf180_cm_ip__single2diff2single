* NGSPICE file created from l2s_rbus.ext - technology: gf180mcuD

.subckt l2s_rbus bus0_i bus1_i vcm vref analog_bus0 analog_bus1 analog_bus2 analog_bus3
+ sub
X0 sub sub sub ppolyf_u_1k_6p0 r_width=1u r_length=50u
X1 analog_bus3 vref sub ppolyf_u_1k_6p0 r_width=1u r_length=50u
X2 analog_bus1 bus1_i sub ppolyf_u_1k_6p0 r_width=1u r_length=50u
X3 sub sub sub ppolyf_u_1k_6p0 r_width=1u r_length=50u
X4 analog_bus2 vcm sub ppolyf_u_1k_6p0 r_width=1u r_length=50u
X5 sub sub sub ppolyf_u_1k_6p0 r_width=1u r_length=50u
X6 analog_bus0 bus0_i sub ppolyf_u_1k_6p0 r_width=1u r_length=50u
X7 sub sub sub ppolyf_u_1k_6p0 r_width=1u r_length=50u
.ends

