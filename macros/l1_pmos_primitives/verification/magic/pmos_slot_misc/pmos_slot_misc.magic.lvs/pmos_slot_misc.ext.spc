* NGSPICE file created from pmos_slot_misc.ext - technology: gf180mcuD

.subckt pmos_slot_misc vdd en_b ms1 en_b_bg ks_bg en_b_rb ni ks iref
X0 ks_bg en_b_bg vdd vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=60u
X1 ms1 en_b vdd vdd pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X2 ni en_b_rb iref vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X3 ms1 en_b ks vdd pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
.ends

