* NGSPICE file created from slot_16.ext - technology: gf180mcuD

.subckt slot_16 s16_an_0_outp s16_an_0_outn s16_an_0_vcm s16_an_0_vref analog_bus3
+ analog_bus2 analog_bus1 analog_bus0 vbias ibias0 ibias1 dig_out[0] dig_out[1] dig_out[2]
+ dig_out[3] dig_out[4] dig_out[5] dig_out[6] dig_out[7] dig_out[8] dig_out[9] dig_out[10]
+ dig_out[11] dig_in[0] dig_in[1] dig_in[2] dig_in[3] dig_in[4] dig_in[5] dig_in[6]
+ dig_in[7] dig_in[8] dig_in[9] dig_in[10] dig_in[11] dig_in[12] dig_in[13] dig_in[14]
+ dig_in[15] dig_in[16] dig_in[17] dig_in[18] dig_in[19] dig_in[20] dig_in[21] dig_in[22]
+ dig_in[23] reset enable clk vdd_3v3 vss_5v0 vdd_5v0
X0 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.21122n ps=1.02864m w=1u l=6u
X1 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.28258n ps=1.45564m w=1u l=4u
X2 oa_core_pd_0.oa_triode_slot_0.vres oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_n_w10l1_1.s vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X3 s16_an_0_outn s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.bus1 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X4 vdd_5v0 a_20863_11406# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X5 vss_5v0 a_17083_11406# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X6 a_17083_11406# a_17083_10974# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X7 a_68240_14592# a_68520_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X8 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X9 a_57320_14592# a_56480_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 vdd_5v0 a_25569_12598# a_24643_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X11 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X12 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X13 s16_ctrl_0.bs5_b a_4903_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X14 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X15 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X16 s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.lx vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X17 a_6581_14208# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X18 vss_5v0 dig_in[5] a_5237_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X19 a_18009_12598# a_17083_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X20 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_4228_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X21 a_70480_14592# a_69080_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X22 a_59560_14592# a_59840_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X23 s16_an_0_vref s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X24 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X25 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_8261_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X26 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X27 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y a_7252_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X28 s16_an_0_vcm analog_bus2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X29 bg_core_pd_0.l2s_su_bg_0.ms1m s16_ctrl_0.en5_b bg_core_pd_0.l2s_n_w0p5l2_0.g vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X30 s16_ctrl_0.xgate_4.ena_b a_17083_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X31 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X32 s16_an_0_outn s16_ctrl_0.xgate_4.ena s16_ctrl_0.bus1 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X33 vss_5v0 a_12463_6098# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X34 a_26184_72460# a_26464_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X36 a_25569_12598# a_24643_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X37 oa_core_pd_0.l2s_p_w8l1nf2_0.s oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X38 vss_5v0 a_8683_6098# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X39 vss_5v0 s16_ctrl_0.oa5_b s16_ctrl_0.oa5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X40 vdd_3v3 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X41 s16_ctrl_0.bus0 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X42 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X43 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X44 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X45 a_8261_12976# s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X46 oa_core_pd_0.oa_triode_slot_0.vres oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_n_w10l1_1.s vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X47 a_9609_4786# s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X48 a_7252_11780# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X49 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X50 s16_ctrl_0.bus1 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X51 a_63760_14592# a_64040_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 a_25624_72460# a_25904_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X53 bg_core_pd_0.pmos_bg_cascodes_0.cb bg_core_pd_0.vpc bg_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X54 vdd_5v0 a_14229_12598# a_13303_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X55 oa_core_pd_0.oa_triode_slot_0.vbr oa_core_pd_0.oa_triode_slot_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X56 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X57 vdd_5v0 a_9609_4786# a_8683_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X58 s16_ctrl_0.xgate_0.ena_b a_24643_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X59 a_24643_10974# s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X60 dig_out[9] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X61 vdd_5v0 a_16243_6098# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X62 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_1.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X63 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X64 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X65 vss_5v0 oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X66 a_66560_14592# a_65720_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X67 a_55080_14592# a_55360_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X68 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X69 vss_5v0 s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.xgate_0.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X70 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X71 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X72 s16_an_0_outp s16_ctrl_0.xgate_0.ena s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X73 s16_ctrl_0.bus0 s16_ctrl_0.xgate_7.ena s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X74 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X75 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X76 a_25569_12598# s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X77 a_57880_14592# a_57040_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X78 vdd_5v0 a_21789_12598# a_20863_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X79 vdd_5v0 s16_ctrl_0.oa5_b s16_ctrl_0.oa5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X80 s16_ctrl_0.bus1 s16_ctrl_0.xgate_7.ena s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X81 s16_an_0_outn s16_ctrl_0.xgate_0.ena s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X82 s16_ctrl_0.vref_rb vss_5v0 cap_nmos_06v0_b c_width=36u c_length=36u
X83 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X84 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y dig_in[1] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X85 oa_core_pd_0.l2s_p_w8l1nf2_0.s oa_core_pd_0.vpc oa_core_pd_0.l2s_p_w8l1nf2_0.d vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X86 a_54520_14592# a_54800_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X87 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X88 a_14229_12598# a_13303_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X89 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X90 vdd_3v3 dig_in[0] s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X91 vdd_3v3 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X92 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X93 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_5236_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X94 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X95 vdd_3v3 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X96 vss_5v0 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X97 a_21144_72460# a_21424_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X98 bias_dist_pd_0.l2s_p_w4l1_0.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X99 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X100 a_20863_11406# a_20863_10974# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X101 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X102 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y dig_in[6] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X103 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X104 s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X105 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X106 pad_ref_rb_0.bias_tree_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X107 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=24u c_length=24u
X108 bias_dist_pd_0.iout0 s16_ctrl_0.en5_b bias_dist_pd_0.l2s_p_w4l1_2.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X109 vss_5v0 oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X110 a_8683_6098# a_8683_6842# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X111 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X112 vss_5v0 dig_in[1] a_5573_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X113 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X114 a_23944_72460# a_23664_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X115 a_62080_14592# bg_core_pd_0.pnp8_0.e2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X116 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X117 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X118 vdd_5v0 a_16243_6098# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X119 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X120 s16_ctrl_0.en5_b a_12463_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X121 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X122 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X123 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X124 bg_core_pd_0.bg_npair_slot_0.eb bg_core_pd_0.l2s_n_w10l1_0.g bg_core_pd_0.vpc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X125 a_5236_11780# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X126 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X127 bias_dist_pd_0.l2s_p_w4l1_1.s bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X128 vss_5v0 oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X129 vss_5v0 a_20863_10974# a_20863_11406# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X130 a_6581_14208# dig_in[0] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X131 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X132 a_13303_11406# a_13303_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X133 vdd_3v3 s16_ctrl_0.en5 s16_ctrl_0.en_3v3_b vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X134 a_69920_14592# a_70200_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X135 vdd_5v0 s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.xgate_0.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X136 s16_ctrl_0.xgate_2.ena_b a_20863_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X137 s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.oa vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X138 a_8260_11780# s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X139 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X140 s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X141 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.l2s_p_w12l1nf2_0.s vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X142 s16_ctrl_0.xgate_7.ena_b a_13303_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X143 s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X144 a_14229_12598# s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X145 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X146 vss_5v0 vdd_3v3 dig_out[4] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X147 oa_core_pd_0.l2s_p_w8l1nf2_0.s oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X148 vss_5v0 s16_ctrl_0.s16_mode_0.oa a_8683_6842# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X149 vdd_5v0 a_8683_6098# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X150 a_4903_6098# a_4903_6842# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X151 bg_core_pd_0.bg_npair_slot_0.eb a_61520_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X152 vss_5v0 vss_5v0 bg_core_pd_0.bg_npair_slot_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X153 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X154 vss_5v0 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X155 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X156 vss_5v0 s16_ctrl_0.en_3v3_b s16_ctrl_0.en_3v3 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X157 oa_core_pd_0.vpc oa_core_pd_0.oa_triode_slot_0.vbr oa_core_pd_0.l2s_n_w10l1_1.s vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X158 vss_5v0 a_20863_11406# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X159 a_52840_14592# a_52000_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X160 a_16243_6842# s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X161 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X162 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X163 oa_core_pd_0.vpc oa_core_pd_0.vpc oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X164 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X165 vss_5v0 s16_ctrl_0.s16_mode_0.bs a_4903_6842# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X166 a_9609_4786# a_8683_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X167 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X168 a_4903_6098# a_4903_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X169 a_69360_14592# a_65160_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X170 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X171 a_57880_14592# a_58160_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X172 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_2.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X173 bias_dist_pd_0.iout1 s16_ctrl_0.en5_b bias_dist_pd_0.l2s_p_w4l1_1.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X174 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X175 vss_5v0 oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X176 vss_5v0 s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p a_17169_4786# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X177 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X178 s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X179 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X180 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X181 vss_5v0 s16_ctrl_0.s16_mode_0.ld a_24643_10974# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X182 a_21704_72460# a_21984_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X183 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X184 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X185 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X186 bg_core_pd_0.l2s_n_w10l1_0.g bg_core_pd_0.vpc bg_core_pd_0.pmos_bg_cascodes_0.ca vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X187 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.l2s_p_w4l1_2.s vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X188 a_68800_14592# a_67960_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X189 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X190 a_57320_14592# a_57600_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X191 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X192 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X193 vdd_5v0 a_13389_4786# a_12463_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X194 vdd_5v0 a_8683_6098# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X195 s16_ctrl_0.xgate_0.ena_b a_24643_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X196 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_6581_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X197 bias_dist_pd_0.iout0 s16_ctrl_0.en5 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X198 s16_ctrl_0.bus0 analog_bus0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X199 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X200 a_4228_11780# s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X201 oa_core_pd_0.vpg oa_core_pd_0.vpg oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=4.72p ps=23.68u w=4u l=4u
X202 a_70480_14592# a_70760_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X203 pad_ref_rb_0.bias_tree_rb_0.vbnc pad_ref_rb_0.bias_tree_rb_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=15u
X204 a_23944_72460# a_24224_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X205 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X206 vdd_3v3 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X207 vdd_3v3 dig_in[5] s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X208 vss_5v0 a_8683_6098# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X209 a_26744_72460# a_26464_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X210 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B a_4229_12640# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X211 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X212 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X213 bias_dist_pd_0.l2s_tsn_0.vpcl s16_ctrl_0.bs5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X214 bias_dist_pd_0.ivcm bg_core_pd_0.vpc bias_dist_pd_0.l2s_p_w12l1nf2_0.s vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X215 a_4903_6098# a_4903_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X216 s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.ld vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X217 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X218 vss_5v0 vdd_3v3 dig_out[10] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X219 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X220 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X221 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A a_8261_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X222 a_8683_6842# s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X223 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_7252_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X224 vss_5v0 s16_ctrl_0.s16_mode_0.bd a_13303_10974# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X225 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X226 bg_core_pd_0.l2s_n_w0p5l2_0.g bg_core_pd_0.l2s_n_w10l1_0.g vss_5v0 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X227 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X228 p3_sout_0.d2s_iref s16_ctrl_0.en5_b bias_dist_pd_0.l2s_p_w4l1_0.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X229 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X230 a_64320_14592# a_63480_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X231 vss_5v0 a_16243_6842# a_16243_6098# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X232 a_52840_14592# a_53120_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X233 s16_ctrl_0.vref_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X234 oa_core_pd_0.oa_triode_slot_0.vres oa_core_pd_0.oa_triode_slot_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X235 dig_out[1] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X236 a_4229_12640# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X237 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X238 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X239 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X240 s16_ctrl_0.xgate_7.ena_b a_13303_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X241 vss_5v0 s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p a_14229_12598# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X242 a_66560_14592# a_66840_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X243 a_55640_14592# a_54800_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X244 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X245 vss_5v0 s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.xgate_5.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X246 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X247 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X248 bias_dist_pd_0.l2s_p_w4l1_1.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X249 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X250 vss_5v0 oa_core_pd_0.oa_triode_slot_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X251 s16_an_0_outp s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X252 a_24643_11406# a_24643_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X253 a_22264_72460# a_21984_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X254 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X255 vdd_5v0 a_18009_12598# a_17083_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X256 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X257 a_7588_13760# dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X258 vss_5v0 vss_5v0 bg_core_pd_0.pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X259 s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.bd vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X260 s16_an_0_outn s16_ctrl_0.xgate_0.ena_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X261 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X262 bg_core_pd_0.pmos_bg_cascodes_0.ca bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X263 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X264 a_24504_72460# a_24784_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X265 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_cascodes_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X266 a_17169_4786# a_16243_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X267 s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X268 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X269 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X270 s16_ctrl_0.oa5_b a_8683_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X271 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X272 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X273 a_71040_14592# a_70200_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X274 a_21704_72460# a_21424_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X275 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.l2s_p_w8l1nf2_0.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X276 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X277 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X278 bg_core_pd_0.vpc s16_ctrl_0.bs5_b bias_dist_pd_0.l2s_tsn_0.vpcl vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X279 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X280 a_5829_4786# s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X281 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X282 a_8260_12192# s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X283 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X284 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X285 s16_an_0_vref analog_bus3 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X286 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X287 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X288 vdd_5v0 s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.xgate_5.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X289 vdd_3v3 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X290 vss_5v0 dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X291 a_62080_14592# a_61520_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X292 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X293 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_0.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X294 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X295 a_4565_14208# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X296 vdd_5v0 a_5829_4786# a_4903_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X297 a_26744_72460# a_27024_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X298 vss_5v0 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X299 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_5236_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X300 bias_dist_pd_0.l2s_p_w4l1_1.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X301 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X302 vdd_5v0 a_12463_6098# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X303 vdd_5v0 a_17083_11406# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X304 oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X305 vss_5v0 a_24643_11406# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X306 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y a_8260_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X307 vdd_5v0 a_20863_11406# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X308 a_64880_14592# a_58720_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X309 a_53400_14592# a_53680_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X310 a_17083_11406# a_17083_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X311 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X312 oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X313 a_20863_11406# a_20863_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X314 s16_ctrl_0.xgate_4.ena_b a_17083_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X315 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X316 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.l2s_p_w12l1nf2_0.s vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X317 a_5237_12640# s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X318 bg_core_pd_0.vpg a_61800_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X319 a_25569_12598# a_24643_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X320 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X321 s16_ctrl_0.xgate_2.ena_b a_20863_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X322 oa_core_pd_0.oa_triode_slot_0.vres oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_n_w10l1_1.s vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X323 a_16243_6098# a_16243_6842# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X324 dig_out[7] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X325 vss_5v0 s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.xgate_4.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X326 a_67120_14592# a_66280_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X327 vss_5v0 oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X328 vss_5v0 a_4903_6842# a_4903_6098# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X329 vss_5v0 s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.xgate_2.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X330 a_8260_11780# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X331 pad_ref_rb_0.bias_tree_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X332 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X333 s16_ctrl_0.oa5_b a_8683_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X334 bg_core_pd_0.pmos_bg_cascodes_0.cb bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X335 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X336 vss_5v0 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X337 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X338 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X339 s16_ctrl_0.oa5_b a_8683_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X340 s16_an_0_outp s16_ctrl_0.xgate_2.ena s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X341 a_69360_14592# a_61800_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X342 oa_core_pd_0.l2s_p_w8l1nf2_0.s oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X343 bg_core_pd_0.bg_npair_slot_0.eb bg_core_pd_0.l2s_n_w10l1_0.g bg_core_pd_0.vpc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X344 a_58440_14592# a_54240_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X345 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X346 vss_5v0 s16_ctrl_0.s16_mode_0.rc a_16243_6842# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X347 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X348 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X349 vdd_5v0 a_13303_11406# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X350 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X351 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X352 vdd_5v0 a_12463_6098# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X353 vss_5v0 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X354 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X355 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X356 vss_5v0 a_13303_11406# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X357 a_25064_72460# a_24784_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X358 vdd_5v0 a_21789_12598# a_20863_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X359 s16_ctrl_0.xgate_0.ena_b a_24643_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X360 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X361 s16_ctrl_0.bs5_b a_4903_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X362 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X363 s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X364 a_27304_72460# a_27584_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X365 a_14229_12598# a_13303_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X366 a_5829_4786# a_4903_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X367 vdd_5v0 a_9609_4786# a_8683_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X368 a_7588_13760# s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X369 vdd_5v0 a_4903_6098# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X370 vdd_3v3 dig_in[2] s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X371 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_4229_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X372 a_12463_6098# a_12463_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X373 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X374 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X375 a_24504_72460# a_24224_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X376 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.l2s_p_w8l1nf2_0.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X377 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X378 vdd_5v0 s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.xgate_4.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X379 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X380 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X381 s16_ctrl_0.vcm_rb s16_ctrl_0.xgate_5.ena s16_an_0_vcm vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X382 vdd_5v0 s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.xgate_2.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X383 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X384 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y dig_in[5] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X385 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X386 a_64880_14592# a_65160_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X387 a_21789_12598# a_20863_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X388 s16_ctrl_0.vref_rb s16_ctrl_0.xgate_5.ena s16_an_0_vref vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X389 vdd_3v3 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X390 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X391 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X392 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X393 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X394 a_4229_12976# dig_in[6] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X395 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X396 pad_ref_rb_0.bias_tree_rb_0.ni s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X397 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X398 vss_5v0 a_17083_10974# a_17083_11406# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X399 a_67680_14592# a_66840_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X400 a_56200_14592# a_56480_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X401 a_4565_14208# dig_in[2] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X402 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X403 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X404 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X405 vss_5v0 s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p a_13389_4786# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X406 a_6244_11780# s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X407 a_17083_10974# s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X408 a_64320_14592# a_64600_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X409 a_53400_14592# a_52560_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X410 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_4229_12640# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X411 oa_core_pd_0.l2s_su_oa_0.ms1 s16_ctrl_0.oa5_b oa_core_pd_0.l2s_n_w0p5l2_0.g vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X412 a_20863_10974# s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X413 oa_core_pd_0.oa_triode_slot_0.vres oa_core_pd_0.oa_triode_slot_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X414 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_2.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X415 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X416 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.l2s_p_w2l1_0.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X417 vdd_5v0 a_4903_6098# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X418 a_55640_14592# a_55920_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X419 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X420 a_12463_6098# a_12463_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X421 vss_5v0 a_17083_11406# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X422 s16_ctrl_0.vref_rb pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X423 bg_core_pd_0.vpc s16_ctrl_0.bs5 bias_dist_pd_0.l2s_tsn_0.vpcl vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X424 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X425 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X426 vdd_3v3 s16_ctrl_0.en_3v3_b s16_ctrl_0.en_3v3 vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X427 oa_core_pd_0.l2s_p_w8l1nf2_0.s oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X428 a_22264_72460# a_22544_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X429 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X430 oa_core_pd_0.oa_triode_slot_0.vres oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_n_w10l1_1.s vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X431 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] a_7588_13760# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X432 bias_dist_pd_0.l2s_p_w12l1nf2_0.s bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X433 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X434 s16_ctrl_0.xgate_4.ena_b a_17083_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X435 bias_dist_pd_0.l2s_p_w12l1nf2_0.s bg_core_pd_0.vpc bias_dist_pd_0.ivcm vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X436 vss_5v0 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X437 bias_dist_pd_0.l2s_p_w4l1_0.s bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X438 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X439 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X440 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X441 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X442 bias_dist_pd_0.l2s_p_w4l1_1.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X443 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X444 vss_5v0 a_16243_6098# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X445 a_4903_6842# s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X446 a_71040_14592# a_61240_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X447 a_60120_14592# a_59280_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X448 vss_5v0 s16_ctrl_0.en5_b s16_an_0_vcm vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X449 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B a_8260_12192# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X450 vdd_3v3 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X451 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X452 vss_5v0 a_12463_6842# a_12463_6098# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X453 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X454 s16_ctrl_0.vcm_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X455 bg_core_pd_0.vpg bg_core_pd_0.vpc bg_core_pd_0.pmos_bg_cascodes_0.cb vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X456 bg_core_pd_0.l2s_su_bg_0.ms1m s16_ctrl_0.en5_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X457 bg_core_pd_0.bg_npair_slot_0.ea bg_core_pd_0.l2s_n_w10l1_0.g bg_core_pd_0.l2s_n_w10l1_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X458 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.l2s_p_w4l1_1.s vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X459 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_4565_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X460 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X461 a_17169_4786# s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X462 a_62640_14592# a_60960_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X463 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X464 s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X465 a_27304_72460# a_27024_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X466 a_5237_12976# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X467 vss_5v0 s16_ctrl_0.s16_ls5_4.level_shift_5v_0.in_p a_25569_12598# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X468 vss_5v0 s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p a_5829_4786# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X469 vdd_5v0 a_17169_4786# a_16243_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X470 vss_5v0 s16_ctrl_0.en5_b s16_ctrl_0.en5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X471 a_53960_14592# bg_core_pd_0.vpc vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X472 vdd_5v0 a_24643_11406# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X473 oa_core_pd_0.oa_triode_slot_0.vres oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_n_w10l1_1.s vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X474 a_8260_12192# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X475 vss_5v0 vdd_3v3 dig_out[0] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X476 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y a_5237_12640# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X477 s16_ctrl_0.xgate_5.ena_b a_16243_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X478 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X479 a_13389_4786# s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X480 a_59000_14592# a_59280_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X481 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X482 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X483 oa_core_pd_0.oa_triode_slot_0.vbr oa_core_pd_0.oa_triode_slot_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X484 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X485 oa_core_pd_0.oa_triode_slot_0.vres oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_n_w10l1_1.s vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X486 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X487 a_13389_4786# a_12463_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X488 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_8260_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X489 a_67120_14592# a_67400_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X490 a_56200_14592# a_55360_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X491 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X492 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X493 vss_5v0 vdd_3v3 dig_out[2] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X494 s16_ctrl_0.oa5_b a_8683_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X495 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X496 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X497 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X498 a_5237_12640# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X499 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X500 vss_5v0 oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X501 a_69920_14592# a_68520_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X502 a_58440_14592# a_58720_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X503 s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.bs vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X504 vss_5v0 s16_ctrl_0.s16_mode_0.sb a_17083_10974# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X505 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X506 vdd_5v0 s16_ctrl_0.en5_b s16_ctrl_0.en5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X507 s16_an_0_outp s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X508 s16_ctrl_0.s16_ls5_5.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X509 vss_5v0 s16_ctrl_0.s16_mode_0.lx a_20863_10974# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X510 a_71600_14592# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X511 a_60680_14592# a_59840_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X512 s16_ctrl_0.bs5_b a_4903_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X513 a_25064_72460# a_25344_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X514 oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X515 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X516 s16_ctrl_0.xgate_2.ena_b a_20863_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X517 vdd_5v0 a_18009_12598# a_17083_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X518 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X519 s16_ctrl_0.xgate_5.ena_b a_16243_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X520 vss_5v0 a_27584_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X521 bg_core_pd_0.vpg bg_core_pd_0.l2s_n_w0p5l2_0.g vss_5v0 vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X522 vss_5v0 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X523 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X524 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X525 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_0.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X526 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X527 s16_ctrl_0.xgate_5.ena_b a_16243_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X528 oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X529 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y dig_in[0] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X530 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X531 vss_5v0 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X532 vss_5v0 a_4903_6098# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X533 vss_5v0 s16_ctrl_0.bs5_b s16_ctrl_0.bs5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X534 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X535 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X536 a_12463_6098# a_12463_6842# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X537 vdd_3v3 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X538 vss_5v0 a_20863_11406# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X539 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X540 vdd_5v0 a_25569_12598# a_24643_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X541 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X542 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X543 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.l2s_p_w8l1nf2_0.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X544 a_65440_14592# a_64040_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X545 a_53960_14592# a_54240_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X546 s16_an_0_outn s16_ctrl_0.xgate_2.ena_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X547 s16_ctrl_0.vcm_rb s16_ctrl_0.xgate_5.ena_b s16_an_0_vcm vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X548 bg_core_pd_0.vpg s16_ctrl_0.en5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X549 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X550 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X551 a_5573_14208# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X552 vss_5v0 dig_in[6] a_4229_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X553 a_18009_12598# a_17083_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X554 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X555 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X556 vss_5v0 vdd_3v3 dig_out[6] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X557 a_17169_4786# a_16243_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X558 s16_an_0_outp s16_ctrl_0.xgate_4.ena_b s16_ctrl_0.bus0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X559 vss_5v0 s16_ctrl_0.s16_mode_0.en a_12463_6842# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X560 a_67680_14592# a_67960_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X561 a_56760_14592# a_55920_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X562 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X563 s16_ctrl_0.vref_rb s16_ctrl_0.xgate_5.ena_b s16_an_0_vref vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X564 vss_5v0 dig_in[0] a_6581_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X565 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y a_6244_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X566 a_24643_11406# a_24643_10974# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X567 a_4229_12640# s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X568 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_cascodes_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X569 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X570 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X571 a_23384_72460# a_23104_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X572 vss_5v0 vdd_3v3 dig_out[8] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X573 s16_an_0_outn s16_ctrl_0.xgate_2.ena s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X574 vdd_5v0 s16_ctrl_0.bs5_b s16_ctrl_0.bs5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X575 vdd_5v0 a_5829_4786# a_4903_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X576 a_59000_14592# a_57600_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X577 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X578 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X579 bg_core_pd_0.pmos_bg_cascodes_0.ca bg_core_pd_0.vpc bg_core_pd_0.l2s_n_w10l1_0.g vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X580 bias_dist_pd_0.l2s_p_w4l1_2.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X581 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X582 s16_an_0_outp s16_ctrl_0.xgate_4.ena s16_ctrl_0.bus0 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X583 a_17083_11406# a_17083_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X584 a_6244_11780# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X585 s16_ctrl_0.xgate_0.ena_b a_24643_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X586 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X587 a_20863_11406# a_20863_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X588 oa_core_pd_0.l2s_n_w0p5l2_0.g oa_core_pd_0.oa_triode_slot_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X589 vdd_5v0 a_14229_12598# a_13303_10974# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X590 a_18009_12598# s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X591 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X592 s16_ctrl_0.xgate_4.ena_b a_17083_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X593 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X594 a_22824_72460# a_22544_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X595 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X596 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X597 s16_ctrl_0.xgate_2.ena_b a_20863_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X598 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X599 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X600 bias_dist_pd_0.l2s_p_w12l1nf2_0.s bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X601 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X602 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X603 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X604 dig_out[5] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X605 a_63200_14592# a_63480_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X606 a_52280_14592# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X607 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X608 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X609 vss_5v0 a_16243_6098# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X610 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X611 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X612 bg_core_pd_0.pmos_bg_cascodes_0.cb bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X613 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X614 vss_5v0 bg_core_pd_0.l2s_n_w10l1_0.g vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=10u
X615 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_cascodes_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X616 a_71600_14592# a_70760_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X617 vdd_5v0 pad_ref_rb_0.bias_tree_rb_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=19.2p pd=80.95999u as=19.2p ps=80.95999u w=40u l=2u
X618 a_60120_14592# a_60400_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X619 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.bias_tree_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X620 a_13303_11406# a_13303_10974# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X621 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y dig_in[2] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X622 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X623 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X624 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_1.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X625 vdd_3v3 dig_in[1] s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X626 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_5237_12976# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X627 vss_5v0 a_8683_6842# a_8683_6098# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X628 vss_5v0 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X629 a_62640_14592# a_62920_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X630 a_51720_14592# bg_core_pd_0.bg_npair_slot_0.ea vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X631 bias_dist_pd_0.l2s_p_w4l1_2.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X632 vdd_5v0 a_13303_11406# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X633 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X634 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X635 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs a_4228_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X636 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.pmos_bg_cascodes_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X637 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X638 a_13303_11406# a_13303_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X639 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X640 a_68240_14592# a_67400_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X641 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_8260_12192# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X642 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.l2s_p_w8l1nf2_0.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X643 s16_ctrl_0.xgate_7.ena_b a_13303_11406# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X644 a_56760_14592# a_57040_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X645 s16_ctrl_0.xgate_7.ena_b a_13303_11406# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X646 vss_5v0 s16_ctrl_0.en5 s16_ctrl_0.en_3v3_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X647 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X648 a_21789_12598# a_20863_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X649 a_12463_6842# s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X650 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X651 bias_dist_pd_0.l2s_p_w4l1_2.s bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X652 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X653 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X654 oa_core_pd_0.vpg s16_ctrl_0.oa5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X655 vss_5v0 dig_in[2] a_4565_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X656 oa_core_pd_0.l2s_su_oa_0.ms1 s16_ctrl_0.oa5_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X657 a_5237_12976# dig_in[5] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X658 a_59560_14592# a_58160_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X659 a_5829_4786# a_4903_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X660 vss_5v0 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.xgate_7.ena vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X661 bias_dist_pd_0.ivcm a_20864_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X662 vss_5v0 oa_core_pd_0.oa_triode_slot_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X663 a_4228_11780# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X664 oa_core_pd_0.l2s_n_w10l1_1.s oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.oa_triode_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X665 a_5573_14208# dig_in[1] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X666 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X667 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X668 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X669 a_8261_12976# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X670 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X671 oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X672 a_7252_11780# s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X673 a_9609_4786# a_8683_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X674 pad_ref_rb_0.bias_tree_rb_0.ni pad_ref_rb_0.bias_tree_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X675 vss_5v0 bg_core_pd_0.l2s_n_w10l1_0.g vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=10u
X676 oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.vpc oa_core_pd_0.l2s_p_w8l1nf2_0.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X677 a_16243_6098# a_16243_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X678 a_26184_72460# a_25904_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X679 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_5237_12640# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X680 vss_5v0 a_12463_6098# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X681 oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X682 bg_core_pd_0.pmos_bg_cascodes_0.ca bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X683 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X684 vdd_3v3 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X685 vss_5v0 a_24643_10974# a_24643_11406# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X686 a_22824_72460# a_23104_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X687 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X688 pad_ref_rb_0.bias_tree_rb_0.ni s16_ctrl_0.en5_b bias_dist_pd_0.iout0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X689 vss_5v0 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X690 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X691 s16_ctrl_0.s16_ls5_0.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.rc vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X692 dig_out[11] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X693 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X694 a_60680_14592# a_60960_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X695 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X696 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d bias_dist_pd_0.ivcm pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X697 a_25624_72460# a_25344_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X698 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X699 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X700 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X701 vdd_5v0 a_13389_4786# a_12463_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X702 a_21789_12598# s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X703 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X704 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X705 s16_ctrl_0.xgate_5.ena_b a_16243_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X706 s16_ctrl_0.en5_b a_12463_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X707 a_66000_14592# a_66280_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X708 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X709 vss_5v0 a_24643_11406# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X710 a_55080_14592# a_53680_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X711 vss_5v0 a_4903_6098# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X712 vss_5v0 s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p a_18009_12598# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X713 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X714 oa_core_pd_0.l2s_p_w2l1_0.s oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X715 vdd_5v0 s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.xgate_7.ena vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X716 s16_ctrl_0.s16_ls5_1.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.en vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X717 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X718 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X719 vss_5v0 s16_ctrl_0.s16_ls5_7.level_shift_5v_0.in_p a_21789_12598# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X720 a_63200_14592# a_60400_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X721 pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt bias_dist_pd_0.ivcm pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.BA_d pad_ref_rb_0.vcm_rb_0.pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X722 bg_core_pd_0.bg_npair_slot_0.ea bg_core_pd_0.l2s_n_w10l1_0.g bg_core_pd_0.l2s_n_w10l1_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X723 a_51720_14592# a_52000_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X724 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X725 bias_dist_pd_0.l2s_p_w4l1_0.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X726 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X727 oa_core_pd_0.oa_triode_slot_0.vbr oa_core_pd_0.vpc oa_core_pd_0.l2s_p_w2l1_0.s vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=1u
X728 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X729 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X730 a_16243_6098# a_16243_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X731 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X732 a_65440_14592# a_65720_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X733 a_54520_14592# a_53120_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X734 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_5573_14208# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X735 a_4229_12976# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X736 s16_ctrl_0.s16_ls5_6.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.sb vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X737 vss_5v0 a_13303_10974# a_13303_11406# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X738 vss_5v0 pad_ref_rb_0.bias_tree_rb_0.ni s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X739 a_5236_11780# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X740 vss_5v0 oa_core_pd_0.l2s_p_w8l1nf2_0.d oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X741 s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X742 a_21144_72460# a_20864_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X743 a_13303_10974# s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X744 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X745 a_8683_6098# a_8683_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X746 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X747 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X748 vdd_3v3 dig_in[6] s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X749 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X750 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X751 a_23384_72460# a_23664_70752# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X752 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X753 s16_ctrl_0.en5_b a_12463_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X754 vss_5v0 a_13303_11406# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X755 bias_dist_pd_0.l2s_p_w4l1_0.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X756 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X757 s16_ctrl_0.en5_b a_12463_6098# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X758 vdd_3v3 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X759 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_6244_11780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X760 vdd_5v0 a_24643_11406# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X761 vss_5v0 oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X762 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X763 vdd_5v0 a_17169_4786# a_16243_6842# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X764 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X765 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X766 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X767 bg_core_pd_0.bg_npair_slot_0.eb a_61240_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X768 a_24643_11406# a_24643_10974# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X769 s16_ctrl_0.bs5_b a_4903_6098# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X770 vss_5v0 s16_ctrl_0.s16_ls5_2.level_shift_5v_0.in_p a_9609_4786# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X771 vss_5v0 oa_core_pd_0.l2s_p_w8l1nf2_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X772 oa_core_pd_0.l2s_n_w0p5l2_0.g s16_ctrl_0.oa5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X773 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.l2s_p_w4l1_0.s vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X774 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.level_shift_5v_0.in_p vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X775 s16_ctrl_0.bus1 analog_bus1 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X776 a_63760_14592# a_62920_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X777 a_52280_14592# a_52560_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X778 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X779 bias_dist_pd_0.l2s_p_w4l1_2.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X780 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X781 oa_core_pd_0.vpc oa_core_pd_0.l2s_n_w0p5l2_0.g vss_5v0 vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X782 bg_core_pd_0.l2s_n_w0p5l2_0.g s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X783 dig_out[3] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X784 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X785 vss_5v0 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X786 a_13389_4786# a_12463_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X787 a_8683_6098# a_8683_6842# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X788 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=12u c_length=12u
X789 a_68800_14592# a_69080_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X790 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X791 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X792 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X793 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X794 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A a_7588_13760# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X795 a_66000_14592# a_64600_12884# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X796 vdd_5v0 a_17083_11406# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X797 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
.ends

