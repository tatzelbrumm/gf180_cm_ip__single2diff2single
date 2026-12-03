* NGSPICE file created from gf180mcu_IOPadDiff2Single.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadDiff2Single DVDD DVSS PAD VDD VSS vinp vinn vref iref en_3v3
+ en_3v3_b
X0 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0.40744n ps=1.56824m w=1u l=4u
X1 a_n4508_60089# a_n4788_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X2 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X3 l1 vabp l2 l2 pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X4 DVDD vbp rb_u2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
D0 pb DVDD diode_pd2nw_06v0 pj=6u area=2p
X5 DVDD DVDD DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X6 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X7 DVDD vbp rt_u3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X8 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X9 en_3v3 en_3v3 a_16442_48372# DVSS nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X10 a_1780_44110# vcn2 l2 DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X11 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X12 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X13 DVDD ls_s1n ls_net1 DVDD pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X14 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X15 ls_inp ls_inn DVSS DVSS nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X16 DVDD vbp vbp DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X17 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X18 DVSS vbn DVSS DVSS nfet_06v0 ad=2.16p pd=9.96u as=0.24019n ps=0.9468m w=4.5u l=6u
X19 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X20 rb_u2 a_n2548_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X21 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X22 rt_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X23 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X24 DVDD vbp vcn2 DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X25 dabp dabp DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X26 DVDD vbp rb_u2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X27 rt_u3 vfb x rt_u3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X28 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X29 a vbpc pr DVDD pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X30 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X31 VDD en_3v3 ls_inn VDD pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X32 ni en_hv iref DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X33 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X34 l1 vabn a_1780_44110# DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X35 vbn vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X36 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X37 DVDD ls_s2n en_hv DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X38 b vbnc y DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X39 DVSS ni vbp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X40 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X41 x vref rb_u0 rb_u0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X42 DVDD l2 pr DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X43 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X44 a_2866_43482# vcn2 a DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X45 ls_net1 ls_s1n DVDD DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X46 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X47 rb_u1 vref y rb_u1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X48 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X49 rt_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X50 DVSS vbn DVSS DVSS nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X51 vcn2 vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X52 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X53 a en_hvd DVDD DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
X54 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X55 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X56 rt_u1 a_n5348_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X57 en_bd ed_x DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X58 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X59 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X60 a pa cap_nmos_06v0_b c_width=20u c_length=20u
X61 ni ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X62 rb_u2 vfb x rb_u2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X63 b vbnc y DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X64 DVSS ni ni DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X65 rb_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X66 en_b en_hv DVDD DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
X67 vbp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X68 PAD pa DVSS ppolyf_u_1k_6p0 r_width=2u r_length=4u
X69 DVDD l2 pl DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X70 DVDD vbp vbnc DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X71 rb_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X72 y vref rb_u3 rb_u3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X73 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X74 VDD ls_inn ls_inp VDD pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X75 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X76 vcn2 vcn2 a_18730_43432# DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=2u
X77 DVDD vbp rt_u0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X78 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X79 DVSS ls_inp ls_net1 DVSS nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X80 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X81 a_1780_44110# vcn2 l2 DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X82 a_n5068_60089# a_n3668_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X83 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X84 DVSS ni DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X85 DVDD DVDD DVDD DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X86 DVDD vbp vbn DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X87 DVSS ls_inn ls_s1n DVSS nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X88 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X89 DVSS vbn DVSS DVSS nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X90 pr vbpc a DVDD pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X91 a_n5628_60089# a_n3108_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X92 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X93 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X94 DVDD vbp rb_u0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X95 en_hvd en_bd DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X96 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X97 ni en_b DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X98 DVDD ls_net1 ls_s1n DVDD pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X99 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X100 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X101 rt_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X102 x vbnc l1 DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X103 l1 vabn a_1780_44110# DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X104 ls_inn en_3v3 VDD VDD pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X105 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X106 vabn vbp DVDD DVDD pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=4u
X107 ed_x en_b a_13072_60772# DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
D1 vfb DVDD diode_pd2nw_06v0 pj=42u area=20p
X108 pl l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X109 vbn vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X110 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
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
X121 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X122 b en_bd DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X123 b vabp a a pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X124 ls_s2n ls_s1n DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X125 a_1780_44110# vcn2 l2 DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X126 DVDD ls_s1n ls_s2n DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X127 rb_u0 a_n3108_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X128 DVDD vbp rb_u0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X129 b vabn a_2866_43482# DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X130 pl l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X131 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X132 DVSS ni DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X133 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X134 a_18730_43432# a_18730_43432# a_18730_42912# DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=2u
X135 ls_s1n ls_net1 DVDD DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X136 a_n5628_60089# a_n5908_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
D2 DVSS vfb diode_nd2ps_06v0 pj=42u area=20p
X137 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X138 pl vbpc l2 DVDD pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X139 rt_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X140 rb_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X141 vbp vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X142 y vinp rt_u0 rt_u0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X143 rt_u1 vinn x rt_u1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X144 DVDD vbp rt_u3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X145 ls_inp ls_inn VDD VDD pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
D3 DVSS pb diode_nd2ps_06v0 pj=6u area=2p
X146 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X147 en_hv ls_s2n DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
D4 pa DVDD diode_pd2nw_06v0 pj=6u area=2p
X148 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X149 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X150 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X151 rb_u1 a_n3668_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X152 ls_s2n ls_s1n DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X153 vbn vbn DVSS DVSS nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X154 x vfb rb_u2 rb_u2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X155 vbpc ni DVSS DVSS nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X156 a_2866_43482# vcn2 a DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X157 rt_u2 vref y rt_u2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X158 DVDD vbp rb_u3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X159 a_18730_42912# a_18730_42912# DVSS DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=2u
X160 a_16442_48372# en_3v3 DVSS DVSS nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X161 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X162 DVDD vbp rt_u2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X163 en_hv ls_s2n DVSS DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X164 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X165 DVSS dabn dabn DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X166 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X167 DVDD vbp vabn DVDD pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=4u
X168 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X169 x vfb rt_u3 rt_u3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X170 l1 vabn a_1780_44110# DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X171 DVDD vbp vcn2 DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X172 x vbnc l1 DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X173 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X174 vabp vabp dabp dabp pfet_06v0 ad=2.86p pd=13.88u as=2.86p ps=13.88u w=6.5u l=1u
X175 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X176 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X177 DVSS vbn y DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X178 vbnc vbnc DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=12u
X179 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X180 l1 vbnc x DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X181 vabp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X182 DVDD DVDD DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X183 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X184 en_hv ls_s2n DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X185 en_hvd en_bd DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X186 DVDD vbp vbp DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X187 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X188 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X189 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X190 rt_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X191 dabn vabn vabn DVSS nfet_06v0 ad=1.56p pd=7.46u as=1.56p ps=7.46u w=3.25u l=1u
X192 dabn dabn DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X193 rt_u2 a_n6468_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X194 DVDD vbp rb_u3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X195 vbnc vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X196 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X197 vabn vbp DVDD DVDD pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X198 DVSS vabn DVSS DVSS nfet_06v0 ad=1.92p pd=8.96u as=0 ps=0 w=4u l=1u
X199 rb_u0 vref x rb_u0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X200 rt_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X201 rt_u0 a_n5908_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X202 DVSS vabn DVSS DVSS nfet_06v0 ad=1.56p pd=7.46u as=0 ps=0 w=3.25u l=1u
X203 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X204 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X205 DVDD dabp dabp DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X206 DVSS ni vbp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X207 vbp vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X208 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X209 DVDD ls_s2n en_hv DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X210 vbpc vbpc DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=4u
X211 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X212 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X213 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X214 rb_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X215 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X216 a_n4508_60089# a_n4228_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X217 y vref rb_u1 rb_u1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X218 DVDD l2 pl DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X219 PAD a DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X220 ni ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X221 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X222 a_13072_60772# vbp DVDD DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=4u
X223 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X224 vbp ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X225 DVSS vcn2 DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X226 DVDD DVDD DVDD DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X227 vabn en_bd DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X228 DVSS en_3v3 ls_inn DVSS nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X229 DVDD vbp vbnc DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X230 en_hv ls_s2n DVDD DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X231 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X232 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X233 DVSS ni DVSS DVSS nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X234 DVSS ls_s2n en_hv DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X235 DVSS vbn x DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X236 DVDD l2 pr DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X237 DVDD vbp vbn DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X238 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X239 rb_u1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X240 y vref rt_u2 rt_u2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X241 l1 vbnc x DVSS nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X242 DVSS ni DVSS DVSS nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X243 rb_u3 a_n4228_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X244 DVSS ed_x DVSS DVSS nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=10u
X245 DVSS ni vabp DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X246 DVDD a PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X247 DVDD vbp rt_u1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X248 DVSS ls_s1n ls_s2n DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X249 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X250 vbnc vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X251 DVDD vbp rt_u0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
D5 vfb DVDD diode_pd2nw_06v0 pj=42u area=20p
X252 rb_u3 vref y rb_u3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X253 rt_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X254 DVSS ls_s2n en_hv DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X255 a_1780_44110# vcn2 l2 DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X256 pr l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X257 ls_net1 ls_inp DVSS DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X258 DVDD vbp rb_u1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X259 DVSS ls_inn ls_inp DVSS nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X260 en_b en_hv DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X261 a_n6188_60089# a_n2548_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X262 DVDD ed_x en_bd DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
D6 DVSS vfb diode_nd2ps_06v0 pj=42u area=20p
X263 rb_u3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X264 rt_u3 a_n4788_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X265 x vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X266 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X267 rt_u0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X268 DVSS en_b ed_x DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X269 vabp en_hvd DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.7u
X270 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X271 pb b cap_nmos_06v0_b c_width=20u c_length=20u
X272 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X273 pr l2 DVDD DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X274 rt_u0 vinp y rt_u0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X275 y vbnc b DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X276 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
D7 DVSS pa diode_nd2ps_06v0 pj=6u area=2p
X277 vcn2 vbp DVDD DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X278 a_2866_43482# vcn2 a DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X279 DVSS ni ni DVSS nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X280 rb_u2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X281 a_2866_43482# vcn2 a DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X282 DVSS DVSS DVSS DVSS nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X283 DVDD vbp rb_u1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X284 ls_inn en_3v3 DVSS DVSS nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X285 DVSS en_b iref DVSS nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X286 DVDD vbp rt_u2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X287 DVSS ni vbpc DVSS nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X288 y vbnc b DVSS nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X289 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X290 DVDD vbp vabn DVDD pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X291 a_n5068_60089# a_n5348_52701# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X292 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X293 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X294 y vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X295 x vinn rt_u1 rt_u1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X296 ls_s1n ls_inn DVSS DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X297 DVSS vbn DVSS DVSS nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X298 PAD pb DVSS ppolyf_u_1k_6p0 r_width=2u r_length=4u
.ends

