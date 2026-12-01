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
C0 w_n6496_63518# w_n5108_63518# 0.50021f
C1 w_n6496_63518# w_n3720_63518# 0.39194f
C2 w_n6496_63518# w_n2332_63518# 0.09435f
C3 w_n6496_63518# w_n2332_41614# 0
C4 w_n6496_63518# a_n6024_63726# 0.75494f
C5 w_n6496_63518# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.00652f
C6 w_n6496_63518# a_n7416_44738# 1.97837f
C7 w_n6496_63518# a_n6048_57123# 0.04345f
C8 w_n6496_63518# a_n5488_57123# 0.15849f
C9 w_n6496_63518# a_n4928_57123# 0.13251f
C10 w_n6496_63518# a_n4368_57123# 0
C11 w_n6496_63518# DVDD 1.67334f
C12 w_n6496_63518# DVSS 1.92815f
C13 w_n6496_63518# outn 1.4205f
C14 w_n6496_63518# VDD 0.85151f
C15 w_n5108_63518# w_n3720_63518# 1.51001f
C16 w_n5108_63518# w_n2332_63518# 0.15889f
C17 w_n5108_63518# a_n6024_63726# 0.79446f
C18 w_n5108_63518# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 1.41164f
C19 w_n5108_63518# a_n6024_41918# 0.00148f
C20 w_n5108_63518# a_n7416_44738# 1.97585f
C21 w_n5108_63518# a_n6048_57123# 0.09521f
C22 w_n5108_63518# a_n5488_57123# 0.00184f
C23 w_n5108_63518# a_n4928_57123# 0.0023f
C24 w_n5108_63518# a_n4368_57123# 0.00766f
C25 w_n5108_63518# DVDD 1.59421f
C26 w_n5108_63518# DVSS 2.56347f
C27 w_n5108_63518# outn 0.00162f
C28 w_n5108_63518# vref 0.00652f
C29 w_n5108_63518# VDD 0.84607f
C30 w_n3720_63518# w_n2332_63518# 0.88497f
C31 w_n3720_63518# w_n6496_41614# 0
C32 w_n3720_63518# w_n3720_41614# 0
C33 w_n3720_63518# w_n2332_41614# 0
C34 w_n3720_63518# a_n6024_63726# 0.041f
C35 w_n3720_63518# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.00162f
C36 w_n3720_63518# a_n6024_41918# 0.77051f
C37 w_n3720_63518# a_n7416_44738# 1.95451f
C38 w_n3720_63518# a_n6048_57123# 0.15105f
C39 w_n3720_63518# a_n5488_57123# 0.11912f
C40 w_n3720_63518# a_n4928_57123# 0.0036f
C41 w_n3720_63518# a_n4368_57123# 0.00263f
C42 w_n3720_63518# DVDD 1.61313f
C43 w_n3720_63518# DVSS 2.2458f
C44 w_n3720_63518# vref 1.41164f
C45 w_n3720_63518# outp 0.00652f
C46 w_n3720_63518# VDD 0.84607f
C47 w_n2332_63518# w_n6496_41614# 0
C48 w_n2332_63518# w_n5108_41614# 0
C49 w_n2332_63518# w_n3720_41614# 0
C50 w_n2332_63518# w_n2332_41614# 0.00232f
C51 w_n2332_63518# a_n6024_63726# 0.00339f
C52 w_n2332_63518# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.00266f
C53 w_n2332_63518# a_n6024_41918# 0.82877f
C54 w_n2332_63518# a_n7416_44738# 1.99479f
C55 w_n2332_63518# a_n6048_57123# 0.04107f
C56 w_n2332_63518# a_n5488_57123# 0.02776f
C57 w_n2332_63518# a_n4928_57123# 0.18132f
C58 w_n2332_63518# a_n4368_57123# 0.1532f
C59 w_n2332_63518# DVDD 2.49199f
C60 w_n2332_63518# DVSS 1.99446f
C61 w_n2332_63518# vref 0.07562f
C62 w_n2332_63518# outp 1.41068f
C63 w_n2332_63518# VDD 0.77415f
C64 w_19536_63718# w_20924_63718# 0.91012f
C65 w_19536_63718# w_20924_42414# 0
C66 w_19536_63718# a_n7416_44738# 2.00821f
C67 w_19536_63718# a_n4736_26710# 0.76903f
C68 w_19536_63718# a_n4736_24402# 0.03786f
C69 w_19536_63718# DVDD 1.62962f
C70 w_19536_63718# DVSS 2.14679f
C71 w_19536_63718# a_19716_57743# 0.09623f
C72 w_19536_63718# a_20276_57743# 0.00791f
C73 w_19536_63718# outp 1.41068f
C74 w_19536_63718# vcm 0.00652f
C75 w_19536_63718# VDD 0.83366f
C76 w_20924_63718# w_19536_42414# 0
C77 w_20924_63718# w_20924_42414# 0.0024f
C78 w_20924_63718# a_n7416_44738# 2.00756f
C79 w_20924_63718# a_n4736_26710# 0.00461f
C80 w_20924_63718# a_n4736_24402# 0.75347f
C81 w_20924_63718# DVDD 2.18362f
C82 w_20924_63718# DVSS 1.90129f
C83 w_20924_63718# a_19716_57743# 0.15756f
C84 w_20924_63718# a_20276_57743# 0.11588f
C85 w_20924_63718# outp 0.00162f
C86 w_20924_63718# vcm 1.41164f
C87 w_20924_63718# VDD 0.75274f
C88 w_n6496_41614# w_n5108_41614# 0.61153f
C89 w_n6496_41614# w_n3720_41614# 0.74245f
C90 w_n6496_41614# w_n2332_41614# 1.12664f
C91 w_n6496_41614# a_n6024_41918# 0.71299f
C92 w_n6496_41614# a_n7416_44738# 1.9791f
C93 w_n6496_41614# a_n6048_57123# 0.05013f
C94 w_n6496_41614# a_n5768_49735# 0
C95 w_n6496_41614# a_n5488_57123# 0.00386f
C96 w_n6496_41614# a_n5208_49735# 0
C97 w_n6496_41614# a_n4928_57123# 0.11772f
C98 w_n6496_41614# a_n4648_49735# 0
C99 w_n6496_41614# a_n4368_57123# 0.07511f
C100 w_n6496_41614# a_n4088_49735# 0.00436f
C101 w_n6496_41614# a_n3528_49735# 0.04389f
C102 w_n6496_41614# a_n2968_49735# 0.00384f
C103 w_n6496_41614# DVDD 4.78532f
C104 w_n6496_41614# DVSS 2.32305f
C105 w_n6496_41614# vref 0.00652f
C106 w_n6496_41614# vcm 1.46108f
C107 w_n6496_41614# VDD 0.55654f
C108 w_n5108_41614# w_n3720_41614# 1.26986f
C109 w_n5108_41614# w_n2332_41614# 0.20244f
C110 w_n5108_41614# a_n6024_63726# 0.00148f
C111 w_n5108_41614# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.00652f
C112 w_n5108_41614# a_n6024_41918# 0.71532f
C113 w_n5108_41614# a_n7416_44738# 2.25991f
C114 w_n5108_41614# a_n6048_57123# 0.16563f
C115 w_n5108_41614# a_n5488_57123# 0.07511f
C116 w_n5108_41614# a_n4088_49735# 0
C117 w_n5108_41614# a_n3528_49735# 0
C118 w_n5108_41614# a_n2968_49735# 0.00414f
C119 w_n5108_41614# a_n2408_49735# 0.04377f
C120 w_n5108_41614# DVDD 5.06954f
C121 w_n5108_41614# DVSS 2.22515f
C122 w_n5108_41614# vref 1.47766f
C123 w_n5108_41614# vcm 0.02436f
C124 w_n5108_41614# VDD 0.58787f
C125 w_n3720_41614# w_n2332_41614# 0.50135f
C126 w_n3720_41614# a_n6024_63726# 0.71218f
C127 w_n3720_41614# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 1.41104f
C128 w_n3720_41614# a_n6024_41918# 0.00461f
C129 w_n3720_41614# a_n7416_44738# 1.95178f
C130 w_n3720_41614# a_n6048_57123# 0.05013f
C131 w_n3720_41614# a_n5488_57123# 0.11936f
C132 w_n3720_41614# a_n4928_57123# 0.07511f
C133 w_n3720_41614# a_n3528_49735# 0.00384f
C134 w_n3720_41614# a_n2968_49735# 0.04371f
C135 w_n3720_41614# a_n2408_49735# 0.00384f
C136 w_n3720_41614# DVDD 4.54484f
C137 w_n3720_41614# DVSS 1.96509f
C138 w_n3720_41614# vref 0.09897f
C139 w_n3720_41614# vcm 0.00652f
C140 w_n3720_41614# VDD 0.55654f
C141 w_n2332_41614# a_n6024_63726# 0.71871f
C142 w_n2332_41614# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.00428f
C143 w_n2332_41614# a_n6024_41918# 0.00448f
C144 w_n2332_41614# a_n7416_44738# 2.01847f
C145 w_n2332_41614# a_n6048_57123# 0.05013f
C146 w_n2332_41614# a_n5768_49735# 0
C147 w_n2332_41614# a_n5488_57123# 0.00437f
C148 w_n2332_41614# a_n5208_49735# 0.00176f
C149 w_n2332_41614# a_n4928_57123# 0.00346f
C150 w_n2332_41614# a_n4648_49735# 0.00599f
C151 w_n2332_41614# a_n4368_57123# 0.19202f
C152 w_n2332_41614# a_n4088_49735# 0.044f
C153 w_n2332_41614# a_n3528_49735# 0.00458f
C154 w_n2332_41614# a_n2968_49735# 0
C155 w_n2332_41614# a_n2408_49735# 0
C156 w_n2332_41614# DVDD 5.05567f
C157 w_n2332_41614# DVSS 2.23897f
C158 w_n2332_41614# vref 0.17134f
C159 w_n2332_41614# vcm 1.41104f
C160 w_n2332_41614# VDD 0.5932f
C161 w_19536_42414# w_20924_42414# 1.60005f
C162 w_19536_42414# a_n7416_44738# 2.36959f
C163 w_19536_42414# a_n4736_26710# 0.00148f
C164 w_19536_42414# a_n4736_24402# 0.71261f
C165 w_19536_42414# DVDD 4.47716f
C166 w_19536_42414# DVSS 2.46676f
C167 w_19536_42414# a_19716_57743# 0.16563f
C168 w_19536_42414# a_20276_57743# 0.07511f
C169 w_19536_42414# a_20556_50355# 0.00427f
C170 w_19536_42414# a_21116_50355# 0.04384f
C171 w_19536_42414# outn 0.04561f
C172 w_19536_42414# vcm 1.41295f
C173 w_19536_42414# VDD 0.58207f
C174 w_20924_42414# a_n7416_44738# 1.9908f
C175 w_20924_42414# a_n4736_26710# 0.71788f
C176 w_20924_42414# a_n4736_24402# 0.00461f
C177 w_20924_42414# DVDD 4.62358f
C178 w_20924_42414# DVSS 2.34004f
C179 w_20924_42414# a_19436_50355# 0.00176f
C180 w_20924_42414# a_19716_57743# 0.05138f
C181 w_20924_42414# a_19996_50355# 0.00599f
C182 w_20924_42414# a_20276_57743# 0.19447f
C183 w_20924_42414# a_20556_50355# 0.04392f
C184 w_20924_42414# a_21116_50355# 0.00443f
C185 w_20924_42414# outn 1.42812f
C186 w_20924_42414# vcm 0.00162f
C187 w_20924_42414# VDD 0.59387f
C188 a_n6024_63726# gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 18.5552f
C189 a_n6024_63726# a_n6024_41918# 32.6547f
C190 a_n6024_63726# a_n7416_44738# 0.15991f
C191 a_n6024_63726# a_n7256_22706# 7.06743f
C192 a_n6024_63726# a_n4736_26710# 12.4503f
C193 a_n6024_63726# a_n4736_24402# 4.07411f
C194 a_n6024_63726# a_2102_63262# 0.03732f
C195 a_n6024_63726# a_11122_62850# 6.02135f
C196 a_n6024_63726# a_2904_14924# 0.27748f
C197 a_n6024_63726# DVDD 30.9865f
C198 a_n6024_63726# pad 1.88113f
C199 a_n6024_63726# DVSS 31.7611f
C200 a_n6024_63726# a_16708_15692# 0.02275f
C201 a_n6024_63726# a_19020_19548# 0.33321f
C202 a_n6024_63726# a_17508_19592# 0.32967f
C203 a_n6024_63726# outn 5.25814f
C204 a_n6024_63726# vref 0.28282f
C205 a_n6024_63726# outp 0.1142f
C206 a_n6024_63726# vcm 1.07372f
C207 a_n6024_63726# en_3v3 0.02278f
C208 a_n6024_63726# iref 0.02331f
C209 a_n6024_63726# VDD 0.5905f
C210 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_n6024_41918# 0.1181f
C211 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_n7416_44738# 1.70318f
C212 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_n7256_22706# 0.01108f
C213 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_2102_63262# 0.65109f
C214 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_2902_65022# 0
C215 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_4710_63402# 0
C216 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_2902_63402# 0
C217 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_11122_62850# 0.07205f
C218 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD 53.0215f
C219 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad 0.31534f
C220 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVSS 36.7864f
C221 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN outn 0.69192f
C222 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN vref 1.70576f
C223 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN outp 1.03423f
C224 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN vcm 0.70727f
C225 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN VDD 5.00922f
C226 a_n6024_41918# a_n7416_44738# 0.06278f
C227 a_n6024_41918# a_n7256_22706# 9.6855f
C228 a_n6024_41918# a_n4736_26710# 0.25825f
C229 a_n6024_41918# a_n4736_24402# 2.51987f
C230 a_n6024_41918# a_2102_63262# 4.64558f
C231 a_n6024_41918# a_11122_62850# 1.2504f
C232 a_n6024_41918# a_2904_14924# 0.27567f
C233 a_n6024_41918# a_2284_29012# 0.14238f
C234 a_n6024_41918# DVDD 23.5794f
C235 a_n6024_41918# pad 1.81851f
C236 a_n6024_41918# DVSS 30.9793f
C237 a_n6024_41918# a_16708_15692# 0.02275f
C238 a_n6024_41918# a_19020_19548# 0.33823f
C239 a_n6024_41918# outn 0.06558f
C240 a_n6024_41918# vref 16.4151f
C241 a_n6024_41918# outp 3.70907f
C242 a_n6024_41918# vcm 1.33254f
C243 a_n6024_41918# en_3v3 0.02278f
C244 a_n6024_41918# iref 0.02331f
C245 a_n6024_41918# VDD 0.5905f
C246 a_n7416_44738# a_n6328_49735# 0.00136f
C247 a_n7416_44738# a_n6048_57123# 0.00626f
C248 a_n7416_44738# a_n5768_49735# 0.00242f
C249 a_n7416_44738# a_n4648_49735# 0.00117f
C250 a_n7416_44738# a_n4368_57123# 0
C251 a_n7416_44738# a_n4088_49735# 0.00117f
C252 a_n7416_44738# a_n2968_49735# 0.00237f
C253 a_n7416_44738# a_n2408_49735# 0
C254 a_n7416_44738# a_n7256_22706# 1.81491f
C255 a_n7416_44738# a_n4736_26710# 0.05695f
C256 a_n7416_44738# a_n4736_24402# 0.092f
C257 a_n7416_44738# a_2102_63262# 0.03804f
C258 a_n7416_44738# a_11122_62850# 1.29211f
C259 a_n7416_44738# DVDD 0.22254p
C260 a_n7416_44738# DVSS 45.5827f
C261 a_n7416_44738# a_16708_15692# 0.03948f
C262 a_n7416_44738# a_19436_50355# 0.00211f
C263 a_n7416_44738# a_19716_57743# 0.01159f
C264 a_n7416_44738# a_19996_50355# 0.00192f
C265 a_n7416_44738# a_20276_57743# 0.00578f
C266 a_n7416_44738# a_20556_50355# 0.00133f
C267 a_n7416_44738# a_21116_50355# 0.00125f
C268 a_n7416_44738# a_19020_19548# 1.33038f
C269 a_n7416_44738# a_17508_19592# 3.36635f
C270 a_n7416_44738# outn 0.09686f
C271 a_n7416_44738# vref 0.04401f
C272 a_n7416_44738# outp 0.06344f
C273 a_n7416_44738# vcm 17.3064f
C274 a_n7416_44738# en_3v3 0.03689f
C275 a_n7416_44738# iref 17.296f
C276 a_n7416_44738# VDD 6.96071f
C277 a_n6328_49735# a_n5768_49735# 0.04901f
C278 a_n6328_49735# DVDD 0.0017f
C279 a_n6328_49735# DVSS 0.43609f
C280 a_n6328_49735# VDD 0.00461f
C281 a_n6048_57123# a_n5488_57123# 1.67767f
C282 a_n6048_57123# a_n4928_57123# 0.08516f
C283 a_n6048_57123# a_n4368_57123# 0.0874f
C284 a_n6048_57123# DVDD 0.15139f
C285 a_n6048_57123# DVSS 1.61559f
C286 a_n5768_49735# a_n5208_49735# 0.04901f
C287 a_n5768_49735# DVDD 0.00148f
C288 a_n5768_49735# DVSS 0.38612f
C289 a_n5768_49735# VDD 0.00461f
C290 a_n5488_57123# a_n4928_57123# 1.04286f
C291 a_n5488_57123# a_n4368_57123# 0.06071f
C292 a_n5488_57123# DVDD 0.03714f
C293 a_n5488_57123# DVSS 1.09363f
C294 a_n5208_49735# a_n4648_49735# 0.04901f
C295 a_n5208_49735# DVDD 0.0017f
C296 a_n5208_49735# DVSS 0.38597f
C297 a_n5208_49735# VDD 0.00461f
C298 a_n4928_57123# a_n4368_57123# 0.43618f
C299 a_n4928_57123# DVDD 0.04124f
C300 a_n4928_57123# DVSS 0.91566f
C301 a_n4648_49735# a_n4088_49735# 0.04901f
C302 a_n4648_49735# DVDD 0.00159f
C303 a_n4648_49735# DVSS 0.38588f
C304 a_n4648_49735# VDD 0.00461f
C305 a_n4368_57123# DVDD 0.03867f
C306 a_n4368_57123# DVSS 0.68993f
C307 a_n4088_49735# a_n3528_49735# 0.04901f
C308 a_n4088_49735# DVDD 0.00159f
C309 a_n4088_49735# DVSS 0.38562f
C310 a_n4088_49735# VDD 0.00407f
C311 a_n3528_49735# a_n2968_49735# 0.04901f
C312 a_n3528_49735# DVDD 0.0017f
C313 a_n3528_49735# DVSS 0.38589f
C314 a_n3528_49735# VDD 0.00407f
C315 a_n2968_49735# a_n2408_49735# 0.04901f
C316 a_n2968_49735# DVDD 0.00148f
C317 a_n2968_49735# DVSS 0.38605f
C318 a_n2968_49735# VDD 0.00407f
C319 a_n2408_49735# DVDD 0.0017f
C320 a_n2408_49735# DVSS 0.43595f
C321 a_n2408_49735# VDD 0.00407f
C322 a_n7256_22706# a_n4736_26710# 2.36626f
C323 a_n7256_22706# a_n4736_24402# 4.35373f
C324 a_n7256_22706# a_11122_62850# 2.59474f
C325 a_n7256_22706# a_2904_14924# 0.03392f
C326 a_n7256_22706# DVDD 45.7951f
C327 a_n7256_22706# pad 4.37339f
C328 a_n7256_22706# DVSS 87.0091f
C329 a_n7256_22706# a_16708_15692# 0.03589f
C330 a_n7256_22706# a_19020_19548# 3.26616f
C331 a_n7256_22706# a_17508_19592# 0.02551f
C332 a_n7256_22706# outn 15.3478f
C333 a_n7256_22706# vref 0.00849f
C334 a_n7256_22706# outp 0.11836f
C335 a_n7256_22706# vcm 0.04195f
C336 a_n7256_22706# en_3v3 0.03661f
C337 a_n7256_22706# iref 0.0254f
C338 a_n4736_26710# a_n4736_24402# 8.00303f
C339 a_n4736_26710# a_2102_63262# 0.53554f
C340 a_n4736_26710# a_11122_62850# 22.2869f
C341 a_n4736_26710# a_2904_14924# 0.3159f
C342 a_n4736_26710# DVDD 23.7f
C343 a_n4736_26710# pad 2.42686f
C344 a_n4736_26710# DVSS 23.85f
C345 a_n4736_26710# a_16708_15692# 0.06289f
C346 a_n4736_26710# a_19020_19548# 0.41248f
C347 a_n4736_26710# a_17508_19592# 0.05444f
C348 a_n4736_26710# outn 4.02037f
C349 a_n4736_26710# outp 0.96858f
C350 a_n4736_26710# vcm 0.1212f
C351 a_n4736_26710# en_3v3 0.02489f
C352 a_n4736_26710# iref 24.976f
C353 a_n4736_26710# VDD 0.71046f
C354 a_n4736_24402# a_2102_63262# 2.84107f
C355 a_n4736_24402# a_11122_62850# 0.09405f
C356 a_n4736_24402# a_2904_14924# 0.27782f
C357 a_n4736_24402# DVDD 24.9244f
C358 a_n4736_24402# pad 2.42686f
C359 a_n4736_24402# DVSS 27.0247f
C360 a_n4736_24402# a_16708_15692# 0.07422f
C361 a_n4736_24402# a_19020_19548# 0.57271f
C362 a_n4736_24402# a_17508_19592# 0
C363 a_n4736_24402# outn 24.5868f
C364 a_n4736_24402# outp 0.39444f
C365 a_n4736_24402# vcm 7.46395f
C366 a_n4736_24402# en_3v3 0.12535f
C367 a_n4736_24402# iref 0.11297f
C368 a_n4736_24402# VDD 0.81942f
C369 a_2102_63262# a_2902_65022# 6.07608f
C370 a_2102_63262# a_4710_63402# 6.77123f
C371 a_2102_63262# a_2902_63402# 1.51902f
C372 a_2102_63262# a_11122_62850# 8.70105f
C373 a_2102_63262# DVDD 29.6509f
C374 a_2102_63262# DVSS 18.1019f
C375 a_2102_63262# a_16708_15692# 0.06819f
C376 a_2102_63262# a_19020_19548# 0.37666f
C377 a_2102_63262# outn 0.38621f
C378 a_2102_63262# vref 0
C379 a_2102_63262# outp 0.39162f
C380 a_2102_63262# vcm 0.08158f
C381 a_2102_63262# en_3v3 0.03217f
C382 a_2102_63262# iref 0.02775f
C383 a_2102_63262# VDD 2.65561f
C384 a_2902_65022# a_4710_63402# 4.11519f
C385 a_2902_65022# a_2902_63402# 12.876f
C386 a_2902_65022# a_11122_62850# 1.11214f
C387 a_2902_65022# DVDD 8.73867f
C388 a_2902_65022# DVSS 2.0412f
C389 a_2902_65022# outn 0.27409f
C390 a_2902_65022# outp 0.04301f
C391 a_2902_65022# VDD 1.77232f
C392 a_4710_63402# a_2902_63402# 16.8355f
C393 a_4710_63402# a_11122_62850# 0.43147f
C394 a_4710_63402# DVDD 4.07499f
C395 a_4710_63402# DVSS 1.6141f
C396 a_4710_63402# outn 0.11005f
C397 a_4710_63402# outp 0.33263f
C398 a_4710_63402# VDD 1.60764f
C399 a_2902_63402# a_11122_62850# 0.43932f
C400 a_2902_63402# DVDD 3.89017f
C401 a_2902_63402# DVSS 1.22301f
C402 a_2902_63402# outn 0.49009f
C403 a_2902_63402# outp 0.20762f
C404 a_2902_63402# VDD 1.71405f
C405 a_11122_62850# DVDD 17.8684f
C406 a_11122_62850# DVSS 18.2551f
C407 a_11122_62850# a_16708_15692# 0.04615f
C408 a_11122_62850# a_19020_19548# 0.20528f
C409 a_11122_62850# a_17508_19592# 2.33486f
C410 a_11122_62850# outn 2.91994f
C411 a_11122_62850# vref 0
C412 a_11122_62850# outp 0.97668f
C413 a_11122_62850# vcm 0.069f
C414 a_11122_62850# en_3v3 0.04516f
C415 a_11122_62850# iref 0.02996f
C416 a_11122_62850# VDD 10.8623f
C417 a_2904_14924# a_2284_29012# 2.16252f
C418 a_2904_14924# DVDD 67.2296f
C419 a_2904_14924# pad 40.0179f
C420 a_2904_14924# DVSS 80.4183f
C421 a_2904_14924# outn 0.00103f
C422 a_2904_14924# outp 0
C423 a_2904_14924# vcm 0.26283f
C424 a_2284_29012# DVDD 0.11258p
C425 a_2284_29012# pad 80.63589f
C426 a_2284_29012# DVSS 11.6752f
C427 a_2284_29012# vcm 0.15947f
C428 DVDD pad 0.30932p
C429 DVDD DVSS 0.47158p
C430 DVDD a_16708_15692# 3.66605f
C431 DVDD a_19436_50355# 0.0027f
C432 DVDD a_19716_57743# 0.04095f
C433 DVDD a_19996_50355# 0.00239f
C434 DVDD a_20276_57743# 0.02391f
C435 DVDD a_20556_50355# 0.00239f
C436 DVDD a_21116_50355# 0.0027f
C437 DVDD a_19020_19548# 6.26315f
C438 DVDD a_17508_19592# 23.8905f
C439 DVDD m2_1193_69741# 0
C440 DVDD m2_2066_69741# 0
C441 DVDD m2_14172_69741# 0
C442 DVDD outn 19.7433f
C443 DVDD vref 15.507f
C444 DVDD outp 19.6324f
C445 DVDD vcm 19.7287f
C446 DVDD en_3v3 7.3804f
C447 DVDD iref 5.40238f
C448 DVDD VDD 45.3525f
C449 pad DVSS 0.23372p
C450 pad outn 1.86731f
C451 pad outp 2.076f
C452 pad vcm 0.11935f
C453 pad VDD 1.48192f
C454 DVSS a_16708_15692# 30.2834f
C455 DVSS a_19436_50355# 0.43516f
C456 DVSS a_19716_57743# 1.16939f
C457 DVSS a_19996_50355# 0.38492f
C458 DVSS a_20276_57743# 0.67374f
C459 DVSS a_20556_50355# 0.38492f
C460 DVSS a_21116_50355# 0.43516f
C461 DVSS a_19020_19548# 22.5807f
C462 DVSS a_17508_19592# 39.7695f
C463 DVSS a_16612_16972# 9.30968f
C464 DVSS m2_1193_69741# 0.02383f
C465 DVSS m2_2066_69741# 0.02383f
C466 DVSS m2_14172_69741# 0.02383f
C467 DVSS outn 26.2024f
C468 DVSS vref 2.83637f
C469 DVSS outp 35.5385f
C470 DVSS vcm 21.0109f
C471 DVSS en_3v3 14.9549f
C472 DVSS iref 6.73813f
C473 DVSS en_3v3_b 0.0176f
C474 DVSS VDD 29.4125f
C475 a_16708_15692# a_19020_19548# 3.10745f
C476 a_16708_15692# a_17508_19592# 0.08081f
C477 a_16708_15692# a_16612_16972# 1.5709f
C478 a_16708_15692# outn 0.2105f
C479 a_16708_15692# outp 16.312f
C480 a_16708_15692# vcm 0.21517f
C481 a_16708_15692# en_3v3 23.561f
C482 a_16708_15692# iref 0.14601f
C483 a_19436_50355# a_19996_50355# 0.04901f
C484 a_19436_50355# VDD 0.01773f
C485 a_19716_57743# a_20276_57743# 0.4471f
C486 a_19996_50355# a_20556_50355# 0.04901f
C487 a_19996_50355# VDD 0.01773f
C488 a_20556_50355# a_21116_50355# 0.04901f
C489 a_20556_50355# VDD 0.01566f
C490 a_21116_50355# VDD 0.01566f
C491 a_19020_19548# a_17508_19592# 0.13044f
C492 a_19020_19548# outn 3.44877f
C493 a_19020_19548# outp 0.49176f
C494 a_19020_19548# vcm 12.7229f
C495 a_19020_19548# en_3v3 13.4702f
C496 a_19020_19548# iref 0.43875f
C497 a_17508_19592# outn 0.06138f
C498 a_17508_19592# outp 2.92048f
C499 a_17508_19592# vcm 5.6716f
C500 a_17508_19592# en_3v3 0.13797f
C501 a_17508_19592# iref 8.51016f
C502 a_16612_16972# en_3v3 2.91161f
C503 m2_1193_69741# m2_2066_69741# 0.01278f
C504 m2_1193_69741# outp 0
C505 m2_2066_69741# outp 0
C506 m2_14172_69741# outn 0.00277f
C507 m2_14172_69741# outp 0
C508 m2_14172_69741# en_3v3_b 0.00879f
C509 outn vref 0.11641f
C510 outn outp 51.8284f
C511 outn vcm 3.26598f
C512 outn en_3v3 0.44432f
C513 outn iref 0.14258f
C514 outn en_3v3_b 0.11447f
C515 outn VDD 0.6478f
C516 vref outp 1.00226f
C517 vref vcm 2.40453f
C518 vref VDD 0.62175f
C519 outp vcm 5.52236f
C520 outp en_3v3 8.97462f
C521 outp iref 0.15962f
C522 outp en_3v3_b 0
C523 outp VDD 0.82845f
C524 vcm en_3v3 6.5929f
C525 vcm iref 2.62898f
C526 vcm VDD 0.84576f
C527 en_3v3 iref 0.65658f
C528 en_3v3 VDD 0.92961f
C529 iref VDD 0.66915f
C530 VDD VSS 74.33221f
C531 en_3v3_b VSS 0.07059f
C532 iref VSS 4.95745f
C533 en_3v3 VSS 9.20199f
C534 vcm VSS 10.6778f
C535 outp VSS 12.5805f
C536 vref VSS 6.02854f
C537 outn VSS 13.6114f
C538 m2_14172_69741# VSS 0.14802f ; **FLOATING
C539 m2_2066_69741# VSS 0.14673f ; **FLOATING
C540 m2_1193_69741# VSS 0.14769f ; **FLOATING
C541 a_16612_16972# VSS 1.19258f
C542 a_17508_19592# VSS 10.9293f
C543 a_19020_19548# VSS 8.72354f
C544 a_21116_50355# VSS 0.1843f
C545 a_20556_50355# VSS 0.18293f
C546 a_20276_57743# VSS 0.42926f
C547 a_19996_50355# VSS 0.1877f
C548 a_19716_57743# VSS 0.68391f
C549 a_19436_50355# VSS 0.1891f
C550 a_16708_15692# VSS 9.07321f
C551 DVSS VSS 0.34176p
C552 pad VSS 0.11168p
C553 DVDD VSS 1.34769p
C554 a_2284_29012# VSS 9.07025f
C555 a_2904_14924# VSS 13.1086f
C556 a_11122_62850# VSS 9.26664f
C557 a_2902_63402# VSS 3.22032f
C558 a_4710_63402# VSS 3.74994f
C559 a_2902_65022# VSS 2.94226f
C560 a_2102_63262# VSS 26.0814f
C561 a_n4736_24402# VSS 15.1836f
C562 a_n4736_26710# VSS 10.1251f
C563 a_n7256_22706# VSS 19.8711f
C564 a_n2408_49735# VSS 0.20012f
C565 a_n2968_49735# VSS 0.19731f
C566 a_n3528_49735# VSS 0.20012f
C567 a_n4088_49735# VSS 0.19872f
C568 a_n4368_57123# VSS 0.57246f
C569 a_n4648_49735# VSS 0.2052f
C570 a_n4928_57123# VSS 0.59262f
C571 a_n5208_49735# VSS 0.2066f
C572 a_n5488_57123# VSS 0.57317f
C573 a_n5768_49735# VSS 0.2038f
C574 a_n6048_57123# VSS 1.08629f
C575 a_n6328_49735# VSS 0.2066f
C576 a_n7416_44738# VSS 19.1959f
C577 a_n6024_41918# VSS 11.4435f
C578 gf180_cm_io__asig_in_w4_4_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN VSS 14.4903f
C579 a_n6024_63726# VSS 15.5746f
C580 w_20924_42414# VSS 11.9273f
C581 w_19536_42414# VSS 11.2733f
C582 w_n2332_41614# VSS 12.1851f
C583 w_n3720_41614# VSS 10.304f
C584 w_n5108_41614# VSS 11.098f
C585 w_n6496_41614# VSS 11.4721f
C586 w_20924_63718# VSS 10.1811f
C587 w_19536_63718# VSS 10.1046f
C588 w_n2332_63518# VSS 10.4209f
C589 w_n3720_63518# VSS 10.0011f
C590 w_n5108_63518# VSS 9.87038f
C591 w_n6496_63518# VSS 10.0386f
.ends

