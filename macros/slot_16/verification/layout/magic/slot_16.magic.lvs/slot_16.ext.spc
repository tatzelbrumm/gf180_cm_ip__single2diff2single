* NGSPICE file created from slot_16.ext - technology: gf180mcuD

.subckt slot_16 s16_an_0_outp s16_an_0_outn s16_an_0_vcm s16_an_0_vref analog_bus3
+ analog_bus2 analog_bus1 analog_bus0 vbias ibias0 ibias1 dig_out[0] dig_out[1] dig_out[2]
+ dig_out[3] dig_out[4] dig_out[5] dig_out[6] dig_out[7] dig_out[8] dig_out[9] dig_out[10]
+ dig_out[11] dig_in[0] dig_in[1] dig_in[2] dig_in[3] dig_in[4] dig_in[5] dig_in[6]
+ dig_in[7] dig_in[8] dig_in[9] dig_in[10] dig_in[11] dig_in[12] dig_in[13] dig_in[14]
+ dig_in[15] dig_in[16] dig_in[17] dig_in[18] dig_in[19] dig_in[20] dig_in[21] dig_in[22]
+ dig_in[23] reset enable clk vdd_3v3 vss_5v0 vdd_5v0
X0 s16_an_0_outn s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.bus1 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X1 vdd_5v0 a_20863_11406# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X2 vss_5v0 a_17083_11406# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X3 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.28818n ps=1.49084m w=1u l=4u
X4 a_17083_11406# a_17083_10974# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X5 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X6 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X7 vdd_5v0 a_25569_12598# a_24643_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X8 pad_ref_rb_0.bias_tree_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X9 a_27592_72460# a_27872_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X11 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X12 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X13 s16_ctrl_0.bs5_b a_4903_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X14 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X15 s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.lx vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X16 a_6581_14208# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X17 vss_5v0 dig_in[5] a_5237_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X18 a_18009_12598# a_17083_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X19 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_4228_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X20 s16_an_0_vref s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X21 oa_core_pd_0.pmos_oa_core_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X22 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_8261_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X23 a_65140_14850# a_65420_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X24 a_54220_14850# bg_core_pd_0.vpc vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X26 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X27 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X28 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y a_7252_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X29 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X30 s16_an_0_vcm analog_bus2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X31 s16_ctrl_0.xgate_4.ena_b a_17083_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X32 s16_an_0_outn s16_ctrl_0.xgate_4.ena s16_ctrl_0.bus1 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X33 vss_5v0 a_12463_6098# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X34 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X35 a_67940_14850# a_67100_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X36 a_56460_14850# a_56740_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X37 a_25569_12598# a_24643_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X38 vdd_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X39 vss_5v0 a_8683_6098# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X40 vss_5v0 s16_ctrl_0.oa5_b s16_ctrl_0.oa5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X41 vdd_3v3 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X42 vdd_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X43 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0.22369n ps=1.0806m w=1.665u l=2u
X44 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X45 s16_ctrl_0.bus0 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X46 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X47 a_8261_12976# s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X48 vss_5v0 bg_core_pd_0.l2s_n_w10l1_0.g vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X49 a_9609_4786# s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X50 a_7252_11780# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X51 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X52 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X53 s16_ctrl_0.bus1 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X54 bg_core_pd_0.l2s_su_bg_0.ms1m s16_ctrl_0.en5_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X55 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X56 a_23112_72460# a_23392_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X57 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X58 vdd_5v0 a_14229_12598# a_13303_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X59 vdd_5v0 a_9609_4786# a_8683_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X60 s16_ctrl_0.xgate_0.ena_b a_24643_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X61 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.vpc oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X62 a_24643_10974# s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X63 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X64 dig_out[9] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X65 vdd_5v0 a_16243_6098# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X66 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X67 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X68 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt bias_dist_pd_0.ivcm pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X69 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X70 vss_5v0 s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.xgate_0.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X71 s16_an_0_outp s16_ctrl_0.xgate_0.ena s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X72 a_71860_14850# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X74 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X75 s16_ctrl_0.bus0 s16_ctrl_0.xgate_7.ena s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X76 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X77 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X78 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X79 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X80 a_22552_72460# a_22832_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X81 a_25569_12598# s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X82 vdd_5v0 a_21789_12598# a_20863_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X83 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X84 pad_ref_rb_0.bias_tree_rb_0.ni s16_ctrl_0.en5 bias_dist_pd_0.iout0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X85 vdd_5v0 s16_ctrl_0.oa5_b s16_ctrl_0.oa5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X86 s16_ctrl_0.bus1 s16_ctrl_0.xgate_7.ena s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X87 s16_an_0_outn s16_ctrl_0.xgate_0.ena s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X88 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X89 a_63460_14850# a_60660_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X90 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X91 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y dig_in[1] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X92 a_51980_14850# a_52260_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X93 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X94 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X95 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X96 a_14229_12598# a_13303_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X97 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X98 a_28152_72460# a_27872_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X99 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X100 vdd_3v3 dig_in[0] s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X101 vdd_3v3 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X102 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_5236_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X103 vdd_3v3 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X104 a_65700_14850# a_65980_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X105 a_54780_14850# a_53380_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X106 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X107 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X108 vss_5v0 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X109 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_su_oa_0.ks vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X110 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X111 a_62900_14850# a_61220_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X112 a_20863_11406# a_20863_10974# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X113 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X114 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y dig_in[6] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X115 s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X116 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X117 oa_core_pd_0.l2s_su_oa_0.ks s16_ctrl_0.oa5_b oa_core_pd_0.l2s_su_oa_0.ms1 vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X118 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X119 a_8683_6098# a_8683_6842# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X120 vss_5v0 dig_in[1] a_5573_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X121 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X122 vdd_5v0 a_16243_6098# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X123 s16_ctrl_0.en5_b a_12463_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X124 a_67940_14850# a_68220_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X125 a_57020_14850# a_56180_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X126 a_5236_11780# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X127 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X128 vss_5v0 a_20863_10974# a_20863_11406# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X129 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X130 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X131 a_6581_14208# dig_in[0] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X132 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X133 a_13303_11406# a_13303_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X134 vdd_3v3 s16_ctrl_0.en5 s16_ctrl_0.en_3v3_b vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X135 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X136 vdd_5v0 s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.xgate_0.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X137 s16_ctrl_0.xgate_2.ena_b a_20863_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X138 s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.oa vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X139 a_8260_11780# s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X140 s16_ctrl_0.xgate_7.ena_b a_13303_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X141 s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X142 a_70180_14850# a_68780_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X143 a_59260_14850# a_59540_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X144 a_14229_12598# s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X145 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X146 vss_5v0 vdd_3v3 dig_out[4] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X147 vss_5v0 s16_ctrl_0.oa5_b oa_core_pd_0.l2s_su_oa_0.ks vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X148 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X149 vss_5v0 s16_ctrl_0.s16_mode_0.oa a_8683_6842# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X150 vdd_5v0 a_8683_6098# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X151 a_4903_6098# a_4903_6842# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X152 vdd_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X153 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X154 vss_5v0 s16_ctrl_0.en_3v3_b s16_ctrl_0.en_3v3 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X155 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X156 vss_5v0 a_20863_11406# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X157 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X158 bias_dist_pd_0.pmos_oa_cascodes_0.d1 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X159 a_16243_6842# s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X160 a_25912_72460# a_26192_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X161 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X162 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X163 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X164 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X165 vss_5v0 s16_ctrl_0.s16_mode_0.bs a_4903_6842# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X166 a_9609_4786# a_8683_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X167 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X168 a_4903_6098# a_4903_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X169 a_23112_72460# a_22832_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X170 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X171 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X172 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X173 a_60940_14850# a_60100_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X174 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X175 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X176 vss_5v0 s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p a_17169_4786# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X177 a_25352_72460# a_25632_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X178 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X179 s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X180 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X181 vss_5v0 s16_ctrl_0.s16_mode_0.ld a_24643_10974# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X182 a_66260_14850# a_64860_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X183 a_54780_14850# a_55060_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X184 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X185 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X186 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X187 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X188 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X189 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X190 vdd_5v0 a_13389_4786# a_12463_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X191 vdd_5v0 a_8683_6098# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X192 s16_ctrl_0.xgate_0.ena_b a_24643_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X193 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X194 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X195 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X196 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_6581_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X197 a_68500_14850# a_68780_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X198 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X199 a_57580_14850# a_56740_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X200 s16_ctrl_0.bus0 analog_bus0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X201 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X202 a_4228_11780# s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X203 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X204 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_cascodes_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X205 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X206 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X207 a_65700_14850# a_64300_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X208 a_54220_14850# a_54500_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X209 bg_core_pd_0.pmos_bg_cascodes_0.ca bg_core_pd_0.vpc bg_core_pd_0.l2s_n_w10l1_0.g vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X210 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X211 vdd_3v3 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X212 bias_dist_pd_0.pmos_oa_cascodes_0.d2 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X213 vdd_3v3 dig_in[5] s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X214 vss_5v0 a_8683_6098# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X215 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B a_4229_12640# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X216 a_4903_6098# a_4903_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X217 s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.ld vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X218 s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X219 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X220 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X221 oa_core_pd_0.pmos_oa_core_mirror_0.c2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X222 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X223 vss_5v0 vdd_3v3 dig_out[10] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X224 vss_5v0 bg_core_pd_0.l2s_n_w10l1_0.g vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X225 bg_core_pd_0.l2s_n_w0p5l2_0.g s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X226 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X227 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A a_8261_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X228 a_8683_6842# s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X229 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_cascodes_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X230 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_7252_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X231 pad_ref_rb_0.bias_tree_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X232 vss_5v0 s16_ctrl_0.s16_mode_0.bd a_13303_10974# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X233 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X234 vss_5v0 a_16243_6842# a_16243_6098# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X235 a_23672_72460# a_23392_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X236 s16_ctrl_0.vref_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X237 bg_core_pd_0.bg_npair_slot_0.eb bg_core_pd_0.l2s_n_w10l1_0.g bg_core_pd_0.vpc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X238 dig_out[1] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X239 a_4229_12640# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X240 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X241 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X242 s16_ctrl_0.xgate_7.ena_b a_13303_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X243 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X244 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X245 vss_5v0 s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p a_14229_12598# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X246 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X247 vss_5v0 s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.xgate_5.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X248 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X249 a_60940_14850# a_61220_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X250 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X251 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X252 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X253 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X254 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X255 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bg_core_pd_0.vpc bias_dist_pd_0.ivcm vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X256 s16_an_0_outp s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X257 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X258 a_24643_11406# a_24643_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X259 a_63460_14850# a_63740_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X260 a_52540_14850# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X261 vdd_5v0 a_18009_12598# a_17083_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X262 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X263 a_7588_13760# dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X264 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X265 s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.bd vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X266 s16_an_0_outn s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X267 a_28152_72460# a_28432_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X268 a_17169_4786# a_16243_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X269 s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X270 a_69060_14850# a_68220_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X271 s16_ctrl_0.oa5_b a_8683_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X272 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X273 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X274 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X275 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X276 a_5829_4786# s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X277 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X278 a_8260_12192# s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X279 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X280 s16_an_0_vref analog_bus3 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X281 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X282 vdd_5v0 s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.xgate_5.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X283 vdd_3v3 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X284 vss_5v0 dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X285 a_4565_14208# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X286 vdd_5v0 a_5829_4786# a_4903_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X287 vss_5v0 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X288 a_68500_14850# a_67660_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X289 a_57020_14850# a_57300_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X290 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_5236_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X291 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X292 vss_5v0 oa_core_pd_0.l2s_su_oa_0.ks oa_core_pd_0.vpc vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X293 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X294 vdd_5v0 a_12463_6098# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X295 vdd_5v0 a_17083_11406# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X296 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X297 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=12u c_length=12u
X298 vss_5v0 a_24643_11406# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X299 bias_dist_pd_0.pmos_oa_cascodes_0.d0 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X300 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y a_8260_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X301 vdd_5v0 a_20863_11406# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X302 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X303 a_17083_11406# a_17083_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X304 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X305 bias_dist_pd_0.pmos_oa_cascodes_0.d1 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X306 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X307 a_70180_14850# a_70460_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X308 a_59820_14850# a_58420_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X309 a_20863_11406# a_20863_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X310 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X311 s16_ctrl_0.xgate_4.ena_b a_17083_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X312 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X313 a_5237_12640# s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X314 a_25569_12598# a_24643_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X315 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X316 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X317 s16_ctrl_0.xgate_2.ena_b a_20863_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X318 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X319 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X320 a_16243_6098# a_16243_6842# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X321 bg_core_pd_0.bg_npair_slot_0.eb a_61780_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X322 dig_out[7] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X323 vss_5v0 s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.xgate_4.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X324 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X325 vss_5v0 a_4903_6842# a_4903_6098# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X326 vss_5v0 s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.xgate_2.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X327 a_8260_11780# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X328 a_26472_72460# a_26192_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X329 bg_core_pd_0.vpc s16_ctrl_0.bs5 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X330 s16_ctrl_0.oa5_b a_8683_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X331 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X332 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X333 bg_core_pd_0.l2s_n_w10l1_0.g bg_core_pd_0.vpc bg_core_pd_0.pmos_bg_cascodes_0.ca vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X334 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X335 vss_5v0 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X336 s16_ctrl_0.oa5_b a_8683_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X337 s16_an_0_outp s16_ctrl_0.xgate_2.ena s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X338 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X339 a_28712_72460# a_28992_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X340 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X341 vss_5v0 s16_ctrl_0.s16_mode_0.rc a_16243_6842# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X342 a_64020_14850# a_63180_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X343 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X344 vdd_5v0 a_13303_11406# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X345 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X346 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X347 vdd_5v0 a_12463_6098# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X348 vss_5v0 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X349 a_25912_72460# a_25632_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X350 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X351 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X352 vss_5v0 a_13303_11406# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X353 a_66260_14850# a_66540_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X354 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X355 a_55340_14850# a_53940_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X356 vdd_5v0 a_21789_12598# a_20863_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X357 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X358 s16_ctrl_0.xgate_0.ena_b a_24643_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X359 oa_core_pd_0.pmos_oa_core_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X360 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X361 s16_ctrl_0.bs5_b a_4903_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X362 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X363 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X364 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X365 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X366 s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X367 a_14229_12598# a_13303_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X368 a_5829_4786# a_4903_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X369 vdd_5v0 a_9609_4786# a_8683_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X370 a_7588_13760# s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X371 vdd_5v0 a_4903_6098# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X372 a_57580_14850# a_57860_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X373 vdd_5v0 s16_ctrl_0.oa5_b oa_core_pd_0.l2s_su_oa_0.ms1 vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X374 vdd_3v3 dig_in[2] s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X375 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_4229_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X376 a_12463_6098# a_12463_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X377 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X378 vss_5v0 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X379 vdd_5v0 s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.xgate_4.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X380 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X381 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X382 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X383 s16_ctrl_0.vcm_rb s16_ctrl_0.xgate_5.ena s16_an_0_vcm vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X384 vdd_5v0 s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.xgate_2.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X385 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X386 vss_5v0 vss_5v0 bg_core_pd_0.bg_npair_slot_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X387 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y dig_in[5] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X388 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X389 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X390 a_21789_12598# a_20863_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X391 s16_ctrl_0.vref_rb s16_ctrl_0.xgate_5.ena s16_an_0_vref vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X392 vdd_3v3 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X393 vdd_5v0 s16_ctrl_0.oa5 oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X394 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X395 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X396 a_4229_12976# dig_in[6] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X397 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X398 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X399 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X400 vss_5v0 a_17083_10974# a_17083_11406# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X401 a_4565_14208# dig_in[2] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X402 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X403 s16_ctrl_0.vcm_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X404 vss_5v0 s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p a_13389_4786# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X405 bg_core_pd_0.vpg a_62060_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X406 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X407 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X408 a_6244_11780# s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X409 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X410 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X411 a_17083_10974# s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X412 oa_core_pd_0.pmos_oa_core_mirror_0.c8 oa_core_pd_0.vpc oa_core_pd_0.oa_npair_slot_0.vnc vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X413 a_23672_72460# a_23952_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X414 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X415 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_4229_12640# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X416 a_20863_10974# s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X417 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X418 a_64580_14850# a_63740_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X419 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X420 a_53100_14850# a_53380_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X421 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X422 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X423 vdd_5v0 a_4903_6098# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X424 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X425 a_12463_6098# a_12463_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X426 vss_5v0 a_17083_11406# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X427 s16_ctrl_0.vref_rb pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X428 vss_5v0 a_28992_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X429 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X430 bg_core_pd_0.bg_npair_slot_0.eb a_61500_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X431 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X432 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X433 vdd_3v3 s16_ctrl_0.en_3v3_b s16_ctrl_0.en_3v3 vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X434 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X435 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] a_7588_13760# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X436 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X437 bg_core_pd_0.bg_npair_slot_0.ea bg_core_pd_0.l2s_n_w10l1_0.g bg_core_pd_0.l2s_n_w10l1_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X438 a_52540_14850# a_52820_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X439 s16_ctrl_0.xgate_4.ena_b a_17083_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X440 vss_5v0 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X441 vss_5v0 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X442 a_28712_72460# a_28432_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X443 bg_core_pd_0.l2s_su_bg_0.ms1m s16_ctrl_0.en5_b bg_core_pd_0.l2s_n_w0p5l2_0.g vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X444 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X445 a_69060_14850# a_69340_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X446 a_58140_14850# a_57300_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X447 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X448 vss_5v0 a_16243_6098# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X449 a_4903_6842# s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X450 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X451 bias_dist_pd_0.pmos_oa_cascodes_0.d0 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X452 vss_5v0 s16_ctrl_0.en5_b s16_an_0_vcm vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X453 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B a_8260_12192# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X454 oa_core_pd_0.pmos_oa_core_mirror_0.c2 oa_core_pd_0.vpc oa_core_pd_0.l2s_p_w2l1_0.d vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=1u
X455 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X456 vdd_3v3 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X457 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X458 vss_5v0 a_12463_6842# a_12463_6098# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X459 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=24u c_length=24u
X460 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.vpc vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X461 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X462 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_4565_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X463 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X464 a_17169_4786# s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X465 s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X466 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X467 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X468 a_5237_12976# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X469 bg_core_pd_0.l2s_n_w0p5l2_0.g bg_core_pd_0.l2s_n_w10l1_0.g vss_5v0 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X470 vss_5v0 s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p a_25569_12598# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X471 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X472 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X473 vss_5v0 s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p a_5829_4786# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X474 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X475 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X476 vdd_5v0 a_17169_4786# a_16243_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X477 vss_5v0 s16_ctrl_0.en5_b s16_ctrl_0.en5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X478 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X479 vdd_5v0 a_24643_11406# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X480 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X481 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X482 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X483 a_70740_14850# a_69340_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X484 a_8260_12192# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X485 vss_5v0 vdd_3v3 dig_out[0] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X486 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y a_5237_12640# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X487 s16_ctrl_0.xgate_5.ena_b a_16243_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X488 bg_core_pd_0.pmos_bg_cascodes_0.cb bg_core_pd_0.vpc bg_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X489 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X490 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X491 a_13389_4786# s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X492 a_24232_72460# a_23952_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X493 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X494 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X495 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X496 a_13389_4786# a_12463_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X497 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_8260_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X498 a_26472_72460# a_26752_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X499 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X500 vss_5v0 vdd_3v3 dig_out[2] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X501 s16_ctrl_0.oa5_b a_8683_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X502 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X503 a_67380_14850# a_66540_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X504 a_5237_12640# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X505 a_55900_14850# a_56180_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X506 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X507 oa_core_pd_0.vpg oa_core_pd_0.vpg oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=4.72p ps=23.68u w=4u l=4u
X508 s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.bs vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X509 vss_5v0 s16_ctrl_0.s16_mode_0.sb a_17083_10974# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X510 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X511 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X512 a_64020_14850# a_64300_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X513 a_53100_14850# a_52260_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X514 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X515 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X516 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X517 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X518 vdd_5v0 s16_ctrl_0.en5_b s16_ctrl_0.en5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X519 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X520 s16_an_0_outp s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X521 s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X522 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X523 vss_5v0 s16_ctrl_0.s16_mode_0.lx a_20863_10974# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X524 s16_ctrl_0.bs5_b a_4903_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X525 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X526 a_66820_14850# a_65980_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X527 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X528 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X529 a_55340_14850# a_55620_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X530 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X531 s16_ctrl_0.xgate_2.ena_b a_20863_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X532 vdd_5v0 a_18009_12598# a_17083_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X533 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X534 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X535 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X536 s16_ctrl_0.xgate_5.ena_b a_16243_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X537 bias_dist_pd_0.iout0 s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X538 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X539 s16_ctrl_0.xgate_5.ena_b a_16243_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X540 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X541 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y dig_in[0] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X542 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X543 vss_5v0 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X544 oa_core_pd_0.pmos_oa_core_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X545 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X546 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X547 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X548 vss_5v0 a_4903_6098# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X549 vss_5v0 s16_ctrl_0.bs5_b s16_ctrl_0.bs5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X550 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X551 a_12463_6098# a_12463_6842# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X552 bias_dist_pd_0.ivcm a_22272_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X553 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X554 vdd_3v3 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X555 vss_5v0 a_20863_11406# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X556 bias_dist_pd_0.pmos_oa_cascodes_0.d1 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X557 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X558 vdd_5v0 a_25569_12598# a_24643_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X559 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X560 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X561 a_24792_72460# a_24512_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X562 s16_an_0_outn s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X563 s16_ctrl_0.vcm_rb s16_ctrl_0.xgate_5.ena_b s16_an_0_vcm vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X564 a_70740_14850# a_71020_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X565 a_5573_14208# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X566 vss_5v0 dig_in[6] a_4229_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X567 a_18009_12598# a_17083_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X568 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X569 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X570 vss_5v0 vdd_3v3 dig_out[6] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X571 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X572 a_17169_4786# a_16243_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X573 s16_an_0_outp s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.bus0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X574 vss_5v0 s16_ctrl_0.s16_mode_0.en a_12463_6842# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X575 s16_ctrl_0.vref_rb s16_ctrl_0.xgate_5.ena_b s16_an_0_vref vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X576 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X577 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X578 vss_5v0 dig_in[0] a_6581_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X579 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y a_6244_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X580 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X581 a_62340_14850# bg_core_pd_0.pnp8_0.e2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X582 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X583 a_24643_11406# a_24643_10974# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X584 a_4229_12640# s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X585 bg_core_pd_0.pmos_bg_cascodes_0.ca bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X586 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X587 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_cascodes_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X588 a_27032_72460# a_26752_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X589 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X590 vss_5v0 vdd_3v3 dig_out[8] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X591 a_64580_14850# a_64860_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X592 a_53660_14850# a_52820_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X593 s16_an_0_outn s16_ctrl_0.xgate_2.ena s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X594 vdd_5v0 s16_ctrl_0.bs5_b s16_ctrl_0.bs5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X595 bias_dist_pd_0.iout1 s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X596 vdd_5v0 a_5829_4786# a_4903_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X597 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X598 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X599 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X600 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X601 s16_an_0_outp s16_ctrl_0.xgate_4.ena s16_ctrl_0.bus0 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X602 bg_core_pd_0.vpg s16_ctrl_0.en5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X603 a_17083_11406# a_17083_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X604 a_6244_11780# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X605 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X606 s16_ctrl_0.xgate_0.ena_b a_24643_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X607 a_20863_11406# a_20863_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X608 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X609 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X610 vdd_5v0 a_14229_12598# a_13303_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X611 a_18009_12598# s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X612 s16_ctrl_0.xgate_4.ena_b a_17083_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X613 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X614 bg_core_pd_0.vpg bg_core_pd_0.vpc bg_core_pd_0.pmos_bg_cascodes_0.cb vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X615 a_66820_14850# a_67100_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X616 s16_ctrl_0.xgate_2.ena_b a_20863_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X617 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X618 dig_out[5] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X619 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X620 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X621 vss_5v0 a_16243_6098# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X622 a_69620_14850# a_65420_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X623 a_58140_14850# a_58420_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X624 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X625 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X626 bias_dist_pd_0.pmos_oa_cascodes_0.d2 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X627 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X628 vdd_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X629 a_13303_11406# a_13303_10974# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X630 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y dig_in[2] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X631 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X632 a_71300_14850# a_61500_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X633 a_60380_14850# a_59540_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X634 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X635 bias_dist_pd_0.ivcm bg_core_pd_0.vpc bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X636 vdd_3v3 dig_in[1] s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X637 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_5237_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X638 vss_5v0 a_8683_6842# a_8683_6098# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X639 vss_5v0 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X640 vdd_5v0 a_13303_11406# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X641 bg_core_pd_0.pmos_bg_cascodes_0.cb bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X642 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X643 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X644 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs a_4228_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X645 a_24792_72460# a_25072_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X646 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X647 a_13303_11406# a_13303_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X648 bg_core_pd_0.bg_npair_slot_0.eb bg_core_pd_0.l2s_n_w10l1_0.g bg_core_pd_0.vpc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X649 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_8260_12192# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X650 oa_core_pd_0.pmos_oa_core_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X651 s16_ctrl_0.xgate_7.ena_b a_13303_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X652 a_27592_72460# a_27312_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X653 s16_ctrl_0.xgate_7.ena_b a_13303_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X654 bg_core_pd_0.bg_npair_slot_0.ea bg_core_pd_0.l2s_n_w10l1_0.g bg_core_pd_0.l2s_n_w10l1_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X655 vss_5v0 s16_ctrl_0.en5 s16_ctrl_0.en_3v3_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X656 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X657 a_21789_12598# a_20863_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X658 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X659 bg_core_pd_0.pmos_bg_cascodes_0.cb bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X660 a_12463_6842# s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X661 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd bias_dist_pd_0.ivcm pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X662 vss_5v0 dig_in[2] a_4565_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X663 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_cascodes_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X664 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X665 a_24232_72460# a_24512_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X666 a_5237_12976# dig_in[5] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X667 a_5829_4786# a_4903_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X668 vss_5v0 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.xgate_7.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X669 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X670 a_4228_11780# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X671 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X672 a_5573_14208# dig_in[1] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X673 a_65140_14850# a_58980_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X674 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X675 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X676 a_8261_12976# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X677 a_7252_11780# s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X678 a_9609_4786# a_8683_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X679 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X680 a_16243_6098# a_16243_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X681 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X682 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_5237_12640# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X683 vss_5v0 a_12463_6098# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X684 a_67380_14850# a_67660_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X685 a_56460_14850# a_55620_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X686 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X687 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X688 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X689 vdd_3v3 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X690 vss_5v0 a_24643_10974# a_24643_11406# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X691 vss_5v0 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X692 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X693 a_58700_14850# a_58980_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X694 s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.rc vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X695 vss_5v0 s16_ctrl_0.en5_b pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X696 dig_out[11] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X697 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X698 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X699 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X700 oa_core_pd_0.vpg oa_core_pd_0.vpc oa_core_pd_0.vpc vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X701 bias_dist_pd_0.pmos_oa_cascodes_0.d0 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X702 vdd_5v0 a_13389_4786# a_12463_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X703 a_55900_14850# a_55060_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X704 a_21789_12598# s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X705 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X706 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X707 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X708 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X709 s16_ctrl_0.xgate_5.ena_b a_16243_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X710 s16_ctrl_0.en5_b a_12463_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X711 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X712 vss_5v0 a_24643_11406# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X713 vss_5v0 a_4903_6098# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X714 vss_5v0 s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p a_18009_12598# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X715 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X716 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X717 vdd_5v0 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.xgate_7.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X718 bg_core_pd_0.pmos_bg_cascodes_0.ca bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X719 s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.en vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X720 vss_5v0 s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p a_21789_12598# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X721 a_22552_72460# a_22272_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X722 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X723 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X724 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X725 a_62900_14850# a_63180_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X726 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X727 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X728 s16_ctrl_0.vref_rb vss_5v0 cap_nmos_06v0_b c_width=36u c_length=36u
X729 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl s16_ctrl_0.bs5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X730 a_16243_6098# a_16243_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X731 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X732 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.pmos_oa_core_mirror_0.c2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X733 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X734 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_5573_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X735 a_4229_12976# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X736 a_71300_14850# a_70460_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X737 a_59820_14850# a_60100_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X738 s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.sb vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X739 bias_dist_pd_0.iout0 s16_ctrl_0.en5_b pad_ref_rb_0.bias_tree_rb_0.ni vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X740 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X741 vss_5v0 a_13303_10974# a_13303_11406# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X742 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X743 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X744 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X745 a_5236_11780# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X746 s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X747 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X748 p3_sout_0.d2s_iref s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X749 a_62340_14850# a_61780_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X750 a_13303_10974# s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X751 a_8683_6098# a_8683_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X752 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X753 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X754 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X755 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X756 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X757 vdd_3v3 dig_in[6] s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X758 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X759 a_27032_72460# a_27312_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X760 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X761 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X762 a_53660_14850# a_53940_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X763 s16_ctrl_0.en5_b a_12463_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X764 vss_5v0 a_13303_11406# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X765 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X766 s16_ctrl_0.en5_b a_12463_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X767 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X768 vdd_3v3 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X769 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_6244_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X770 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X771 vdd_5v0 a_24643_11406# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X772 a_59260_14850# a_57860_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X773 vdd_5v0 a_17169_4786# a_16243_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X774 bias_dist_pd_0.pmos_oa_cascodes_0.d2 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X775 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X776 bg_core_pd_0.vpg bg_core_pd_0.l2s_n_w0p5l2_0.g vss_5v0 vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X777 a_24643_11406# a_24643_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X778 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X779 s16_ctrl_0.bs5_b a_4903_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X780 vss_5v0 s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p a_9609_4786# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X781 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X782 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X783 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X784 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X785 s16_ctrl_0.bus1 analog_bus1 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X786 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X787 a_69620_14850# a_62060_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X788 a_58700_14850# a_54500_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X789 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X790 dig_out[3] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X791 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X792 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X793 vss_5v0 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X794 a_13389_4786# a_12463_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X795 bg_core_pd_0.vpc s16_ctrl_0.bs5_b bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X796 a_8683_6098# a_8683_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X797 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X798 a_71860_14850# a_71020_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X799 a_60380_14850# a_60660_13142# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X800 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc pad_ref_rb_0.bias_tree_rb_0.vbnc vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=15u
X801 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X802 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X803 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A a_7588_13760# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X804 a_25352_72460# a_25072_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X805 vdd_5v0 a_17083_11406# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X806 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X807 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X808 a_51980_14850# bg_core_pd_0.bg_npair_slot_0.ea vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
.ends

