* NGSPICE file created from s2d_pad_in.ext - technology: gf180mcuD

.subckt s2d_pad_in DVDD DVSS PAD VDD VSS ana
X0 DVDD a_2284_29012# PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X1 PAD a_2284_29012# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
D0 DVSS ana diode_nd2ps_06v0 pj=42u area=20p
X2 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X3 PAD a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X4 PAD a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X5 DVSS a_2284_29012# PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X6 PAD a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X7 DVSS a_2284_29012# PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X8 DVSS a_2284_29012# VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X9 PAD a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X10 PAD a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X11 PAD a_2284_29012# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X12 DVDD a_2284_29012# VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X13 ana PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X14 DVDD a_2284_29012# PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
D1 ana DVDD diode_pd2nw_06v0 pj=42u area=20p
D2 DVSS ana diode_nd2ps_06v0 pj=42u area=20p
X15 DVDD a_2284_29012# PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X16 DVSS a_2284_29012# PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X17 ana PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X18 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X19 DVSS a_2284_29012# PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X20 PAD a_2284_29012# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X21 DVDD a_2284_29012# PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X22 ana PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X23 ana PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X24 PAD a_2284_29012# DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
D3 ana DVDD diode_pd2nw_06v0 pj=42u area=20p
X25 DVDD a_2284_29012# PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X26 DVDD a_2284_29012# PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X27 PAD a_2284_29012# DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
.ends

