* NGSPICE file created from gf180mcu_IOPadDiff2Single.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadDiff2Single DVDD DVSS PAD VDD VSS vinp vinn vref iref en_3v3
+ en_3v3_b
X0 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0.40744n ps=1.56824m w=1u l=4u
X1 DVSS ls_s2n en_hv DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X2 a_n4508_60089# a_n4788_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X3 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X4 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X5 DVDD vbp rb_u2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
D0 pb DVDD diode_pd2nw_06v0 pj=6u area=2p
X6 a_2136_43732# vcn2 a DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=1u
X7 DVDD DVDD DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X8 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X9 a_19042_43004# a_19042_43004# DVSS DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=2u
X10 DVDD vbp rt_u3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X11 DVSS ed_x DVSS DVSS nfet_06v0 ad=4.8p pd=20.96u as=0.24019n ps=0.9468m w=10u l=10u
X12 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X13 DVSS ls_s1n ls_s2n DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X14 DVSS ls_s2n en_hv DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X15 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X16 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X17 b en_bd DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X18 ls_inp ls_inn DVSS DVSS nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X19 DVSS DVSS DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X20 DVDD vbp vbp DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X21 a en_hvd DVDD DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
X22 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X23 ls_net1 ls_inp DVSS DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X24 rb_u2 a_n2548_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X25 en_bd ed_x DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X26 rt_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X27 DVSS ni ni DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X28 DVDD vbp vcn2 DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X29 dabp dabp DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X30 l1 vabp l2 l2 pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X31 x vbnc l1 DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X32 DVDD vbp rb_u2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X33 rt_u3 vfb x rt_u3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X34 a vbpc pr DVDD pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X35 l1 vbnc x DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X36 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X37 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X38 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X39 VDD en_3v3 ls_inn VDD pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X40 vbn vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X41 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X42 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X43 x vref rb_u0 rb_u0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X44 DVDD l2 pr DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X45 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X46 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X47 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X48 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X49 rb_u1 vref y rb_u1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X50 l1 vabn a_1352_43732# DVSS nfet_06v0 ad=1.2p pd=4.6u as=1.2p ps=4.6u w=4u l=1u
X51 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X52 rt_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X53 vcn2 vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X54 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X55 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X56 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X57 rt_u1 a_n5348_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X58 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X59 DVSS ni vbpc DVSS nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X60 a pa cap_nmos_06v0_b c_width=20u c_length=20u
X61 DVSS vbn DVSS DVSS nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X62 l2 vcn2 a_1352_43732# DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=1u
X63 en_hvd en_bd DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X64 DVSS ni vbp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X65 rb_u2 vfb x rb_u2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X66 ls_s1n ls_inn DVSS DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X67 rb_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X68 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X69 PAD pa DVSS ppolyf_u_1k_6p0 r_width=2u r_length=4u
X70 DVDD l2 pl DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X71 DVDD vbp vbnc DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X72 rb_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X73 y vref rb_u3 rb_u3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X74 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X75 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X76 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X77 VDD ls_inn ls_inp VDD pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X78 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X79 DVDD vbp rt_u0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X80 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X81 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X82 a_n5068_60089# a_n3668_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X83 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X84 b vabp a a pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X85 DVSS ni DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X86 DVDD DVDD DVDD DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X87 DVDD vbp vbn DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X88 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X89 pr vbpc a DVDD pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X90 en_hv ls_s2n DVDD DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X91 DVDD ls_s1n ls_net1 DVDD pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X92 a_n5628_60089# a_n3108_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X93 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X94 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X95 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X96 a_1352_43732# vabn l1 DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=1u
X97 vabn en_bd DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X98 DVDD vbp rb_u0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X99 en_b en_hv DVDD DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
X100 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X101 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X102 rt_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X103 l2 vcn2 a_1352_43732# DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=1u
X104 l1 vbnc x DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X105 ls_inn en_3v3 VDD VDD pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X106 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X107 vabn vbp DVDD DVDD pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=4u
D1 vfb DVDD diode_pd2nw_06v0 pj=42u area=20p
X108 pl l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X109 vbn vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X110 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X111 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X112 DVDD vbp rt_u1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X113 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X114 a_2136_43732# vabn b DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X115 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X116 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X117 l2 vbpc pl DVDD pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X118 DVDD ls_s2n en_hv DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X119 ls_net1 ls_s1n DVDD DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X120 a_n6188_60089# a_n6468_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X121 DVSS ni vbp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X122 rb_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X123 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X124 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X125 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X126 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X127 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X128 rb_u0 a_n3108_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X129 DVDD vbp rb_u0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X130 pl l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X131 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X132 vabp vabp dabp dabp pfet_06v0 ad=2.86p pd=13.88u as=2.86p ps=13.88u w=6.5u l=1u
X133 a vcn2 a_2136_43732# DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=1u
X134 a_n5628_60089# a_n5908_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
D2 DVSS vfb diode_nd2ps_06v0 pj=42u area=20p
X135 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X136 en_b en_hv DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X137 vbnc vbnc DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=12u
X138 pl vbpc l2 DVDD pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X139 rt_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X140 rb_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X141 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X142 vbp vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X143 y vinp rt_u0 rt_u0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X144 a_1352_43732# vcn2 l2 DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=1u
X145 rt_u1 vinn x rt_u1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X146 DVDD vbp rt_u3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X147 ls_inp ls_inn VDD VDD pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
D3 DVSS pb diode_nd2ps_06v0 pj=6u area=2p
X148 y vbnc b DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X149 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X150 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
D4 pa DVDD diode_pd2nw_06v0 pj=6u area=2p
X151 rb_u1 a_n3668_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X152 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X153 x vfb rb_u2 rb_u2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X154 DVSS ls_inp ls_net1 DVSS nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X155 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X156 vbpc vbpc DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=4u
X157 rt_u2 vref y rt_u2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X158 DVDD vbp rb_u3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X159 DVSS DVSS DVSS DVSS nfet_06v0 ad=1.56p pd=7.46u as=0 ps=0 w=3.25u l=1u
X160 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X161 DVDD vbp rt_u2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X162 DVSS ls_inn ls_s1n DVSS nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X163 a_13164_60864# vbp DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=4u
X164 DVSS en_b iref DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X165 y vbnc b DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X166 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X167 DVSS dabn dabn DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X168 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X169 DVDD vbp vabn DVDD pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=4u
X170 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X171 DVSS DVSS DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X172 x vfb rt_u3 rt_u3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X173 DVDD vbp vcn2 DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X174 DVDD ls_net1 ls_s1n DVDD pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X175 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X176 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X177 DVDD DVDD DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X178 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X179 ni ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X180 DVDD vbp vbp DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X181 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X182 ni en_hv iref DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X183 a_1352_43732# vcn2 l2 DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=1u
X184 ed_x en_b a_13164_60864# DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X185 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X186 en_3v3 en_3v3 a_16534_48464# DVSS nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X187 rt_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X188 dabn dabn DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X189 rt_u2 a_n6468_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X190 DVDD vbp rb_u3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X191 vbnc vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X192 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X193 vabn vbp DVDD DVDD pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X194 ls_s2n ls_s1n DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X195 rb_u0 vref x rb_u0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X196 rt_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X197 rt_u0 a_n5908_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X198 DVDD ls_s1n ls_s2n DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X199 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X200 a_2136_43732# vcn2 a DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=1u
X201 DVDD dabp dabp DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X202 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X203 vbp vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X204 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X205 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X206 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X207 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X208 ni ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X209 rb_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X210 DVDD ed_x en_bd DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X211 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X212 a_n4508_60089# a_n4228_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X213 y vref rb_u1 rb_u1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X214 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X215 DVDD l2 pl DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X216 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X217 b vbnc y DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X218 en_hv ls_s2n DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X219 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X220 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X221 ls_s2n ls_s1n DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X222 vbn vbn DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X223 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X224 vbpc ni DVSS DVSS nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X225 DVDD DVDD DVDD DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X226 DVSS en_3v3 ls_inn DVSS nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X227 DVDD vbp vbnc DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X228 a_16534_48464# en_3v3 DVSS DVSS nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X229 vcn2 vcn2 a_19042_43524# DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=2u
X230 en_hv ls_s2n DVSS DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X231 b vbnc y DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X232 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X233 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X234 DVDD l2 pr DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X235 DVDD vbp vbn DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X236 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X237 DVSS en_b ed_x DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X238 rb_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X239 vabn vabn dabn DVSS nfet_06v0 ad=1.56p pd=7.46u as=1.56p ps=7.46u w=3.25u l=1u
X240 y vref rt_u2 rt_u2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X241 vbp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X242 vabp en_hvd DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.7u
X243 rb_u3 a_n4228_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X244 DVSS DVSS DVSS DVSS nfet_06v0 ad=1.92p pd=8.96u as=0 ps=0 w=4u l=1u
X245 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X246 DVDD vbp rt_u1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X247 en_hvd en_bd DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X248 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X249 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X250 en_hv ls_s2n DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X251 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X252 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X253 DVSS ni ni DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X254 vbnc vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X255 DVDD vbp rt_u0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
D5 vfb DVDD diode_pd2nw_06v0 pj=42u area=20p
X256 rb_u3 vref y rb_u3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X257 rt_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X258 DVSS ni DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X259 pr l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X260 DVDD vbp rb_u1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X261 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X262 a_19042_43524# a_19042_43524# a_19042_43004# DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=2u
X263 DVSS ls_inn ls_inp DVSS nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X264 a_n6188_60089# a_n2548_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X265 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
D6 DVSS vfb diode_nd2ps_06v0 pj=42u area=20p
X266 rb_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X267 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X268 ni en_b DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X269 rt_u3 a_n4788_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X270 a vcn2 a_2136_43732# DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=1u
X271 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X272 rt_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X273 x vbnc l1 DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X274 DVDD ls_s2n en_hv DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X275 DVSS vbn DVSS DVSS nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X276 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X277 pb b cap_nmos_06v0_b c_width=20u c_length=20u
X278 pr l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X279 rt_u0 vinp y rt_u0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X280 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X281 vcn2 vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
D7 DVSS pa diode_nd2ps_06v0 pj=6u area=2p
X282 a_1352_43732# vabn l1 DVSS nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=1u
X283 rb_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X284 DVDD vbp rb_u1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X285 ls_inn en_3v3 DVSS DVSS nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X286 vbp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X287 ls_s1n ls_net1 DVDD DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X288 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X289 DVDD vbp rt_u2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X290 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X291 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X292 DVDD vbp vabn DVDD pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X293 a_n5068_60089# a_n5348_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X294 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X295 x vinn rt_u1 rt_u1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X296 DVSS ni DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X297 PAD pb DVSS ppolyf_u_1k_6p0 r_width=2u r_length=4u
X298 DVSS vbn DVSS DVSS nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
.ends

