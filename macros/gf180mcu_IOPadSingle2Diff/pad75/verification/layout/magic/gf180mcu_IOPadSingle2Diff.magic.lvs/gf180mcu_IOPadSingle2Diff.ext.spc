* NGSPICE file created from gf180mcu_IOPadSingle2Diff.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadSingle2Diff outp vref yc vcm x y outn xc vbp DVDD pad VDD VSS
X0 a_1620_50330# a_6380_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X1 s2p_deg_0.a0 s2p_pairs_0.u0_gp y s2p_deg_0.a0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X2 pad s2p_rtie_0.ng VSS VSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
D0 s2p_pairs_0.u0_gp DVDD diode_pd2nw_06v0 pj=42u area=20p
X3 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0.26656n ps=1.02176m w=1u l=4u
X4 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X5 DVDD vbp s2p_deg_0.a3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X6 a_2180_50330# a_1900_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X7 s2p_deg_0.b1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X8 DVDD s2p_rtie_0.pg VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X9 DVDD vbp s2p_deg_0.a4 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
D1 VSS s2p_pairs_0.u0_gp diode_nd2ps_06v0 pj=42u area=20p
X10 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X11 a_1620_50330# a_1340_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X12 s2p_deg_0.b0 vref x s2p_deg_0.b0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X13 s2p_deg_0.b3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X14 s2p_deg_0.b2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X15 DVDD vbp s2p_deg_0.b1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X16 s2p_deg_0.a0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X17 x outp s2p_deg_0.b3 s2p_deg_0.b3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X18 s2p_deg_0.a1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X19 DVDD vbp s2p_deg_0.b0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X20 s2p_deg_0.b5 vcm xc s2p_deg_0.b5 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X21 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X22 x vref s2p_deg_0.b1 s2p_deg_0.b1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X23 a_3860_50330# a_4140_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X24 s2p_deg_0.b0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X25 DVDD vbp s2p_deg_0.a5 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X26 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X27 s2p_deg_0.b0 a_6940_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X28 s2p_deg_0.a2 outn y s2p_deg_0.a2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X29 VSS s2p_rtie_0.ng pad VSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X30 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X31 s2p_deg_0.b5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X32 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X33 VSS s2p_rtie_0.ng pad VSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X34 s2p_deg_0.b4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X35 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X36 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X37 s2p_deg_0.a3 a_2460_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X38 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X39 a_3300_50330# a_4700_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X40 s2p_deg_0.b2 vcm x s2p_deg_0.b2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X41 DVDD vbp s2p_deg_0.b3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X42 s2p_deg_0.a2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X43 s2p_deg_0.a2 a_1900_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X44 yc outp s2p_deg_0.a4 s2p_deg_0.a4 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X45 a_1060_50330# a_6940_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X46 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
D2 s2p_pairs_0.u0_gp DVDD diode_pd2nw_06v0 pj=42u area=20p
X47 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X48 DVDD vbp s2p_deg_0.a0 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X49 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X50 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X51 DVDD vbp s2p_deg_0.a2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X52 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X53 DVDD vbp s2p_deg_0.a3 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X54 pad s2p_rtie_0.ng VSS VSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X55 xc vcm s2p_deg_0.b4 s2p_deg_0.b4 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X56 s2p_deg_0.b3 a_5260_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X57 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X58 s2p_deg_0.b4 a_4700_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X59 s2p_deg_0.a3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X60 DVDD vbp s2p_deg_0.b2 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X61 DVDD vbp s2p_deg_0.b5 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X62 s2p_deg_0.a4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X63 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X64 DVDD vbp s2p_deg_0.a1 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X65 s2p_deg_0.a5 outn yc s2p_deg_0.a5 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X66 s2p_deg_0.b1 vref x s2p_deg_0.b1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X67 y s2p_pairs_0.u0_gp s2p_deg_0.a1 s2p_deg_0.a1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X68 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X69 a_2740_50330# a_2460_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X70 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X71 y vcm s2p_deg_0.a3 s2p_deg_0.a3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X72 DVDD vbp s2p_deg_0.a4 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X73 s2p_pairs_0.u0_gp pad DVDD ppolyf_u r_width=2.5u r_length=2.8u
X74 s2p_deg_0.b1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X75 s2p_deg_0.b0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X76 DVDD vbp s2p_deg_0.a5 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X77 VSS s2p_rtie_0.ng pad VSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
X78 s2p_deg_0.a5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X79 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X80 DVDD vbp s2p_deg_0.b4 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X81 s2p_deg_0.a4 a_3020_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X82 a_2740_50330# a_5260_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X83 VSS s2p_rtie_0.ng pad VSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.64p pd=76.56u as=0.14364n ps=83.56u w=38u l=1.15u
D3 VSS s2p_pairs_0.u0_gp diode_nd2ps_06v0 pj=42u area=20p
X84 s2p_deg_0.a0 a_780_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X85 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X86 s2p_deg_0.a1 s2p_pairs_0.u0_gp y s2p_deg_0.a1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X87 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X88 a_1060_50330# a_780_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X89 s2p_deg_0.b3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X90 s2p_deg_0.a5 a_3580_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X91 s2p_deg_0.b3 outp x s2p_deg_0.b3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X92 DVDD vbp s2p_deg_0.b1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X93 s2p_deg_0.a0 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X94 pad s2p_rtie_0.ng VSS VSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X95 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X96 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X97 DVDD vbp s2p_deg_0.b3 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X98 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X99 s2p_deg_0.a2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X100 s2p_deg_0.a3 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X101 DVDD vbp s2p_deg_0.b2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X102 xc vcm s2p_deg_0.b5 s2p_deg_0.b5 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X103 x vcm s2p_deg_0.b2 s2p_deg_0.b2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X104 DVDD vbp s2p_deg_0.a0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X105 DVDD vbp s2p_deg_0.a1 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X106 pad s2p_rtie_0.pg DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1112n pd=85.56u as=11.2p ps=80.56u w=40u l=0.7u
X107 s2p_deg_0.b1 a_6380_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X108 a_3300_50330# a_3020_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X109 s2p_deg_0.b2 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X110 s2p_deg_0.b4 vcm xc s2p_deg_0.b4 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X111 s2p_deg_0.b2 a_5820_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X112 x vref s2p_deg_0.b0 s2p_deg_0.b0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X113 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X114 s2p_deg_0.b5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X115 s2p_deg_0.a1 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X116 DVDD vbp s2p_deg_0.b0 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X117 s2p_deg_0.a4 outp yc s2p_deg_0.a4 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X118 s2p_deg_0.a3 vcm y s2p_deg_0.a3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X119 y s2p_pairs_0.u0_gp s2p_deg_0.a0 s2p_deg_0.a0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X120 VSS s2p_rtie_0.ng VSS ppolyf_u_1k_6p0 r_width=1u r_length=5u
X121 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X122 s2p_deg_0.a1 a_1340_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X123 y outn s2p_deg_0.a2 s2p_deg_0.a2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X124 s2p_deg_0.a4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X125 a_3860_50330# a_3580_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X126 s2p_deg_0.a5 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X127 DVDD vbp s2p_deg_0.b5 DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X128 DVDD vbp DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X129 DVDD vbp s2p_deg_0.b4 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X130 a_2180_50330# a_5820_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X131 DVDD vbp s2p_deg_0.a2 DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X132 yc outn s2p_deg_0.a5 s2p_deg_0.a5 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X133 DVDD s2p_rtie_0.pg pad DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=11.2p pd=80.56u as=0.1112n ps=85.56u w=40u l=0.7u
X134 s2p_deg_0.b4 vbp DVDD DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X135 DVDD vbp DVDD DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X136 pad s2p_rtie_0.ng VSS VSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.14364n pd=83.56u as=10.64p ps=76.56u w=38u l=1.15u
X137 s2p_deg_0.b5 a_4140_42942# VSS ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
.ends

