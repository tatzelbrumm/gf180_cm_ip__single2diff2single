* NGSPICE file created from bd_rxh1_pmos.ext - technology: gf180mcuD

.subckt bd_rxh1_pmos vdd vpg_h1 vpc_h1 d_irb vpcl_irb_hb
X0 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=26.4p ps=0.1376m w=1u l=4u
X1 vpg_h1 vpc_h1 vpc_h1 vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X2 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X3 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X4 vdd vpg_h1 vpg_h1 vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X5 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X6 a_1106_866# vpg_h1 vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X7 vdd vpg_h1 vpg_h1 vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X8 a_1106_866# vpg_h1 vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X9 vdd vpc_h1 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=1u
X10 vdd vpg_h1 a_1106_866# vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X11 vpg_h1 vpg_h1 vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X12 vdd vpcl_irb_hb vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=1u
X13 a_1106_866# vpcl_irb_hb d_irb vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X14 vdd vpg_h1 a_1106_866# vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X15 vpg_h1 vpc_h1 vpc_h1 vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X16 vpg_h1 vpg_h1 vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X17 a_1106_866# vpcl_irb_hb d_irb vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
.ends

