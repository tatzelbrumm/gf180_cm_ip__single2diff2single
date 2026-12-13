* NGSPICE file created from pad_ref_rb.ext - technology: gf180mcuD

.subckt pad_ref_rb en_b vcm iref vref vss ivcm vdd en
X0 ivcm a_2120_640# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X2 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=29.68p ps=0.15192m w=2.5u l=4u
X3 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X4 a_412_2600# a_2120_2320# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X6 vref en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X7 prs_tubs_0.BA_d ivcm prs_tail_0.bt prs_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X8 a_412_3720# a_2120_3440# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X9 vref prs_tmir_0.vbnc vdd vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X10 vdd prs_tmir_0.vbnc vref vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X11 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X12 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X13 a_412_4840# a_2120_4560# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 vss prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=29.376p ps=0.14832m w=1.2u l=6u
X15 a_412_5960# a_2120_5680# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 vss prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X17 vdd prs_tmir_0.vbp prs_tmir_0.vbnc vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X18 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X19 vref prs_tmir_0.vbnc vdd vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X20 vdd prs_tmir_0.vbp prs_tail_0.bt vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X21 a_412_1480# a_2120_1200# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X22 prs_tail_0.bt vcm vcm prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X23 a_412_7080# a_2120_6800# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X24 a_412_6520# a_2120_6800# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X26 prs_tmir_0.vbnc prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X27 prs_tail_0.bt prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X28 a_412_920# a_2120_1200# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X29 vdd prs_tmir_0.vbp prs_tmir_0.vbp vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X30 prs_tmir_0.vbnc prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X31 vref prs_tgp_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=6u
X32 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X33 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X34 prs_tmir_0.vbp prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X35 a_412_2040# a_2120_2320# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X36 prs_tgp_0.ni en iref vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X37 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X38 prs_tmir_0.vbp prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X39 a_412_3160# a_2120_3440# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X40 vdd prs_tmir_0.vbnc vref vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X41 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X42 vcm en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X43 a_412_4280# a_2120_4560# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 vcm vss cap_nmos_06v0_b c_width=12u c_length=12u
X45 prs_tmir_0.vbnc prs_tmir_0.vbnc vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X46 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X47 a_412_5400# a_2120_5680# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X48 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X49 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X50 vref prs_tmir_0.vbnc vdd vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X51 vdd prs_tmir_0.vbnc vref vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X52 vss prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X53 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X54 a_412_5400# a_2120_5120# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 vss prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X56 a_412_6520# a_2120_6240# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X57 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X58 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X59 prs_tmir_0.vbp prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X60 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X61 vdd prs_tmir_0.vbp prs_tmir_0.vbnc vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X62 vss a_2120_7360# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X63 vref prs_tmir_0.vbnc vdd vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X64 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X65 vdd prs_tmir_0.vbp prs_tail_0.bt vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X66 vref prs_tgp_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=6u
X67 a_412_2040# a_2120_1760# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X68 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X69 vcm vcm prs_tail_0.bt prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X70 a_412_3160# a_2120_2880# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X71 a_412_920# a_2120_640# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X72 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X73 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X74 a_412_4280# a_2120_4000# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X75 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X76 vdd prs_tmir_0.vbp prs_tmir_0.vbp vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X77 prs_tgp_0.ni en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X78 prs_tmir_0.vbp prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X79 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X80 a_412_3720# a_2120_4000# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X81 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X82 a_412_4840# a_2120_5120# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X83 a_412_5960# a_2120_6240# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X84 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X85 prs_tail_0.bt ivcm prs_tubs_0.BA_d prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X86 a_412_1480# a_2120_1760# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X87 prs_tail_0.bt prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X88 a_412_7080# a_2120_7360# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X89 a_412_2600# a_2120_2880# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X90 vdd prs_tmir_0.vbnc vref vss nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X91 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X92 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X93 prs_tgp_0.ni en_b iref vdd pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
.ends

