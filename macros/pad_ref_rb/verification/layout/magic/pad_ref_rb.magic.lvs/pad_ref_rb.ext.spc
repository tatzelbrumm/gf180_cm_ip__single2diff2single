* NGSPICE file created from pad_ref_rb.ext - technology: gf180mcuD

.subckt pad_ref_rb vss vcm vref en_b iref ivcm vdd en
X0 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=29.68p ps=0.15192m w=1u l=4u
X1 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X2 vdd prs_tmir_0.vbp prs_tmir_0.vbnc vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X3 prs_tail_0.bt ivcm prs_tubs_0.BA_d prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X4 a_9240_2120# a_9520_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X6 vdd prs_tmir_0.vbp prs_tmir_0.vbp vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X7 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X8 a_8680_2120# a_8960_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X9 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X10 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X11 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X12 ivcm a_8400_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X13 prs_tmir_0.vbp prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X14 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X15 vdd prs_tmir_0.vbp prs_tail_0.bt vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X16 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X17 prs_tgp_0.ni en_b iref vdd pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X18 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X19 vref en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X20 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X21 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X22 prs_tmir_0.vbnc prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X23 a_14280_2120# a_14000_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X24 prs_tubs_0.BA_d ivcm prs_tail_0.bt prs_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X25 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X26 a_13160_2120# a_12880_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X27 vref prs_tgp_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=6u
X28 vss prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=91.77599p ps=0.39248m w=1u l=6u
X29 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X30 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X31 a_11480_2120# a_11200_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X32 a_12040_2120# a_11760_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X33 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X34 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X35 vref vss cap_nmos_06v0_b c_width=36u c_length=36u
X36 prs_tgp_0.ni en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X37 vref prs_tgp_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=6u
X38 vdd prs_tmir_0.vbnc vref vss nfet_06v0 ad=19.2p pd=80.95999u as=19.2p ps=80.95999u w=40u l=2u
X39 prs_tail_0.bt vcm vcm prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X40 a_10360_2120# a_10080_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X41 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X42 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X43 vss a_15120_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 a_14840_2120# a_14560_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X45 a_8680_2120# a_8400_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X46 a_9240_2120# a_8960_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X47 a_13720_2120# a_13440_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X48 vcm vss cap_nmos_06v0_b c_width=12u c_length=12u
X49 prs_tgp_0.ni en iref vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X50 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X51 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X52 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X53 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X54 vcm vss cap_nmos_06v0_b c_width=24u c_length=24u
X55 vcm en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X56 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X57 vss prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X58 vdd prs_tmir_0.vbp prs_tmir_0.vbp vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X59 a_12600_2120# a_12320_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X60 prs_tmir_0.vbp prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X61 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X62 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X63 vcm vcm prs_tail_0.bt prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X64 a_10920_2120# a_10640_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X65 vss prs_tmir_0.vbnc prs_tmir_0.vbnc vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X66 prs_tgp_0.ni prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X67 vdd prs_tmir_0.vbp prs_tmir_0.vbnc vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X68 prs_tmir_0.vbnc prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X69 a_9800_2120# a_9520_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X70 vdd prs_tmir_0.vbp prs_tail_0.bt vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X71 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X72 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 prs_tail_0.bt prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X74 a_9800_2120# a_10080_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X75 a_14840_2120# a_15120_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X76 vcm prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X77 vss prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X78 prs_tmir_0.vbp prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X79 prs_tail_0.bt prs_tmir_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X80 a_14280_2120# a_14560_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X81 a_13720_2120# a_14000_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X82 prs_tubs_0.BA_d prs_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X83 prs_tmir_0.vbp prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X84 a_12600_2120# a_12880_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X85 a_13160_2120# a_13440_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X86 vss prs_tgp_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X87 a_12040_2120# a_12320_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X88 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X89 a_11480_2120# a_11760_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X90 vdd prs_tmir_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X91 a_10920_2120# a_11200_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X92 a_10360_2120# a_10640_412# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
.ends

