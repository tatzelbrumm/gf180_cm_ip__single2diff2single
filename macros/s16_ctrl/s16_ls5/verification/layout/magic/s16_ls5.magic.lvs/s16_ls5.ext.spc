* NGSPICE file created from s16_ls5.ext - technology: gf180mcuD

.subckt s16_ls5 vss in out_b vdd5 out vdd3
X0 a_2721_2680# a_2257_2588# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1 out_b a_2721_2680# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X2 vdd5 a_2257_2588# a_2169_2680# vdd5 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X3 vdd5 a_2257_2588# a_2721_2680# vdd5 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X4 level_shift_5v_0.in_p in vss vss nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X5 out_b a_2721_2680# vdd5 vdd5 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X6 vdd5 a_2257_2588# a_2721_2680# vdd5 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X7 out_b a_2721_2680# vdd5 vdd5 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X8 vss a_2721_2680# out_b vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X9 a_2257_2588# a_2169_2680# vdd5 vdd5 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X10 out_b a_2721_2680# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X11 vss level_shift_5v_0.in_p a_2169_2680# vss nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X12 vdd3 in level_shift_5v_0.in_p vdd3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X13 vss in a_2257_2588# vss nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X14 vdd5 a_2721_2680# out_b vdd5 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X15 a_2169_2680# level_shift_5v_0.in_p vss vss nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X16 vdd5 a_2257_2588# a_2169_2680# vdd5 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X17 a_2257_2588# in vss vss nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X18 a_2257_2588# a_2169_2680# vdd5 vdd5 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X19 vdd5 a_2721_2680# out_b vdd5 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X20 out out_b vdd5 vdd5 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X21 out out_b vss vss nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X22 vss in level_shift_5v_0.in_p vss nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X23 level_shift_5v_0.in_p in vdd3 vdd3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X24 vss a_2257_2588# a_2721_2680# vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X25 vss a_2721_2680# out_b vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
.ends

