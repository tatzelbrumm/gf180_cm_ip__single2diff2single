* NGSPICE file created from gf180_cm_io__asig_out_w4_4.ext - technology: gf180mcuD

.subckt gf180_cm_io__asig_out_w4_4 pad DVDD DVSS VDD VSS vinp vinn vref iref en_3v3
+ en_3v3_b
X0 GF_NI_BI_24T_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X1 DVDD a_2286_26516# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X2 GF_NI_BI_24T_BASE_0/gf180_cm_io__asig_out_outdrv_24T_n1_p2_diode_0.prep2 GF_NI_BI_24T_BASE_0/gf180_cm_io__asig_out_outdrv_24T_n1_p2_diode_0.prep2 DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X3 GF_NI_BI_24T_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X4 pad a_2286_26516# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X5 DVDD a_5432_26516# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X6 pad a_9790_14516# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X7 DVDD a_11127_26516# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X8 DVSS a_4971_14516# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X9 GF_NI_BI_24T_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X10 GF_NI_BI_24T_BASE_0/comp018green_esd_cdm_0.IP_IN pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X11 DVSS a_11595_14516# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
D0 GF_NI_BI_24T_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD diode_pd2nw_06v0 pj=42u area=20p
X12 DVDD a_7592_26516# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X13 pad a_11127_26516# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
D1 DVSS GF_NI_BI_24T_BASE_0/comp018green_esd_cdm_0.IP_IN diode_nd2ps_06v0 pj=42u area=20p
X14 pad a_3167_14516# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X15 pad a_4058_26516# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X16 DVSS GF_NI_BI_24T_BASE_0/gf180_cm_io__asig_out_outdrv_24T_n1_p2_diode_0.nrep1 GF_NI_BI_24T_BASE_0/gf180_cm_io__asig_out_outdrv_24T_n1_p2_diode_0.nrep1 DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X17 pad a_7592_26516# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X18 GF_NI_BI_24T_BASE_0/gf180_cm_io__asig_out_outdrv_24T_n1_p2_diode_0.nrep1 GF_NI_BI_24T_BASE_0/gf180_cm_io__asig_out_outdrv_24T_n1_p2_diode_0.nrep1 DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X19 DVDD GF_NI_BI_24T_BASE_0/gf180_cm_io__asig_out_outdrv_24T_n1_p2_diode_0.prep2 GF_NI_BI_24T_BASE_0/gf180_cm_io__asig_out_outdrv_24T_n1_p2_diode_0.prep2 DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X20 DVSS a_9387_14516# pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X21 pad a_9361_26516# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X22 pad a_7583_22190# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X23 DVDD a_10740_26516# pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
D2 GF_NI_BI_24T_BASE_0/comp018green_esd_cdm_0.IP_IN DVDD diode_pd2nw_06v0 pj=42u area=20p
D3 DVSS GF_NI_BI_24T_BASE_0/comp018green_esd_cdm_0.IP_IN diode_nd2ps_06v0 pj=42u area=20p
.ends

