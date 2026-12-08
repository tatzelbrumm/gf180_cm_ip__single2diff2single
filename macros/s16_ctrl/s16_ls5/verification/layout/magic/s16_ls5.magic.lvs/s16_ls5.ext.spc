* NGSPICE file created from s16_ls5.ext - technology: gf180mcuD

.subckt s16_ls5 vss in out_b vdd5 out vdd3
X0 vdd5 a_1427_1958# a_1339_2050# vdd5 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X1 vss level_shift_5v_0.in_p a_1339_2050# vss nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X2 a_1891_2050# a_1427_1958# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X3 vss in level_shift_5v_0.in_p vss nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X4 vdd5 a_1891_2050# out_b vdd5 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X5 vss a_1891_2050# out_b vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X6 a_1427_1958# a_1339_2050# vdd5 vdd5 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X7 out out_b vss vss nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X8 vdd5 a_1891_2050# out_b vdd5 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X9 level_shift_5v_0.in_p in vdd3 vdd3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X10 vss a_1891_2050# out_b vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X11 out out_b vdd5 vdd5 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X12 a_1339_2050# level_shift_5v_0.in_p vss vss nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X13 vdd5 a_1427_1958# a_1339_2050# vdd5 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X14 vss in a_1427_1958# vss nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X15 out_b a_1891_2050# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X16 vdd5 a_1427_1958# a_1891_2050# vdd5 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X17 out_b a_1891_2050# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X18 vss a_1427_1958# a_1891_2050# vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X19 out_b a_1891_2050# vdd5 vdd5 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X20 level_shift_5v_0.in_p in vss vss nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X21 a_1427_1958# a_1339_2050# vdd5 vdd5 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X22 vdd5 a_1427_1958# a_1891_2050# vdd5 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X23 vdd3 in level_shift_5v_0.in_p vdd3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X24 out_b a_1891_2050# vdd5 vdd5 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X25 a_1427_1958# in vss vss nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
.ends

