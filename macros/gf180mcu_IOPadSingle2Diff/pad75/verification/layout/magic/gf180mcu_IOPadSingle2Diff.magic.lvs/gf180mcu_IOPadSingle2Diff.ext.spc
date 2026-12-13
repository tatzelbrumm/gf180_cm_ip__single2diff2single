* NGSPICE file created from gf180mcu_IOPadSingle2Diff.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadSingle2Diff vcm y xc x vref yc outn outp vbp DVDD DVSS pad VDD
+ VSS
X0 a_1620_50330# a_6380_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X1 DVDD vbp s2p_deg_0.a3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X2 pad s2p_rtie_0.ng DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
D0 s2p_pairs_0.u0_gp DVDD diode_pd2nw_06v0 pj=42u area=20p
X3 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X4 a_2180_50330# a_1900_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X5 DVDD s2p_rtie_0.pg VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
D1 DVSS s2p_pairs_0.u0_gp diode_nd2ps_06v0 pj=42u area=20p
X6 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X7 a_1620_50330# a_1340_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X8 s2p_deg_0.a4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X9 s2p_deg_0.a5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X10 s2p_deg_0.b5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X11 DVDD vbp s2p_deg_0.a2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X12 s2p_deg_0.b4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X13 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0.26656n ps=1.02176m w=1u l=4u
X14 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X15 y outn s2p_deg_0.a2 s2p_deg_0.a2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X16 y vcm s2p_deg_0.a3 s2p_deg_0.a3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X17 s2p_deg_0.b2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X18 a_3860_50330# a_4140_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X19 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X20 s2p_deg_0.b0 a_6940_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X21 s2p_deg_0.b5 vcm xc s2p_deg_0.b5 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X22 s2p_deg_0.b4 vcm xc s2p_deg_0.b4 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X23 DVDD vbp s2p_deg_0.b3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X24 s2p_deg_0.a1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X25 DVSS s2p_rtie_0.ng pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X26 DVDD vbp s2p_deg_0.a0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X27 s2p_deg_0.b0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X28 DVDD vbp s2p_deg_0.b1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X29 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X30 DVSS s2p_rtie_0.ng pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X31 s2p_deg_0.a3 a_2460_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X32 DVDD vbp s2p_deg_0.b2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X33 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X34 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X35 a_3300_50330# a_4700_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X36 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X37 DVDD vbp s2p_deg_0.a1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X38 DVDD vbp s2p_deg_0.a5 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X39 s2p_deg_0.a2 a_1900_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X40 DVDD vbp s2p_deg_0.b0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X41 a_1060_50330# a_6940_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X42 DVDD vbp s2p_deg_0.b4 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X43 s2p_deg_0.b3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X44 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
D2 s2p_pairs_0.u0_gp DVDD diode_pd2nw_06v0 pj=42u area=20p
X45 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X46 s2p_deg_0.a0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X47 s2p_deg_0.b1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X48 y s2p_pairs_0.u0_gp s2p_deg_0.a0 s2p_deg_0.a0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X49 y s2p_pairs_0.u0_gp s2p_deg_0.a1 s2p_deg_0.a1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X50 s2p_deg_0.a3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X51 yc outp s2p_deg_0.a4 s2p_deg_0.a4 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X52 yc outn s2p_deg_0.a5 s2p_deg_0.a5 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X53 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X54 pad s2p_rtie_0.ng DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X55 DVDD vbp s2p_deg_0.a2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X56 s2p_deg_0.b3 a_5260_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X57 DVDD vbp s2p_deg_0.a4 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X58 s2p_deg_0.b4 a_4700_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X59 DVDD vbp s2p_deg_0.b5 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X60 DVDD vbp s2p_deg_0.a3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X61 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X62 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X63 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X64 a_2740_50330# a_2460_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X65 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X66 s2p_deg_0.a2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X67 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X68 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X69 s2p_deg_0.a5 outn yc s2p_deg_0.a5 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X70 s2p_deg_0.a4 outp yc s2p_deg_0.a4 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X71 DVSS s2p_rtie_0.ng pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X72 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X73 s2p_deg_0.a4 a_3020_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X74 xc vcm s2p_deg_0.b5 s2p_deg_0.b5 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X75 xc vcm s2p_deg_0.b4 s2p_deg_0.b4 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X76 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X77 a_2740_50330# a_5260_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X78 s2p_deg_0.a2 outn y s2p_deg_0.a2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X79 s2p_deg_0.a3 vcm y s2p_deg_0.a3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X80 DVSS s2p_rtie_0.ng pad DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
D3 DVSS s2p_pairs_0.u0_gp diode_nd2ps_06v0 pj=42u area=20p
X81 s2p_deg_0.b3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X82 s2p_deg_0.a0 a_780_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X83 s2p_deg_0.a0 s2p_pairs_0.u0_gp y s2p_deg_0.a0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X84 s2p_deg_0.a1 s2p_pairs_0.u0_gp y s2p_deg_0.a1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X85 s2p_deg_0.b2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X86 s2p_deg_0.a0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X87 a_1060_50330# a_780_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X88 s2p_deg_0.a1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X89 s2p_deg_0.a5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X90 s2p_deg_0.b1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X91 s2p_deg_0.a5 a_3580_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X92 s2p_deg_0.b0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X93 x vcm s2p_deg_0.b2 s2p_deg_0.b2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X94 DVDD vbp s2p_deg_0.a4 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X95 s2p_deg_0.b4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X96 x outp s2p_deg_0.b3 s2p_deg_0.b3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X97 x vref s2p_deg_0.b0 s2p_deg_0.b0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X98 DVDD vbp s2p_deg_0.b5 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X99 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X100 x vref s2p_deg_0.b1 s2p_deg_0.b1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X101 pad s2p_rtie_0.ng DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X102 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X103 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X104 DVDD vbp s2p_deg_0.a5 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X105 DVDD vbp s2p_deg_0.b4 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X106 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X107 s2p_deg_0.a4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X108 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X109 s2p_deg_0.b1 a_6380_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X110 a_3300_50330# a_3020_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X111 s2p_deg_0.b5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X112 s2p_deg_0.a2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X113 s2p_deg_0.b2 a_5820_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X114 s2p_deg_0.a3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X115 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X116 DVDD vbp s2p_deg_0.b2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X117 DVDD vbp s2p_deg_0.a1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X118 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X119 DVSS s2p_rtie_0.ng VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X120 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X121 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X122 DVDD vbp s2p_deg_0.b0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X123 s2p_deg_0.a1 a_1340_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X124 a_3860_50330# a_3580_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X125 a_2180_50330# a_5820_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X126 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X127 DVDD vbp s2p_deg_0.b3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X128 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X129 s2p_deg_0.b2 vcm x s2p_deg_0.b2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X130 DVDD vbp s2p_deg_0.a0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X131 s2p_deg_0.b3 outp x s2p_deg_0.b3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X132 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X133 s2p_deg_0.b1 vref x s2p_deg_0.b1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X134 s2p_deg_0.b0 vref x s2p_deg_0.b0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X135 DVDD vbp s2p_deg_0.b1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X136 pad s2p_rtie_0.ng DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X137 s2p_deg_0.b5 a_4140_42942# DVSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
.ends

