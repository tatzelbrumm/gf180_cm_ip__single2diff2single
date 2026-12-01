* NGSPICE file created from gf180mcu_IOPadSingle2Diff.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadSingle2Diff DVDD DVSS pad VDD VSS vref outp outn vcm iref en_3v3
+ en_3v3_b
X0 w_n5108_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.33484n ps=1.35504m w=1u l=4u
X2 a_19716_57743# a_19436_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X3 outp DVSS cap_nmos_06v0 c_width=10u c_length=10u
X4 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X5 a_n4368_57123# a_n4648_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X6 a_n4736_26710# outp w_19536_63718# w_19536_63718# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X7 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X8 a_n7416_44738# a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X9 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X10 DVSS a_n7256_22706# a_n6024_41918# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X11 DVDD DVDD DVDD DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X12 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X13 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X14 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X15 w_n2332_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X16 a_4710_63402# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X17 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X18 a_n7416_44738# a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X19 a_n4368_57123# a_n4088_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X20 vcm a_16708_15692# outp DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X21 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X22 w_20924_63718# vcm a_n4736_24402# w_20924_63718# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X23 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.28483n ps=1.10264m w=1.5u l=6u
X24 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X25 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X26 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X27 DVDD a_n7416_44738# w_n2332_41614# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X28 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X29 DVDD a_n7416_44738# w_n3720_41614# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X30 DVSS a_n7256_22706# a_n6024_63726# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X31 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X32 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X33 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X34 a_n6024_63726# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN w_n5108_63518# w_n5108_63518# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
D0 DVSS gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN diode_nd2ps_06v0 pj=42u area=20p
X35 DVDD a_n7416_44738# a_19020_19548# DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X36 w_n3720_63518# vref a_n6024_41918# w_n3720_63518# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X37 a_17508_19592# en_3v3 iref DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X38 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X39 DVSS a_n7256_22706# a_n6024_41918# DVSS nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X40 DVSS a_n7256_22706# a_n6024_63726# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X41 DVDD a_n7416_44738# w_n3720_63518# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X42 DVSS a_n7256_22706# a_n4736_24402# DVSS nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X43 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X44 a_n7256_22706# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X45 DVSS a_17508_19592# a_11122_62850# DVSS nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X46 DVDD a_n7416_44738# w_n5108_63518# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X47 DVDD a_n7416_44738# w_n6496_41614# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X48 a_17508_19592# a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X49 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X50 w_n2332_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X51 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X52 DVDD a_n7416_44738# w_20924_63718# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X53 w_n3720_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X54 a_19020_19548# a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X55 DVDD a_n7416_44738# w_n6496_63518# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X56 a_n6024_41918# vref w_n5108_41614# w_n5108_41614# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X57 a_11122_62850# a_17508_19592# DVSS DVSS nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X58 a_n6024_41918# outp w_n2332_63518# w_n2332_63518# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X59 w_n2332_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X60 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X61 DVSS a_n7256_22706# a_n4736_26710# DVSS nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X62 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X63 w_n3720_41614# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_n6024_63726# w_n3720_41614# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X64 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X65 a_16612_16972# a_16708_15692# en_3v3 DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X66 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X67 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X68 a_n6048_57123# a_n2408_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X69 w_n6496_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X70 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X71 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X72 w_n2332_63518# a_n4648_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X73 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X74 a_19020_19548# a_19020_19548# DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X75 a_11122_62850# a_11122_62850# DVDD DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=6u
X76 DVSS a_17508_19592# a_n7416_44738# DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X77 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X78 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X79 DVSS a_16708_15692# a_16612_16972# DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X80 a_n6024_63726# a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X81 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X82 w_n6496_63518# outn a_n6024_63726# w_n6496_63518# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X83 a_n6024_63726# vcm w_n2332_41614# w_n2332_41614# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X84 DVDD DVDD DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X85 DVSS a_17508_19592# a_n7416_44738# DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X86 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X87 DVDD a_n7416_44738# w_19536_63718# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X88 DVSS a_2904_14924# VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X89 outn a_16708_15692# vcm DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X90 a_n4736_24402# vcm w_19536_42414# w_19536_42414# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X91 a_n5488_57123# a_n2968_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X92 DVDD a_2102_63262# a_2902_63402# DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X93 a_n6024_63726# a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X94 DVDD a_n7416_44738# a_n7416_44738# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X95 a_2902_63402# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X96 DVDD a_n7416_44738# w_20924_42414# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X97 a_n6024_41918# a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X98 DVDD a_n7416_44738# a_n7256_22706# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X99 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X100 outn DVSS cap_nmos_06v0 c_width=10u c_length=10u
X101 w_20924_42414# outn a_n4736_26710# w_20924_42414# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X102 DVDD a_n7416_44738# w_n2332_63518# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X103 a_n4736_24402# a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X104 w_n6496_41614# vcm a_n6024_41918# w_n6496_41614# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X105 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X106 DVSS a_n7256_22706# a_n4736_26710# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X107 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X108 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X109 outn en_3v3 vcm DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X110 a_2102_63262# a_19020_19548# a_n4736_24402# DVSS nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X111 DVSS a_17508_19592# a_17508_19592# DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X112 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X113 a_n4736_24402# a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X114 DVDD a_2284_29012# VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X115 a_20276_57743# a_19996_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X116 DVDD a_2102_63262# a_2902_65022# DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X117 w_20924_42414# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X118 a_n4736_26710# a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X119 a_n7256_22706# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X120 DVDD a_19020_19548# a_n4736_26710# DVSS nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X121 DVSS a_n7256_22706# a_n6024_41918# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X122 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X123 a_n5488_57123# a_n5768_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X124 a_n6024_41918# a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X125 w_n5108_41614# a_n2408_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X126 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X127 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X128 a_2902_63402# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X129 a_n6024_63726# outn w_n6496_63518# w_n6496_63518# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X130 DVDD a_n7416_44738# w_n5108_41614# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X131 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X132 a_n4928_57123# a_n5208_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X133 a_n4736_24402# vcm w_20924_63718# w_20924_63718# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X134 DVDD a_n7416_44738# w_19536_42414# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X135 DVDD a_2102_63262# a_4710_63402# DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X136 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X137 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X138 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X139 DVDD a_n7416_44738# w_n5108_63518# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X140 DVDD DVDD DVDD DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X141 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X142 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X143 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X144 w_n3720_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X145 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X146 w_n5108_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
D1 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD diode_pd2nw_06v0 pj=42u area=20p
X147 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X148 w_n3720_41614# a_n2968_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X149 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X150 outp a_19020_19548# a_n6024_41918# DVSS nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X151 w_19536_42414# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X152 a_n6024_41918# vcm w_n6496_41614# w_n6496_41614# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X153 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X154 w_20924_63718# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X155 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X156 DVDD a_n7416_44738# w_n3720_41614# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X157 DVSS DVSS DVSS DVSS nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=2u
X158 w_n6496_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X159 w_n6496_63518# a_n5208_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X160 DVDD a_n7416_44738# a_19020_19548# DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X161 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
D2 DVSS gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN diode_nd2ps_06v0 pj=42u area=20p
X162 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X163 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X164 w_n5108_63518# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_n6024_63726# w_n5108_63518# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X165 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X166 a_17508_19592# a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X167 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X168 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X169 DVDD a_n7416_44738# w_n6496_41614# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X170 a_4710_63402# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X171 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X172 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X173 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X174 DVSS DVSS DVSS DVSS nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=2u
X175 w_20924_42414# a_20556_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X176 w_n3720_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X177 w_19536_63718# outp a_n4736_26710# w_19536_63718# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X178 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X179 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X180 a_n4928_57123# a_n3528_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X181 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X182 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X183 a_n6024_63726# a_19020_19548# outn DVSS nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X184 w_n3720_63518# a_n5768_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X185 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X186 a_n6024_41918# vref w_n3720_63518# w_n3720_63518# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X187 w_n3720_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X188 DVDD a_n7416_44738# w_n2332_41614# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X189 w_n5108_41614# vref a_n6024_41918# w_n5108_41614# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X190 w_19536_63718# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X191 w_n6496_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X192 outp a_11122_62850# a_2902_63402# DVDD pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X193 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X194 DVDD a_n7416_44738# w_n2332_63518# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X195 a_n6024_63726# a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X196 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X197 w_20924_63718# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X198 a_n7416_44738# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X199 w_n6496_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X200 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X201 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X202 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X203 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X204 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X205 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X206 w_n2332_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X207 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X208 a_16708_15692# en_3v3 DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X209 a_n6024_63726# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN w_n3720_41614# w_n3720_41614# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X210 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X211 a_n4736_26710# outn w_20924_42414# w_20924_42414# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X212 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X213 a_n6048_57123# a_n6328_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X214 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X215 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X216 outn a_11122_62850# a_2902_65022# DVDD pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X217 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X218 DVDD a_n7416_44738# w_20924_42414# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X219 w_n2332_63518# outp a_n6024_41918# w_n2332_63518# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X220 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X221 DVDD a_n7416_44738# a_n7256_22706# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X222 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X223 w_19536_63718# a_19436_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X224 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X225 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X226 a_2902_65022# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X227 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X228 a_19716_57743# a_21116_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X229 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
D3 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD diode_pd2nw_06v0 pj=42u area=20p
X230 w_19536_63718# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X231 w_n2332_41614# a_n4088_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X232 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X233 DVSS a_17508_19592# a_17508_19592# DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X234 DVDD a_n7416_44738# w_n3720_63518# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X235 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X236 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X237 DVDD DVDD DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X238 a_20276_57743# a_20556_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X239 w_n6496_41614# a_n3528_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X240 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X241 DVSS a_16708_15692# a_17508_19592# DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X242 w_n5108_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X243 w_20924_42414# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X244 DVDD a_n7416_44738# w_20924_63718# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X245 w_n2332_41614# vcm a_n6024_63726# w_n2332_41614# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X246 DVDD a_2102_63262# a_2902_65022# DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X247 DVDD a_n7416_44738# w_n6496_63518# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X248 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X249 w_20924_63718# a_19996_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X250 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X251 DVDD a_n7416_44738# w_n5108_41614# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X252 DVDD a_n7416_44738# a_n7416_44738# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X253 DVDD a_n7416_44738# w_19536_42414# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X254 a_2102_63262# a_11122_62850# a_4710_63402# DVDD pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X255 w_19536_42414# vcm a_n4736_24402# w_19536_42414# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X256 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X257 outp en_3v3 vcm DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X258 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X259 DVSS a_n7256_22706# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X260 DVDD a_2102_63262# a_4710_63402# DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X261 a_19020_19548# a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X262 w_19536_42414# a_21116_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X263 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X264 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X265 w_n5108_63518# a_n6328_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X266 DVDD a_2102_63262# a_2902_63402# DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X267 DVDD DVSS a_16708_15692# DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=50u
X268 w_n5108_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X269 a_n7416_44738# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X270 w_19536_42414# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X271 DVDD a_n7416_44738# w_19536_63718# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X272 DVSS a_n7256_22706# a_n7256_22706# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X273 a_2902_65022# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X274 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
.ends

