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
.ends

