* NGSPICE file created from gf180_cm_io__asig_out_wr4_4.ext - technology: gf180mcuD

.subckt gf180_cm_io__asig_out_wr4_4 DVDD DVSS PAD VDD VSS ng0 ng1 nrep ng4 ng5 ng6
+ ng7 pg0 pg1 pg2 prep pg4 pg5 pg6 pg7 ana
X0 ana PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X1 DVDD pg0 PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X2 prep prep DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X3 ana PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X4 PAD pg0 DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X5 DVDD pg2 PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X6 PAD ng6 DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X7 DVDD pg7 PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X8 DVSS ng1 PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X9 ana PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X10 ana PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X11 DVSS ng7 PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
D0 ana DVDD diode_pd2nw_06v0 pj=42u area=20p
X12 DVDD pg4 PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X13 PAD pg7 DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
D1 DVSS ana diode_nd2ps_06v0 pj=42u area=20p
X14 PAD ng0 DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X15 PAD pg1 DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X16 DVSS nrep nrep DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X17 PAD pg4 DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X18 nrep nrep DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X19 DVDD prep prep DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X20 DVSS ng5 PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X21 PAD pg5 DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X22 PAD ng4 DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X23 DVDD pg6 PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
D2 ana DVDD diode_pd2nw_06v0 pj=42u area=20p
D3 DVSS ana diode_nd2ps_06v0 pj=42u area=20p
.ends

