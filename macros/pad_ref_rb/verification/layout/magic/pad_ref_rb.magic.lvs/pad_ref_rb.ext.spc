* NGSPICE file created from pad_ref_rb.ext - technology: gf180mcuD

.subckt pad_ref_rb vss en_b vdd vcm vref en iref ivcm
X0 vcm_rb_0.vbp bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X1 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=29.68p ps=0.15192m w=1u l=4u
X2 bias_tree_rb_0.vbnc vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X3 vref bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X4 vcm_rb_0.pmos_rb_tubs_0.BA_d vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X5 bias_tree_rb_0.ni en_b iref vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X6 a_21704_4700# a_21424_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X7 vss bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=93.45599p ps=0.40384m w=1.2u l=6u
X8 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X9 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X10 vcm_rb_0.pmos_rb_tubs_0.bt vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X11 vcm vcm vcm_rb_0.pmos_rb_tubs_0.bt vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X12 vcm vss cap_nmos_06v0_b c_width=12u c_length=12u
X13 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 a_20584_4700# a_20864_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X15 a_20024_4700# a_20304_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 a_22824_4700# a_22544_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X17 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X18 a_19464_4700# a_19744_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X19 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X20 bias_tree_rb_0.ni bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X21 bias_tree_rb_0.ni bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X22 vcm_rb_0.pmos_rb_tubs_0.BA_d ivcm vcm_rb_0.pmos_rb_tubs_0.bt vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X23 vss bias_tree_rb_0.ni vref vss nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X24 a_21144_4700# a_21424_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 a_21704_4700# a_21984_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X26 a_23944_4700# a_23664_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X27 bias_tree_rb_0.ni bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X28 vcm_rb_0.vbp vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X29 a_25624_4700# a_25904_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X30 vdd vcm_rb_0.vbp vcm_rb_0.pmos_rb_tubs_0.bt vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X31 a_20024_4700# a_19744_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X32 a_20584_4700# a_20304_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X33 a_22264_4700# a_22544_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X34 bias_tree_rb_0.ni bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X35 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X36 a_19464_4700# a_19184_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X37 a_24504_4700# a_24224_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X38 a_21144_4700# a_20864_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X39 a_23384_4700# a_23664_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X40 vdd vcm_rb_0.vbp vcm_rb_0.vbp vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X41 a_22824_4700# a_23104_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X42 a_25624_4700# a_25344_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X43 vcm vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X44 vss bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X45 vcm_rb_0.pmos_rb_tubs_0.bt vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X46 vdd vcm_rb_0.vbp bias_tree_rb_0.vbnc vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X47 a_22264_4700# a_21984_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X48 a_24504_4700# a_24784_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X49 iref en bias_tree_rb_0.ni vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X50 ivcm a_19184_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X51 a_23944_4700# a_24224_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X53 bias_tree_rb_0.vbnc bias_tree_rb_0.vbnc vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=15u
X54 a_23384_4700# a_23104_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X56 vcm_rb_0.vbp vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X57 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X58 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X59 a_25064_4700# a_25344_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X60 vcm vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X61 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X62 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X63 vss bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X64 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X65 a_25064_4700# a_24784_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X66 vcm_rb_0.pmos_rb_tubs_0.BA_d vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X67 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X68 vref vss cap_nmos_06v0_b c_width=36u c_length=36u
X69 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X70 vss a_25904_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X71 vcm_rb_0.pmos_rb_tubs_0.BA_d vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X72 vcm_rb_0.pmos_rb_tubs_0.bt vcm vcm vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X73 bias_tree_rb_0.ni en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X74 vcm_rb_0.vbp bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X75 vss bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X76 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X77 vdd vcm_rb_0.vbp vcm_rb_0.pmos_rb_tubs_0.bt vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X78 bias_tree_rb_0.vbnc vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X79 vcm en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X80 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X81 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X82 vcm vss cap_nmos_06v0_b c_width=24u c_length=24u
X83 vcm_rb_0.pmos_rb_tubs_0.BA_d vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X84 vdd vcm_rb_0.vbp vcm_rb_0.vbp vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X85 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X86 vcm_rb_0.pmos_rb_tubs_0.bt ivcm vcm_rb_0.pmos_rb_tubs_0.BA_d vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X87 vcm vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X88 bias_tree_rb_0.ni bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X89 vdd vcm_rb_0.vbp bias_tree_rb_0.vbnc vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X90 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X91 vref en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X92 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X93 vdd bias_tree_rb_0.vbnc vref vss nfet_06v0 ad=19.2p pd=80.95999u as=19.2p ps=80.95999u w=40u l=2u
X94 vcm vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
.ends

