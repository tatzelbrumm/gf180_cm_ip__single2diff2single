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
C0 w_1774_65174# w_3162_65174# 0.50021f
C1 w_1774_65174# w_4550_65174# 0.39194f
C2 w_1774_65174# w_5938_65174# 0.09435f
C3 w_1774_65174# w_5938_43270# 0
C4 w_1774_65174# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.00652f
C5 w_1774_65174# a_2222_58779# 0.04345f
C6 w_1774_65174# a_2782_58779# 0.15849f
C7 w_1774_65174# a_3342_58779# 0.13251f
C8 w_1774_65174# a_3902_58779# 0
C9 w_1774_65174# DVDD 1.65978f
C10 w_1774_65174# DVSS 1.84624f
C11 w_1774_65174# outn 1.40862f
C12 w_1774_65174# y 0.70975f
C13 w_1774_65174# vref 0.24879f
C14 w_1774_65174# vbp 1.97837f
C15 w_1774_65174# VDD 0.81839f
C16 w_3162_65174# w_4550_65174# 1.51001f
C17 w_3162_65174# w_5938_65174# 0.15889f
C18 w_3162_65174# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 1.77453f
C19 w_3162_65174# a_2222_58779# 0.09521f
C20 w_3162_65174# a_2782_58779# 0.00184f
C21 w_3162_65174# a_3342_58779# 0.0023f
C22 w_3162_65174# a_3902_58779# 0.00766f
C23 w_3162_65174# DVDD 1.78952f
C24 w_3162_65174# DVSS 2.22654f
C25 w_3162_65174# outn 0.0037f
C26 w_3162_65174# y 0.70881f
C27 w_3162_65174# vref 0.06686f
C28 w_3162_65174# x 0.00148f
C29 w_3162_65174# vbp 1.97597f
C30 w_3162_65174# VDD 0.81455f
C31 w_4550_65174# w_5938_65174# 0.88497f
C32 w_4550_65174# w_1774_43270# 0
C33 w_4550_65174# w_4550_43270# 0
C34 w_4550_65174# w_5938_43270# 0
C35 w_4550_65174# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.53837f
C36 w_4550_65174# a_2222_58779# 0.15105f
C37 w_4550_65174# a_2782_58779# 0.11912f
C38 w_4550_65174# a_3342_58779# 0.0036f
C39 w_4550_65174# a_3902_58779# 0.00263f
C40 w_4550_65174# DVDD 1.77282f
C41 w_4550_65174# DVSS 1.9565f
C42 w_4550_65174# y 0.00461f
C43 w_4550_65174# vref 1.40453f
C44 w_4550_65174# x 0.70567f
C45 w_4550_65174# outp 0.00748f
C46 w_4550_65174# vbp 1.95451f
C47 w_4550_65174# VDD 0.81455f
C48 w_5938_65174# w_1774_43270# 0
C49 w_5938_65174# w_3162_43270# 0
C50 w_5938_65174# w_4550_43270# 0
C51 w_5938_65174# w_5938_43270# 0.00232f
C52 w_5938_65174# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.53675f
C53 w_5938_65174# a_2222_58779# 0.04107f
C54 w_5938_65174# a_2782_58779# 0.02776f
C55 w_5938_65174# a_3342_58779# 0.18132f
C56 w_5938_65174# a_3902_58779# 0.1532f
C57 w_5938_65174# DVDD 2.32104f
C58 w_5938_65174# DVSS 2.08459f
C59 w_5938_65174# y 0
C60 w_5938_65174# vref 0.00938f
C61 w_5938_65174# x 0.79719f
C62 w_5938_65174# outp 1.40453f
C63 w_5938_65174# vbp 2.13715f
C64 w_5938_65174# vcm 0
C65 w_5938_65174# VDD 0.74272f
C66 w_1774_43270# w_3162_43270# 0.61153f
C67 w_1774_43270# w_4550_43270# 0.74245f
C68 w_1774_43270# w_5938_43270# 1.12664f
C69 w_1774_43270# a_2222_58779# 0.05013f
C70 w_1774_43270# a_2502_51391# 0
C71 w_1774_43270# a_2782_58779# 0.00386f
C72 w_1774_43270# a_3062_51391# 0
C73 w_1774_43270# a_3342_58779# 0.11772f
C74 w_1774_43270# a_3622_51391# 0
C75 w_1774_43270# a_3902_58779# 0.07511f
C76 w_1774_43270# a_4182_51391# 0.00436f
C77 w_1774_43270# a_4742_51391# 0.04389f
C78 w_1774_43270# a_5302_51391# 0.00384f
C79 w_1774_43270# DVDD 4.0518f
C80 w_1774_43270# DVSS 2.65012f
C81 w_1774_43270# vref 0.08796f
C82 w_1774_43270# x 0.93453f
C83 w_1774_43270# vbp 1.9791f
C84 w_1774_43270# vcm 1.43434f
C85 w_1774_43270# VDD 0.67444f
C86 w_3162_43270# w_4550_43270# 1.26986f
C87 w_3162_43270# w_5938_43270# 0.20244f
C88 w_3162_43270# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.00652f
C89 w_3162_43270# a_2222_58779# 0.16563f
C90 w_3162_43270# a_2782_58779# 0.07511f
C91 w_3162_43270# a_4182_51391# 0
C92 w_3162_43270# a_4742_51391# 0
C93 w_3162_43270# a_5302_51391# 0.00414f
C94 w_3162_43270# a_5862_51391# 0.04377f
C95 w_3162_43270# a_2284_29012# 0
C96 w_3162_43270# DVDD 4.34633f
C97 w_3162_43270# DVSS 2.59152f
C98 w_3162_43270# y 0.00148f
C99 w_3162_43270# vref 1.40527f
C100 w_3162_43270# x 1.13379f
C101 w_3162_43270# vbp 2.25991f
C102 w_3162_43270# vcm 0.00162f
C103 w_3162_43270# VDD 0.6081f
C104 w_4550_43270# w_5938_43270# 0.50135f
C105 w_4550_43270# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 1.40527f
C106 w_4550_43270# a_2222_58779# 0.05013f
C107 w_4550_43270# a_2782_58779# 0.11936f
C108 w_4550_43270# a_3342_58779# 0.07511f
C109 w_4550_43270# a_4742_51391# 0.00384f
C110 w_4550_43270# a_5302_51391# 0.04371f
C111 w_4550_43270# a_5862_51391# 0.00384f
C112 w_4550_43270# a_2284_29012# 0
C113 w_4550_43270# DVDD 3.80731f
C114 w_4550_43270# DVSS 2.51961f
C115 w_4550_43270# y 0.7064f
C116 w_4550_43270# vref 0.00162f
C117 w_4550_43270# x 0.42886f
C118 w_4550_43270# vbp 1.95178f
C119 w_4550_43270# vcm 0.00652f
C120 w_4550_43270# VDD 0.57433f
C121 w_5938_43270# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.02717f
C122 w_5938_43270# a_2222_58779# 0.05013f
C123 w_5938_43270# a_2502_51391# 0
C124 w_5938_43270# a_2782_58779# 0.00437f
C125 w_5938_43270# a_3062_51391# 0.00176f
C126 w_5938_43270# a_3342_58779# 0.00346f
C127 w_5938_43270# a_3622_51391# 0.00599f
C128 w_5938_43270# a_3902_58779# 0.19202f
C129 w_5938_43270# a_4182_51391# 0.044f
C130 w_5938_43270# a_4742_51391# 0.00458f
C131 w_5938_43270# a_5302_51391# 0
C132 w_5938_43270# a_5862_51391# 0
C133 w_5938_43270# a_2284_29012# 0
C134 w_5938_43270# DVDD 4.36666f
C135 w_5938_43270# DVSS 2.65351f
C136 w_5938_43270# y 0.71016f
C137 w_5938_43270# x 0.54154f
C138 w_5938_43270# vbp 2.01847f
C139 w_5938_43270# vcm 1.40613f
C140 w_5938_43270# VDD 0.7805f
C141 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_2904_14924# 1.74225f
C142 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_2284_29012# 0.00539f
C143 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD 55.3436f
C144 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad 0.35457f
C145 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVSS 35.0915f
C146 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN outn 0.00415f
C147 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN y 3.41451f
C148 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN vref 1.45049f
C149 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN x 0.84816f
C150 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN outp 0.04506f
C151 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN vbp 0.05904f
C152 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN vcm 0.45136f
C153 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN VDD 1.33894f
C154 a_1942_51391# a_2502_51391# 0.04901f
C155 a_1942_51391# DVDD 0.00697f
C156 a_1942_51391# DVSS 0.43388f
C157 a_1942_51391# vbp 0.00136f
C158 a_1942_51391# VDD 0.06617f
C159 a_2222_58779# a_2782_58779# 1.67767f
C160 a_2222_58779# a_3342_58779# 0.08516f
C161 a_2222_58779# a_3902_58779# 0.0874f
C162 a_2222_58779# DVDD 1.26597f
C163 a_2222_58779# DVSS 0.51965f
C164 a_2222_58779# vbp 0.00626f
C165 a_2502_51391# a_3062_51391# 0.04901f
C166 a_2502_51391# DVDD 0.00676f
C167 a_2502_51391# DVSS 0.38432f
C168 a_2502_51391# vbp 0.00242f
C169 a_2502_51391# VDD 0.06617f
C170 a_2782_58779# a_3342_58779# 1.04286f
C171 a_2782_58779# a_3902_58779# 0.06071f
C172 a_2782_58779# DVDD 0.75552f
C173 a_2782_58779# DVSS 0.36891f
C174 a_3062_51391# a_3622_51391# 0.04901f
C175 a_3062_51391# DVDD 0.00697f
C176 a_3062_51391# DVSS 0.38413f
C177 a_3062_51391# VDD 0.06617f
C178 a_3342_58779# a_3902_58779# 0.43618f
C179 a_3342_58779# DVDD 0.57168f
C180 a_3342_58779# DVSS 0.37872f
C181 a_3622_51391# a_4182_51391# 0.04901f
C182 a_3622_51391# DVDD 0.00687f
C183 a_3622_51391# DVSS 0.38413f
C184 a_3622_51391# vbp 0.00117f
C185 a_3622_51391# VDD 0.06617f
C186 a_3902_58779# DVDD 0.33813f
C187 a_3902_58779# DVSS 0.38404f
C188 a_3902_58779# vbp 0
C189 a_4182_51391# a_4742_51391# 0.04901f
C190 a_4182_51391# DVDD 0.00625f
C191 a_4182_51391# DVSS 0.38413f
C192 a_4182_51391# vbp 0.00117f
C193 a_4182_51391# VDD 0.0598f
C194 a_4742_51391# a_5302_51391# 0.04901f
C195 a_4742_51391# DVDD 0.00636f
C196 a_4742_51391# DVSS 0.38413f
C197 a_4742_51391# VDD 0.0598f
C198 a_5302_51391# a_5862_51391# 0.04901f
C199 a_5302_51391# DVDD 0.00614f
C200 a_5302_51391# DVSS 0.38432f
C201 a_5302_51391# vbp 0.00237f
C202 a_5302_51391# VDD 0.0598f
C203 a_5862_51391# DVDD 0.00636f
C204 a_5862_51391# DVSS 0.43388f
C205 a_5862_51391# vbp 0
C206 a_5862_51391# VDD 0.0598f
C207 a_2904_14924# a_2284_29012# 2.28792f
C208 a_2904_14924# DVDD 66.88271f
C209 a_2904_14924# pad 41.4098f
C210 a_2904_14924# DVSS 80.8295f
C211 a_2904_14924# y 0.00447f
C212 a_2904_14924# vref 1.32285f
C213 a_2904_14924# x 0.00197f
C214 a_2904_14924# vcm 0.10109f
C215 a_2284_29012# DVDD 0.11247p
C216 a_2284_29012# pad 82.3764f
C217 a_2284_29012# DVSS 11.8691f
C218 a_2284_29012# y 0.00195f
C219 a_2284_29012# vref 0.00681f
C220 a_2284_29012# x 0.00133f
C221 a_2284_29012# vcm 0.00233f
C222 DVDD pad 0.31672p
C223 DVDD DVSS 0.27279p
C224 DVDD m2_1193_69741# 0
C225 DVDD m2_2066_69741# 0
C226 DVDD m2_14172_69741# 0
C227 DVDD outn 0.47343f
C228 DVDD y 4.71268f
C229 DVDD vref 4.48689f
C230 DVDD x 6.01001f
C231 DVDD outp 0.48934f
C232 DVDD vbp 90.8129f
C233 DVDD vcm 2.58211f
C234 DVDD VDD 26.2879f
C235 pad DVSS 0.24026p
C236 pad y 0.00861f
C237 pad x 0.00289f
C238 pad vcm 0.00492f
C239 pad VDD 1.48192f
C240 DVSS m2_1193_69741# 0.02383f
C241 DVSS m2_2066_69741# 0.02381f
C242 DVSS m2_14172_69741# 0.02383f
C243 DVSS outn 1.03778f
C244 DVSS y 2.23374f
C245 DVSS vref 2.97526f
C246 DVSS x 2.03943f
C247 DVSS outp 0.9152f
C248 DVSS vbp 12.2745f
C249 DVSS vcm 1.08442f
C250 DVSS VDD 18.7607f
C251 m2_1193_69741# m2_2066_69741# 0.01278f
C252 m2_2066_69741# outn 0.0012f
C253 outn y 1.20568f
C254 outn vref 0.06162f
C255 outn outp 0.07881f
C256 y vref 0.64442f
C257 y x 2.45882f
C258 y outp 0.79469f
C259 y vbp 0.07215f
C260 y vcm 10.301f
C261 y VDD 0.35561f
C262 vref x 2.17291f
C263 vref outp 0.22735f
C264 vref vbp 0.14225f
C265 vref vcm 0.21634f
C266 vref VDD 2.47239f
C267 x outp 0.88012f
C268 x vbp 0.42319f
C269 x vcm 11.5943f
C270 x VDD 0.2519f
C271 outp vbp 0.06115f
C272 outp vcm 0
C273 vbp vcm 0.2048f
C274 vbp VDD 4.83385f
C275 vcm VDD 0.20213f
C276 VDD VSS 40.8907f
C277 vcm VSS 5.04157f
C278 vbp VSS 11.8689f
C279 outp VSS 1.06877f
C280 x VSS 7.37838f
C281 vref VSS 13.4316f
C282 y VSS 9.96832f
C283 outn VSS 1.51999f
C284 m2_14172_69741# VSS 0.16398f ; **FLOATING
C285 m2_2066_69741# VSS 0.14499f ; **FLOATING
C286 m2_1193_69741# VSS 0.14769f ; **FLOATING
C287 DVSS VSS 0.16071p
C288 pad VSS 0.1127p
C289 DVDD VSS 0.93156p
C290 a_2284_29012# VSS 9.05417f
C291 a_2904_14924# VSS 11.8547f
C292 a_5862_51391# VSS 0.14163f
C293 a_5302_51391# VSS 0.13848f
C294 a_4742_51391# VSS 0.14144f
C295 a_4182_51391# VSS 0.13988f
C296 a_3902_58779# VSS 0.57246f
C297 a_3622_51391# VSS 0.14015f
C298 a_3342_58779# VSS 0.59262f
C299 a_3062_51391# VSS 0.14164f
C300 a_2782_58779# VSS 0.57317f
C301 a_2502_51391# VSS 0.13868f
C302 a_2222_58779# VSS 1.08629f
C303 a_1942_51391# VSS 0.14177f
C304 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN VSS 12.8622f
C305 w_5938_43270# VSS 12.0966f
C306 w_4550_43270# VSS 10.4222f
C307 w_3162_43270# VSS 11.3842f
C308 w_1774_43270# VSS 11.6708f
C309 w_5938_65174# VSS 10.2663f
C310 w_4550_65174# VSS 10.0411f
C311 w_3162_65174# VSS 9.91035f
C312 w_1774_65174# VSS 9.96483f
.ends

