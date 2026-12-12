* NGSPICE file created from pmos_s2d_pd_switches.ext - technology: gf180mcuD

.subckt pmos_s2d_pd_switches vdd en_3v3 voutp voutn vbpc vcm
X0 vbpc vbpc vdd vdd pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=6u
X1 voutp en_3v3 vcm vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X2 voutn en_3v3 vcm vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
.ends

