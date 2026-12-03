* NGSPICE file created from gf180mcu_IOPadSingle2Diff.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadSingle2Diff outn outp vref vbp vcm x y DVDD DVSS pad VDD VSS
X0 w_1774_65574# a_3062_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X1 w_5938_43270# vcm y w_5938_43270# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X2 w_1774_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X3 a_2782_58979# a_5302_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X4 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X5 DVDD vbp w_3162_43270# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
D0 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD diode_pd2nw_06v0 pj=42u area=20p
X6 w_4550_65574# a_2502_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X7 DVDD vbp w_1774_65574# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X8 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X9 w_4550_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
D1 DVSS gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN diode_nd2ps_06v0 pj=42u area=20p
X10 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X11 DVDD vbp w_4550_65574# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X12 DVDD vbp w_5938_65574# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X13 w_3162_65574# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X14 y gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN w_4550_43270# w_4550_43270# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X15 w_4550_43270# a_5302_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X16 DVDD vbp w_5938_43270# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X17 x outp w_5938_65574# w_5938_65574# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X18 w_5938_65574# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X19 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0.23856n ps=0.89056m w=1u l=4u
X20 w_1774_65574# outn y w_1774_65574# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X21 w_5938_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X22 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X23 w_3162_43270# vref x w_3162_43270# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X24 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X25 a_3342_58979# a_3062_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X26 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X27 x vcm w_1774_43270# w_1774_43270# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X28 w_3162_43270# a_5862_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X29 w_4550_65574# vref x w_4550_65574# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X30 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X31 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X32 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X33 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X34 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X35 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X36 DVDD vbp w_3162_65574# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X37 DVDD vbp w_1774_43270# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X38 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
D2 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD diode_pd2nw_06v0 pj=42u area=20p
X39 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X40 a_2222_58979# a_5862_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X41 DVDD vbp w_3162_43270# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X42 y gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN w_3162_65574# w_3162_65574# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X43 DVDD vbp w_4550_43270# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X44 w_3162_65574# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X45 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X46 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X47 w_3162_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X48 w_5938_43270# a_4182_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X49 w_1774_65574# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X50 w_5938_65574# a_3622_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X51 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X52 w_4550_65574# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X53 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X54 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X55 y vcm w_5938_43270# w_5938_43270# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X56 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X57 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X58 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X59 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X60 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X61 w_1774_43270# vcm x w_1774_43270# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X62 w_5938_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X63 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X64 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X65 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X66 DVDD vbp w_5938_65574# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X67 DVSS a_2904_14924# VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X68 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X69 w_4550_43270# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN y w_4550_43270# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X70 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X71 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X72 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X73 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X74 DVDD vbp w_1774_65574# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X75 a_3902_58979# a_4182_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X76 DVSS a_2904_14924# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
D3 DVSS gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN diode_nd2ps_06v0 pj=42u area=20p
X77 DVDD vbp w_4550_65574# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X78 DVDD vbp w_1774_43270# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X79 a_3902_58979# a_3622_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X80 w_1774_65574# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X81 x vref w_3162_43270# w_3162_43270# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X82 w_1774_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X83 DVDD vbp w_4550_43270# DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X84 w_5938_65574# outp x w_5938_65574# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X85 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X86 w_4550_65574# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X87 w_3162_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X88 w_3162_65574# a_1942_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X89 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X90 w_4550_43270# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X91 DVDD vbp w_3162_65574# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X92 DVDD a_2284_29012# VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X93 DVSS DVSS DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X94 pad a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X95 a_2222_58979# a_1942_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X96 x vref w_4550_65574# w_4550_65574# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X97 DVDD vbp w_5938_43270# DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X98 w_1774_43270# a_4742_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X99 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X100 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X101 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X102 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X103 w_3162_65574# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN y w_3162_65574# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X104 y outn w_1774_65574# w_1774_65574# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X105 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X106 a_2782_58979# a_2502_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X107 w_5938_65574# vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X108 a_3342_58979# a_4742_51591# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X109 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X110 DVDD a_2284_29012# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X111 pad a_2904_14924# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
C0 w_1774_65574# w_3162_65574# 0.50697f
C1 w_1774_65574# w_4550_65574# 0.39194f
C2 w_1774_65574# w_5938_65574# 0.09435f
C3 w_1774_65574# w_5938_43270# 0
C4 w_1774_65574# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.00652f
C5 w_1774_65574# a_2222_58979# 0.04345f
C6 w_1774_65574# a_2782_58979# 0.15849f
C7 w_1774_65574# a_3342_58979# 0.13251f
C8 w_1774_65574# a_3902_58979# 0
C9 w_1774_65574# DVDD 1.84056f
C10 w_1774_65574# DVSS 1.85309f
C11 w_1774_65574# outn 1.4086f
C12 w_1774_65574# y 0.70975f
C13 w_1774_65574# vref 0.24879f
C14 w_1774_65574# vbp 1.97627f
C15 w_1774_65574# VDD 0.83569f
C16 w_3162_65574# w_4550_65574# 1.51687f
C17 w_3162_65574# w_5938_65574# 0.15887f
C18 w_3162_65574# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 1.77451f
C19 w_3162_65574# a_2222_58979# 0.09521f
C20 w_3162_65574# a_2782_58979# 0.00184f
C21 w_3162_65574# a_3342_58979# 0.0023f
C22 w_3162_65574# a_3902_58979# 0.00766f
C23 w_3162_65574# DVDD 1.90724f
C24 w_3162_65574# DVSS 2.2754f
C25 w_3162_65574# outn 0.0037f
C26 w_3162_65574# y 0.70881f
C27 w_3162_65574# vref 0.06686f
C28 w_3162_65574# x 0.00148f
C29 w_3162_65574# vbp 1.97388f
C30 w_3162_65574# VDD 0.83014f
C31 w_4550_65574# w_5938_65574# 0.89182f
C32 w_4550_65574# w_1774_43270# 0
C33 w_4550_65574# w_4550_43270# 0
C34 w_4550_65574# w_5938_43270# 0
C35 w_4550_65574# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.53837f
C36 w_4550_65574# a_2222_58979# 0.15105f
C37 w_4550_65574# a_2782_58979# 0.11912f
C38 w_4550_65574# a_3342_58979# 0.0036f
C39 w_4550_65574# a_3902_58979# 0.00263f
C40 w_4550_65574# DVDD 1.85024f
C41 w_4550_65574# DVSS 2.07335f
C42 w_4550_65574# y 0.00461f
C43 w_4550_65574# vref 1.40452f
C44 w_4550_65574# x 0.70567f
C45 w_4550_65574# outp 0.00748f
C46 w_4550_65574# vbp 1.95215f
C47 w_4550_65574# VDD 0.83015f
C48 w_5938_65574# w_1774_43270# 0
C49 w_5938_65574# w_3162_43270# 0
C50 w_5938_65574# w_4550_43270# 0
C51 w_5938_65574# w_5938_43270# 0.00232f
C52 w_5938_65574# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.53675f
C53 w_5938_65574# a_2222_58979# 0.04107f
C54 w_5938_65574# a_2782_58979# 0.02776f
C55 w_5938_65574# a_3342_58979# 0.18132f
C56 w_5938_65574# a_3902_58979# 0.1532f
C57 w_5938_65574# DVDD 2.49128f
C58 w_5938_65574# DVSS 2.10882f
C59 w_5938_65574# y 0
C60 w_5938_65574# vref 0.00938f
C61 w_5938_65574# x 0.78011f
C62 w_5938_65574# outp 1.40452f
C63 w_5938_65574# vbp 2.15597f
C64 w_5938_65574# vcm 0.00132f
C65 w_5938_65574# VDD 0.75423f
C66 w_1774_43270# w_3162_43270# 0.61839f
C67 w_1774_43270# w_4550_43270# 0.74237f
C68 w_1774_43270# w_5938_43270# 1.12664f
C69 w_1774_43270# a_2222_58979# 0.05013f
C70 w_1774_43270# a_2502_51591# 0
C71 w_1774_43270# a_2782_58979# 0.00386f
C72 w_1774_43270# a_3062_51591# 0
C73 w_1774_43270# a_3342_58979# 0.11772f
C74 w_1774_43270# a_3622_51591# 0
C75 w_1774_43270# a_3902_58979# 0.07511f
C76 w_1774_43270# a_4182_51591# 0.00436f
C77 w_1774_43270# a_4742_51591# 0.04389f
C78 w_1774_43270# a_5302_51591# 0.00384f
C79 w_1774_43270# DVDD 4.2464f
C80 w_1774_43270# DVSS 2.62868f
C81 w_1774_43270# vref 0.08796f
C82 w_1774_43270# x 0.93453f
C83 w_1774_43270# vbp 1.97681f
C84 w_1774_43270# vcm 1.43432f
C85 w_1774_43270# VDD 0.78635f
C86 w_3162_43270# w_4550_43270# 1.27672f
C87 w_3162_43270# w_5938_43270# 0.20241f
C88 w_3162_43270# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.00652f
C89 w_3162_43270# a_2222_58979# 0.16563f
C90 w_3162_43270# a_2782_58979# 0.07511f
C91 w_3162_43270# a_4182_51591# 0
C92 w_3162_43270# a_4742_51591# 0
C93 w_3162_43270# a_5302_51591# 0.00414f
C94 w_3162_43270# a_5862_51591# 0.04377f
C95 w_3162_43270# a_2284_29012# 0
C96 w_3162_43270# DVDD 4.54511f
C97 w_3162_43270# DVSS 2.56997f
C98 w_3162_43270# y 0.00148f
C99 w_3162_43270# vref 1.40525f
C100 w_3162_43270# x 1.13379f
C101 w_3162_43270# vbp 2.25678f
C102 w_3162_43270# vcm 0.00162f
C103 w_3162_43270# VDD 0.62368f
C104 w_4550_43270# w_5938_43270# 0.50821f
C105 w_4550_43270# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 1.40525f
C106 w_4550_43270# a_2222_58979# 0.05013f
C107 w_4550_43270# a_2782_58979# 0.11936f
C108 w_4550_43270# a_3342_58979# 0.07511f
C109 w_4550_43270# a_4742_51591# 0.00384f
C110 w_4550_43270# a_5302_51591# 0.04371f
C111 w_4550_43270# a_5862_51591# 0.00384f
C112 w_4550_43270# a_2284_29012# 0
C113 w_4550_43270# DVDD 4.00088f
C114 w_4550_43270# DVSS 2.49816f
C115 w_4550_43270# y 0.7064f
C116 w_4550_43270# vref 0.00162f
C117 w_4550_43270# x 0.42886f
C118 w_4550_43270# vbp 1.94998f
C119 w_4550_43270# vcm 0.00652f
C120 w_4550_43270# VDD 0.58124f
C121 w_5938_43270# gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN 0.02717f
C122 w_5938_43270# a_2222_58979# 0.05013f
C123 w_5938_43270# a_2502_51591# 0
C124 w_5938_43270# a_2782_58979# 0.00437f
C125 w_5938_43270# a_3062_51591# 0.00176f
C126 w_5938_43270# a_3342_58979# 0.00346f
C127 w_5938_43270# a_3622_51591# 0.00599f
C128 w_5938_43270# a_3902_58979# 0.19202f
C129 w_5938_43270# a_4182_51591# 0.044f
C130 w_5938_43270# a_4742_51591# 0.00458f
C131 w_5938_43270# a_5302_51591# 0
C132 w_5938_43270# a_5862_51591# 0
C133 w_5938_43270# a_2284_29012# 0
C134 w_5938_43270# DVDD 4.55723f
C135 w_5938_43270# DVSS 2.63519f
C136 w_5938_43270# y 0.71016f
C137 w_5938_43270# x 0.54154f
C138 w_5938_43270# vbp 2.03786f
C139 w_5938_43270# vcm 1.40611f
C140 w_5938_43270# VDD 0.86374f
C141 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_2904_14924# 1.74225f
C142 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN a_2284_29012# 0.00539f
C143 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD 55.5169f
C144 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN pad 0.35457f
C145 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN DVSS 35.0626f
C146 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN outn 0.00415f
C147 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN y 3.41382f
C148 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN vref 1.45049f
C149 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN x 0.84747f
C150 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN outp 0.04506f
C151 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN vbp 0.05904f
C152 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN vcm 0.45067f
C153 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN VDD 1.33622f
C154 a_1942_51591# a_2502_51591# 0.04901f
C155 a_1942_51591# DVDD 0.01015f
C156 a_1942_51591# DVSS 0.43388f
C157 a_1942_51591# vbp 0.00136f
C158 a_1942_51591# VDD 0.06289f
C159 a_2222_58979# a_2782_58979# 1.67767f
C160 a_2222_58979# a_3342_58979# 0.08516f
C161 a_2222_58979# a_3902_58979# 0.0874f
C162 a_2222_58979# DVDD 1.35497f
C163 a_2222_58979# DVSS 0.47408f
C164 a_2222_58979# vbp 0.00626f
C165 a_2502_51591# a_3062_51591# 0.04901f
C166 a_2502_51591# DVDD 0.01012f
C167 a_2502_51591# DVSS 0.38432f
C168 a_2502_51591# vbp 0.00224f
C169 a_2502_51591# VDD 0.06277f
C170 a_2782_58979# a_3342_58979# 1.04286f
C171 a_2782_58979# a_3902_58979# 0.06071f
C172 a_2782_58979# DVDD 0.75828f
C173 a_2782_58979# DVSS 0.36424f
C174 a_3062_51591# a_3622_51591# 0.04901f
C175 a_3062_51591# DVDD 0.01015f
C176 a_3062_51591# DVSS 0.38413f
C177 a_3062_51591# VDD 0.06265f
C178 a_3342_58979# a_3902_58979# 0.43618f
C179 a_3342_58979# DVDD 0.57223f
C180 a_3342_58979# DVSS 0.37552f
C181 a_3622_51591# a_4182_51591# 0.04901f
C182 a_3622_51591# DVDD 0.01014f
C183 a_3622_51591# DVSS 0.38413f
C184 a_3622_51591# vbp 0.0011f
C185 a_3622_51591# VDD 0.06265f
C186 a_3902_58979# DVDD 0.3408f
C187 a_3902_58979# DVSS 0.37934f
C188 a_4182_51591# a_4742_51591# 0.04901f
C189 a_4182_51591# DVDD 0.00917f
C190 a_4182_51591# DVSS 0.38413f
C191 a_4182_51591# vbp 0.0011f
C192 a_4182_51591# VDD 0.05657f
C193 a_4742_51591# a_5302_51591# 0.04901f
C194 a_4742_51591# DVDD 0.00918f
C195 a_4742_51591# DVSS 0.38413f
C196 a_4742_51591# VDD 0.05647f
C197 a_5302_51591# a_5862_51591# 0.04901f
C198 a_5302_51591# DVDD 0.00916f
C199 a_5302_51591# DVSS 0.38432f
C200 a_5302_51591# vbp 0.00219f
C201 a_5302_51591# VDD 0.0566f
C202 a_5862_51591# DVDD 0.00918f
C203 a_5862_51591# DVSS 0.43388f
C204 a_5862_51591# vbp 0
C205 a_5862_51591# VDD 0.0566f
C206 a_2904_14924# a_2284_29012# 2.28792f
C207 a_2904_14924# DVDD 66.88271f
C208 a_2904_14924# pad 41.4098f
C209 a_2904_14924# DVSS 80.8295f
C210 a_2904_14924# y 0.00447f
C211 a_2904_14924# vref 1.32285f
C212 a_2904_14924# x 0.00197f
C213 a_2904_14924# vcm 0.10109f
C214 a_2284_29012# DVDD 0.11247p
C215 a_2284_29012# pad 82.3764f
C216 a_2284_29012# DVSS 11.8691f
C217 a_2284_29012# y 0.00195f
C218 a_2284_29012# vref 0.00681f
C219 a_2284_29012# x 0.00133f
C220 a_2284_29012# vcm 0.00233f
C221 DVDD pad 0.31672p
C222 DVDD DVSS 0.27482p
C223 DVDD m2_1193_69741# 0
C224 DVDD m2_2066_69741# 0
C225 DVDD m2_14172_69741# 0
C226 DVDD outn 0.35726f
C227 DVDD y 4.09113f
C228 DVDD vref 5.04323f
C229 DVDD x 8.5956f
C230 DVDD outp 0.35531f
C231 DVDD vbp 87.0832f
C232 DVDD vcm 2.6322f
C233 DVDD VDD 26.8908f
C234 pad DVSS 0.24026p
C235 pad y 0.00861f
C236 pad x 0.00289f
C237 pad vcm 0.00492f
C238 pad VDD 1.48192f
C239 DVSS m2_1193_69741# 0.02383f
C240 DVSS m2_2066_69741# 0.02358f
C241 DVSS m2_14172_69741# 0.02383f
C242 DVSS outn 1.02242f
C243 DVSS y 2.85094f
C244 DVSS vref 3.14928f
C245 DVSS x 2.20598f
C246 DVSS outp 0.91667f
C247 DVSS vbp 12.0011f
C248 DVSS vcm 1.06061f
C249 DVSS VDD 18.7024f
C250 m2_1193_69741# m2_2066_69741# 0.01278f
C251 m2_1193_69741# vref 0
C252 m2_2066_69741# outn 0.00173f
C253 m2_2066_69741# vref 0
C254 outn y 1.20568f
C255 outn vref 0.06162f
C256 outn outp 0.05947f
C257 y vref 0.64442f
C258 y x 2.43921f
C259 y outp 0.79469f
C260 y vbp 0.07036f
C261 y vcm 10.4447f
C262 y VDD 0.35561f
C263 vref x 2.17291f
C264 vref outp 0.20768f
C265 vref vbp 0.12859f
C266 vref vcm 0.21634f
C267 vref VDD 2.46184f
C268 x outp 0.88012f
C269 x vbp 0.46913f
C270 x vcm 11.7198f
C271 x VDD 0.23926f
C272 outp vbp 0.06115f
C273 outp vcm 0
C274 vbp vcm 0.16648f
C275 vbp VDD 4.89654f
C276 vcm VDD 0.20213f
C277 VDD VSS 41.1525f
C278 vcm VSS 4.98708f
C279 vbp VSS 12.473f
C280 outp VSS 0.97091f
C281 x VSS 6.93602f
C282 vref VSS 13.1665f
C283 y VSS 9.90169f
C284 outn VSS 1.39317f
C285 m2_14172_69741# VSS 0.16398f ; **FLOATING
C286 m2_2066_69741# VSS 0.14429f ; **FLOATING
C287 m2_1193_69741# VSS 0.14753f ; **FLOATING
C288 DVSS VSS 0.1604p
C289 pad VSS 0.1127p
C290 DVDD VSS 0.9445p
C291 a_2284_29012# VSS 9.05417f
C292 a_2904_14924# VSS 11.8547f
C293 a_5862_51591# VSS 0.14058f
C294 a_5302_51591# VSS 0.1376f
C295 a_4742_51591# VSS 0.14045f
C296 a_4182_51591# VSS 0.13903f
C297 a_3902_58979# VSS 0.57246f
C298 a_3622_51591# VSS 0.1393f
C299 a_3342_58979# VSS 0.59262f
C300 a_3062_51591# VSS 0.14071f
C301 a_2782_58979# VSS 0.57317f
C302 a_2502_51591# VSS 0.13786f
C303 a_2222_58979# VSS 1.08629f
C304 a_1942_51591# VSS 0.14071f
C305 gf180_cm_io__asig_in_cdmr_0/GF_NI_IN_C_BASE_0/comp018green_esd_cdm_0.IP_IN VSS 12.9391f
C306 w_5938_43270# VSS 12f
C307 w_4550_43270# VSS 10.4416f
C308 w_3162_43270# VSS 11.3603f
C309 w_1774_43270# VSS 11.5713f
C310 w_5938_65574# VSS 10.3001f
C311 w_4550_65574# VSS 10.054f
C312 w_3162_65574# VSS 9.92325f
C313 w_1774_65574# VSS 9.98625f
.ends

