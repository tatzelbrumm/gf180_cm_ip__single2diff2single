* NGSPICE file created from bd_rxe_pmos.ext - technology: gf180mcuD

.subckt bd_rxe_pmos vdd vpg_e vpc_e d_irb ivcm d_s2d_iref d_d2s_iref vpcl_irb_ext
+ vpcl_s2d_ext vpcl_d2s_ext
X0 vdd vpg_e a_7014_1262# vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X1 a_1646_1262# vpg_e vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X2 a_1646_1262# vpcl_irb_ext d_irb vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X3 vdd vpg_e vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=58.07999p ps=0.29216m w=1u l=4u
X4 vdd vpg_e vpg_e vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X5 a_2918_1262# vpcl_irb_ext ivcm vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X6 a_4190_4150# vpcl_d2s_ext d_d2s_iref vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X7 a_4190_4150# vpcl_d2s_ext d_d2s_iref vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X8 vdd vpg_e a_7014_1262# vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X9 vpg_e vpg_e vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X10 a_4190_4150# vpg_e vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X11 vdd vpg_e vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X12 a_7014_1262# vpg_e vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X13 vdd vpg_e a_1646_1262# vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X14 vdd vpg_e a_4190_4150# vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X15 vdd vpg_e a_2918_1262# vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X16 vdd vpg_e a_4190_4150# vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X17 vpg_e vpc_e vpc_e vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X18 a_7014_1262# vpg_e vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X19 a_2918_1262# vpg_e vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X20 vdd vpc_e vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=1u
X21 vdd vpg_e vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X22 a_2918_1262# vpcl_irb_ext ivcm vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X23 a_1646_1262# vpcl_irb_ext d_irb vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X24 vdd vpg_e vpg_e vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X25 a_7014_1262# vpcl_s2d_ext d_s2d_iref vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X26 vpg_e vpg_e vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X27 a_4190_4150# vpg_e vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X28 a_2918_1262# vpg_e vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X29 a_1646_1262# vpg_e vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X30 vdd vpg_e vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X31 vdd vpg_e a_2918_1262# vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X32 vdd vpg_e a_1646_1262# vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X33 vpg_e vpc_e vpc_e vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X34 a_7014_1262# vpcl_s2d_ext d_s2d_iref vdd pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=1u
X35 vdd vpcl_irb_ext vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=1u
.ends

