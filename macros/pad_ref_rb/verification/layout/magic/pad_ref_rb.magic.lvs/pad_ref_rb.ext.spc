* NGSPICE file created from pad_ref_rb.ext - technology: gf180mcuD

.subckt pad_ref_rb vss en_b vdd vcm vref en iref ivcm
X0 a_14072_13394# a_13792_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 vref_s2d_rb_0.ni vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X2 a_16312_13394# a_16592_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X3 a_13512_13394# a_13232_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X4 vref_s2d_rb_0.vbnc vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X5 vcm_rb_0.pmos_vcm_tail_0.bt vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X6 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=29.68p ps=0.15192m w=1u l=4u
X7 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X8 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X9 vss vref_s2d_rb_0.ni vref vss nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X10 vdd vcm_rb_0.vbp vcm_rb_0.pmos_vcm_tail_0.bt vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X11 vcm_rb_0.vbp vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X12 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X13 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 vcm_rb_0.pmos_vcm_tail_0.bt ivcm vcm_rb_0.nmirror_bd_slot_0.bd vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X15 a_16312_13394# a_16032_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 a_18552_13394# a_18832_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X17 vref vref_s2d_rb_0.vbnc vdd vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X18 vss vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=94.41599p ps=0.40784m w=1u l=6u
X19 a_14072_13394# a_14352_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X20 vdd vcm_rb_0.vbp vref_s2d_rb_0.vbnc vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X21 a_16872_13394# a_16592_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X22 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X23 vcm_rb_0.pmos_vcm_tail_0.bt vcm vcm vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X24 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X25 vss a_18832_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X26 vcm_rb_0.vbp vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X27 vss vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X28 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X29 a_12392_13394# a_12112_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X30 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X31 vref_s2d_rb_0.ni en_b iref vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X32 vdd vcm_rb_0.vbp vcm_rb_0.vbp vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X33 a_16872_13394# a_17152_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X34 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 vref vref_s2d_rb_0.vbnc vdd vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X36 vref_s2d_rb_0.ni vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X37 vref vref_s2d_rb_0.vbnc vdd vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X38 vss vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X39 a_15192_13394# a_14912_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X40 ivcm a_12112_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X41 vss vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X42 a_14632_13394# a_14352_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X43 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X44 vcm vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X45 vcm_rb_0.vbp vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X46 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X47 vcm_rb_0.pmos_vcm_tail_0.bt vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X48 vref_s2d_rb_0.ni vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X49 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X50 a_12392_13394# a_12672_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X51 vcm_rb_0.nmirror_bd_slot_0.bd ivcm vcm_rb_0.pmos_vcm_tail_0.bt vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X52 vcm_rb_0.nmirror_bd_slot_0.bd vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X53 iref en vref_s2d_rb_0.ni vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X54 vcm en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X55 a_17432_13394# a_17152_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X56 vref_s2d_rb_0.vbnc vref_s2d_rb_0.vbnc vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=15u
X57 vcm vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X58 vref vss cap_nmos_06v0_b c_width=36u c_length=36u
X59 vref_s2d_rb_0.vbnc vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X60 a_15192_13394# a_15472_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X61 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X62 a_17992_13394# a_17712_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X63 vcm_rb_0.nmirror_bd_slot_0.bd vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X64 a_14632_13394# a_14912_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X65 vcm vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X66 vdd vcm_rb_0.vbp vref_s2d_rb_0.vbnc vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X67 vdd vcm_rb_0.vbp vcm_rb_0.pmos_vcm_tail_0.bt vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X68 vcm_rb_0.nmirror_bd_slot_0.bd vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X69 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X70 vcm_rb_0.nmirror_bd_slot_0.bd vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X71 vcm_rb_0.vbp vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X72 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X73 a_12952_13394# a_12672_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X74 vref_s2d_rb_0.ni vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X75 a_17992_13394# a_18272_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X76 a_17432_13394# a_17712_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X77 vcm vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X78 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X79 vcm vss cap_nmos_06v0_b c_width=24u c_length=24u
X80 vss vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X81 a_12952_13394# a_13232_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X82 a_15752_13394# a_15472_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X83 vref en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X84 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X85 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X86 vdd vcm_rb_0.vbp vcm_rb_0.vbp vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X87 vref_s2d_rb_0.ni vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X88 vref_s2d_rb_0.ni en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X89 a_13512_13394# a_13792_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X90 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X91 a_15752_13394# a_16032_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X92 a_18552_13394# a_18272_11686# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X93 vref vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X94 vref vref_s2d_rb_0.vbnc vdd vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X95 vcm vss cap_nmos_06v0_b c_width=12u c_length=12u
X96 vcm vcm vcm_rb_0.pmos_vcm_tail_0.bt vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X97 vss vref_s2d_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
.ends

