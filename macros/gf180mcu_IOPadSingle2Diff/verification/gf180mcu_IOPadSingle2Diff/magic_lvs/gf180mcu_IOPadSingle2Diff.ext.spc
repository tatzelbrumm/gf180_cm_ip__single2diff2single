* NGSPICE file created from gf180mcu_IOPadSingle2Diff.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadSingle2Diff DVDD DVSS pad VDD VSS vref outp outn vcm iref en_3v3
+ en_3v3_b
X0 w_n5108_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.33484n ps=1.35504m w=1u l=4u
X2 DVSS a_n7256_22166# a_n7256_22166# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X3 a_19716_57743# a_19436_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X4 outp DVSS cap_nmos_06v0 c_width=10u c_length=10u
X5 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X6 a_n4368_57123# a_n4648_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X7 a_n4736_23862# outp w_19536_63718# w_19536_63718# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X8 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X9 a_n7416_44738# a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X10 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X11 DVDD DVDD DVDD DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X12 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X13 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X14 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X15 a_n6024_41918# a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X16 w_n2332_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X17 a_4710_63402# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X18 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X19 a_n7416_44738# a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X20 a_n4368_57123# a_n4088_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X21 vcm a_16708_15692# outp DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X22 DVSS a_n7256_22166# a_n6024_41918# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X23 DVSS a_n7256_22166# a_n6024_63726# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X24 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X25 w_20924_63718# vcm a_n4736_31962# w_20924_63718# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X26 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.28483n ps=1.10264m w=1.5u l=6u
X27 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X28 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X29 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X30 DVDD a_n7416_44738# w_n2332_41614# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X31 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X32 DVDD a_n7416_44738# w_n3720_41614# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X33 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X34 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X35 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X36 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X37 a_n6024_63726# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN w_n5108_63518# w_n5108_63518# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
D0 DVSS gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN diode_nd2ps_06v0 pj=42u area=20p
X38 DVDD a_n7416_44738# a_19020_19548# DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X39 w_n3720_63518# vref a_n6024_41918# w_n3720_63518# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X40 a_17508_19592# en_3v3 iref DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X41 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X42 DVSS a_n7256_22166# a_n4736_31962# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X43 DVSS a_n7256_22166# a_n6024_63726# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X44 DVDD a_n7416_44738# w_n3720_63518# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X45 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X46 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X47 a_n7256_22166# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X48 DVSS a_17508_19592# a_11122_62850# DVSS nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X49 DVDD a_n7416_44738# w_n5108_63518# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X50 DVDD a_n7416_44738# w_n6496_41614# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X51 a_17508_19592# a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X52 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X53 w_n2332_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X54 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X55 DVDD a_n7416_44738# w_20924_63718# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X56 w_n3720_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X57 a_19020_19548# a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X58 DVDD a_n7416_44738# w_n6496_63518# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X59 a_n6024_41918# vref w_n5108_41614# w_n5108_41614# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X60 DVSS a_n7256_22166# a_n6024_63726# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X61 a_11122_62850# a_17508_19592# DVSS DVSS nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X62 a_n6024_41918# outp w_n2332_63518# w_n2332_63518# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X63 w_n2332_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X64 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X65 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X66 w_n3720_41614# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_n6024_63726# w_n3720_41614# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X67 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X68 a_16612_16972# a_16708_15692# en_3v3 DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X69 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X70 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X71 a_n6048_57123# a_n2408_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X72 w_n6496_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X73 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X74 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X75 w_n2332_63518# a_n4648_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X76 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X77 a_19020_19548# a_19020_19548# DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X78 a_11122_62850# a_11122_62850# DVDD DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=6u
X79 DVSS a_17508_19592# a_n7416_44738# DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X80 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X81 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X82 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X83 DVSS a_16708_15692# a_16612_16972# DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X84 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X85 w_n6496_63518# outn a_n6024_63726# w_n6496_63518# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X86 a_n6024_63726# vcm w_n2332_41614# w_n2332_41614# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X87 DVDD DVDD DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X88 DVSS a_17508_19592# a_n7416_44738# DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X89 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X90 DVDD a_n7416_44738# w_19536_63718# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X91 a_n4736_31962# a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X92 DVSS a_2904_14924# VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X93 outn a_16708_15692# vcm DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X94 a_n4736_31962# vcm w_19536_42414# w_19536_42414# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X95 a_n5488_57123# a_n2968_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X96 DVDD a_2102_63262# a_2902_63402# DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X97 DVDD a_n7416_44738# a_n7416_44738# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X98 a_2902_63402# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X99 DVDD a_n7416_44738# w_20924_42414# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X100 DVDD a_n7416_44738# a_n7256_22166# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X101 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X102 outn DVSS cap_nmos_06v0 c_width=10u c_length=10u
X103 w_20924_42414# outn a_n4736_23862# w_20924_42414# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X104 DVDD a_n7416_44738# w_n2332_63518# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X105 a_n4736_31962# a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X106 a_n4736_23862# a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X107 w_n6496_41614# vcm a_n6024_41918# w_n6496_41614# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X108 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X109 DVSS a_n7256_22166# a_n4736_23862# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X110 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X111 outn en_3v3 vcm DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X112 a_2102_63262# a_19020_19548# a_n4736_31962# DVSS nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X113 DVSS a_17508_19592# a_17508_19592# DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X114 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X115 DVDD a_2284_29012# VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X116 a_20276_57743# a_19996_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X117 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X118 DVDD a_2102_63262# a_2902_65022# DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X119 w_20924_42414# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X120 a_n7256_22166# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X121 DVDD a_19020_19548# a_n4736_23862# DVSS nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X122 a_n6024_63726# a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X123 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X124 a_n5488_57123# a_n5768_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X125 a_n6024_41918# a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X126 w_n5108_41614# a_n2408_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X127 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X128 a_2902_63402# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X129 a_n6024_63726# outn w_n6496_63518# w_n6496_63518# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X130 DVDD a_n7416_44738# w_n5108_41614# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X131 a_n4928_57123# a_n5208_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X132 a_n4736_31962# vcm w_20924_63718# w_20924_63718# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X133 DVDD a_n7416_44738# w_19536_42414# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X134 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X135 DVDD a_2102_63262# a_4710_63402# DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X136 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X137 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X138 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X139 DVDD a_n7416_44738# w_n5108_63518# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X140 DVDD DVDD DVDD DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X141 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X142 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X143 a_n4736_23862# a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X144 w_n3720_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X145 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X146 w_n5108_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
D1 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD diode_pd2nw_06v0 pj=42u area=20p
X147 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X148 w_n3720_41614# a_n2968_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X149 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X150 outp a_19020_19548# a_n6024_41918# DVSS nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X151 w_19536_42414# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X152 a_n6024_41918# vcm w_n6496_41614# w_n6496_41614# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X153 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X154 w_20924_63718# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X155 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X156 DVDD a_n7416_44738# w_n3720_41614# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X157 DVSS DVSS DVSS DVSS nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=2u
X158 w_n6496_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X159 w_n6496_63518# a_n5208_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X160 DVDD a_n7416_44738# a_19020_19548# DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
D2 DVSS gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN diode_nd2ps_06v0 pj=42u area=20p
X161 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X162 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X163 w_n5108_63518# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_n6024_63726# w_n5108_63518# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X164 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X165 a_17508_19592# a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X166 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X167 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X168 DVDD a_n7416_44738# w_n6496_41614# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X169 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X170 a_4710_63402# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X171 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X172 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X173 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X174 DVSS DVSS DVSS DVSS nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=2u
X175 w_20924_42414# a_20556_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X176 w_n3720_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X177 w_19536_63718# outp a_n4736_23862# w_19536_63718# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X178 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X179 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X180 a_n4928_57123# a_n3528_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X181 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X182 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X183 a_n6024_63726# a_19020_19548# outn DVSS nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X184 w_n3720_63518# a_n5768_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X185 a_n6024_41918# vref w_n3720_63518# w_n3720_63518# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X186 w_n3720_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X187 DVDD a_n7416_44738# w_n2332_41614# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X188 w_n5108_41614# vref a_n6024_41918# w_n5108_41614# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X189 w_19536_63718# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X190 w_n6496_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X191 outp a_11122_62850# a_2902_63402# DVDD pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X192 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X193 DVDD a_n7416_44738# w_n2332_63518# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X194 a_n6024_63726# a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X195 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X196 w_20924_63718# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X197 a_n7416_44738# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X198 w_n6496_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X199 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X200 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X201 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X202 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X203 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X204 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X205 w_n2332_41614# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X206 a_16708_15692# en_3v3 DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X207 a_n6024_63726# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN w_n3720_41614# w_n3720_41614# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X208 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X209 a_n4736_23862# outn w_20924_42414# w_20924_42414# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X210 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X211 a_n6048_57123# a_n6328_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X212 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X213 outn a_11122_62850# a_2902_65022# DVDD pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X214 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X215 DVDD a_n7416_44738# w_20924_42414# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X216 w_n2332_63518# outp a_n6024_41918# w_n2332_63518# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X217 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X218 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X219 DVDD a_n7416_44738# a_n7256_22166# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X220 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X221 w_19536_63718# a_19436_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X222 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X223 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X224 a_2902_65022# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X225 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X226 a_19716_57743# a_21116_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X227 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X228 DVSS a_n7256_22166# a_n6024_41918# DVSS nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
D3 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD diode_pd2nw_06v0 pj=42u area=20p
X229 w_19536_63718# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X230 w_n2332_41614# a_n4088_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X231 DVSS a_17508_19592# a_17508_19592# DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X232 DVDD a_n7416_44738# w_n3720_63518# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X233 DVSS a_n7256_22166# a_n6024_41918# DVSS nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X234 DVSS a_17508_19592# DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X235 DVDD DVDD DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X236 a_20276_57743# a_20556_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X237 w_n6496_41614# a_n3528_49735# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X238 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X239 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X240 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X241 DVSS a_16708_15692# a_17508_19592# DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X242 w_n5108_63518# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X243 w_20924_42414# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X244 DVDD a_n7416_44738# w_20924_63718# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X245 w_n2332_41614# vcm a_n6024_63726# w_n2332_41614# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X246 DVDD a_2102_63262# a_2902_65022# DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X247 DVDD a_n7416_44738# w_n6496_63518# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X248 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X249 w_20924_63718# a_19996_50355# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X250 DVDD a_n7416_44738# w_n5108_41614# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X251 DVDD a_n7416_44738# a_n7416_44738# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X252 DVDD a_n7416_44738# w_19536_42414# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X253 a_2102_63262# a_11122_62850# a_4710_63402# DVDD pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X254 w_19536_42414# vcm a_n4736_31962# w_19536_42414# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X255 DVDD a_n7416_44738# DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X256 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X257 outp en_3v3 vcm DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X258 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X259 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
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
X270 DVSS a_n7256_22166# DVSS DVSS nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X271 w_19536_42414# a_n7416_44738# DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X272 DVDD a_n7416_44738# w_19536_63718# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X273 a_2902_65022# a_2102_63262# DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X274 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
.ends

