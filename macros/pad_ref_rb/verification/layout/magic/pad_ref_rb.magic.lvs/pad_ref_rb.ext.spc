* NGSPICE file created from pad_ref_rb.ext - technology: gf180mcuD

.subckt pad_ref_rb vss en_b vdd vcm vref en iref ivcm
X0 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 a_11948_7944# a_12228_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X2 a_14748_7944# a_14468_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X3 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X4 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=29.68p ps=0.15192m w=2.5u l=4u
X5 vdd vcm_rb_0.vbp vcm_rb_0.vbp vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X6 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X7 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X8 vcm_rb_0.pmos_rb_tubs_0.bt vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X9 a_11388_7944# a_11108_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 vref vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X11 a_13068_7944# a_13348_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X12 a_15308_7944# a_15028_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X13 a_15868_7944# a_15588_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 vref_s2d_rb_0.vbnc vref_s2d_rb_0.vbnc vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=15u
X15 iref en vref_s2d_rb_0.ni vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X16 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X17 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vcm_rb_0.pmos_rb_tubs_0.BA_d vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X18 a_9148_7944# ivcm vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X19 vdd vcm_rb_0.vbp vref_s2d_rb_0.vbnc vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X20 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vcm_rb_0.pmos_rb_tubs_0.BA_d vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X21 a_14188_7944# a_14468_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X22 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X23 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vcm_rb_0.pmos_rb_tubs_0.BA_d vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X24 vcm vss cap_nmos_06v0_b c_width=24u c_length=24u
X25 vss vref_s2d_rb_0.ni vref_s2d_rb_0.ni vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X26 vref vss cap_nmos_06v0_b c_width=36u c_length=36u
X27 a_13068_7944# a_12788_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X28 a_14748_7944# a_15028_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X29 a_15308_7944# a_15588_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X30 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X31 vdd vcm_rb_0.vbp vcm_rb_0.pmos_rb_tubs_0.bt vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X32 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vcm vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X33 a_14188_7944# a_13908_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X34 vref en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X35 a_15868_7944# vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X36 vss vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=93.45599p ps=0.40384m w=1.2u l=6u
X37 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X38 vdd vref_s2d_rb_0.vbnc vref vss nfet_06v0 ad=19.2p pd=80.95999u as=19.2p ps=80.95999u w=40u l=2u
X39 vss vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X40 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X41 vss vref_s2d_rb_0.ni vref_s2d_rb_0.ni vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X42 vref_s2d_rb_0.ni en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X43 vcm_rb_0.vbp vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X44 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X45 vss vref_s2d_rb_0.ni vcm_rb_0.vbp vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X46 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X47 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X48 vref_s2d_rb_0.vbnc vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X49 vss vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X50 vdd vcm_rb_0.vbp vref_s2d_rb_0.vbnc vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X51 vcm en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X52 vss vref_s2d_rb_0.ni vref vss nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X53 vdd vcm_rb_0.vbp vcm_rb_0.vbp vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X54 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X55 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X56 vcm_rb_0.pmos_rb_tubs_0.bt vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X57 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vcm vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X58 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X59 vref_s2d_rb_0.ni en_b iref vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X60 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X61 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X62 vdd vcm_rb_0.vbp vcm_rb_0.pmos_rb_tubs_0.bt vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X63 vcm_rb_0.pmos_rb_tubs_0.bt ivcm vcm_rb_0.pmos_rb_tubs_0.BA_d vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X64 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vcm_rb_0.pmos_rb_tubs_0.BA_d vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X65 a_10828_7944# a_10548_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X66 vcm_rb_0.pmos_rb_tubs_0.bt vcm vcm vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X67 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vcm vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X68 a_11948_7944# a_11668_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X69 a_13628_7944# a_13908_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X70 vss vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X71 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X72 a_9708_7944# a_9428_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 a_10268_7944# a_10548_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X74 a_12508_7944# a_12228_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X75 vss vref_s2d_rb_0.ni vref_s2d_rb_0.ni vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X76 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X77 vss vref_s2d_rb_0.ni vref_s2d_rb_0.ni vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X78 vcm vcm vcm_rb_0.pmos_rb_tubs_0.bt vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X79 vcm vss cap_nmos_06v0_b c_width=12u c_length=12u
X80 a_10828_7944# a_11108_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X81 a_11388_7944# a_11668_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X82 vss vref_s2d_rb_0.ni vcm_rb_0.vbp vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X83 vref_s2d_rb_0.vbnc vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X84 a_9708_7944# a_9988_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X85 a_13628_7944# a_13348_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X86 vss vref_s2d_rb_0.ni vref_s2d_rb_0.ni vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X87 vcm_rb_0.vbp vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X88 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X89 vss vcm_rb_0.pmos_rb_tubs_0.BA_d vcm vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X90 a_9148_7944# a_9428_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X91 a_10268_7944# a_9988_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X92 a_12508_7944# a_12788_6236# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X93 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X94 vcm_rb_0.pmos_rb_tubs_0.BA_d ivcm vcm_rb_0.pmos_rb_tubs_0.bt vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
.ends

