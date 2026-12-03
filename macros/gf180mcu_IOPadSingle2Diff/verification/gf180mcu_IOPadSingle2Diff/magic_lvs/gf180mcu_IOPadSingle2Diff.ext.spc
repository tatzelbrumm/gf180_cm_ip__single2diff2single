* NGSPICE file created from gf180mcu_IOPadSingle2Diff.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadSingle2Diff outn outp vref vbp vcm x y DVDD DVSS pad VDD VSS
X0 w_1774_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1 DVDD vbp w_4550_43270# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X2 w_5938_43270# vcm y w_5938_43270# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X3 w_3162_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X4 w_5938_43270# a_4182_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X5 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
D0 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD diode_pd2nw_06v0 pj=42u area=20p
X6 w_3162_65174# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X7 w_5938_65174# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X8 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X9 w_4550_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X10 w_5938_65174# a_3622_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X11 x vref w_4550_65174# w_4550_65174# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
D1 DVSS gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN diode_nd2ps_06v0 pj=42u area=20p
X12 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X13 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X14 w_3162_65174# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN y w_3162_65174# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X15 y gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN w_4550_43270# w_4550_43270# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X16 DVDD vbp w_5938_43270# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X17 y outn w_1774_65174# w_1774_65174# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X18 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0.23856n ps=0.89056m w=1u l=4u
X19 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X20 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X21 DVDD vbp w_3162_65174# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X22 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X23 w_3162_43270# vref x w_3162_43270# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X24 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X25 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X26 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X27 x vcm w_1774_43270# w_1774_43270# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X28 a_3902_58779# a_4182_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X29 w_3162_65174# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X30 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X31 a_3902_58779# a_3622_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X32 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X33 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X34 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X35 w_1774_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X36 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
D2 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD diode_pd2nw_06v0 pj=42u area=20p
X37 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X38 w_3162_65174# a_1942_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X39 w_1774_65174# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X40 DVDD vbp w_3162_43270# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X41 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X42 w_4550_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X43 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X44 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X45 w_4550_65174# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X46 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X47 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X48 x outp w_5938_65174# w_5938_65174# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X49 DVDD vbp w_5938_65174# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X50 w_1774_65174# outn y w_1774_65174# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X51 a_2222_58779# a_1942_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X52 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X53 w_1774_43270# a_4742_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X54 DVDD vbp w_5938_43270# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X55 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X56 w_4550_65174# vref x w_4550_65174# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X57 DVDD vbp w_1774_65174# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X58 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X59 y vcm w_5938_43270# w_5938_43270# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X60 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X61 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X62 w_5938_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X63 w_1774_43270# vcm x w_1774_43270# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X64 DVDD vbp w_4550_65174# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X65 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X66 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X67 a_2782_58779# a_2502_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X68 w_1774_65174# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X69 DVSS a_2904_14924# VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X70 a_3342_58779# a_4742_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X71 w_4550_43270# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN y w_4550_43270# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X72 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X73 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X74 w_4550_65174# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X75 y gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN w_3162_65174# w_3162_65174# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X76 w_1774_65174# a_3062_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X77 DVDD vbp w_3162_65174# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X78 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
D3 DVSS gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN diode_nd2ps_06v0 pj=42u area=20p
X79 DVDD vbp w_1774_43270# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X80 a_2782_58779# a_5302_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X81 w_4550_65174# a_2502_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X82 DVDD vbp w_3162_43270# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X83 x vref w_3162_43270# w_3162_43270# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X84 DVDD vbp w_4550_43270# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X85 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X86 w_3162_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X87 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X88 DVDD a_2284_29012# VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X89 w_4550_43270# a_5302_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X90 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X91 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X92 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X93 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X94 w_5938_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X95 a_3342_58779# a_3062_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X96 w_5938_65174# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X97 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X98 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X99 w_3162_43270# a_5862_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X100 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X101 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X102 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X103 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X104 DVDD vbp w_1774_65174# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X105 w_5938_65174# outp x w_5938_65174# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X106 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X107 a_2222_58779# a_5862_51391# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X108 DVDD vbp w_1774_43270# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X109 DVDD vbp w_4550_65174# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X110 DVDD vbp w_5938_65174# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X111 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
.ends

