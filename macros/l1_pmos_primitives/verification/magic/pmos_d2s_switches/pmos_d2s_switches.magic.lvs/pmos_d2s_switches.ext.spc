* NGSPICE file created from pmos_d2s_switches.ext - technology: gf180mcuD

.subckt pmos_d2s_switches vdd en_hv en_b a vabp vbpc
X0 en_b en_hv vdd vdd pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
X1 vabp en_hv vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.7u
X2 vbpc vbpc vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=4u
X3 a en_hv vdd vdd pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
.ends

