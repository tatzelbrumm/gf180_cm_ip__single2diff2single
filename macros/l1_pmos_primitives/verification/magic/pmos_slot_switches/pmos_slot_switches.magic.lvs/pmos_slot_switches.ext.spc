* NGSPICE file created from pmos_slot_switches.ext - technology: gf180mcuD

.subckt pmos_slot_switches vdd en0_b iout0 en1_b iout1 en2_b iout2 en vpg en_bg vpg_bg
+ selbg_b vpcl selbg d0 d1 d2 vpc_bg
X0 vpg_bg en_bg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X1 vpcl selbg_b vpc_bg vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X2 iout0 en0_b d0 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X3 vpcl selbg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X4 iout1 en1_b d1 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X5 iout2 en2_b d2 vdd pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X6 vpg en vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
.ends

