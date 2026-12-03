* NGSPICE file created from gf180mcu_IOPadDiff2Single.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadDiff2Single DVDD DVSS PAD VDD VSS vinp vinn vref iref en_3v3
+ en_3v3_b
X0 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0.40896n ps=1.57376m w=1u l=4u
X1 a_n4508_60089# a_n4788_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X2 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X3 l1 vabp l2 l2 pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X4 DVDD vbp rb_u2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
D0 pb DVDD diode_pd2nw_06v0 pj=6u area=2p
X5 DVDD DVDD DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X6 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X7 DVDD vbp rt_u3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X8 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X9 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X10 a_1780_44110# vcn2 l2 DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X11 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X12 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X13 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X14 DVDD ls_s1n ls_net1 DVDD pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X15 DVDD en_b en_hv DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X16 ls_inp ls_inn DVSS DVSS nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X17 DVDD vbp vbp DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X18 DVSS vbn DVSS DVSS nfet_06v0 ad=2.16p pd=9.96u as=0.24091n ps=0.95024m w=4.5u l=6u
X19 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X20 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X21 rb_u2 a_n2548_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X22 rt_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X23 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X24 DVDD vbp vcn2 DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X25 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X26 dabp dabp DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X27 DVDD vbp rb_u2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X28 rt_u3 vfb x rt_u3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X29 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X30 a vbpc pr DVDD pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X31 a_16442_63492# en_3v3 DVSS DVSS nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X32 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X33 VDD en_3v3 ls_inn VDD pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X34 l1 vabn a_1780_44110# DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X35 vbn vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X36 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X37 b vbnc y DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X38 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X39 x vref rb_u0 rb_u0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X40 a_2866_43482# vcn2 a DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X41 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X42 DVDD l2 pr DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X43 DVSS ni vbp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X44 en_hv en_b DVDD DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X45 DVDD ls_s2n en_b DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X46 ls_net1 ls_s1n DVDD DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X47 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X48 rb_u1 vref y rb_u1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X49 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X50 ni ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X51 rt_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X52 DVSS vbn DVSS DVSS nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X53 vcn2 vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X54 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X55 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X56 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X57 rt_u1 a_n5348_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X58 en_bd ed_x DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X59 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X60 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X61 a pa cap_nmos_06v0_b c_width=20u c_length=20u
X62 rb_u2 vfb x rb_u2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X63 ni ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X64 b vbnc y DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X65 rb_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X66 a en_hvd DVDD DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
X67 PAD pa DVSS ppolyf_u_1k_6p0 r_width=2u r_length=4u
X68 DVDD l2 pl DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X69 DVDD vbp vbnc DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X70 vbp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X71 rb_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X72 y vref rb_u3 rb_u3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X73 DVSS ni DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X74 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X75 DVDD en_b en_hv DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X76 VDD ls_inn ls_inp VDD pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X77 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X78 DVDD vbp rt_u0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X79 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X80 DVSS ls_inn ls_net1 DVSS nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X81 a_1780_44110# vcn2 l2 DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X82 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X83 a_n5068_60089# a_n3668_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X84 DVDD DVDD DVDD DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X85 DVDD vbp vbn DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X86 DVSS ls_inp ls_s1n DVSS nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X87 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X88 DVSS vbn DVSS DVSS nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X89 pr vbpc a DVDD pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X90 a_n5628_60089# a_n3108_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X91 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X92 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X93 DVDD vbp rb_u0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X94 en_hvd en_bd DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X95 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X96 DVDD ls_net1 ls_s1n DVDD pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X97 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X98 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X99 rt_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X100 x vbnc l1 DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X101 l1 vabn a_1780_44110# DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X102 ls_inn en_3v3 VDD VDD pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X103 vabn en_bd DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X104 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X105 vabn vbp DVDD DVDD pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=4u
X106 ed_x en_b a_13072_60772# DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
D1 vfb DVDD diode_pd2nw_06v0 pj=42u area=20p
X107 pl l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X108 vbn vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X109 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X110 DVSS en_b en_hv DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X111 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X112 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X113 DVDD vbp rt_u1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X114 DVSS vcn2 DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X115 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X116 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X117 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X118 l2 vbpc pl DVDD pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X119 a_n6188_60089# a_n6468_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X120 rb_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X121 b vabp a a pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X122 b en_bd DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X123 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X124 ls_s2n ls_s1n DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X125 a_1780_44110# vcn2 l2 DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X126 DVDD ls_s1n ls_s2n DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X127 rb_u0 a_n3108_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X128 DVDD vbp rb_u0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X129 b vabn a_2866_43482# DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X130 pl l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X131 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X132 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X133 ls_s1n ls_net1 DVDD DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X134 a_n5628_60089# a_n5908_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
D2 DVSS vfb diode_nd2ps_06v0 pj=42u area=20p
X135 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X136 pl vbpc l2 DVDD pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X137 rt_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X138 rb_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X139 vbp vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X140 y vinp rt_u0 rt_u0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X141 rt_u1 vinn x rt_u1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X142 DVDD vbp rt_u3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X143 ls_inp ls_inn VDD VDD pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
D3 DVSS pb diode_nd2ps_06v0 pj=6u area=2p
X144 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X145 en_b ls_s2n DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X146 DVSS en_b en_hv DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
D4 pa DVDD diode_pd2nw_06v0 pj=6u area=2p
X147 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X148 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X149 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X150 rb_u1 a_n3668_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X151 ls_s2n ls_s1n DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X152 x vfb rb_u2 rb_u2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X153 a_2866_43482# vcn2 a DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X154 rt_u2 vref y rt_u2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X155 DVDD vbp rb_u3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X156 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X157 DVDD vbp rt_u2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X158 en_b ls_s2n DVSS DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X159 vcn2 vcn2 a_18730_59332# DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=2u
X160 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X161 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X162 DVSS dabn dabn DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X163 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X164 DVDD vbp vabn DVDD pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=4u
X165 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X166 x vfb rt_u3 rt_u3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X167 l1 vabn a_1780_44110# DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X168 DVDD vbp vcn2 DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X169 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X170 x vbnc l1 DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X171 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X172 vabp vabp dabp dabp pfet_06v0 ad=2.86p pd=13.88u as=2.86p ps=13.88u w=6.5u l=1u
X173 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X174 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X175 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X176 l1 vbnc x DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X177 DVSS en_b iref DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X178 DVDD DVDD DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X179 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X180 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X181 en_b ls_s2n DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X182 en_hvd en_bd DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X183 DVDD vbp vbp DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X184 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X185 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X186 rt_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X187 dabn vabn vabn DVSS nfet_06v0 ad=1.56p pd=7.46u as=1.56p ps=7.46u w=3.25u l=1u
X188 dabn dabn DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X189 rt_u2 a_n6468_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X190 DVDD vbp rb_u3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X191 vbnc vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X192 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X193 vabn vbp DVDD DVDD pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X194 vabp en_hvd DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.7u
X195 DVSS vabn DVSS DVSS nfet_06v0 ad=1.92p pd=8.96u as=0 ps=0 w=4u l=1u
X196 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X197 rb_u0 vref x rb_u0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X198 rt_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X199 rt_u0 a_n5908_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X200 DVSS vabn DVSS DVSS nfet_06v0 ad=1.56p pd=7.46u as=0 ps=0 w=3.25u l=1u
X201 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X202 en_3v3 en_3v3 a_16442_63492# DVSS nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X203 DVDD dabp dabp DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X204 vbp vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X205 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X206 DVSS ni vbp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X207 DVDD ls_s2n en_b DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X208 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X209 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X210 en_hv en_b DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X211 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X212 en_hv en_b DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X213 rb_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X214 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X215 a_18730_59332# a_18730_59332# a_18730_58812# DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=2u
X216 DVSS ni ni DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X217 a_n4508_60089# a_n4228_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X218 y vref rb_u1 rb_u1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X219 DVDD l2 pl DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X220 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X221 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X222 a_13072_60772# vbp DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=4u
X223 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X224 DVSS vcn2 DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X225 vbp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X226 DVDD DVDD DVDD DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X227 DVSS ni DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X228 DVSS en_3v3 ls_inn DVSS nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X229 ni en_hv iref DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X230 DVDD vbp vbnc DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X231 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X232 en_b ls_s2n DVDD DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X233 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X234 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X235 DVSS ls_s2n en_b DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X236 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X237 DVDD l2 pr DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X238 DVDD vbp vbn DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X239 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X240 a_18730_58812# a_18730_58812# DVSS DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=2u
X241 rb_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X242 y vref rt_u2 rt_u2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X243 l1 vbnc x DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X244 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X245 rb_u3 a_n4228_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X246 DVSS ed_x DVSS DVSS nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=10u
X247 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X248 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X249 DVDD vbp rt_u1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X250 DVSS ls_s1n ls_s2n DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X251 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X252 vbnc vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X253 DVDD vbp rt_u0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
D5 vfb DVDD diode_pd2nw_06v0 pj=42u area=20p
X254 en_hv en_b DVSS DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X255 rb_u3 vref y rb_u3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X256 rt_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X257 DVSS ls_s2n en_b DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X258 a_1780_44110# vcn2 l2 DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X259 vbnc vbnc DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=12u
X260 pr l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X261 ls_net1 ls_inn DVSS DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X262 DVDD vbp rb_u1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X263 DVSS ls_inn ls_inp DVSS nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X264 a_n6188_60089# a_n2548_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X265 DVDD ed_x en_bd DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X266 DVSS ni DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
D6 DVSS vfb diode_nd2ps_06v0 pj=42u area=20p
X267 rb_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X268 rt_u3 a_n4788_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X269 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X270 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X271 rt_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X272 DVSS en_b ed_x DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X273 vbpc vbpc DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=4u
X274 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X275 pb b cap_nmos_06v0_b c_width=20u c_length=20u
X276 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X277 pr l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X278 rt_u0 vinp y rt_u0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X279 y vbnc b DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X280 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
D7 DVSS pa diode_nd2ps_06v0 pj=6u area=2p
X281 vcn2 vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X282 ni en_b DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X283 a_2866_43482# vcn2 a DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X284 rb_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X285 a_2866_43482# vcn2 a DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X286 DVSS ni ni DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X287 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X288 DVDD vbp rb_u1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X289 ls_inn en_3v3 DVSS DVSS nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X290 vbn vbn DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X291 vbpc ni DVSS DVSS nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X292 DVDD vbp rt_u2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X293 DVSS ni vbpc DVSS nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X294 y vbnc b DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X295 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X296 DVDD vbp vabn DVDD pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X297 a_n5068_60089# a_n5348_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X298 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X299 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X300 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X301 x vinn rt_u1 rt_u1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X302 ls_s1n ls_inp DVSS DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X303 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X304 PAD pb DVSS ppolyf_u_1k_6p0 r_width=2u r_length=4u
.ends

