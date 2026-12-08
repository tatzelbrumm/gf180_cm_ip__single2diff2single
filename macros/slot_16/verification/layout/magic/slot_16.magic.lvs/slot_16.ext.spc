* NGSPICE file created from slot_16.ext - technology: gf180mcuD

.subckt slot_16 analog_bus3 analog_bus2 analog_bus1 analog_bus0 vbias ibias0 ibias1
+ dig_out[0] dig_out[1] dig_out[2] dig_out[3] dig_out[4] dig_out[5] dig_out[6] dig_out[7]
+ dig_out[8] dig_out[9] dig_out[10] dig_out[11] dig_in[0] dig_in[1] dig_in[2] dig_in[3]
+ dig_in[4] dig_in[5] dig_in[6] dig_in[7] dig_in[8] dig_in[9] dig_in[10] dig_in[11]
+ dig_in[12] dig_in[13] dig_in[14] dig_in[15] dig_in[16] dig_in[17] dig_in[18] dig_in[19]
+ dig_in[20] dig_in[21] dig_in[22] dig_in[23] reset enable clk vdd_3v3 vss_5v0 vdd_5v0
X0 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.28818n ps=1.49084m w=1u l=4u
X1 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A a_8261_13256# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X2 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bd vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X3 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X4 vdd_5v0 s16_ctrl_0.en5_b s16_ctrl_0.en5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X5 a_31879_13508# a_30953_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X6 pad_ref_rb_0.bias_tree_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X7 a_27592_72460# a_27872_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X8 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_7252_12060# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X9 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X10 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X11 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X12 bg_core_pd_0.vpg bg_core_pd_0.l2s_su_bg_0.ks vss_5v0 vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X13 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X14 vss_5v0 a_19193_11884# a_19193_12316# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X15 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X16 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X17 oa_core_pd_0.pmos_oa_core_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X18 a_60940_14782# a_60100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X19 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X20 vss_5v0 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X21 a_19193_11884# s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X22 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X23 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X24 a_8260_12472# s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X25 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X26 a_18439_4716# s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X27 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X28 s16_ctrl_0.vcm_pad analog_bus2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X29 s16_ctrl_0.oa5_b a_11633_6028# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X30 vss_5v0 s16_ctrl_0.s16_mode_0.lx a_25073_11884# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X31 a_20119_13508# a_19193_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X32 vdd_5v0 a_18439_4716# a_17513_6772# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X33 a_66260_14782# a_64860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X34 a_54780_14782# a_55060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 vdd_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X36 vdd_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X37 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0.22369n ps=1.0806m w=1.665u l=2u
X38 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X39 a_7588_14040# dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X40 a_5753_6028# a_5753_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X41 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X42 a_68500_14782# a_68780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X43 a_57580_14782# a_56740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X45 s16_ctrl_0.outp s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X46 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X47 vss_5v0 s16_ctrl_0.s16_mode_0.rc a_23393_6772# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X48 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X49 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X50 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X51 a_5237_12920# s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X52 vss_5v0 dig_in[1] a_5573_14488# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X53 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X54 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X55 a_23112_72460# a_23392_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X56 a_65700_14782# a_64300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X57 a_54220_14782# a_54500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X58 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X59 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.vpc oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X60 a_19193_12316# a_19193_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X61 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X62 dig_out[9] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X63 a_6581_14488# dig_in[0] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X64 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X65 s16_ctrl_0.xgate_4.ena_b a_19193_12316# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X66 a_23393_6772# s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X67 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt bias_dist_pd_0.ivcm pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X68 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X69 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X70 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X71 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X72 vdd_5v0 a_20119_13508# a_19193_11884# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X73 a_22552_72460# a_22832_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X74 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_5236_12060# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X75 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X76 vss_5v0 a_19193_12316# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X77 pad_ref_rb_0.bias_tree_rb_0.ni s16_ctrl_0.en5 bias_dist_pd_0.iout0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X78 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X79 vss_5v0 s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.xgate_2.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X80 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y a_8260_12060# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X81 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X82 a_24319_4716# a_23393_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X83 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X84 vss_5v0 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y a_24319_4716# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X85 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X86 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X87 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X88 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X89 a_28152_72460# a_27872_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X90 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X91 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X92 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X93 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X94 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X95 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_su_oa_0.ks vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X96 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X97 s16_ctrl_0.en5_b a_17513_6028# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X98 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X99 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X100 a_60940_14782# a_61220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X101 vss_5v0 bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X102 oa_core_pd_0.l2s_su_oa_0.ks s16_ctrl_0.oa5_b oa_core_pd_0.l2s_su_oa_0.ms1 vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X103 a_8260_12060# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X104 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X105 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X106 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.rc vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X107 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X108 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X109 vdd_5v0 a_13313_12316# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X110 vdd_3v3 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X111 a_63460_14782# a_63740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X112 a_52540_14782# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X113 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X114 a_25999_13508# s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X115 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X116 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X117 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X118 vss_5v0 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y a_31879_13508# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X119 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X120 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X121 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y dig_in[5] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X122 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X123 a_69060_14782# a_68220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X124 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_6581_14488# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X125 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X126 a_11633_6028# a_11633_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X127 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X128 vss_5v0 vdd_3v3 dig_out[4] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X129 s16_ctrl_0.outn s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X130 vss_5v0 s16_ctrl_0.oa5_b oa_core_pd_0.l2s_su_oa_0.ks vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X131 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X132 a_14239_13508# a_13313_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X133 vdd_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X134 s16_ctrl_0.outp s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.bus0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X135 vdd_5v0 a_18439_4716# a_17513_6772# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X136 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X137 vdd_5v0 a_31879_13508# a_30953_11884# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X138 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X139 bias_dist_pd_0.pmos_oa_cascodes_0.d1 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X140 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.en vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X141 a_7588_14040# s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X142 a_68500_14782# a_67660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X143 a_25912_72460# a_26192_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X144 vdd_3v3 dig_in[2] s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X145 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_4229_13256# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X146 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_4229_12920# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X147 a_57020_14782# a_57300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X148 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X149 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X150 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X151 vdd_5v0 s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.xgate_5.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X152 a_23112_72460# a_22832_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X153 vss_5v0 s16_ctrl_0.en5_b s16_ctrl_0.en5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X154 a_70180_14782# a_70460_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X155 a_59820_14782# a_58420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X156 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X157 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X158 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X159 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X160 a_25352_72460# a_25632_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X161 s16_ctrl_0.outn s16_ctrl_0.xgate_4.ena s16_ctrl_0.bus1 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X162 a_24319_4716# s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X163 bg_core_pd_0.bg_res_0.eb a_61780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X164 a_4229_13256# dig_in[6] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X165 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X166 vdd_5v0 a_14239_13508# a_13313_11884# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X167 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X168 vss_5v0 a_17513_6028# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X169 vdd_3v3 s16_ctrl_0.en_3v3_b s16_ctrl_0.en_3v3 vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X170 vss_5v0 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X171 vdd_5v0 a_24319_4716# a_23393_6772# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X172 a_6244_12060# s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X173 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X174 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X175 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X176 a_5753_6028# a_5753_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X177 s16_ctrl_0.vref_pad s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X178 vss_5v0 s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.xgate_4.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X179 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X180 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X181 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X182 s16_ctrl_0.bus0 analog_bus0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X183 vss_5v0 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X184 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X185 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X186 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X187 a_64020_14782# a_63180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X188 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B a_8260_12472# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X189 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X190 bias_dist_pd_0.pmos_oa_cascodes_0.d2 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X191 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X192 a_66260_14782# a_66540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X193 a_55340_14782# a_53940_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X194 s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X195 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X196 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X197 oa_core_pd_0.pmos_oa_core_mirror_0.c2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X198 vdd_5v0 a_13313_12316# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X199 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X200 vss_5v0 vdd_3v3 dig_out[10] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X201 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X202 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] a_7588_14040# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X203 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X204 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X205 a_57580_14782# a_57860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X206 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X207 a_8260_12472# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X208 pad_ref_rb_0.bias_tree_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X209 s16_ctrl_0.vcm_rb s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.vcm_pad vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X210 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X211 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y a_5237_12920# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X212 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X213 vss_5v0 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y a_25999_13508# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X214 a_23672_72460# a_23392_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X215 a_4565_14488# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X216 vss_5v0 dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X217 s16_ctrl_0.vref_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X218 dig_out[1] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X219 s16_ctrl_0.vref_rb s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.vref_pad vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X220 a_23393_6028# a_23393_6772# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X221 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X222 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X223 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X224 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X225 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X226 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X227 s16_ctrl_0.en5_b a_17513_6028# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X228 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X229 vdd_5v0 a_5753_6028# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X230 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X231 a_5237_13256# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X232 a_5237_12920# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X233 vdd_5v0 a_25999_13508# a_25073_11884# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X234 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bg_core_pd_0.vpc bias_dist_pd_0.ivcm vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X235 s16_ctrl_0.xgate_5.ena_b a_23393_6028# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X236 bg_core_pd_0.pmos_bg_mirror_0.ca bg_core_pd_0.vpc bg_core_pd_0.bg_npair_slot_0.g vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X237 bg_core_pd_0.vpg a_62060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X238 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X239 s16_ctrl_0.xgate_5.ena_b a_23393_6028# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X240 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X241 a_28152_72460# a_28432_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X242 vdd_5v0 a_30953_12316# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X243 vdd_3v3 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X244 s16_ctrl_0.en5_b a_17513_6028# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X245 a_64580_14782# a_63740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X246 a_53100_14782# a_53380_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X247 vss_5v0 bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X248 a_11633_6028# a_11633_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X249 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X250 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X251 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X252 bg_core_pd_0.bg_res_0.eb a_61500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X253 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X254 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X255 vss_5v0 a_5753_6772# a_5753_6028# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X256 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_8260_12060# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X257 s16_ctrl_0.vref_pad analog_bus3 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X258 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X259 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X260 bg_core_pd_0.bg_res_0.eb bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.vpc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X261 vss_5v0 a_19193_12316# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X262 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X263 vdd_5v0 a_24319_4716# a_23393_6772# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X264 a_52540_14782# a_52820_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X265 vdd_5v0 s16_ctrl_0.bs5_b s16_ctrl_0.bs5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X266 vss_5v0 oa_core_pd_0.l2s_su_oa_0.ks oa_core_pd_0.vpc vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X267 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X268 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X269 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=12u c_length=12u
X270 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X271 bias_dist_pd_0.pmos_oa_cascodes_0.d0 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X272 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X273 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X274 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X275 a_69060_14782# a_69340_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X276 bias_dist_pd_0.pmos_oa_cascodes_0.d1 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X277 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X278 a_58140_14782# a_57300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X279 vss_5v0 a_5753_6028# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X280 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X281 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X282 vss_5v0 s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.xgate_5.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X283 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X284 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X285 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X286 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X287 dig_out[7] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X288 vss_5v0 s16_ctrl_0.en5 s16_ctrl_0.en_3v3_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X289 a_6679_4716# a_5753_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X290 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X291 a_4229_12920# s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X292 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X293 a_26472_72460# a_26192_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X294 bg_core_pd_0.vpc s16_ctrl_0.bs5 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X295 bg_core_pd_0.l2s_su_bg_0.ks bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X296 a_30953_12316# a_30953_11884# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X297 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X298 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X299 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y dig_in[0] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X300 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X301 vss_5v0 a_23393_6028# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X302 vdd_5v0 s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.xgate_2.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X303 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X304 vdd_5v0 a_11633_6028# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X305 a_28712_72460# a_28992_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X306 a_4565_14488# dig_in[2] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X307 a_70740_14782# a_69340_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X308 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X309 a_25073_12316# a_25073_11884# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X310 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X311 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X312 vss_5v0 a_30953_11884# a_30953_12316# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X313 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X314 a_25912_72460# a_25632_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X315 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X316 vss_5v0 dig_in[6] a_4229_13256# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X317 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X318 s16_ctrl_0.bus0 s16_ctrl_0.xgate_7.ena s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X319 s16_ctrl_0.outn s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.bus1 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X320 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X321 oa_core_pd_0.pmos_oa_core_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X322 a_31879_13508# a_30953_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X323 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X324 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y a_6244_12060# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X325 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X326 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X327 s16_ctrl_0.bus1 s16_ctrl_0.xgate_7.ena s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X328 vdd_3v3 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X329 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X330 a_13313_12316# a_13313_11884# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X331 a_67380_14782# a_66540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X332 a_55900_14782# a_56180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X333 vdd_5v0 a_30953_12316# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X334 vdd_5v0 s16_ctrl_0.oa5_b oa_core_pd_0.l2s_su_oa_0.ms1 vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X335 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X336 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X337 vss_5v0 a_11633_6772# a_11633_6028# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X338 vss_5v0 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X339 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X340 a_5753_6028# a_5753_6772# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X341 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X342 a_64020_14782# a_64300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X343 vdd_5v0 a_25073_12316# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X344 a_53100_14782# a_52260_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X345 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X346 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X347 vdd_3v3 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X348 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X349 a_20119_13508# a_19193_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X350 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X351 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X352 bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.vpc bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X353 a_6244_12060# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X354 a_66820_14782# a_65980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X355 a_55340_14782# a_55620_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X356 vdd_5v0 s16_ctrl_0.oa5 oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X357 s16_ctrl_0.bs5_b a_5753_6028# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X358 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X359 s16_ctrl_0.xgate_0.ena_b a_30953_12316# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X360 vss_5v0 s16_ctrl_0.s16_mode_0.bs a_5753_6772# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X361 a_25999_13508# a_25073_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X362 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X363 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X364 vdd_5v0 a_5753_6028# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X365 vss_5v0 a_11633_6028# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X366 s16_ctrl_0.bs5_b a_5753_6028# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X367 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_8260_12472# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X368 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X369 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X370 s16_ctrl_0.vcm_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X371 s16_ctrl_0.xgate_5.ena_b a_23393_6028# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X372 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X373 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X374 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X375 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X376 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X377 oa_core_pd_0.pmos_oa_core_mirror_0.c8 oa_core_pd_0.vpc oa_core_pd_0.oa_npair_slot_0.vnc vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X378 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_4565_14488# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X379 s16_ctrl_0.xgate_2.ena_b a_25073_12316# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X380 a_23672_72460# a_23952_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X381 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X382 a_12559_4716# a_11633_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X383 vss_5v0 a_30953_12316# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X384 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X385 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X386 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X387 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X388 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y dig_in[2] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X389 s16_ctrl_0.vref_rb pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X390 vss_5v0 a_28992_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X391 a_13313_12316# a_13313_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X392 a_70740_14782# a_71020_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X393 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X394 vdd_3v3 dig_in[1] s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X395 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_5237_13256# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X396 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_5237_12920# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X397 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X398 a_6679_4716# a_5753_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X399 s16_ctrl_0.xgate_7.ena_b a_13313_12316# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X400 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X401 s16_ctrl_0.xgate_7.ena_b a_13313_12316# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X402 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs a_4228_12060# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X403 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X404 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X405 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X406 a_62340_14782# bg_core_pd_0.bg_res_0.e2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X407 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X408 s16_ctrl_0.bus0 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X409 vss_5v0 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X410 vdd_5v0 s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.xgate_4.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X411 a_28712_72460# a_28432_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X412 s16_ctrl_0.bus1 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X413 a_64580_14782# a_64860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X414 a_53660_14782# a_52820_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X415 vss_5v0 s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.xgate_0.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X416 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X417 vss_5v0 s16_ctrl_0.bs5_b s16_ctrl_0.bs5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X418 a_19193_12316# a_19193_11884# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X419 a_5237_13256# dig_in[5] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X420 a_23393_6028# a_23393_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X421 vss_5v0 a_25073_11884# a_25073_12316# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X422 a_4228_12060# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X423 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X424 bias_dist_pd_0.pmos_oa_cascodes_0.d0 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X425 oa_core_pd_0.pmos_oa_core_mirror_0.c2 oa_core_pd_0.vpc oa_core_pd_0.l2s_p_w2l1_0.d vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=1u
X426 bg_core_pd_0.vpg s16_ctrl_0.en5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X427 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X428 a_8261_13256# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X429 a_11633_6028# a_11633_6772# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X430 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X431 a_7252_12060# s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X432 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=24u c_length=24u
X433 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.vpc vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X434 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X435 s16_ctrl_0.outp s16_ctrl_0.xgate_0.ena s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X436 bg_core_pd_0.l2s_su_bg_0.ms1m s16_ctrl_0.en5_b bg_core_pd_0.l2s_su_bg_0.ks vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X437 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X438 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X439 a_66820_14782# a_67100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X440 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X441 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X442 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X443 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X444 s16_ctrl_0.outn s16_ctrl_0.xgate_0.ena s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X445 vss_5v0 a_13313_11884# a_13313_12316# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X446 vdd_5v0 a_25073_12316# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X447 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X448 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X449 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X450 s16_ctrl_0.oa5_b a_11633_6028# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X451 a_69620_14782# a_65420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X452 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X453 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X454 vdd_5v0 a_19193_12316# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X455 vss_5v0 s16_ctrl_0.s16_mode_0.oa a_11633_6772# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X456 a_5753_6772# s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X457 a_58140_14782# a_58420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X458 vss_5v0 vdd_3v3 dig_out[0] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X459 vdd_5v0 a_11633_6028# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X460 s16_ctrl_0.oa5_b a_11633_6028# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X461 vss_5v0 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X462 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X463 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X464 a_14239_13508# a_13313_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X465 bg_core_pd_0.bg_res_0.ea bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.bg_npair_slot_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X466 a_24232_72460# a_23952_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X467 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X468 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X469 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X470 a_71300_14782# a_61500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X471 a_60380_14782# a_59540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X472 vdd_3v3 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X473 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X474 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X475 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X476 vdd_3v3 dig_in[6] s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X477 a_26472_72460# a_26752_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X478 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X479 vss_5v0 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y a_6679_4716# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X480 vss_5v0 vdd_3v3 dig_out[2] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X481 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X482 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X483 a_5573_14488# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X484 vdd_5v0 a_17513_6028# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X485 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X486 s16_ctrl_0.xgate_4.ena_b a_19193_12316# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X487 oa_core_pd_0.vpg oa_core_pd_0.vpg oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=4.72p ps=23.68u w=4u l=4u
X488 vss_5v0 dig_in[0] a_6581_14488# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X489 a_12559_4716# a_11633_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X490 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X491 vss_5v0 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y a_12559_4716# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X492 vss_5v0 a_25073_12316# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X493 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X494 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X495 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X496 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X497 bg_core_pd_0.l2s_su_bg_0.ks s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X498 a_6679_4716# s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X499 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X500 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X501 a_13313_12316# a_13313_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X502 a_4229_13256# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X503 vdd_3v3 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X504 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X505 s16_ctrl_0.xgate_7.ena_b a_13313_12316# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X506 vdd_5v0 a_6679_4716# a_5753_6772# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X507 a_65140_14782# a_58980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X508 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X509 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X510 a_5236_12060# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X511 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X512 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X513 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X514 s16_ctrl_0.bs5_b a_5753_6028# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X515 vss_5v0 a_13313_12316# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X516 bg_core_pd_0.pmos_bg_mirror_0.cb bg_core_pd_0.vpc bg_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X517 bias_dist_pd_0.iout0 s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X518 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X519 a_67380_14782# a_67660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X520 a_56460_14782# a_55620_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X521 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X522 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X523 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X524 oa_core_pd_0.pmos_oa_core_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X525 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X526 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X527 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X528 vdd_5v0 a_20119_13508# a_19193_11884# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X529 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X530 vss_5v0 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X531 bias_dist_pd_0.ivcm a_22272_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X532 a_58700_14782# a_58980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X533 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X534 bias_dist_pd_0.pmos_oa_cascodes_0.d1 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X535 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X536 vss_5v0 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.xgate_7.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X537 vdd_3v3 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X538 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X539 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_6244_12060# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X540 a_24792_72460# a_24512_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X541 a_55900_14782# a_55060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X542 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X543 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X544 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X545 vss_5v0 vdd_3v3 dig_out[6] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X546 bg_core_pd_0.l2s_su_bg_0.ms1m s16_ctrl_0.en5_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X547 a_11633_6772# s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X548 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X549 a_30953_12316# a_30953_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X550 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X551 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X552 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X553 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X554 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X555 a_20119_13508# s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X556 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X557 vdd_5v0 a_19193_12316# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X558 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X559 s16_ctrl_0.xgate_0.ena_b a_30953_12316# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X560 a_17513_6028# a_17513_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X561 vdd_3v3 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X562 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X563 a_27032_72460# a_26752_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X564 vdd_5v0 s16_ctrl_0.oa5_b s16_ctrl_0.oa5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X565 vss_5v0 vdd_3v3 dig_out[8] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X566 a_62900_14782# a_63180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X567 vss_5v0 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X568 bias_dist_pd_0.iout1 s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X569 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X570 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X571 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X572 a_71300_14782# a_70460_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X573 a_59820_14782# a_60100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X574 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X575 a_23393_6028# a_23393_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X576 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X577 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X578 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X579 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X580 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A a_7588_14040# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X581 s16_ctrl_0.xgate_0.ena_b a_30953_12316# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X582 vss_5v0 dig_in[2] a_4565_14488# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X583 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X584 a_12559_4716# s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X585 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X586 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X587 vdd_3v3 s16_ctrl_0.en5 s16_ctrl_0.en_3v3_b vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X588 a_62340_14782# a_61780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X589 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X590 a_5573_14488# dig_in[1] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X591 dig_out[5] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X592 vdd_5v0 a_12559_4716# a_11633_6772# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X593 vss_5v0 a_17513_6772# a_17513_6028# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X594 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X595 s16_ctrl_0.xgate_2.ena_b a_25073_12316# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X596 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X597 vdd_5v0 a_31879_13508# a_30953_11884# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X598 vss_5v0 a_30953_12316# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X599 a_53660_14782# a_53940_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X600 s16_ctrl_0.oa5_b a_11633_6028# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X601 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X602 bias_dist_pd_0.pmos_oa_cascodes_0.d2 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X603 vss_5v0 dig_in[5] a_5237_13256# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X604 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X605 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_4228_12060# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X606 s16_ctrl_0.xgate_5.ena_b a_23393_6028# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X607 vdd_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X608 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_8261_13256# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X609 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X610 vdd_5v0 a_6679_4716# a_5753_6772# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X611 a_30953_11884# s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X612 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y a_7252_12060# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X613 vdd_3v3 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X614 bg_core_pd_0.pmos_bg_mirror_0.ca bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X615 a_59260_14782# a_57860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X616 s16_ctrl_0.xgate_7.ena_b a_13313_12316# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X617 vss_5v0 a_17513_6028# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X618 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X619 bias_dist_pd_0.ivcm bg_core_pd_0.vpc bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X620 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X621 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X622 a_24792_72460# a_25072_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X623 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X624 a_31879_13508# s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X625 s16_ctrl_0.outp s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X626 a_18439_4716# a_17513_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X627 vdd_5v0 a_14239_13508# a_13313_11884# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X628 vdd_5v0 a_17513_6028# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X629 oa_core_pd_0.pmos_oa_core_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X630 a_69620_14782# a_62060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X631 a_27592_72460# a_27312_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X632 a_8261_13256# s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X633 s16_ctrl_0.vcm_rb s16_ctrl_0.xgate_5.ena s16_ctrl_0.vcm_pad vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X634 a_58700_14782# a_54500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X635 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X636 s16_ctrl_0.outn s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X637 vdd_5v0 a_23393_6028# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X638 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X639 a_7252_12060# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X640 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd bias_dist_pd_0.ivcm pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X641 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X642 a_24232_72460# a_24512_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X643 s16_ctrl_0.vref_rb s16_ctrl_0.xgate_5.ena s16_ctrl_0.vref_pad vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X644 bg_core_pd_0.vpg bg_core_pd_0.vpc bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X645 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X646 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X647 a_71860_14782# a_71020_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X648 a_60380_14782# a_60660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X649 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X650 a_30953_12316# a_30953_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X651 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X652 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y dig_in[6] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X653 vss_5v0 s16_ctrl_0.s16_mode_0.sb a_19193_11884# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X654 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X655 vss_5v0 a_5753_6028# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X656 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X657 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X658 s16_ctrl_0.xgate_0.ena_b a_30953_12316# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X659 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_5573_14488# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X660 a_25073_12316# a_25073_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X661 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X662 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X663 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X664 a_51980_14782# bg_core_pd_0.bg_res_0.ea vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X665 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X666 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X667 s16_ctrl_0.outp s16_ctrl_0.xgate_2.ena s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X668 a_14239_13508# s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X669 s16_ctrl_0.xgate_2.ena_b a_25073_12316# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X670 vss_5v0 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y a_20119_13508# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X671 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y dig_in[1] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X672 vss_5v0 s16_ctrl_0.en5_b pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X673 bg_core_pd_0.pmos_bg_mirror_0.cb bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X674 vdd_5v0 s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.xgate_0.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X675 dig_out[11] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X676 vdd_3v3 dig_in[0] s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X677 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.ld vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X678 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_5236_12060# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X679 oa_core_pd_0.vpg oa_core_pd_0.vpc oa_core_pd_0.vpc vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X680 a_17513_6028# a_17513_6772# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X681 a_65140_14782# a_65420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X682 bias_dist_pd_0.pmos_oa_cascodes_0.d0 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X683 a_54220_14782# bg_core_pd_0.vpc vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X684 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X685 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X686 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X687 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X688 bg_core_pd_0.bg_res_0.eb bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.vpc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X689 bg_core_pd_0.bg_res_0.ea bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.bg_npair_slot_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X690 bg_core_pd_0.pmos_bg_mirror_0.cb bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X691 a_67940_14782# a_67100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X692 a_56460_14782# a_56740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X693 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X694 vss_5v0 s16_ctrl_0.en_3v3_b s16_ctrl_0.en_3v3 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X695 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X696 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.sb vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X697 vdd_5v0 a_12559_4716# a_11633_6772# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X698 s16_ctrl_0.xgate_4.ena_b a_19193_12316# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X699 vss_5v0 s16_ctrl_0.s16_mode_0.en a_17513_6772# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X700 a_22552_72460# a_22272_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X701 vdd_5v0 a_25999_13508# a_25073_11884# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X702 a_17513_6028# a_17513_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X703 s16_ctrl_0.en5_b a_17513_6028# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X704 vss_5v0 a_25073_12316# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X705 a_5236_12060# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X706 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X707 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X708 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X709 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X710 s16_ctrl_0.vref_rb vss_5v0 cap_nmos_06v0_b c_width=36u c_length=36u
X711 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl s16_ctrl_0.bs5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X712 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bs vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X713 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.pmos_oa_core_mirror_0.c2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X714 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X715 a_8260_12060# s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X716 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X717 vss_5v0 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X718 a_25073_11884# s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X719 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X720 bias_dist_pd_0.iout0 s16_ctrl_0.en5_b pad_ref_rb_0.bias_tree_rb_0.ni vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X721 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X722 vss_5v0 s16_ctrl_0.oa5_b s16_ctrl_0.oa5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X723 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X724 vss_5v0 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X725 a_25999_13508# a_25073_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X726 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X727 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X728 vss_5v0 s16_ctrl_0.s16_mode_0.ld a_30953_11884# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X729 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X730 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X731 vss_5v0 a_13313_12316# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X732 p3_sout_0.d2s_iref s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X733 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X734 a_71860_14782# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X735 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X736 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X737 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X738 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X739 a_18439_4716# a_17513_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X740 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X741 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X742 vss_5v0 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y a_18439_4716# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X743 a_27032_72460# a_27312_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X744 a_13313_11884# s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X745 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X746 vss_5v0 a_11633_6028# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X747 s16_ctrl_0.bs5_b a_5753_6028# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X748 vss_5v0 a_23393_6772# a_23393_6028# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X749 a_63460_14782# a_60660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X750 a_51980_14782# a_52260_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X751 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X752 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X753 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X754 vdd_3v3 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X755 vdd_3v3 dig_in[5] s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X756 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X757 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B a_4229_12920# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X758 s16_ctrl_0.outn s16_ctrl_0.xgate_2.ena s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X759 a_65700_14782# a_65980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X760 bg_core_pd_0.pmos_bg_mirror_0.ca bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X761 a_54780_14782# a_53380_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X762 a_25073_12316# a_25073_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X763 a_6581_14488# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X764 vss_5v0 s16_ctrl_0.s16_mode_0.bd a_13313_11884# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X765 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X766 bias_dist_pd_0.pmos_oa_cascodes_0.d2 oa_core_pd_0.vpc bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X767 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X768 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X769 a_19193_12316# a_19193_11884# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X770 s16_ctrl_0.outp s16_ctrl_0.xgate_4.ena s16_ctrl_0.bus0 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X771 a_62900_14782# a_61220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X772 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X773 s16_ctrl_0.xgate_2.ena_b a_25073_12316# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X774 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X775 vss_5v0 a_23393_6028# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X776 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X777 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X778 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X779 s16_ctrl_0.bus1 analog_bus1 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X780 vss_5v0 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X781 s16_ctrl_0.xgate_4.ena_b a_19193_12316# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X782 vss_5v0 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y a_14239_13508# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X783 a_67940_14782# a_68220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X784 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X785 a_57020_14782# a_56180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X786 a_4228_12060# s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X787 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X788 dig_out[3] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X789 a_4229_12920# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X790 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X791 a_24319_4716# a_23393_6772# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X792 bg_core_pd_0.vpc s16_ctrl_0.bs5_b bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X793 vdd_5v0 a_23393_6028# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X794 vdd_5v0 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.xgate_7.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X795 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.lx vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X796 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X797 a_70180_14782# a_68780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X798 a_59260_14782# a_59540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X799 a_17513_6772# s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X800 vss_5v0 s16_ctrl_0.en5_b s16_ctrl_0.vcm_pad vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X801 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc pad_ref_rb_0.bias_tree_rb_0.vbnc vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=15u
X802 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X803 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X804 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X805 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X806 a_25352_72460# a_25072_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X807 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.oa vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X808 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
.ends

