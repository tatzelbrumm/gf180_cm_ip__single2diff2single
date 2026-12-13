* NGSPICE file created from gf180mcu_IOPadSingle2Diff.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadSingle2Diff vref outp yc vcm x y outn xc vbp DVDD pad VDD VSS
X0 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X1 a_3500_50330# a_4900_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X2 s2p_deg_0.a2 a_2100_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X3 a_4060_50330# a_4340_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X4 s2p_deg_0.a0 s2p_pairs_0.u0_gp y s2p_deg_0.a0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X5 pad s2p_rtie_0.ng VSS VSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
D0 s2p_pairs_0.u0_gp DVDD diode_pd2nw_06v0 pj=42u area=20p
X6 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0.26656n ps=1.02176m w=1u l=4u
X7 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X8 DVDD vbp s2p_deg_0.a3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X9 s2p_deg_0.b1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X10 DVDD vbp s2p_deg_0.a4 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
D1 VSS s2p_pairs_0.u0_gp diode_nd2ps_06v0 pj=42u area=20p
X11 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X12 s2p_deg_0.a3 a_2660_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X13 s2p_deg_0.b0 vref x s2p_deg_0.b0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X14 s2p_deg_0.b3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X15 s2p_deg_0.b2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X16 a_1260_50330# a_7140_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X17 DVDD vbp s2p_deg_0.b1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X18 s2p_deg_0.a0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X19 x outp s2p_deg_0.b3 s2p_deg_0.b3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X20 s2p_deg_0.a1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X21 DVDD vbp s2p_deg_0.b0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X22 s2p_deg_0.b5 vcm xc s2p_deg_0.b5 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X23 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X24 x vref s2p_deg_0.b1 s2p_deg_0.b1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X25 s2p_deg_0.b3 a_5460_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X26 s2p_deg_0.b0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X27 DVDD vbp s2p_deg_0.a5 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X28 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X29 s2p_deg_0.a2 outn y s2p_deg_0.a2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X30 VSS s2p_rtie_0.ng pad VSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X31 s2p_deg_0.b4 a_4900_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X32 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X33 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X34 s2p_deg_0.b5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X35 VSS s2p_rtie_0.ng pad VSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X36 s2p_deg_0.b4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X37 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X38 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X39 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X40 s2p_deg_0.b2 vcm x s2p_deg_0.b2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X41 DVDD vbp s2p_deg_0.b3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X42 s2p_deg_0.a2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X43 a_2940_50330# a_2660_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X44 yc outp s2p_deg_0.a4 s2p_deg_0.a4 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X45 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
D2 s2p_pairs_0.u0_gp DVDD diode_pd2nw_06v0 pj=42u area=20p
X46 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X47 DVDD vbp s2p_deg_0.a0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X48 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X49 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X50 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X51 DVDD vbp s2p_deg_0.a2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X52 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X53 DVDD vbp s2p_deg_0.a3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X54 pad s2p_rtie_0.ng VSS VSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X55 xc vcm s2p_deg_0.b4 s2p_deg_0.b4 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X56 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X57 s2p_deg_0.a4 a_3220_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X58 a_2940_50330# a_5460_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X59 s2p_deg_0.a3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X60 DVDD vbp s2p_deg_0.b2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X61 DVDD vbp s2p_deg_0.b5 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X62 s2p_deg_0.a4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X63 s2p_deg_0.a0 a_980_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X64 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X65 DVDD vbp s2p_deg_0.a1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X66 s2p_deg_0.a5 outn yc s2p_deg_0.a5 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X67 s2p_deg_0.b1 vref x s2p_deg_0.b1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X68 y s2p_pairs_0.u0_gp s2p_deg_0.a1 s2p_deg_0.a1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X69 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X70 a_1260_50330# a_980_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X71 s2p_deg_0.a5 a_3780_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X72 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X73 y vcm s2p_deg_0.a3 s2p_deg_0.a3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X74 DVDD vbp s2p_deg_0.a4 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X75 s2p_deg_0.b2 a_6020_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X76 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X77 s2p_deg_0.b1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X78 s2p_deg_0.b0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X79 DVDD vbp s2p_deg_0.a5 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X80 VSS s2p_rtie_0.ng pad VSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X81 s2p_deg_0.a5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X82 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X83 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X84 DVDD vbp s2p_deg_0.b4 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X85 a_4060_50330# a_3780_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X86 s2p_deg_0.b1 a_6580_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X87 a_3500_50330# a_3220_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X88 VSS s2p_rtie_0.ng pad VSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
D3 VSS s2p_pairs_0.u0_gp diode_nd2ps_06v0 pj=42u area=20p
X89 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X90 s2p_deg_0.a1 s2p_pairs_0.u0_gp y s2p_deg_0.a1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X91 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X92 s2p_deg_0.b3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X93 s2p_deg_0.b3 outp x s2p_deg_0.b3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X94 VSS s2p_rtie_0.ng VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X95 s2p_deg_0.a1 a_1540_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X96 DVDD vbp s2p_deg_0.b1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X97 s2p_deg_0.a0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X98 pad s2p_rtie_0.ng VSS VSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X99 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X100 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X101 DVDD vbp s2p_deg_0.b3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X102 s2p_deg_0.a2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X103 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X104 a_2380_50330# a_6020_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X105 s2p_deg_0.a3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X106 DVDD vbp s2p_deg_0.b2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X107 xc vcm s2p_deg_0.b5 s2p_deg_0.b5 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X108 x vcm s2p_deg_0.b2 s2p_deg_0.b2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X109 DVDD vbp s2p_deg_0.a0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X110 DVDD vbp s2p_deg_0.a1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X111 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X112 s2p_deg_0.b2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X113 s2p_deg_0.b4 vcm xc s2p_deg_0.b4 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X114 VSS VSS VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X115 s2p_deg_0.b5 a_4340_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X116 x vref s2p_deg_0.b0 s2p_deg_0.b0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X117 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X118 s2p_deg_0.b5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X119 a_1820_50330# a_6580_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X120 s2p_deg_0.a1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X121 DVDD vbp s2p_deg_0.b0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X122 s2p_deg_0.a4 outp yc s2p_deg_0.a4 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X123 s2p_deg_0.a3 vcm y s2p_deg_0.a3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X124 y s2p_pairs_0.u0_gp s2p_deg_0.a0 s2p_deg_0.a0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X125 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X126 a_2380_50330# a_2100_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X127 y outn s2p_deg_0.a2 s2p_deg_0.a2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X128 s2p_deg_0.a4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X129 DVDD vbp s2p_deg_0.b5 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X130 DVDD s2p_rtie_0.pg VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X131 s2p_deg_0.a5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X132 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X133 DVDD vbp s2p_deg_0.b4 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X134 a_1820_50330# a_1540_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X135 DVDD vbp s2p_deg_0.a2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X136 s2p_deg_0.b0 a_7140_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X137 yc outn s2p_deg_0.a5 s2p_deg_0.a5 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X138 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X139 s2p_deg_0.b4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X140 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X141 pad s2p_rtie_0.ng VSS VSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
.ends

