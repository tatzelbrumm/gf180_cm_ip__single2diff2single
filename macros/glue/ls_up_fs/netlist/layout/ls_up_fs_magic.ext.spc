* NGSPICE file created from ls_up_fs.ext - technology: gf180mcuD

.subckt ls_up_fs out_b out in vddh vss
X0 a_20504_n400# vss a_16400_0# vddh pfet_06v0 ad=0.22p pd=1.88u as=0.13p ps=1.02u w=0.5u l=20u
X1 a_16400_0# vss a_12296_0# vddh pfet_06v0 ad=0.13p pd=1.02u as=0.13p ps=1.02u w=0.5u l=20u
X2 a_12296_n400# vss a_8192_n400# vddh pfet_06v0 ad=0.13p pd=1.02u as=0.13p ps=1.02u w=0.5u l=20u
X3 vddh a_688_n1392# out_b vddh pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=1u
X4 a_4088_n400# vss a_0_n400# vddh pfet_06v0 ad=0.13p pd=1.02u as=0.22p ps=1.88u w=0.5u l=20u
X5 a_16400_n400# vss a_12296_n400# vddh pfet_06v0 ad=0.13p pd=1.02u as=0.13p ps=1.02u w=0.5u l=20u
X6 vddh a_0_n400# vddh vddh pfet_06v0 ad=1.76p pd=8.88u as=6.6p ps=36.16u w=4u l=4u
X7 vss a_0_n400# a_688_n1392# vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X8 vddh a_0_n400# a_688_n1392# vddh pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=1u
X9 a_4088_0# vss vddh vddh pfet_06v0 ad=0.13p pd=1.02u as=0.22p ps=1.88u w=0.5u l=20u
X10 vss out_b out vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X11 a_12296_0# vss a_8192_0# vddh pfet_06v0 ad=0.13p pd=1.02u as=0.13p ps=1.02u w=0.5u l=20u
X12 a_20504_n400# vss a_16400_n400# vddh pfet_06v0 ad=0.22p pd=1.88u as=0.13p ps=1.02u w=0.5u l=20u
X13 vddh out_b out vddh pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=1u
X14 a_8192_0# vss a_4088_0# vddh pfet_06v0 ad=0.13p pd=1.02u as=0.13p ps=1.02u w=0.5u l=20u
X15 a_8192_n400# vss a_4088_n400# vddh pfet_06v0 ad=0.13p pd=1.02u as=0.13p ps=1.02u w=0.5u l=20u
X16 vss a_688_n1392# out_b vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X17 vddh a_688_n1392# a_0_n400# vddh pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=5u
X18 vss in a_0_n400# vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
.ends

