* NGSPICE file created from pad_ref_rb.ext - technology: gf180mcuD

.subckt pad_ref_rb iref vss vcm vref en_b ivcm vdd en
X0 a_412_1300# a_2120_1020# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=29.68p ps=0.15192m w=2.5u l=4u
X2 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X3 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X4 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 a_412_2420# a_2120_2140# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X6 vref en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X7 prs_tubs_0.BA_d ivcm prs_tail_0.bt prs_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X8 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X9 vss a_2120_7740# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 vref prs_tmir_0.vbnc vdd vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X11 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X12 vdd prs_tmir_0.vbnc vref vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X13 a_412_3540# a_2120_3260# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X15 a_412_4660# a_2120_4380# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 vss prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=29.376p ps=0.14832m w=1.2u l=6u
X17 vss prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X18 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X19 a_412_5780# a_2120_5500# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X20 vdd prs_tmir_0.vbp prs_tmir_0.vbnc vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X21 vdd prs_tmir_0.vbp prs_tail_0.bt vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X22 vref prs_tmir_0.vbnc vdd vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X23 a_412_5220# a_2120_5500# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X24 prs_tail_0.bt vcm vcm prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X25 prs_tmir_0.vbnc prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X26 prs_tail_0.bt prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X27 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X28 a_412_6340# a_2120_6620# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X29 prs_tmir_0.vbnc prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X30 vdd prs_tmir_0.vbp prs_tmir_0.vbp vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X31 ivcm a_2120_1020# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X32 a_412_7460# a_2120_7740# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X33 prs_tmir_0.vbp prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X34 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X35 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X36 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X37 a_412_1860# a_2120_2140# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X38 prs_tmir_0.vbp prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X39 prs_tgp_0.ni en iref vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X40 vdd prs_tmir_0.vbnc vref vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X41 vcm en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X42 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X43 a_412_2980# a_2120_3260# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 vref prs_tgp_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=6u
X45 vcm vss cap_nmos_06v0_b c_width=12u c_length=12u
X46 a_412_4100# a_2120_4380# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X47 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X48 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X49 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X50 a_412_4100# a_2120_3820# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X51 vref prs_tmir_0.vbnc vdd vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X52 vss prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X53 vdd prs_tmir_0.vbnc vref vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X54 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X55 a_412_5220# a_2120_4940# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X56 vss prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X57 a_412_6340# a_2120_6060# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X58 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X59 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X60 a_412_1860# a_2120_1580# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X61 vdd prs_tmir_0.vbp prs_tmir_0.vbnc vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X62 prs_tmir_0.vbp prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X63 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X64 vref prs_tgp_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=6u
X65 vdd prs_tmir_0.vbp prs_tail_0.bt vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X66 vref prs_tmir_0.vbnc vdd vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X67 a_412_7460# a_2120_7180# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X68 prs_tmir_0.vbnc prs_tmir_0.vbnc vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=6u
X69 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X70 a_412_2980# a_2120_2700# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X71 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X72 vcm vcm prs_tail_0.bt prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X73 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X74 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X75 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X76 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X77 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X78 a_412_2420# a_2120_2700# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X79 prs_tgp_0.ni en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X80 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X81 vdd prs_tmir_0.vbp prs_tmir_0.vbp vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X82 a_412_3540# a_2120_3820# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X83 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X84 prs_tmir_0.vbp prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X85 a_412_4660# a_2120_4940# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X86 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X87 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X88 prs_tail_0.bt ivcm prs_tubs_0.BA_d prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X89 a_412_5780# a_2120_6060# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X90 prs_tail_0.bt prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X91 a_412_1300# a_2120_1580# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X92 vdd prs_tmir_0.vbnc vref vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X93 a_412_6900# a_2120_7180# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X94 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X95 prs_tgp_0.ni en_b iref vdd pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X96 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X97 a_412_6900# a_2120_6620# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
.ends

