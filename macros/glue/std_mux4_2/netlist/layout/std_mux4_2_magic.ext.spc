* NGSPICE file created from std_mux4_2.ext - technology: gf180mcuD

.subckt std_mux4_2 VDD VSS C D Y B A S0 S1
X0 VDD D a_948_440# VDD pfet_03v3 ad=0.3588p pd=1.9u as=0.79695p ps=2.535u w=1.38u l=0.28u
X1 VSS a_1339_24# Y VSS nfet_03v3 ad=0.76p pd=3.52u as=0.26p ps=1.52u w=1u l=0.28u
X2 a_948_440# a_596_24# a_652_68# VDD pfet_03v3 ad=0.79695p pd=2.535u as=0.3588p ps=1.9u w=1.38u l=0.28u
X3 VDD A a_3287_68# VDD pfet_03v3 ad=0.3657p pd=1.91u as=0.41745p ps=1.985u w=1.38u l=0.28u
X4 a_2802_68# B VSS VSS nfet_03v3 ad=0.28p pd=1.56u as=0.26p ps=1.52u w=1u l=0.28u
X5 a_3287_68# a_596_24# a_2194_68# VSS nfet_03v3 ad=0.57p pd=2.14u as=0.6525p ps=2.305u w=1u l=0.28u
X6 a_2802_68# B VDD VDD pfet_03v3 ad=0.7935p pd=2.53u as=0.3588p ps=1.9u w=1.38u l=0.28u
X7 Y a_1339_24# VSS VSS nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X8 a_2194_68# S0 a_2802_68# VSS nfet_03v3 ad=0.6525p pd=2.305u as=0.28p ps=1.56u w=1u l=0.28u
X9 a_396_68# C VSS VSS nfet_03v3 ad=0.5p pd=2u as=0.44p ps=2.88u w=1u l=0.28u
X10 VSS S1 a_2098_320# VSS nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X11 a_1339_24# S1 a_652_68# VSS nfet_03v3 ad=0.26p pd=1.52u as=1.075p ps=4.15u w=1u l=0.28u
X12 Y a_1339_24# VDD VDD pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X13 VSS D a_948_440# VSS nfet_03v3 ad=0.26p pd=1.52u as=0.315p ps=1.63u w=1u l=0.28u
X14 a_2194_68# a_2098_320# a_1339_24# VSS nfet_03v3 ad=1.24p pd=4.48u as=0.26p ps=1.52u w=1u l=0.28u
X15 a_396_68# C VDD VDD pfet_03v3 ad=1.1592p pd=3.06u as=0.6072p ps=3.64u w=1.38u l=0.28u
X16 a_948_440# S0 a_652_68# VSS nfet_03v3 ad=0.315p pd=1.63u as=0.8625p ps=2.725u w=1u l=0.28u
X17 a_652_68# a_596_24# a_396_68# VSS nfet_03v3 ad=0.8625p pd=2.725u as=0.5p ps=2u w=1u l=0.28u
X18 VDD a_1339_24# Y VDD pfet_03v3 ad=1.0488p pd=4.28u as=0.3588p ps=1.9u w=1.38u l=0.28u
X19 a_1339_24# a_2098_320# a_652_68# VDD pfet_03v3 ad=0.3588p pd=1.9u as=2.5875p ps=6.51u w=1.38u l=0.28u
X20 a_2194_68# a_596_24# a_2802_68# VDD pfet_03v3 ad=0.8625p pd=2.63u as=0.7935p ps=2.53u w=1.38u l=0.28u
X21 a_596_24# S0 VSS VSS nfet_03v3 ad=0.795p pd=3.59u as=0.265p ps=1.53u w=1u l=0.28u
X22 a_596_24# S0 VDD VDD pfet_03v3 ad=1.0971p pd=4.35u as=0.3657p ps=1.91u w=1.38u l=0.28u
X23 a_2194_68# S1 a_1339_24# VDD pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X24 VDD S1 a_2098_320# VDD pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X25 a_3287_68# S0 a_2194_68# VDD pfet_03v3 ad=0.41745p pd=1.985u as=0.8625p ps=2.63u w=1.38u l=0.28u
X26 VSS A a_3287_68# VSS nfet_03v3 ad=0.265p pd=1.53u as=0.57p ps=2.14u w=1u l=0.28u
X27 a_652_68# S0 a_396_68# VDD pfet_03v3 ad=0.3588p pd=1.9u as=1.1592p ps=3.06u w=1.38u l=0.28u
.ends

