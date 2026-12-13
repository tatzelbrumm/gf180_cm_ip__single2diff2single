* NGSPICE file created from slot_16.ext - technology: gf180mcuD

.subckt slot_16 s16_an_0_outp s16_an_0_outn s16_an_0_vcm s16_an_0_vref s16_an_0_vbp
+ s16_an_0_y s16_an_0_x s16_an_0_yc s16_an_0_xc s16_an_1_en_hvd s16_an_1_vfb s16_an_1_vabp
+ s16_an_1_a s16_an_1_vcn2 s16_an_1_b s16_an_1_vabn analog_bus3 analog_bus2 analog_bus1
+ analog_bus0 vbias ibias0 ibias1 dig_out[0] dig_out[1] dig_out[2] dig_out[3] dig_out[4]
+ dig_out[5] dig_out[6] dig_out[7] dig_out[8] dig_out[9] dig_out[10] dig_out[11] dig_in[0]
+ dig_in[1] dig_in[2] dig_in[3] dig_in[4] dig_in[5] dig_in[6] dig_in[7] dig_in[8]
+ dig_in[9] dig_in[10] dig_in[11] dig_in[12] dig_in[13] dig_in[14] dig_in[15] dig_in[16]
+ dig_in[17] dig_in[18] dig_in[19] dig_in[20] dig_in[21] dig_in[22] dig_in[23] reset
+ enable clk vdd_3v3 vss_5v0 vdd_5v0
X0 s16_an_0_vbp s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X1 vss_5v0 a_6280_25905# vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.49708n ps=2.3139m w=1u l=3u
X2 vss_5v0 s16_ctrl_0.s16_ls5_2.in a_12463_6562# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X3 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X4 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X5 vss_5v0 d2s_slot_0.vbn a_6518_21717# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X6 a_17169_4506# a_16243_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X7 bias_dist_pd_0.iout0 s16_ctrl_0.en5_b bias_dist_pd_0.l2s_p_w4l1_2.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X8 pad_ref_rb_0.prs_tail_0.bt bias_dist_pd_0.ivcm pad_ref_rb_0.prs_tubs_0.BA_d pad_ref_rb_0.prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X9 a_14534_23033# d2s_slot_0.rt_u2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X10 oa_core_pd_0.oas_triode_0.vbr oa_core_pd_0.oas_triode_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X11 bias_dist_pd_0.l2s_p_w12l1nf2_0.s bg_core_pd_0.vpc bias_dist_pd_0.ivcm vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X12 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u2 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X13 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_2.A a_6244_11500# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X14 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X15 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X16 vdd_5v0 a_24643_11126# s16_ctrl_0.s16_ls5_4.out_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X17 a_2092_74280# a_3800_74000# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X18 d2s_slot_0.rt_u1 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X19 bg_core_pd_0.bgs_npair_0.g bg_core_pd_0.bgs_npair_0.g bg_core_pd_0.bgs_res_0.ea vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X20 a_4229_12360# s16_ctrl_0.s16_mode_0.std_inv_2_4.Y s16_ctrl_0.s16_mode_0.std_nor2_2_2.B vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X21 d2s_slot_0.rb_u3 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X22 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_3.B s16_ctrl_0.s16_mode_0.std_nor2_2_2.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X23 s16_an_0_vref s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X24 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0.49118n ps=2.48036m w=1u l=4u
X25 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X26 vss_5v0 a_6280_25905# vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=3u
X27 d2s_slot_0.rb_u0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X28 s16_ctrl_0.s16_mode_0.std_nor2_2_6.B s16_ctrl_0.s16_mode_0.std_inv_2_5.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X29 a_51300_6398# a_52140_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X30 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X31 vdd_5v0 d2s_slot_0.vbp s16_an_1_vabn vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=4u
X32 s16_ctrl_0.bus0 s16_ctrl_0.s16_ls5_6.out_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X33 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X34 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.vbn vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X35 s16_an_0_outn s16_ctrl_0.s16_ls5_4.out_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X36 a_13303_11126# a_13303_10694# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X37 s2d_slot_0.s2s_nsw_0.ni s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X38 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X39 a_54660_6398# a_54380_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X40 s16_an_0_vcm analog_bus2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X41 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X42 vdd_5v0 a_5829_4506# a_4903_6562# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X43 oa_core_pd_0.vpg oa_core_pd_0.vpg oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=4.8p ps=23.84u w=4u l=4u
X44 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_4.A s16_ctrl_0.s16_mode_0.std_inv_2_4.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X45 a_54100_6398# a_53820_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X46 vss_5v0 s16_ctrl_0.s16_ls5_7.in s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X47 oa_core_pd_0.vpg s16_ctrl_0.oa5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X48 a_6518_18941# s16_an_0_vcm d2s_slot_0.rb_u1 d2s_slot_0.rb_u1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X49 a_1190_28769# a_1190_28769# vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=4u
X50 a_55780_6398# a_56620_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X51 s16_ctrl_0.s16_ls5_4.out_b a_24643_11126# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X52 pad_ref_rb_0.prs_tmir_0.vbp pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X53 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=24u c_length=12u
X54 vdd_5v0 s2d_slot_0.s2s_lcas_0.vcmfb s2d_slot_0.s2s_lcas_0.dd vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X55 a_8683_5818# a_8683_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X56 vdd_5v0 d2s_slot_0.ls_net1 d2s_slot_0.ls_s1n vdd_5v0 pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X57 a_13303_11126# a_13303_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X58 vdd_5v0 s16_an_0_vbp s2d_slot_0.s2s_btail_0.vbn vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X59 vss_5v0 s2d_slot_0.s2s_bnc_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=3u
X60 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X61 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X62 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.vpc oa_core_pd_0.oas_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X63 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u1 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X64 s16_ctrl_0.s16_mode_0.std_inv_2_2.A enable vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X65 s16_ctrl_0.s16_ls5_6.out_b a_13303_11126# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X66 s16_an_0_outp s16_ctrl_0.s16_ls5_4.out s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X67 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X68 s16_ctrl_0.bus0 s16_ctrl_0.s16_ls5_6.out s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X69 a_21789_12318# a_20863_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X70 vss_5v0 vss_5v0 bg_core_pd_0.bgs_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X71 vss_5v0 s2d_slot_0.s2s_bnc_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=3u
X72 d2s_slot_0.ls_net1 d2s_slot_0.ls_inn vss_5v0 vss_5v0 nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X73 vss_5v0 dig_in[2] a_4565_13928# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X74 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X75 vss_5v0 a_16243_5818# s16_ctrl_0.s16_ls5_3.out_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X76 vss_5v0 a_8683_5818# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X77 bg_core_pd_0.bgs_npair_0.g bg_core_pd_0.vpc bg_core_pd_0.bgs_mirror_0.ca vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X78 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X79 a_1440_18251# s16_an_1_vcn2 d2s_slot_0.l2 vss_5v0 nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=1u
X80 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.l2s_p_w4l1_2.s vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X81 oa_core_pd_0.oas_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X82 s16_an_1_vabn d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=4u
X83 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X84 dig_out[9] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X85 a_5573_13928# dig_in[1] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X86 vss_5v0 a_17083_11126# s16_ctrl_0.s16_ls5_5.out_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X87 s16_an_0_yc s2d_slot_0.s2s_bnc_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X88 s16_ctrl_0.s16_ls5_5.in s16_ctrl_0.s16_mode_0.std_nor2_2_6.B vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X89 s16_ctrl_0.s16_mode_0.std_nor2_2_3.B dig_in[2] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X90 a_60820_6398# bg_core_pd_0.bgs_res_0.eb vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X91 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X92 vss_5v0 s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=0.5352p pd=3.19u as=0 ps=0 w=1.115u l=6u
X93 vss_5v0 d2s_slot_0.en_b d2s_slot_0.iref vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X94 s16_an_0_outn s2d_slot_0.s2s_bnc_0.vbnc s16_an_0_y vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X95 a_2092_73720# a_3800_74000# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X96 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X97 s16_ctrl_0.bs5_b a_4903_5818# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X98 vss_5v0 a_8683_6562# a_8683_5818# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X99 vdd_3v3 dig_in[1] s16_ctrl_0.s16_mode_0.std_inv_2_5.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X100 s16_ctrl_0.s16_mode_0.std_inv_2_6.A s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y a_5237_12696# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X101 a_16243_5818# a_16243_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X102 d2s_slot_0.ni a_39632_17943# d2s_slot_0.iref vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X103 bg_core_pd_0.vpc a_53260_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X104 s16_ctrl_0.s16_mode_0.std_inv_2_5.Y s16_ctrl_0.s16_mode_0.std_inv_2_5.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X105 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_2.A a_4228_11500# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X106 a_55780_6398# a_55500_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X107 a_24643_10694# s16_ctrl_0.s16_ls5_4.in vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X108 vss_5v0 a_24643_10694# a_24643_11126# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X109 vss_5v0 bg_core_pd_0.bgs_npair_0.g vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=10u
X110 pad_ref_rb_0.prs_tgp_0.ni s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X111 s16_ctrl_0.s16_ls5_7.in s16_ctrl_0.s16_mode_0.std_nor2_2_2.B a_7252_11500# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X112 vss_5v0 d2s_slot_0.ni d2s_slot_0.vbp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X113 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X114 a_55220_6398# a_54940_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X115 s16_ctrl_0.s16_ls5_6.out_b a_13303_11126# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X116 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_2.A s16_ctrl_0.s16_ls5_5.in vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X117 vdd_5v0 s2d_slot_0.s2s_lcas_0.vcmfb vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X118 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X119 s16_an_0_outp s16_ctrl_0.s16_ls5_5.out s16_ctrl_0.bus0 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X120 a_53540_6398# a_57740_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X121 a_12463_6562# s16_ctrl_0.s16_ls5_2.in vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X122 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_4.A s16_ctrl_0.s16_mode_0.std_nor2_2_5.B vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X123 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X124 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.l2s_p_w4l1_0.s vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X125 a_25569_12318# a_24643_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X126 a_25569_12318# s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X127 s2d_slot_0.s2s_lcas_0.dd s2d_slot_0.s2s_lcas_0.vcmfb vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X128 s2d_slot_0.s2s_tree_0.vbpc s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X129 bias_dist_pd_0.iout1 s16_ctrl_0.en5_b bias_dist_pd_0.l2s_p_w4l1_1.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X130 a_5237_12696# dig_in[5] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X131 a_5829_4506# a_4903_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X132 vss_5v0 d2s_slot_0.vbn a_6518_18941# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X133 a_12286_64245# s2d_slot_0.s2s_nsw_0.en_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X134 vss_5v0 s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=0.5352p pd=3.19u as=0 ps=0 w=1.115u l=6u
X135 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X136 s16_an_0_outp s16_ctrl_0.s16_ls5_7.out_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X137 a_59700_6398# a_59420_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X138 s16_ctrl_0.en5_b a_12463_5818# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X139 a_2092_74840# a_3800_75120# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X140 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X141 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X142 d2s_slot_0.rb_u0 s16_an_0_vcm a_6518_21717# d2s_slot_0.rb_u0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X143 a_8261_12696# s16_ctrl_0.s16_mode_0.std_nor2_2_3.B s16_ctrl_0.s16_mode_0.std_nor2_2_6.B vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X144 s2d_slot_0.s2s_lcas_0.vcmfb s2d_slot_0.s2s_tree_0.vbpc s2d_slot_0.s2s_lcas_0.dd vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X145 vss_5v0 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X146 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X147 d2s_slot_0.ls_net1 d2s_slot_0.ls_s1n vdd_5v0 vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X148 vdd_5v0 d2s_slot_0.l2 d2s_slot_0.pr vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X149 a_9609_4506# a_8683_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X150 a_7252_11500# s16_ctrl_0.s16_mode_0.std_inv_2_2.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X151 vss_5v0 s16_ctrl_0.oa5_b oa_core_pd_0.oas_su_0.ks vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X152 a_39632_17943# d2s_slot_0.en_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X153 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X154 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X155 d2s_slot_0.rt_u2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X156 d2s_slot_0.ls_s1n d2s_slot_0.ls_net1 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X157 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_3.B a_5237_12360# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X158 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X159 vss_5v0 d2s_slot_0.ni d2s_slot_0.vbp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X160 vdd_5v0 d2s_slot_0.ls_s2n d2s_slot_0.en_b vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X161 a_2092_68680# a_3800_68960# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X162 s16_an_0_outn s2d_slot_0.s2s_tree_0.vbpc s2d_slot_0.s2s_lcas_0.ln vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X163 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X164 oa_core_pd_0.oas_npair_0.vres oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X165 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u3 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X166 s16_ctrl_0.s16_ls5_3.in s16_ctrl_0.s16_mode_0.std_inv_2_6.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X167 vdd_3v3 s16_ctrl_0.en5 s16_ctrl_0.en_3v3_b vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X168 a_60260_6398# a_61940_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X169 vdd_3v3 s16_ctrl_0.s16_ls5_2.in s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X170 a_2092_70360# a_3800_70640# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X171 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X172 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X173 s2d_slot_0.s2s_sink_0.bnx s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.916p pd=13.11u as=2.916p ps=13.11u w=6.075u l=6u
X174 s16_ctrl_0.s16_mode_0.std_inv_2_6.Y s16_ctrl_0.s16_mode_0.std_inv_2_6.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X175 vss_5v0 s16_ctrl_0.s16_ls5_3.in s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X176 s16_an_0_vcm s2d_slot_0.s2s_nsw_0.en_b s16_an_0_outn vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X177 vss_5v0 oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X178 vss_5v0 oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X179 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X180 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X181 vdd_5v0 d2s_slot_0.ls_s1n d2s_slot_0.ls_net1 vdd_5v0 pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X182 vss_5v0 s16_ctrl_0.s16_ls5_4.out_b s16_ctrl_0.s16_ls5_4.out vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X183 pad_ref_rb_0.prs_tgp_0.ni pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X184 vdd_5v0 s2d_slot_0.s2s_tree_0.vbpc vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=2u
X185 s16_ctrl_0.s16_mode_0.std_inv_2_5.A s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y a_5573_13928# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X186 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y s16_ctrl_0.s16_ls5_3.in vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X187 s2d_slot_0.s2s_btail_0.vbn s2d_slot_0.s2s_bnc_0.vbnc s2d_slot_0.s2s_sink_0.bnx vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X188 vdd_5v0 d2s_slot_0.en_b a_39632_17943# vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X189 vss_5v0 vdd_3v3 dig_out[4] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X190 a_52980_6398# a_54380_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X191 a_14534_19113# d2s_slot_0.rb_u2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X192 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_6.A s16_ctrl_0.s16_mode_0.std_inv_2_6.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X193 s16_ctrl_0.s16_ls5_1.in s16_ctrl_0.s16_ls5_0.in vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X194 a_63900_6398# a_63620_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X195 vss_5v0 a_13303_10694# a_13303_11126# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X196 oa_core_pd_0.oas_npair_0.vres oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X197 a_14534_20793# d2s_slot_0.rb_u3 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X198 vdd_5v0 a_21789_12318# a_20863_10694# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X199 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X200 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X201 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_0.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X202 s16_an_1_vcn2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X203 vdd_5v0 a_13389_4506# a_12463_6562# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X204 vss_5v0 bg_core_pd_0.bgs_npair_0.g vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=10u
X205 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_y vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X206 s16_an_0_outn vss_5v0 cap_nmos_06v0 c_width=10u c_length=10u
X207 vss_5v0 s16_ctrl_0.en_3v3_b s16_ctrl_0.en_3v3 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X208 vdd_5v0 s16_ctrl_0.oa5_b s16_ctrl_0.oa5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X209 vss_5v0 a_6280_25905# vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=3u
X210 s16_ctrl_0.s16_mode_0.std_inv_2_5.A s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X211 a_56340_6398# a_56060_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X212 a_6280_25905# d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X213 a_8683_5818# a_8683_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X214 s16_ctrl_0.s16_ls5_3.out_b a_16243_5818# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X215 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X216 vss_5v0 a_24643_11126# s16_ctrl_0.s16_ls5_4.out_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X217 bias_dist_pd_0.l2s_tsn_0.vpcl s16_ctrl_0.bs5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X218 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_2.A s16_ctrl_0.s16_ls5_3.in vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X219 a_14229_12318# a_13303_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X220 a_57460_6398# a_58860_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X221 a_14229_12318# s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X222 s16_an_0_vbp s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X223 vss_5v0 s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=0.5352p pd=3.19u as=0 ps=0 w=1.115u l=6u
X224 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X225 vss_5v0 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X226 vss_5v0 a_4903_5818# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X227 s16_an_0_x s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X228 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X229 d2s_slot_0.rt_u1 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X230 s16_ctrl_0.s16_ls5_6.in s16_ctrl_0.s16_mode_0.std_nor2_2_3.B a_5236_11500# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X231 vdd_5v0 s16_ctrl_0.s16_ls5_6.out_b s16_ctrl_0.s16_ls5_6.out vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X232 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y s16_ctrl_0.s16_ls5_2.in vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X233 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X234 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X235 a_56900_6398# a_58300_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X236 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_y vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X237 a_2092_71480# a_3800_71760# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X238 pad_ref_rb_0.prs_tmir_0.vbp pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X239 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_2.A s16_ctrl_0.s16_ls5_1.in vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X240 vss_5v0 s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.916p pd=13.11u as=0 ps=0 w=6.075u l=6u
X241 d2s_slot_0.l2 s16_an_1_vcn2 a_1440_18251# vss_5v0 nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=1u
X242 s16_ctrl_0.s16_mode_0.std_inv_2_1.A s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X243 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X244 d2s_slot_0.pr a_1190_28769# s16_an_1_a vdd_5v0 pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X245 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_2.B s16_ctrl_0.s16_ls5_7.in vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X246 s16_an_0_outn s16_ctrl_0.en_3v3 s16_an_0_vcm vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X247 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X248 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_1.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X249 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X250 a_14534_21913# d2s_slot_0.rt_u1 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X251 a_4229_12696# s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_inv_2_1.A vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X252 vdd_5v0 a_16243_5818# s16_ctrl_0.s16_ls5_3.out_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X253 a_60540_6398# bg_core_pd_0.bgs_res_0.eb vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X254 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y s16_ctrl_0.s16_ls5_5.in vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X255 s16_an_1_vabp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X256 a_24643_11126# a_24643_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X257 s16_ctrl_0.bs5_b a_4903_5818# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X258 a_5236_11500# s16_ctrl_0.s16_mode_0.std_inv_2_2.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X259 vss_5v0 s2d_slot_0.s2s_bnc_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=3u
X260 d2s_slot_0.pl d2s_slot_0.l2 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X261 vss_5v0 d2s_slot_0.vbn a_6518_21717# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X262 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y s16_ctrl_0.s16_ls5_0.in vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X263 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_0.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X264 a_13303_11126# a_13303_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X265 vdd_5v0 s2d_slot_0.s2s_tree_0.vbpc s2d_slot_0.s2s_tree_0.vbpc vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=6u
X266 oa_core_pd_0.oas_npair_0.vres oa_core_pd_0.oas_triode_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X267 s16_an_1_vabp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X268 s16_an_1_vcn2 s16_an_1_vcn2 a_39632_23379# vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=2u
X269 vss_5v0 s2d_slot_0.s2s_bnc_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=3u
X270 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_x vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X271 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X272 vdd_5v0 d2s_slot_0.en_b a_39632_17943# vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X273 a_59700_6398# a_62500_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X274 a_8260_11500# s16_ctrl_0.s16_mode_0.std_nor2_2_5.B s16_ctrl_0.s16_ls5_4.in vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X275 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=1.92p pd=8.96u as=0 ps=0 w=4u l=1u
X276 a_14534_21913# a_21922_20233# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X277 s16_ctrl_0.s16_ls5_6.out_b a_13303_11126# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X278 d2s_slot_0.ls_s2n d2s_slot_0.ls_s1n vdd_5v0 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X279 vdd_3v3 dig_in[6] s16_ctrl_0.s16_mode_0.std_inv_2_1.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X280 s16_ctrl_0.bus0 analog_bus0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X281 s16_ctrl_0.s16_mode_0.std_nor2_2_2.B s16_ctrl_0.s16_mode_0.std_nor2_2_3.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X282 vss_5v0 s16_ctrl_0.s16_ls5_4.in a_24643_10694# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X283 a_2092_72600# a_3800_72880# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X284 a_14534_19113# a_21922_19113# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X285 bg_core_pd_0.bgs_n3_0.ks bg_core_pd_0.bgs_npair_0.g vss_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=1u
X286 d2s_slot_0.ni d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X287 d2s_slot_0.en_b d2s_slot_0.ls_s2n vdd_5v0 vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X288 vss_5v0 dig_in[3] s16_ctrl_0.s16_mode_0.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X289 bg_core_pd_0.vpc bg_core_pd_0.bgs_npair_0.g bg_core_pd_0.bgs_res_0.eb vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X290 pad_ref_rb_0.prs_tubs_0.BA_d bias_dist_pd_0.ivcm pad_ref_rb_0.prs_tail_0.bt pad_ref_rb_0.prs_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X291 s16_an_0_vbp s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X292 bias_dist_pd_0.l2s_p_w12l1nf2_0.s bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X293 d2s_slot_0.rb_u2 s16_an_1_vfb a_6518_21717# d2s_slot_0.rb_u2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X294 bias_dist_pd_0.l2s_p_w4l1_2.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X295 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X296 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u2 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X297 a_6518_18941# s16_an_0_vcm d2s_slot_0.rt_u2 d2s_slot_0.rt_u2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X298 a_39632_17943# d2s_slot_0.en_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X299 vss_5v0 d2s_slot_0.ls_s2n d2s_slot_0.en_b vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X300 a_57460_6398# a_57180_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X301 vss_5v0 a_13303_11126# s16_ctrl_0.s16_ls5_6.out_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X302 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X303 bg_core_pd_0.bgs_n3_0.ks s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X304 s16_an_0_xc s2d_slot_0.s2s_bnc_0.vbnc s2d_slot_0.s2s_lcas_0.vcmfb vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X305 a_59140_6398# a_59980_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X306 s16_an_0_yc s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X307 s16_an_0_y s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X308 d2s_slot_0.ni d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X309 s16_ctrl_0.s16_mode_0.std_inv_2_4.Y s16_ctrl_0.s16_mode_0.std_inv_2_4.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X310 vdd_3v3 dig_in[3] s16_ctrl_0.s16_mode_0.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X311 vss_5v0 s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.916p pd=13.11u as=0 ps=0 w=6.075u l=6u
X312 s16_an_1_vabp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X313 s16_an_0_outp s2d_slot_0.s2s_bnc_0.vbnc s16_an_0_x vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X314 s16_an_0_outp s2d_slot_0.s2s_tree_0.vbpc s2d_slot_0.s2s_lcas_0.lp vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X315 vdd_5v0 d2s_slot_0.ls_s1n d2s_slot_0.ls_s2n vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X316 vdd_5v0 s16_an_0_vbp s16_an_0_vbp vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X317 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.oas_mirror_0.c2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X318 vdd_5v0 a_17169_4506# a_16243_6562# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X319 a_58580_6398# a_59420_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X320 bg_core_pd_0.bgs_mirror_0.ca bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X321 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X322 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_1.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X323 d2s_slot_0.rt_u1 s16_ctrl_0.vinn a_6518_21717# d2s_slot_0.rt_u1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X324 vdd_5v0 a_17083_11126# s16_ctrl_0.s16_ls5_5.out_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X325 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X326 a_2092_69800# a_3800_69520# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X327 bg_core_pd_0.vpc s16_ctrl_0.bs5_b bias_dist_pd_0.l2s_tsn_0.vpcl vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X328 s16_an_1_vabp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X329 vss_5v0 vdd_3v3 dig_out[10] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X330 vdd_5v0 a_20863_11126# s16_ctrl_0.s16_ls5_7.out_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X331 s16_ctrl_0.vref_rb pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=6u
X332 s2d_slot_0.s2s_bnc_0.vbnc s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X333 vss_5v0 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y a_9609_4506# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X334 a_17083_11126# a_17083_10694# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X335 vss_5v0 s16_ctrl_0.s16_ls5_0.in s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X336 bg_core_pd_0.bgs_mirror_0.ca bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X337 vdd_5v0 a_25569_12318# a_24643_10694# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X338 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X339 vdd_3v3 enable s16_ctrl_0.s16_mode_0.std_inv_2_2.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X340 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X341 vss_5v0 d2s_slot_0.vbn a_6518_18941# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X342 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp pad_ref_rb_0.prs_tmir_0.vbnc vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X343 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X344 a_60820_6398# a_61380_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X345 a_6581_13928# s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_inv_2_4.A vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X346 a_18009_12318# a_17083_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X347 s16_an_0_y s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X348 oa_core_pd_0.oas_su_0.ms1 s16_ctrl_0.oa5_b oa_core_pd_0.oas_su_0.ks vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X349 s16_an_0_outp s16_ctrl_0.s16_ls5_4.out_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X350 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X351 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u1 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X352 dig_out[1] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X353 a_13389_4506# a_12463_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X354 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_3.B s16_ctrl_0.s16_ls5_6.in vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X355 s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.prs_tail_0.bt pad_ref_rb_0.prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X356 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X357 a_61100_6398# bg_core_pd_0.vpg vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X358 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_xc vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X359 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_y vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X360 s16_ctrl_0.en_3v3 s16_ctrl_0.en_3v3 a_37524_27943# vss_5v0 nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X361 s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X362 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X363 d2s_slot_0.vbn d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X364 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_inv_2_4.A vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X365 a_62780_6398# a_63620_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X366 vss_5v0 s16_ctrl_0.s16_ls5_6.in a_13303_10694# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X367 pad_ref_rb_0.prs_tmir_0.vbp pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X368 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X369 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X370 vdd_5v0 a_8683_5818# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X371 s16_ctrl_0.s16_ls5_4.out_b a_24643_11126# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X372 vss_5v0 d2s_slot_0.en_b d2s_slot_0.ed_x vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X373 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X374 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X375 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_0.Y a_7588_13480# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X376 a_55220_6398# a_56060_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X377 a_4228_11500# s16_ctrl_0.s16_ls5_0.in s16_ctrl_0.s16_ls5_1.in vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X378 a_2092_72600# a_3800_72320# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X379 a_58580_6398# a_58300_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X380 vss_5v0 s16_ctrl_0.oa5_b s16_ctrl_0.oa5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X381 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X382 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X383 s2d_slot_0.s2s_lcas_0.lp s2d_slot_0.s2s_lcas_0.vcmfb vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X384 vss_5v0 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y a_14229_12318# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X385 bg_core_pd_0.bgs_su_0.ms1m s16_ctrl_0.en5_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X386 vss_5v0 vss_5v0 bg_core_pd_0.bgs_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X387 vss_5v0 s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X388 oa_core_pd_0.oas_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X389 a_58020_6398# a_57740_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X390 s16_ctrl_0.s16_ls5_5.in s16_ctrl_0.s16_mode_0.std_inv_2_2.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X391 vss_5v0 vss_5v0 bg_core_pd_0.bgs_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X392 vdd_5v0 s2d_slot_0.s2s_lcas_0.vcmfb s2d_slot_0.s2s_lcas_0.lp vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X393 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_yc vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X394 a_14534_23033# a_21922_19113# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X395 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_inv_2_6.A vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X396 s16_ctrl_0.s16_mode_0.std_nor2_2_5.B s16_ctrl_0.s16_mode_0.std_inv_2_4.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X397 s16_an_0_outp vss_5v0 cap_nmos_06v0 c_width=10u c_length=10u
X398 oa_core_pd_0.oas_npair_0.vres oa_core_pd_0.oas_triode_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X399 s16_an_1_en_hvd d2s_slot_0.en_bd vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X400 s16_ctrl_0.s16_ls5_2.in s16_ctrl_0.s16_mode_0.std_inv_2_2.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X401 vss_5v0 s2d_slot_0.s2s_bnc_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=3u
X402 a_4903_5818# a_4903_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X403 s16_an_0_x s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X404 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X405 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X406 vss_5v0 dig_in[5] a_5237_12696# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X407 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y s16_ctrl_0.s16_ls5_7.in vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X408 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X409 d2s_slot_0.rb_u3 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X410 vdd_5v0 a_14229_12318# a_13303_10694# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X411 bg_core_pd_0.bgs_mirror_0.cb bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X412 d2s_slot_0.rb_u0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X413 s16_ctrl_0.s16_ls5_4.out_b a_24643_11126# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X414 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X415 vss_5v0 d2s_slot_0.ls_s1n d2s_slot_0.ls_s2n vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X416 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.bgs_mirror_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X417 bias_dist_pd_0.l2s_p_w12l1nf2_0.s bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X418 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X419 s16_ctrl_0.s16_mode_0.std_nor2_2_6.B s16_ctrl_0.s16_mode_0.std_nor2_2_3.B a_8261_12696# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X420 vdd_5v0 a_16243_5818# s16_ctrl_0.s16_ls5_3.out_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X421 bg_core_pd_0.vpg s16_ctrl_0.en5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X422 oa_core_pd_0.vpc oa_core_pd_0.vpc oa_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X423 a_60260_6398# a_59980_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X424 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_2.A a_7252_11500# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X425 s16_an_0_xc s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X426 s16_an_0_outp s16_ctrl_0.en_3v3 s16_an_0_vcm vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X427 s16_an_0_vref analog_bus3 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X428 s16_ctrl_0.s16_ls5_5.out_b a_17083_11126# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X429 s16_ctrl_0.vref_rb vss_5v0 cap_nmos_06v0_b c_width=36u c_length=18u
X430 s16_an_0_yc s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X431 s16_an_0_outn s2d_slot_0.s2s_tree_0.vbpc s2d_slot_0.s2s_lcas_0.ln vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X432 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X433 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X434 vss_5v0 oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X435 vss_5v0 d2s_slot_0.ls_s2n d2s_slot_0.en_b vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X436 a_62780_6398# a_62500_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X437 vss_5v0 a_12463_5818# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X438 a_2092_73720# a_3800_73440# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X439 s16_an_0_xc s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X440 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_2.A s16_ctrl_0.s16_ls5_2.in vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X441 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u3 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X442 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_3.B s16_ctrl_0.s16_mode_0.std_nor2_2_5.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X443 a_62220_6398# a_61940_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X444 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u0 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X445 vdd_3v3 s16_ctrl_0.s16_ls5_4.in s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X446 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X447 a_63340_6398# a_64740_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X448 s16_ctrl_0.s16_ls5_6.out_b a_13303_11126# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X449 a_8260_11912# s16_ctrl_0.s16_mode_0.std_inv_2_6.Y s16_ctrl_0.s16_ls5_3.in vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X450 s2d_slot_0.s2s_lcas_0.vcmfb s2d_slot_0.s2s_tree_0.vbpc s2d_slot_0.s2s_lcas_0.dd vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X451 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X452 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X453 d2s_slot_0.rt_u3 s16_an_1_vfb a_6518_21717# d2s_slot_0.rt_u3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X454 s16_ctrl_0.vref_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X455 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X456 d2s_slot_0.vbn d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X457 vss_5v0 d2s_slot_0.vbn a_6518_18941# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X458 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_y vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X459 d2s_slot_0.rt_u3 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X460 a_8261_12696# s16_ctrl_0.s16_mode_0.std_inv_2_5.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X461 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp pad_ref_rb_0.prs_tmir_0.vbnc vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X462 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X463 d2s_slot_0.rt_u0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X464 a_56340_6398# a_57180_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X465 a_9609_4506# s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X466 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X467 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X468 a_66700_6398# a_66420_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X469 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X470 s2d_slot_0.s2s_lcas_0.ln s2d_slot_0.s2s_lcas_0.vcmfb vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X471 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X472 a_39632_23379# a_39632_23379# a_39632_22859# vss_5v0 nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=2u
X473 vss_5v0 vss_5v0 bg_core_pd_0.bgs_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X474 a_24643_11126# a_24643_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X475 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X476 d2s_slot_0.ni d2s_slot_0.en_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X477 vdd_5v0 a_9609_4506# a_8683_6562# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X478 bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.l2s_p_w4l1_1.s vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X479 a_6518_18941# a_6280_25905# s16_an_1_b vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X480 d2s_slot_0.ls_inn s16_ctrl_0.en_3v3 vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X481 a_59140_6398# a_58860_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X482 a_20863_11126# a_20863_10694# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X483 vdd_5v0 a_18009_12318# a_17083_10694# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X484 vdd_5v0 s2d_slot_0.s2s_lcas_0.vcmfb s2d_slot_0.s2s_lcas_0.ln vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X485 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X486 dig_out[7] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X487 a_2092_74840# a_3800_74560# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X488 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X489 s16_ctrl_0.s16_ls5_3.in s16_ctrl_0.s16_mode_0.std_inv_2_2.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X490 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_yc vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X491 s16_an_1_vabn d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X492 vdd_3v3 d2s_slot_0.ls_inn d2s_slot_0.ls_inp vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X493 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X494 a_6518_18941# s16_an_0_vcm d2s_slot_0.rb_u3 d2s_slot_0.rb_u3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X495 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_1.A s16_ctrl_0.s16_ls5_0.in vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X496 a_6518_21717# s16_an_0_vcm d2s_slot_0.rb_u0 d2s_slot_0.rb_u0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X497 a_39632_17943# d2s_slot_0.en_b vss_5v0 vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X498 s16_ctrl_0.vref_rb s16_ctrl_0.s16_ls5_3.out_b s16_an_0_vref vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X499 s16_an_0_outp s16_ctrl_0.s16_ls5_5.out_b s16_ctrl_0.bus0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X500 vss_5v0 dig_in[1] a_5573_13928# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X501 s16_ctrl_0.s16_ls5_1.in s16_ctrl_0.s16_mode_0.std_inv_2_2.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X502 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X503 s16_ctrl_0.vref_rb pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=6u
X504 vss_5v0 s16_ctrl_0.en_3v3 s2d_slot_0.s2s_nsw_0.en_b vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X505 vdd_5v0 s16_an_0_vbp s2d_slot_0.s2s_bnc_0.vbnc vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X506 d2s_slot_0.ls_inn s16_ctrl_0.en_3v3 vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X507 vss_5v0 a_20863_10694# a_20863_11126# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X508 s16_an_0_vcm s2d_slot_0.s2s_nsw_0.en_b s16_an_0_outp vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X509 a_6581_13928# dig_in[0] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X510 bg_core_pd_0.bgs_res_0.e2 a_61380_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X511 pad_ref_rb_0.prs_tgp_0.ni pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X512 vss_5v0 oa_core_pd_0.oas_triode_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X513 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u3 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X514 s16_ctrl_0.s16_mode_0.std_inv_2_5.A dig_in[1] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X515 s16_ctrl_0.s16_ls5_7.in s16_ctrl_0.s16_mode_0.std_nor2_2_2.B vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X516 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X517 a_70060_6398# a_70900_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X518 vss_5v0 d2s_slot_0.ls_inn d2s_slot_0.ls_inp vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X519 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X520 vdd_3v3 dig_in[0] s16_ctrl_0.s16_mode_0.std_inv_2_4.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X521 vdd_5v0 s16_ctrl_0.s16_ls5_3.out_b s16_ctrl_0.s16_ls5_3.out vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X522 vdd_3v3 s16_ctrl_0.s16_ls5_6.in s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X523 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X524 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.vbp vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X525 a_63340_6398# a_63060_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X526 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X527 d2s_slot_0.pl a_1190_28769# d2s_slot_0.l2 vdd_5v0 pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X528 vdd_5v0 a_8683_5818# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X529 s16_ctrl_0.oa5_b a_8683_5818# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X530 s16_an_0_x s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X531 a_14534_20793# a_21922_20793# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X532 vdd_3v3 s16_ctrl_0.s16_ls5_1.in s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X533 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_2.A a_5236_11500# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X534 vdd_5v0 a_17083_11126# s16_ctrl_0.s16_ls5_5.out_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X535 vss_5v0 d2s_slot_0.ni s16_an_1_vabp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X536 a_65020_6398# a_65860_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X537 bias_dist_pd_0.l2s_p_w4l1_2.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X538 s16_ctrl_0.vcm_rb s16_ctrl_0.s16_ls5_3.out s16_an_0_vcm vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X539 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X540 oa_core_pd_0.oas_su_0.ks oa_core_pd_0.oas_triode_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=1u
X541 vss_5v0 s16_ctrl_0.s16_ls5_2.in s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X542 vss_5v0 a_24643_11126# s16_ctrl_0.s16_ls5_4.out_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X543 oa_core_pd_0.oas_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X544 s16_ctrl_0.s16_ls5_4.in s16_ctrl_0.s16_mode_0.std_nor2_2_5.B a_8260_11500# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X545 vdd_5v0 a_20863_11126# s16_ctrl_0.s16_ls5_7.out_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X546 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X547 a_1440_18251# s16_an_1_vcn2 d2s_slot_0.l2 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=1u
X548 a_63900_6398# a_65300_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X549 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X550 s16_ctrl_0.s16_mode_0.std_inv_2_1.A dig_in[6] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X551 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_4.Y s16_ctrl_0.s16_mode_0.std_nor2_2_2.B vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X552 a_67820_6398# a_67540_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X553 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y s16_ctrl_0.s16_ls5_3.in vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X554 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_2.A s16_ctrl_0.s16_ls5_7.in vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X555 pad_ref_rb_0.prs_tmir_0.vbnc pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X556 s16_an_0_yc s2d_slot_0.s2s_bnc_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X557 bg_core_pd_0.vpc s16_ctrl_0.bs5 bias_dist_pd_0.l2s_tsn_0.vpcl vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X558 s16_an_0_y s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X559 bias_dist_pd_0.l2s_p_w4l1_0.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X560 s16_ctrl_0.s16_mode_0.std_inv_2_0.Y dig_in[3] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X561 a_8683_5818# a_8683_6562# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X562 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X563 a_12286_64245# s2d_slot_0.s2s_nsw_0.en_b s16_ctrl_0.en_3v3 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X564 s16_an_0_outn s2d_slot_0.s2s_bnc_0.vbnc s16_an_0_y vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X565 oa_core_pd_0.oas_npair_0.vres oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X566 vss_5v0 d2s_slot_0.ni d2s_slot_0.ni vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X567 a_4903_5818# a_4903_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X568 s16_ctrl_0.en5_b a_12463_5818# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X569 s16_ctrl_0.bs5_b a_4903_5818# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X570 vdd_5v0 s2d_slot_0.s2s_lcas_0.vcmfb vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X571 s2d_slot_0.s2s_nsw_0.en_b vss_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=50u
X572 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X573 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X574 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X575 s16_ctrl_0.s16_mode_0.std_inv_2_0.Y dig_in[3] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X576 vss_5v0 s16_ctrl_0.s16_ls5_5.out_b s16_ctrl_0.s16_ls5_5.out vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X577 a_2092_68680# a_3800_68400# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X578 a_2092_70360# a_3800_70080# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X579 vdd_5v0 s16_ctrl_0.s16_ls5_4.out_b s16_ctrl_0.s16_ls5_4.out vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X580 s16_ctrl_0.s16_ls5_7.out_b a_20863_11126# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X581 vss_5v0 s16_ctrl_0.s16_ls5_7.out_b s16_ctrl_0.s16_ls5_7.out vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X582 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X583 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y s16_ctrl_0.s16_ls5_1.in vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X584 a_8260_11500# s16_ctrl_0.s16_mode_0.std_inv_2_2.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X585 s16_ctrl_0.oa5_b a_8683_5818# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X586 s2d_slot_0.s2s_btail_0.vbn s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X587 vss_5v0 d2s_slot_0.ni s16_an_1_vabp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X588 vss_5v0 d2s_slot_0.ls_inn d2s_slot_0.ls_net1 vss_5v0 nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X589 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y s16_ctrl_0.s16_ls5_2.in vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X590 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y s16_ctrl_0.s16_ls5_5.in vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X591 vss_5v0 s16_ctrl_0.s16_ls5_1.in a_8683_6562# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X592 s16_ctrl_0.vref_rb pad_ref_rb_0.prs_tmir_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X593 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X594 a_4903_5818# a_4903_6562# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X595 s2d_slot_0.s2s_bnc_0.vbnc s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X596 vdd_5v0 d2s_slot_0.vbp s16_an_1_vcn2 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X597 vss_5v0 s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=0.5352p pd=3.19u as=0 ps=0 w=1.115u l=6u
X598 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X599 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_4.A s16_ctrl_0.s16_mode_0.std_inv_2_4.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X600 s16_an_0_outn s16_ctrl_0.s16_ls5_4.out s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X601 s16_ctrl_0.bus1 s16_ctrl_0.s16_ls5_6.out s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X602 s16_ctrl_0.s16_mode_0.std_inv_2_2.A enable vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X603 vss_5v0 d2s_slot_0.ls_inp d2s_slot_0.ls_s1n vss_5v0 nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X604 vss_5v0 s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X605 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.oas_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X606 bias_dist_pd_0.l2s_p_w4l1_1.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X607 a_39632_22859# a_39632_22859# vss_5v0 vss_5v0 nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=2u
X608 vss_5v0 a_20863_11126# s16_ctrl_0.s16_ls5_7.out_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X609 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X610 s16_ctrl_0.s16_mode_0.std_inv_2_4.A s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y a_6581_13928# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X611 a_64460_6398# a_64180_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X612 vdd_5v0 a_12463_5818# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X613 a_16243_6562# s16_ctrl_0.s16_ls5_3.in vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X614 s16_ctrl_0.s16_ls5_6.in s16_ctrl_0.s16_mode_0.std_nor2_2_3.B vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X615 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X616 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X617 vss_5v0 d2s_slot_0.vbn a_6518_21717# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X618 a_66140_6398# a_66980_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X619 s16_an_0_outn s16_ctrl_0.s16_ls5_5.out_b s16_ctrl_0.bus1 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X620 vss_5v0 a_13303_11126# s16_ctrl_0.s16_ls5_6.out_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X621 a_14534_20233# d2s_slot_0.rb_u1 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X622 bg_core_pd_0.vpc bg_core_pd_0.bgs_npair_0.g bg_core_pd_0.bgs_res_0.eb vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X623 s16_ctrl_0.vref_rb pad_ref_rb_0.prs_tmir_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X624 d2s_slot_0.pr d2s_slot_0.l2 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X625 vss_5v0 s16_ctrl_0.s16_ls5_0.in a_4903_6562# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X626 s16_ctrl_0.s16_mode_0.std_inv_2_4.A s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X627 a_9609_4506# a_8683_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X628 s16_ctrl_0.s16_ls5_4.out_b a_24643_11126# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X629 a_2092_71480# a_3800_71200# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X630 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X631 a_65580_6398# a_66420_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X632 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X633 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X634 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X635 a_61100_6398# a_68660_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X636 a_17083_10694# s16_ctrl_0.s16_ls5_5.in vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X637 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X638 vss_5v0 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y a_17169_4506# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X639 a_20863_10694# s16_ctrl_0.s16_ls5_7.in vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X640 vdd_3v3 s16_ctrl_0.en_3v3_b s16_ctrl_0.en_3v3 vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X641 vss_5v0 pad_ref_rb_0.prs_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X642 vss_5v0 s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=0.5352p pd=3.19u as=0 ps=0 w=1.115u l=6u
X643 s16_ctrl_0.s16_ls5_0.in s16_ctrl_0.s16_mode_0.std_inv_2_1.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X644 pad_ref_rb_0.prs_tgp_0.ni pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X645 s2d_slot_0.s2s_btail_0.vbn s2d_slot_0.s2s_bnc_0.vbnc s2d_slot_0.s2s_sink_0.bnx vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X646 a_1190_28769# d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X647 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_2.A s16_ctrl_0.s16_ls5_6.in vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X648 s16_ctrl_0.vcm_rb pad_ref_rb_0.prs_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X649 a_6518_21717# s16_ctrl_0.vinn d2s_slot_0.rt_u1 d2s_slot_0.rt_u1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X650 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X651 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X652 bias_dist_pd_0.ivcm a_3800_68400# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X653 vss_5v0 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X654 s2d_slot_0.s2s_lcas_0.dd s2d_slot_0.s2s_lcas_0.vcmfb vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X655 s16_ctrl_0.s16_mode_0.std_inv_2_6.A s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X656 s16_an_0_outn s16_ctrl_0.s16_ls5_5.out s16_ctrl_0.bus1 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X657 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp pad_ref_rb_0.prs_tail_0.bt vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X658 a_6518_21717# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X659 s16_ctrl_0.s16_mode_0.std_inv_2_5.Y s16_ctrl_0.s16_mode_0.std_inv_2_5.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X660 vdd_5v0 a_13389_4506# a_12463_6562# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X661 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_5.B s16_ctrl_0.s16_ls5_4.in vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X662 s16_ctrl_0.vcm_rb pad_ref_rb_0.prs_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X663 a_21789_12318# a_20863_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X664 oa_core_pd_0.oas_triode_0.vbr oa_core_pd_0.oas_triode_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X665 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.oas_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X666 a_14534_19673# d2s_slot_0.rb_u0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X667 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X668 a_14534_21353# d2s_slot_0.rt_u3 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X669 d2s_slot_0.rt_u3 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X670 d2s_slot_0.rt_u0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X671 d2s_slot_0.en_b d2s_slot_0.ls_s2n vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X672 oa_core_pd_0.oas_su_0.ms1 s16_ctrl_0.oa5_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X673 bias_dist_pd_0.l2s_p_w4l1_2.s bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X674 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_5.A s16_ctrl_0.s16_mode_0.std_inv_2_5.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X675 a_60540_6398# a_70340_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X676 s16_an_1_en_hvd d2s_slot_0.en_bd vdd_5v0 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X677 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X678 a_1440_18251# s16_an_1_vabn d2s_slot_0.l1 vss_5v0 nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=1u
X679 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X680 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X681 vdd_5v0 d2s_slot_0.ls_s2n d2s_slot_0.en_b vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X682 s16_an_1_b a_6280_25905# a_6518_18941# vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X683 d2s_slot_0.vbp d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X684 vss_5v0 s16_ctrl_0.en5_b s16_an_0_vcm vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X685 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X686 a_62220_6398# a_63060_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X687 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X688 a_65580_6398# a_65300_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X689 vss_5v0 s16_ctrl_0.s16_ls5_3.out_b s16_ctrl_0.s16_ls5_3.out vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X690 a_6244_11500# s16_ctrl_0.s16_mode_0.std_nor2_2_6.B s16_ctrl_0.s16_ls5_5.in vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X691 vdd_3v3 dig_in[5] s16_ctrl_0.s16_mode_0.std_inv_2_6.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X692 vss_5v0 a_8683_5818# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X693 s16_ctrl_0.s16_mode_0.std_nor2_2_5.B s16_ctrl_0.s16_mode_0.std_nor2_2_3.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X694 s16_ctrl_0.s16_mode_0.std_nor2_2_2.B s16_ctrl_0.s16_mode_0.std_inv_2_4.Y a_4229_12360# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X695 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X696 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X697 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y s16_ctrl_0.s16_ls5_4.in vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X698 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X699 a_65020_6398# a_64740_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X700 vss_5v0 a_16243_5818# s16_ctrl_0.s16_ls5_3.out_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X701 pad_ref_rb_0.prs_tubs_0.BA_d pad_ref_rb_0.prs_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X702 vss_5v0 s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=0.5352p pd=3.19u as=0 ps=0 w=1.115u l=6u
X703 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_3.B s16_ctrl_0.s16_mode_0.std_nor2_2_6.B vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X704 a_2092_69240# a_3800_69520# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X705 a_66700_6398# a_67540_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X706 s16_ctrl_0.s16_ls5_3.in s16_ctrl_0.s16_mode_0.std_inv_2_6.Y a_8260_11912# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X707 a_2092_70920# a_3800_71200# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X708 vss_5v0 s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=0.5352p pd=3.19u as=0 ps=0 w=1.115u l=6u
X709 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X710 vdd_5v0 a_4903_5818# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X711 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X712 a_6518_21717# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X713 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_5.Y a_8261_12696# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X714 a_12463_5818# a_12463_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X715 a_8683_6562# s16_ctrl_0.s16_ls5_1.in vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X716 vss_5v0 pad_ref_rb_0.prs_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X717 vss_5v0 vss_5v0 bg_core_pd_0.bgs_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X718 s2d_slot_0.s2s_nsw_0.ni s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X719 a_14534_22473# d2s_slot_0.rt_u0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X720 bias_dist_pd_0.l2s_p_w4l1_0.s bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X721 vdd_5v0 d2s_slot_0.l2 d2s_slot_0.pr vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X722 vss_5v0 vdd_3v3 dig_out[0] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X723 vss_5v0 pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X724 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X725 a_69500_6398# a_69220_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X726 vss_5v0 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y a_25569_12318# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X727 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y s16_ctrl_0.s16_ls5_7.in vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X728 vss_5v0 a_16243_6562# a_16243_5818# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X729 bias_dist_pd_0.ivcm bg_core_pd_0.vpc bias_dist_pd_0.l2s_p_w12l1nf2_0.s vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X730 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X731 s16_ctrl_0.oa5_b a_8683_5818# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X732 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X733 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X734 a_4229_12360# s16_ctrl_0.s16_mode_0.std_nor2_2_3.B vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X735 vdd_5v0 s2d_slot_0.s2s_lcas_0.vcmfb vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X736 s2d_slot_0.s2s_nsw_0.ni s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X737 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.oas_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X738 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X739 s16_ctrl_0.s16_ls5_5.out_b a_17083_11126# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X740 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X741 d2s_slot_0.ls_inp d2s_slot_0.ls_inn vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X742 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_6.A s16_ctrl_0.s16_mode_0.std_inv_2_6.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X743 a_8260_11912# s16_ctrl_0.s16_mode_0.std_inv_2_2.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X744 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X745 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X746 vdd_5v0 s16_an_0_vbp s2d_slot_0.s2s_btail_0.vbn vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X747 oa_core_pd_0.oas_npair_0.vres oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X748 vss_5v0 vdd_3v3 dig_out[2] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X749 vss_5v0 d2s_slot_0.vbn a_6518_21717# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X750 vss_5v0 s16_ctrl_0.s16_ls5_0.in s16_ctrl_0.s16_ls5_1.in vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X751 d2s_slot_0.rt_u0 s16_ctrl_0.vinp a_6518_18941# d2s_slot_0.rt_u0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X752 a_4565_13928# s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_nor2_2_3.B vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X753 vss_5v0 dig_in[4] s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X754 d2s_slot_0.iref s16_ctrl_0.en5_b bias_dist_pd_0.l2s_p_w4l1_0.s vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X755 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X756 a_2092_72040# a_3800_72320# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X757 vdd_5v0 a_12463_5818# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X758 vss_5v0 s16_ctrl_0.s16_ls5_4.in s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X759 pad_ref_rb_0.prs_tubs_0.BA_d pad_ref_rb_0.prs_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X760 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X761 d2s_slot_0.rb_u2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X762 a_58020_6398# a_64180_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X763 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X764 bias_dist_pd_0.pmos_oa_cascodes_0.co1 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X765 oa_core_pd_0.oas_npair_0.vres oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X766 d2s_slot_0.ed_x d2s_slot_0.en_b a_33692_30735# vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X767 d2s_slot_0.ls_inp d2s_slot_0.ls_inn vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X768 a_7588_13480# dig_in[4] s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X769 vdd_5v0 s2d_slot_0.s2s_lcas_0.vcmfb s2d_slot_0.s2s_lcas_0.dd vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X770 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_nor2_2_3.B vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X771 a_17083_11126# a_17083_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X772 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp pad_ref_rb_0.prs_tail_0.bt vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X773 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X774 vss_5v0 d2s_slot_0.ni a_1190_28769# vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X775 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y s16_ctrl_0.s16_ls5_6.in vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X776 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X777 a_20863_11126# a_20863_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X778 s16_ctrl_0.s16_ls5_5.out_b a_17083_11126# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X779 oa_core_pd_0.oas_npair_0.vres oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X780 a_66140_6398# a_65860_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X781 a_17169_4506# a_16243_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X782 a_25569_12318# a_24643_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X783 vss_5v0 vss_5v0 bg_core_pd_0.bgs_res_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X784 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s2d_slot_0.s2s_sink_0.bnx vss_5v0 nfet_06v0 ad=2.916p pd=13.11u as=2.916p ps=13.11u w=6.075u l=6u
X785 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u3 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X786 d2s_slot_0.en_b d2s_slot_0.ls_s2n vdd_5v0 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X787 a_64460_6398# a_68660_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X788 s16_ctrl_0.s16_ls5_7.out_b a_20863_11126# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X789 vss_5v0 vss_5v0 bg_core_pd_0.bgs_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X790 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u0 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X791 pad_ref_rb_0.prs_tmir_0.vbnc pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X792 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X793 vss_5v0 s16_ctrl_0.s16_ls5_5.in a_17083_10694# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X794 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X795 d2s_slot_0.en_b d2s_slot_0.ls_s2n vss_5v0 vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X796 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_inv_2_1.A vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X797 vdd_5v0 d2s_slot_0.vbp a_6280_25905# vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X798 a_67260_6398# a_68100_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X799 a_5829_4506# s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X800 s16_ctrl_0.s16_ls5_7.in s16_ctrl_0.s16_mode_0.std_inv_2_2.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X801 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X802 s16_an_1_a a_1190_28769# d2s_slot_0.pr vdd_5v0 pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X803 a_6518_21717# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X804 a_39632_17943# d2s_slot_0.en_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X805 s16_an_0_outn s16_ctrl_0.s16_ls5_7.out_b s16_ctrl_0.vinp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X806 vss_5v0 s16_ctrl_0.s16_ls5_7.in a_20863_10694# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X807 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X808 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X809 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X810 vdd_5v0 oa_core_pd_0.vpg oa_core_pd_0.oas_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X811 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X812 vss_5v0 oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X813 s16_ctrl_0.vcm_rb s16_ctrl_0.s16_ls5_3.out_b s16_an_0_vcm vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X814 s16_ctrl_0.vcm_rb pad_ref_rb_0.prs_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X815 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_2.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X816 d2s_slot_0.pr d2s_slot_0.l2 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X817 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X818 a_2092_73160# a_3800_73440# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X819 s16_an_0_xc s2d_slot_0.s2s_bnc_0.vbnc s2d_slot_0.s2s_lcas_0.vcmfb vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X820 vdd_3v3 s16_ctrl_0.s16_ls5_5.in s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X821 d2s_slot_0.rb_u1 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X822 vdd_5v0 a_5829_4506# a_4903_6562# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X823 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X824 s16_ctrl_0.vcm_rb pad_ref_rb_0.prs_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X825 s16_an_0_outp s2d_slot_0.s2s_bnc_0.vbnc s16_an_0_x vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X826 vss_5v0 d2s_slot_0.ni s16_an_1_vabp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X827 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X828 s16_an_0_outp s2d_slot_0.s2s_tree_0.vbpc s2d_slot_0.s2s_lcas_0.lp vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=2.2p ps=10.88u w=5u l=2u
X829 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_xc vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X830 oa_core_pd_0.oas_mirror_0.c2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X831 s16_an_0_vbp s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X832 a_69500_6398# a_70340_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X833 s16_ctrl_0.s16_ls5_3.out_b a_16243_5818# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X834 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_2.A a_8260_11500# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X835 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X836 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.vbp vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X837 vdd_5v0 a_13303_11126# s16_ctrl_0.s16_ls5_6.out_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X838 s16_an_0_y s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X839 vss_5v0 s16_ctrl_0.s16_ls5_6.in s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X840 s2d_slot_0.s2s_tree_0.vbpc s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X841 s2d_slot_0.s2s_btail_0.vbn s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X842 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X843 vss_5v0 a_4903_5818# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X844 vss_5v0 vdd_3v3 dig_out[6] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X845 a_5237_12360# s16_ctrl_0.s16_mode_0.std_inv_2_4.A s16_ctrl_0.s16_mode_0.std_nor2_2_5.B vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X846 s16_an_0_outn s16_ctrl_0.s16_ls5_7.out s16_ctrl_0.vinp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X847 pad_ref_rb_0.prs_tmir_0.vbnc pad_ref_rb_0.prs_tmir_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X848 s16_ctrl_0.s16_mode_0.std_inv_2_4.Y s16_ctrl_0.s16_mode_0.std_inv_2_4.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X849 vdd_5v0 a_21789_12318# a_20863_10694# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X850 vss_5v0 d2s_slot_0.ni d2s_slot_0.ni vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X851 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X852 bg_core_pd_0.bgs_mirror_0.cb bg_core_pd_0.vpc bg_core_pd_0.vpg vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X853 a_6518_18941# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X854 vss_5v0 bg_core_pd_0.bgs_n3_0.ks bg_core_pd_0.vpg vss_5v0 nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=2u
X855 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X856 a_16243_5818# a_16243_6562# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X857 pad_ref_rb_0.prs_tail_0.bt pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X858 vss_5v0 d2s_slot_0.en_b a_39632_17943# vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X859 vdd_5v0 s16_ctrl_0.en5_b s16_ctrl_0.en5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X860 a_2092_74280# a_3800_74560# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X861 pad_ref_rb_0.prs_tgp_0.ni pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X862 s16_an_0_y s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X863 a_14229_12318# a_13303_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X864 bg_core_pd_0.bgs_mirror_0.cb bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X865 vdd_5v0 d2s_slot_0.vbp s16_an_1_vabn vdd_5v0 pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X866 a_67260_6398# a_66980_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X867 vdd_5v0 a_4903_5818# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X868 a_12463_5818# a_12463_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X869 vss_5v0 a_4903_6562# a_4903_5818# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X870 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X871 vss_5v0 d2s_slot_0.ni s16_an_1_vabp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X872 vss_5v0 d2s_slot_0.vbn a_6518_18941# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X873 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpc bias_dist_pd_0.l2s_p_w4l1_2.s vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X874 s16_ctrl_0.s16_mode_0.std_inv_2_6.Y s16_ctrl_0.s16_mode_0.std_inv_2_6.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X875 a_68380_6398# a_69780_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X876 a_6518_21717# a_6280_25905# d2s_slot_0.l1 vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X877 vss_5v0 s16_ctrl_0.s16_ls5_1.in s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X878 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X879 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X880 vss_5v0 vdd_3v3 dig_out[8] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X881 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X882 s16_ctrl_0.s16_ls5_3.out_b a_16243_5818# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X883 a_67820_6398# a_69220_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X884 s16_ctrl_0.s16_ls5_7.out_b a_20863_11126# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X885 vss_5v0 vss_5v0 bg_core_pd_0.bgs_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X886 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_x vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X887 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X888 d2s_slot_0.rt_u2 s16_an_0_vcm a_6518_18941# d2s_slot_0.rt_u2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X889 vss_5v0 s16_ctrl_0.s16_ls5_3.in a_16243_6562# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X890 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X891 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X892 s2d_slot_0.s2s_nsw_0.ni s16_ctrl_0.en_3v3 bias_dist_pd_0.iout1 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X893 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_x vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X894 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_y vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X895 s16_ctrl_0.s16_ls5_6.in s16_ctrl_0.s16_mode_0.std_inv_2_2.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X896 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X897 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X898 vss_5v0 a_20863_11126# s16_ctrl_0.s16_ls5_7.out_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X899 vss_5v0 a_17083_10694# a_17083_11126# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X900 pad_ref_rb_0.prs_tubs_0.BA_d pad_ref_rb_0.prs_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X901 a_4565_13928# dig_in[2] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X902 s16_ctrl_0.s16_ls5_4.in s16_ctrl_0.s16_mode_0.std_nor2_2_5.B vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X903 vdd_5v0 a_25569_12318# a_24643_10694# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X904 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_yc vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X905 dig_out[5] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X906 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X907 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X908 a_6518_18941# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X909 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X910 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X911 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u2 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X912 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y s16_ctrl_0.s16_ls5_1.in vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X913 bias_dist_pd_0.l2s_p_w4l1_0.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X914 vss_5v0 pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X915 vdd_5v0 a_9609_4506# a_8683_6562# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X916 a_5829_4506# a_4903_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X917 a_7588_13480# s16_ctrl_0.s16_mode_0.std_inv_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X918 s16_ctrl_0.s16_mode_0.std_inv_2_1.A s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y a_4229_12696# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X919 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X920 a_6518_21717# s16_an_1_vfb d2s_slot_0.rb_u2 d2s_slot_0.rb_u2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X921 vdd_3v3 dig_in[2] s16_ctrl_0.s16_mode_0.std_nor2_2_3.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X922 a_18009_12318# s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X923 a_18009_12318# a_17083_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X924 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X925 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X926 a_51860_6398# a_52700_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X927 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X928 vdd_5v0 s16_ctrl_0.s16_ls5_5.out_b s16_ctrl_0.s16_ls5_5.out vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X929 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X930 d2s_slot_0.l1 s16_an_1_vabp d2s_slot_0.l2 d2s_slot_0.l2 pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X931 s16_ctrl_0.bus1 s16_ctrl_0.s16_ls5_6.out_b s16_ctrl_0.vinn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X932 s16_ctrl_0.s16_ls5_5.in s16_ctrl_0.s16_mode_0.std_nor2_2_6.B a_6244_11500# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X933 d2s_slot_0.rb_u1 s16_an_0_vcm a_6518_18941# d2s_slot_0.rb_u1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X934 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.vbn vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X935 vdd_5v0 s16_ctrl_0.s16_ls5_7.out_b s16_ctrl_0.s16_ls5_7.out vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X936 s16_ctrl_0.s16_mode_0.std_inv_2_6.A dig_in[5] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X937 a_68380_6398# a_68100_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X938 a_2092_69800# a_3800_70080# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X939 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_2.A s16_ctrl_0.s16_ls5_4.in vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X940 a_37524_27943# s16_ctrl_0.en_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X941 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_2.A s16_ctrl_0.s16_ls5_2.in vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X942 s16_an_0_xc s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X943 vss_5v0 s2d_slot_0.s2s_bnc_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=3u
X944 a_6518_21717# a_6280_25905# d2s_slot_0.l1 vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X945 a_6280_25905# d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X946 vdd_3v3 s16_ctrl_0.s16_ls5_7.in s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X947 s16_ctrl_0.s16_mode_0.std_nor2_2_6.B s16_ctrl_0.s16_mode_0.std_nor2_2_3.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X948 vss_5v0 vss_5v0 bg_core_pd_0.bgs_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X949 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X950 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X951 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X952 d2s_slot_0.ls_s1n d2s_slot_0.ls_inp vss_5v0 vss_5v0 nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X953 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X954 a_4229_12696# dig_in[6] vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X955 pad_ref_rb_0.prs_tubs_0.BA_d pad_ref_rb_0.prs_tubs_0.BA_d vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X956 bias_dist_pd_0.l2s_p_w4l1_1.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X957 d2s_slot_0.l1 s16_an_1_vabn a_1440_18251# vss_5v0 nfet_06v0 ad=1.2p pd=4.6u as=1.2p ps=4.6u w=4u l=1u
X958 vdd_5v0 s16_ctrl_0.bs5_b s16_ctrl_0.bs5 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X959 a_33692_30735# d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=4u
X960 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u1 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X961 a_6518_21717# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X962 a_6518_18941# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X963 vss_5v0 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y a_13389_4506# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X964 vss_5v0 oa_core_pd_0.oas_triode_0.vbr vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X965 vdd_5v0 d2s_slot_0.vbp s16_an_1_vcn2 vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X966 vss_5v0 s16_ctrl_0.en5 s16_ctrl_0.en_3v3_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X967 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X968 a_17083_11126# a_17083_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X969 a_6244_11500# s16_ctrl_0.s16_mode_0.std_inv_2_2.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X970 s16_an_0_x s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X971 a_20863_11126# a_20863_10694# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X972 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X973 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_3.B a_4229_12360# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X974 a_70060_6398# a_69780_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X975 s16_ctrl_0.s16_ls5_5.out_b a_17083_11126# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X976 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X977 vdd_5v0 a_14229_12318# a_13303_10694# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X978 a_14534_20233# a_21922_20233# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X979 s2d_slot_0.s2s_lcas_0.ln s2d_slot_0.s2s_lcas_0.vcmfb vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X980 vdd_5v0 s2d_slot_0.s2s_tree_0.vbpc vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=2u
X981 s16_ctrl_0.s16_ls5_7.out_b a_20863_11126# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X982 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_6.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X983 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_2.A a_8260_11912# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X984 vss_5v0 a_3800_75120# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X985 s2d_slot_0.s2s_nsw_0.ni s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X986 vdd_5v0 s16_an_0_vbp s16_an_0_vbp vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X987 a_51860_6398# a_51580_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X988 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_x vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X989 pad_ref_rb_0.prs_tail_0.bt s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.prs_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X990 s16_ctrl_0.vref_rb vss_5v0 cap_nmos_06v0_b c_width=36u c_length=18u
X991 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X992 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X993 vss_5v0 a_17083_11126# s16_ctrl_0.s16_ls5_5.out_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X994 pad_ref_rb_0.prs_tgp_0.ni s16_ctrl_0.en5 bias_dist_pd_0.iout0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X995 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.l2s_p_w12l1nf2_0.s vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X996 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X997 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X998 a_6518_18941# a_6280_25905# s16_an_1_b vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X999 s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y dig_in[4] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X1000 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X1001 vdd_5v0 s2d_slot_0.s2s_lcas_0.vcmfb s2d_slot_0.s2s_lcas_0.ln vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X1002 s16_ctrl_0.s16_mode_0.std_nor2_2_3.B s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y a_4565_13928# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X1003 a_51300_6398# a_51020_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1004 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y s16_ctrl_0.s16_ls5_4.in vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X1005 d2s_slot_0.l2 s16_an_1_vcn2 a_1440_18251# vss_5v0 nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=1u
X1006 a_52420_6398# a_53820_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1007 s16_an_0_x s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X1008 s16_an_0_vbp s2d_slot_0.s2s_nsw_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X1009 a_2092_70920# a_3800_70640# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1010 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_x vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X1011 vdd_3v3 s16_ctrl_0.en_3v3 d2s_slot_0.ls_inn vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1012 s16_ctrl_0.s16_mode_0.std_nor2_2_3.B s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X1013 s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y dig_in[4] a_7588_13480# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X1014 vdd_5v0 d2s_slot_0.ed_x d2s_slot_0.en_bd vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X1015 vss_5v0 s16_ctrl_0.en5_b s16_ctrl_0.en5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X1016 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X1017 vdd_5v0 a_24643_11126# s16_ctrl_0.s16_ls5_4.out_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X1018 s16_ctrl_0.vcm_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X1019 vdd_5v0 s16_an_0_vbp s2d_slot_0.s2s_bnc_0.vbnc vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X1020 vss_5v0 oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X1021 s16_an_1_vcn2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X1022 vss_5v0 enable s16_ctrl_0.s16_mode_0.std_inv_2_2.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X1023 s16_ctrl_0.s16_ls5_3.out_b a_16243_5818# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X1024 vdd_5v0 d2s_slot_0.l2 d2s_slot_0.pl vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X1025 dig_out[11] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X1026 vdd_5v0 a_13303_11126# s16_ctrl_0.s16_ls5_6.out_b vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X1027 vss_5v0 a_12463_5818# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X1028 bg_core_pd_0.vpg bg_core_pd_0.vpc bg_core_pd_0.bgs_mirror_0.cb vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X1029 a_14534_19673# a_21922_19673# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X1030 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1031 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=24u c_length=12u
X1032 a_14534_21353# a_21922_20793# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X1033 s16_ctrl_0.vref_rb s16_ctrl_0.s16_ls5_3.out s16_an_0_vref vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X1034 s16_ctrl_0.s16_ls5_1.in s16_ctrl_0.s16_ls5_0.in a_4228_11500# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X1035 vss_5v0 a_6280_25905# vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=3u
X1036 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1037 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.vpc oa_core_pd_0.oas_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X1038 bias_dist_pd_0.l2s_p_w4l1_1.s bias_dist_pd_0.l2s_tsn_0.vpcl bias_dist_pd_0.pmos_dist_bg_mirror_0.cb1 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X1039 vss_5v0 d2s_slot_0.en_b a_39632_17943# vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X1040 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1041 vss_5v0 s16_ctrl_0.en_3v3 d2s_slot_0.ls_inn vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X1042 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X1043 a_4903_6562# s16_ctrl_0.s16_ls5_0.in vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X1044 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X1045 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1046 vdd_3v3 s16_ctrl_0.s16_ls5_3.in s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1047 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_6.B s16_ctrl_0.s16_ls5_5.in vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1048 vdd_5v0 d2s_slot_0.l2 d2s_slot_0.pl vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X1049 vss_5v0 a_12463_6562# a_12463_5818# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X1050 vss_5v0 a_70900_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1051 pad_ref_rb_0.prs_tgp_0.ni s16_ctrl_0.en5_b bias_dist_pd_0.iout0 vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X1052 vss_5v0 s2d_slot_0.s2s_btail_0.vbn s16_an_0_xc vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X1053 s2d_slot_0.s2s_lcas_0.lp s2d_slot_0.s2s_lcas_0.vcmfb vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X1054 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X1055 a_17169_4506# s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X1056 a_21789_12318# s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X1057 d2s_slot_0.l2 a_1190_28769# d2s_slot_0.pl vdd_5v0 pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X1058 d2s_slot_0.rb_u3 s16_an_0_vcm a_6518_18941# d2s_slot_0.rb_u3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X1059 a_5237_12696# s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_inv_2_6.A vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1060 d2s_slot_0.l1 a_6280_25905# a_6518_21717# vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X1061 vss_5v0 s16_ctrl_0.s16_ls5_6.out_b s16_ctrl_0.s16_ls5_6.out vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X1062 a_6518_21717# s16_an_1_vfb d2s_slot_0.rt_u3 d2s_slot_0.rt_u3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X1063 a_52980_6398# a_52700_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1064 a_6518_18941# s16_ctrl_0.vinp d2s_slot_0.rt_u0 d2s_slot_0.rt_u0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X1065 vss_5v0 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y a_5829_4506# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X1066 a_4228_11500# s16_ctrl_0.s16_mode_0.std_inv_2_2.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1067 a_2092_69240# a_3800_68960# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1068 s16_an_0_vbp s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1069 d2s_slot_0.vbp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X1070 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.bgs_mirror_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X1071 vdd_5v0 a_17169_4506# a_16243_6562# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X1072 s2d_slot_0.s2s_nsw_0.ni s2d_slot_0.s2s_nsw_0.en_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X1073 vdd_5v0 s2d_slot_0.s2s_lcas_0.vcmfb s2d_slot_0.s2s_lcas_0.lp vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=2.64p ps=12.88u w=6u l=4u
X1074 a_6518_18941# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X1075 a_52420_6398# a_52140_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1076 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y s16_ctrl_0.s16_ls5_6.in vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X1077 a_7252_11500# s16_ctrl_0.s16_mode_0.std_nor2_2_2.B s16_ctrl_0.s16_ls5_7.in vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1078 a_14534_22473# a_21922_19673# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X1079 vss_5v0 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y a_18009_12318# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X1080 s16_ctrl_0.s16_mode_0.std_nor2_2_5.B s16_ctrl_0.s16_mode_0.std_inv_2_4.A a_5237_12360# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.515p ps=3.03u w=1u l=0.28u
X1081 a_54100_6398# a_54940_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1082 d2s_slot_0.vbn d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1083 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.bgs_mirror_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X1084 vss_5v0 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y a_21789_12318# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X1085 s16_ctrl_0.s16_ls5_2.in s16_ctrl_0.s16_mode_0.std_inv_2_2.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X1086 s16_an_0_outp s16_ctrl_0.s16_ls5_7.out s16_ctrl_0.vinn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X1087 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X1088 bg_core_pd_0.bgs_su_0.ms1m s16_ctrl_0.en5_b bg_core_pd_0.bgs_n3_0.ks vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X1089 pad_ref_rb_0.prs_tail_0.bt pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1090 a_13389_4506# s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X1091 vdd_5v0 d2s_slot_0.vbp a_6280_25905# vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X1092 vdd_5v0 a_18009_12318# a_17083_10694# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X1093 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X1094 a_56900_6398# a_56620_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1095 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1096 bg_core_pd_0.bgs_mirror_0.ca bg_core_pd_0.vpc bg_core_pd_0.bgs_npair_0.g vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X1097 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1098 oa_core_pd_0.oas_triode_0.vbr oa_core_pd_0.vpc oa_core_pd_0.oas_mirror_0.c2 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X1099 s16_ctrl_0.vref_rb pad_ref_rb_0.prs_tmir_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X1100 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X1101 a_1440_18251# s16_an_1_vabn d2s_slot_0.l1 vss_5v0 nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=1u
X1102 a_13389_4506# a_12463_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X1103 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X1104 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X1105 vdd_5v0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1106 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X1107 vss_5v0 s16_ctrl_0.s16_ls5_5.in s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X1108 s16_ctrl_0.oa5_b a_8683_5818# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1109 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X1110 vss_5v0 s16_ctrl_0.bs5_b s16_ctrl_0.bs5 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X1111 d2s_slot_0.vbp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X1112 d2s_slot_0.ls_s2n d2s_slot_0.ls_s1n vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X1113 pad_ref_rb_0.prs_tgp_0.ni pad_ref_rb_0.prs_tgp_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X1114 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1115 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1116 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X1117 a_5237_12360# s16_ctrl_0.s16_mode_0.std_nor2_2_3.B vss_5v0 vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X1118 a_2092_72040# a_3800_71760# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1119 s16_an_0_yc s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X1120 vdd_5v0 bg_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1121 d2s_slot_0.rb_u2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1122 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y s16_ctrl_0.s16_ls5_0.in vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X1123 a_13303_10694# s16_ctrl_0.s16_ls5_6.in vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X1124 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1125 bias_dist_pd_0.l2s_p_w4l1_2.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X1126 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X1127 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X1128 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_6.Y s16_ctrl_0.s16_ls5_3.in vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1129 bias_dist_pd_0.l2s_p_w4l1_0.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X1130 d2s_slot_0.pl d2s_slot_0.l2 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X1131 s16_ctrl_0.vref_rb pad_ref_rb_0.prs_tmir_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X1132 vss_5v0 a_51580_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1133 s16_ctrl_0.s16_ls5_0.in s16_ctrl_0.s16_mode_0.std_inv_2_1.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X1134 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1135 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1136 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X1137 d2s_slot_0.l1 a_6280_25905# a_6518_21717# vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X1138 d2s_slot_0.vbp d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1139 a_5573_13928# s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_inv_2_5.A vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1140 a_6280_25905# a_6280_25905# vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=12u
X1141 s16_ctrl_0.bs5_b a_4903_5818# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1142 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_npair_0.vnc oa_core_pd_0.oas_npair_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X1143 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u2 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X1144 bg_core_pd_0.bgs_res_0.ea a_51020_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1145 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=12u c_length=12u
X1146 oa_core_pd_0.oas_mirror_0.c8 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1147 vss_5v0 dig_in[0] a_6581_13928# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1148 s16_ctrl_0.en5_b a_12463_5818# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1149 s16_ctrl_0.bus1 analog_bus1 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X1150 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.Y s16_ctrl_0.s16_mode_0.std_inv_2_5.A vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1151 a_16243_5818# a_16243_6562# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X1152 a_53540_6398# a_53260_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1153 vdd_5v0 bg_core_pd_0.vpg bg_core_pd_0.bgs_mirror_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X1154 vss_5v0 oa_core_pd_0.oas_npair_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X1155 a_24643_11126# a_24643_10694# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1156 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.pmos_dist_bg_mirror_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X1157 vss_5v0 d2s_slot_0.ed_x vss_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=10u
X1158 vdd_5v0 s2d_slot_0.s2s_lcas_0.vcmfb vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X1159 vss_5v0 s2d_slot_0.s2s_btail_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=0.5352p pd=3.19u as=0 ps=0 w=1.115u l=6u
X1160 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1161 bias_dist_pd_0.pmos_oa_cascodes_0.co2 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1162 vdd_5v0 bg_core_pd_0.vpg bias_dist_pd_0.l2s_p_w12l1nf2_0.s vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X1163 oa_core_pd_0.vpc oa_core_pd_0.oas_su_0.ks vss_5v0 vss_5v0 nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=2u
X1164 bg_core_pd_0.bgs_npair_0.g bg_core_pd_0.bgs_npair_0.g bg_core_pd_0.bgs_res_0.ea vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X1165 a_2092_73160# a_3800_72880# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1166 d2s_slot_0.rt_u2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1167 dig_out[3] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X1168 s16_ctrl_0.s16_mode_0.std_inv_2_4.A dig_in[0] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1169 vss_5v0 s16_ctrl_0.s16_mode_0.std_inv_2_1.A s16_ctrl_0.s16_ls5_0.in vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X1170 vss_5v0 s2d_slot_0.s2s_bnc_0.vbnc s2d_slot_0.s2s_bnc_0.vbnc vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=6u
X1171 d2s_slot_0.rb_u1 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1172 a_54660_6398# a_55500_4690# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1173 a_5236_11500# s16_ctrl_0.s16_mode_0.std_nor2_2_3.B s16_ctrl_0.s16_ls5_6.in vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1174 bias_dist_pd_0.l2s_p_w4l1_1.s oa_core_pd_0.vpc bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X1175 a_12463_5818# a_12463_6562# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1176 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1177 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbnc s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=7.2p pd=30.96u as=7.2p ps=30.96u w=15u l=3u
X1178 vdd_3v3 s16_ctrl_0.s16_ls5_0.in s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1179 vdd_3v3 s16_ctrl_0.s16_mode_0.std_inv_2_5.A s16_ctrl_0.s16_mode_0.std_inv_2_5.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1180 s16_ctrl_0.s16_ls5_4.in s16_ctrl_0.s16_mode_0.std_inv_2_2.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1181 bias_dist_pd_0.pmos_oa_cascodes_0.co0 oa_core_pd_0.vpg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1182 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X1183 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=1.92p pd=8.96u as=0 ps=0 w=4u l=1u
X1184 pad_ref_rb_0.prs_tmir_0.vbp pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X1185 vdd_5v0 pad_ref_rb_0.prs_tmir_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1186 s16_an_1_b a_6280_25905# a_6518_18941# vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=3.6p ps=15.96u w=7.5u l=3u
X1187 s16_ctrl_0.s16_mode_0.std_nor2_2_2.B s16_ctrl_0.s16_mode_0.std_inv_2_4.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.7176p ps=3.8u w=1.38u l=0.28u
X1188 vdd_5v0 oa_core_pd_0.vpg bias_dist_pd_0.pmos_oa_cascodes_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1189 vss_5v0 dig_in[6] a_4229_12696# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1190 oa_core_pd_0.oas_npair_0.d10 oa_core_pd_0.oas_triode_0.vbr oa_core_pd_0.vpc vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=1u
X1191 d2s_slot_0.en_bd d2s_slot_0.ed_x vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X1192 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u1 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X1193 s16_ctrl_0.en5_b a_12463_5818# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
.ends

