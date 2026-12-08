* NGSPICE file created from pad_ref_rb.ext - technology: gf180mcuD

.subckt pad_ref_rb vss en_b vdd vcm vref en iref ivcm
X0 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=29.68p ps=0.15192m w=1u l=4u
X1 vref bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X2 vcm_rb_0.pmos_vcm_tail_0.bt vcm vcm vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X3 vcm_rb_0.vbp vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X4 vdd vcm_rb_0.vbp vcm_rb_0.pmos_vcm_tail_0.bt vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X5 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X6 vss bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=94.41599p ps=0.40784m w=1.2u l=6u
X7 vdd vcm_rb_0.vbp bias_tree_rb_0.vbnc vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X8 bias_tree_rb_0.ni en iref vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X9 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X10 vss bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X11 vcm_rb_0.nmirror_bd_slot_0.bd vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X12 vcm_rb_0.vbp bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X13 bias_tree_rb_0.vbnc vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X14 vdd bias_tree_rb_0.vbnc vref vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X15 vcm_rb_0.pmos_vcm_tail_0.bt vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X16 vss bias_tree_rb_0.ni vref vss nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X17 bias_tree_rb_0.ni bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X18 vss bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X19 vcm vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X20 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X21 a_21432_4700# a_21712_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X22 vcm_rb_0.pmos_vcm_tail_0.bt ivcm vcm_rb_0.nmirror_bd_slot_0.bd vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X23 vss vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X24 a_20872_4700# a_20592_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 a_22552_4700# a_22832_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X26 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X27 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X28 bias_tree_rb_0.ni bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X29 vdd bias_tree_rb_0.vbnc vref vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X30 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X31 a_21992_4700# a_21712_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X32 a_21432_4700# a_21152_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X33 vdd bias_tree_rb_0.vbnc vref vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X34 a_23672_4700# a_23952_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 iref en_b bias_tree_rb_0.ni vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X36 vcm vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X37 a_25912_4700# a_25632_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X38 vcm_rb_0.vbp bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X39 vcm vss cap_nmos_06v0_b c_width=24u c_length=24u
X40 ivcm a_20592_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X41 vcm_rb_0.nmirror_bd_slot_0.bd ivcm vcm_rb_0.pmos_vcm_tail_0.bt vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X42 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X43 a_22552_4700# a_22272_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 vdd vcm_rb_0.vbp vcm_rb_0.vbp vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X45 vcm_rb_0.nmirror_bd_slot_0.bd vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X46 vcm en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X47 a_24232_4700# a_24512_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X48 vss en_b bias_tree_rb_0.ni vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X49 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X50 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X51 a_20872_4700# a_21152_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 a_23672_4700# a_23392_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X53 vcm vcm vcm_rb_0.pmos_vcm_tail_0.bt vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X54 a_25352_4700# a_25632_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 a_23112_4700# a_22832_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X56 vdd vcm_rb_0.vbp vcm_rb_0.pmos_vcm_tail_0.bt vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X57 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X58 vdd vcm_rb_0.vbp bias_tree_rb_0.vbnc vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X59 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X60 a_24792_4700# a_24512_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X61 a_21992_4700# a_22272_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X62 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X63 a_26472_4700# a_26752_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X64 a_24232_4700# a_23952_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X65 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X66 vcm vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X67 vcm vss cap_nmos_06v0_b c_width=12u c_length=12u
X68 a_23112_4700# a_23392_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X69 a_25352_4700# a_25072_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X70 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X71 vss vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X72 a_27032_4700# a_27312_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 bias_tree_rb_0.ni bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X74 a_26472_4700# a_26192_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X75 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X76 vcm_rb_0.nmirror_bd_slot_0.bd vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X77 vss bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X78 vss a_27312_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X79 a_24792_4700# a_25072_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X80 a_27032_4700# a_26752_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X81 vcm_rb_0.vbp vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X82 vcm_rb_0.nmirror_bd_slot_0.bd vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X83 a_25912_4700# a_26192_2992# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X84 vcm vcm_rb_0.nmirror_bd_slot_0.bd vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X85 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X86 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X87 bias_tree_rb_0.ni bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X88 vref en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X89 vref vss cap_nmos_06v0_b c_width=36u c_length=36u
X90 vcm_rb_0.pmos_vcm_tail_0.bt vcm_rb_0.vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X91 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X92 vss bias_tree_rb_0.vbnc bias_tree_rb_0.vbnc vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=15u
X93 bias_tree_rb_0.vbnc vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X94 vdd bias_tree_rb_0.vbnc vref vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X95 vdd vcm_rb_0.vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X96 vdd vcm_rb_0.vbp vcm_rb_0.vbp vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X97 bias_tree_rb_0.ni bias_tree_rb_0.ni vss vss nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
.ends

