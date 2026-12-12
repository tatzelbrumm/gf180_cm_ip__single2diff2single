* NGSPICE file created from slot_16.ext - technology: gf180mcuD

.subckt slot_16 s16_an_0_outn s16_an_0_outp s16_an_0_vref s16_an_0_vbp s16_an_0_vcm
+ s16_an_0_x s16_an_0_y s16_an_1_en_hvd s16_an_1_vfb s16_an_1_vabp s16_an_1_a s16_an_1_vcn2
+ s16_an_1_b s16_an_1_vabn analog_bus3 analog_bus2 analog_bus1 analog_bus0 vbias ibias0
+ ibias1 dig_out[0] dig_out[1] dig_out[2] dig_out[3] dig_out[4] dig_out[5] dig_out[6]
+ dig_out[7] dig_out[8] dig_out[9] dig_out[10] dig_out[11] dig_in[0] dig_in[1] dig_in[2]
+ dig_in[3] dig_in[4] dig_in[5] dig_in[6] dig_in[7] dig_in[8] dig_in[9] dig_in[10]
+ dig_in[11] dig_in[12] dig_in[13] dig_in[14] dig_in[15] dig_in[16] dig_in[17] dig_in[18]
+ dig_in[19] dig_in[20] dig_in[21] dig_in[22] dig_in[23] reset enable clk vdd_3v3
+ vss_5v0 vdd_5v0
X0 s16_an_0_vbp a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X1 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X2 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X3 d2s_slot_0.ls_inn d2s_slot_0.en_3v3 vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X4 a_3180_9640# a_3276_9596# d2s_slot_0.l1 vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X5 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X6 d2s_slot_0.rt_u2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X7 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0.46971n ps=2.1484m w=1.665u l=2u
X8 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X9 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X10 vdd_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X11 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X12 s16_an_1_vabp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X13 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X14 a_54392_43634# a_54672_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X15 vss_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X16 a_11312_2236# d2s_slot_0.en_b vss_5v0 vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X17 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X18 vdd_5v0 s16_an_0_vbp w_19534_46450# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X19 a_27552_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X20 a_29557_31456# s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X21 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.oa vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X22 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.5329n ps=2.67268m w=1u l=4u
X23 bias_dist_pd_0.vpg_bg bg_core_pd_0.l2s_su_bg_0.ks vss_5v0 vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X24 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X25 vss_5v0 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X26 vdd_5v0 a_11917_31456# a_12381_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X27 vdd_5v0 d2s_slot_0.vbp s16_an_1_vabn vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=4u
X28 vdd_5v0 s16_an_0_vbp a_2276_57530# vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X29 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X30 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X31 a_31584_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X32 s16_ctrl_0.bus1 s16_ctrl_0.xgate_4.ena s16_an_0_outn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X33 a_2562_19750# a_2562_19750# vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=4u
X34 a_60940_14782# a_60100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 bias_dist_pd_0.vpc_bg bias_dist_pd_0.selbg bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X36 s16_an_1_en_hvd d2s_slot_0.en_bd vdd_5v0 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X37 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X38 s16_an_0_outp d2s_slot_0.en_3v3 s16_an_0_vcm vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X39 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X40 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X41 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X42 a_10149_40340# s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X43 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X44 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X45 a_18261_31268# a_17797_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X46 s16_an_0_vcm analog_bus2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X47 vss_5v0 a_2276_47036# a_2012_47080# vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X48 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X49 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X50 a_2780_15880# s16_an_1_vabn d2s_slot_0.l1 vss_5v0 nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=1u
X51 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X52 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X53 vss_5v0 a_23677_31456# a_24141_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X54 a_11917_31456# a_11829_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X55 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X56 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X57 a_66260_14782# a_64860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X58 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.rc vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X59 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X60 a_54780_14782# a_55060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X61 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X62 a_27552_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X63 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_30576_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X64 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y a_28560_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X65 a_48232_43634# a_47952_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X66 vdd_3v3 dig_in[2] s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X67 d2s_slot_0.rt_u1 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X68 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X69 d2s_slot_0.rt_u1 a_26832_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X70 a_3180_9640# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X71 vss_5v0 a_2276_57530# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X72 a_68500_14782# a_68780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 a_57580_14782# a_56740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X74 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X75 a_31584_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X76 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X77 a_16117_40248# a_16029_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X78 vss_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X79 s16_an_0_outn a_2276_57530# s16_an_0_y vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X80 vss_5v0 s16_ctrl_0.s16_mode_0.en a_17797_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X81 vdd_5v0 a_17797_31456# a_17709_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X82 vdd_5v0 a_30021_31268# bias_dist_pd_0.selbg_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X83 s16_ctrl_0.bus0 s16_ctrl_0.xgate_4.ena_b s16_an_0_outp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X84 d2s_slot_0.vbn d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X85 a_49912_43634# a_50192_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X86 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X87 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X88 a_65700_14782# a_64300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X89 a_54220_14782# a_54500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X90 vdd_5v0 a_29557_31456# a_30021_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X91 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X92 a_3242_65842# a_7962_62030# a_5850_65982# vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X93 w_20922_46450# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X94 a_22461_40340# a_21997_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X95 dig_out[9] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X96 d2s_slot_0.ls_net1 d2s_slot_0.ls_inn vss_5v0 vss_5v0 nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X97 vdd_5v0 d2s_slot_0.ls_s1n d2s_slot_0.ls_net1 vdd_5v0 pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X98 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X99 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X100 vdd_5v0 d2s_slot_0.en_b a_11312_2236# vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X101 vdd_5v0 a_3242_65842# a_5850_65982# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X102 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X103 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X104 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X105 vss_5v0 a_2012_47080# s16_an_0_vbp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X106 a_31248_41228# dig_in[2] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X107 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X108 vss_5v0 d2s_slot_0.ni d2s_slot_0.vbp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X109 s16_an_1_vabn d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X110 a_5850_65982# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X111 a_2276_57530# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X112 d2s_slot_0.rt_u0 d2s_slot_0.vinp a_3180_11952# d2s_slot_0.rt_u0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X113 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X114 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X115 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X116 vdd_3v3 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X117 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X118 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X119 d2s_slot_0.ls_s1n d2s_slot_0.ls_inp vss_5v0 vss_5v0 nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X120 s16_an_0_vcm a_2276_47036# s16_an_0_outp vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X121 d2s_slot_0.vinp s16_ctrl_0.xgate_2.ena_b s16_an_0_outn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X122 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X123 vss_5v0 a_2012_47080# s16_an_0_vbp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X124 s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X125 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X126 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=24u c_length=24u
X127 a_25992_17109# a_25712_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X128 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X129 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X130 a_3180_9640# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X131 w_20922_67754# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X132 vdd_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X133 a_7962_62030# a_7962_62030# vdd_5v0 vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=6u
X134 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X135 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X136 vss_5v0 a_2276_57530# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X137 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y dig_in[6] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X138 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X139 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X140 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X141 vdd_5v0 a_21997_40248# a_22461_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X142 a_4532_52248# a_2276_57530# vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X143 vdd_5v0 s16_an_0_vbp a_2012_50356# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X144 oa_core_pd_0.en_b a_24141_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X145 d2s_slot_0.rb_u3 a_27952_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X146 vss_5v0 a_10237_40248# a_10701_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X147 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X148 a_60940_14782# a_61220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X149 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X150 a_23677_31456# a_23589_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X151 w_19534_67754# a_19434_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X152 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A a_27552_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X153 s16_ctrl_0.xgate_5.ena s16_ctrl_0.xgate_5.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X154 vss_5v0 a_30021_31268# bias_dist_pd_0.selbg_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X155 vss_5v0 bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X156 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X157 vdd_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X158 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X159 vss_5v0 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y a_29469_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X160 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X161 vdd_5v0 a_4357_40248# a_4269_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X162 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X163 a_25992_17109# a_29632_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X164 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X165 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X166 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X167 a_48792_43634# a_48512_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X168 vss_5v0 dig_in[6] a_31584_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X169 vss_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X170 d2s_slot_0.ed_x d2s_slot_0.en_b a_3212_24880# vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X171 a_3180_9640# s16_an_1_vfb d2s_slot_0.rt_u3 d2s_slot_0.rt_u3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X172 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X173 a_63460_14782# a_63740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X174 a_52540_14782# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X175 a_2012_50356# a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X176 a_10237_40248# a_10149_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X177 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_29568_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X178 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X179 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X180 a_27552_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X181 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_30576_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X182 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X183 a_19714_61779# a_21114_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X184 vdd_5v0 s16_an_0_vbp w_20922_46450# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X185 w_20922_46450# s16_an_0_outn a_4532_52248# w_20922_46450# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X186 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X187 d2s_slot_0.en_3v3 d2s_slot_0.en_3v3_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X188 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X189 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=12u c_length=12u
X190 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X191 a_31584_38800# s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X192 a_3180_9640# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X193 d2s_slot_0.rb_u0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X194 a_69060_14782# a_68220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X195 bias_dist_pd_0.vpc_oa bias_dist_pd_0.vpc_oa bias_dist_pd_0.vpg_oa vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X196 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X197 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X198 vss_5v0 vdd_3v3 dig_out[4] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X199 pad_ref_rb_0.vref_s2d_rb_0.vbnc pad_ref_rb_0.vref_s2d_rb_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=15u
X200 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] a_28224_40780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X201 d2s_slot_0.en_b d2s_slot_0.ls_s2n vdd_5v0 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X202 a_2012_47080# d2s_slot_0.en_3v3 bias_dist_pd_0.iout1 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X203 d2s_slot_0.ls_net1 d2s_slot_0.ls_s1n vdd_5v0 vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X204 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X205 oa_core_pd_0.pmos_oa_core_mirror_0.c2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X206 vdd_5v0 a_3242_65842# a_4042_65982# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X207 oa_core_pd_0.l2s_su_oa_0.ms1 oa_core_pd_0.en_b oa_core_pd_0.l2s_su_oa_0.ks vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X208 vdd_5v0 s16_an_0_vbp w_19534_67754# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X209 a_11312_2236# d2s_slot_0.en_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X210 a_20274_61779# a_20554_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X211 vss_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X212 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u2 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X213 d2s_slot_0.rt_u3 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X214 a_16228_2236# a_16228_2236# vss_5v0 vss_5v0 nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=2u
X215 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X216 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X217 s16_an_0_vbp s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X218 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X219 vss_5v0 a_2012_50356# s16_an_0_x vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X220 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X221 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X222 bg_core_pd_0.en bias_dist_pd_0.en0_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X223 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X224 a_68500_14782# a_67660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X225 a_57020_14782# a_57300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X226 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X227 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X228 a_26552_17109# a_26272_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X229 vss_5v0 a_2276_47036# a_7916_47940# vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X230 a_3500_59318# s16_an_0_vcm w_19534_46450# w_19534_46450# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X231 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B a_31584_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X232 vss_5v0 d2s_slot_0.ed_x vss_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=0 ps=0 w=10u l=10u
X233 vdd_5v0 a_30021_31268# bias_dist_pd_0.selbg_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X234 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X235 vdd_5v0 a_24141_31268# oa_core_pd_0.en_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X236 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X237 vdd_5v0 a_29557_31456# a_29469_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X238 a_70180_14782# a_70460_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X239 a_59820_14782# a_58420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X240 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X241 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X242 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X243 vdd_5v0 a_29557_31456# a_30021_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X244 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X245 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X246 d2s_slot_0.rb_u1 a_28512_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X247 a_27552_39212# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X248 vdd_5v0 a_23677_31456# a_24141_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X249 vss_5v0 d2s_slot_0.ls_s1n d2s_slot_0.ls_s2n vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X250 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X251 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X252 a_2012_47080# a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X253 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X254 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X255 a_52152_43634# a_52432_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X256 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X257 a_3180_11952# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X258 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X259 bg_core_pd_0.bg_res_0.eb a_61780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X260 vss_5v0 a_2012_50356# s16_an_0_y vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X261 vdd_5v0 a_16117_40248# a_16029_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X262 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X263 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X264 w_20922_67754# a_19994_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X265 a_11917_31456# a_11829_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X266 d2s_slot_0.rt_u1 d2s_slot_0.vinn a_3180_9640# d2s_slot_0.rt_u1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X267 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X268 d2s_slot_0.ni a_11312_2236# d2s_slot_0.iref vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X269 pad_ref_rb_0.vref_s2d_rb_0.ni bias_dist_pd_0.en0_b bias_dist_pd_0.iout0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X270 s16_an_0_vref s16_ctrl_0.xgate_5.ena s16_ctrl_0.vref_rb vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X271 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u1 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X272 vss_5v0 a_18261_31268# bias_dist_pd_0.en0_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X273 vdd_5v0 d2s_slot_0.ls_net1 d2s_slot_0.ls_s1n vdd_5v0 pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X274 vss_5v0 d2s_slot_0.en_b d2s_slot_0.iref vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X275 vss_5v0 a_54672_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X276 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_27552_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X277 d2s_slot_0.pr d2s_slot_0.l2 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X278 a_3180_11952# s16_an_0_vcm d2s_slot_0.rt_u2 d2s_slot_0.rt_u2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X279 d2s_slot_0.rb_u2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X280 d2s_slot_0.vinn s16_ctrl_0.xgate_2.ena s16_an_0_outp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X281 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X282 pad_ref_rb_0.vref_s2d_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X283 s16_ctrl_0.xgate_7.ena s16_ctrl_0.xgate_7.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X284 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X285 a_3180_11952# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X286 s16_an_0_outn a_2276_47036# s16_an_0_vcm vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X287 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X288 s16_ctrl_0.bus0 analog_bus0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X289 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X290 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X291 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X292 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_31584_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X293 vss_5v0 d2s_slot_0.ls_inn d2s_slot_0.ls_inp vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X294 s16_an_1_vabp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X295 a_48792_43634# a_49072_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X296 a_11829_31548# s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X297 a_64020_14782# a_63180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X298 w_19534_67754# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X299 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X300 d2s_slot_0.rb_u1 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X301 d2s_slot_0.rb_u3 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X302 vdd_5v0 a_10237_40248# a_10149_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X303 vdd_3v3 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X304 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X305 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X306 s16_an_0_outn vss_5v0 cap_nmos_06v0 c_width=10u c_length=10u
X307 vdd_5v0 a_16117_40248# a_16581_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X308 bias_dist_pd_0.en0_b a_18261_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X309 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X310 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X311 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X312 a_27672_17109# a_27392_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X313 a_3500_59318# a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X314 s16_ctrl_0.xgate_2.ena s16_ctrl_0.xgate_2.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X315 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y dig_in[0] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X316 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X317 a_66260_14782# a_66540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X318 a_55340_14782# a_53940_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X319 vss_5v0 a_24141_31268# oa_core_pd_0.en_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X320 vdd_5v0 d2s_slot_0.en_b a_11312_2236# vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X321 s16_an_1_a a_2562_19750# d2s_slot_0.pr vdd_5v0 pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X322 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X323 d2s_slot_0.pr d2s_slot_0.l2 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X324 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X325 s16_an_0_vcm s16_ctrl_0.xgate_5.ena s16_ctrl_0.vcm_rb vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X326 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X327 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X328 vss_5v0 d2s_slot_0.vbn a_3180_9640# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X329 a_27112_17109# a_26832_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X330 vss_5v0 vdd_3v3 dig_out[10] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X331 vdd_5v0 a_3242_65842# a_4042_67602# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X332 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X333 a_48232_43634# a_48512_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X334 d2s_slot_0.l2 s16_an_1_vcn2 a_2780_15880# vss_5v0 nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=1u
X335 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y dig_in[1] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X336 d2s_slot_0.rb_u2 a_29632_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X337 d2s_slot_0.vinn s16_ctrl_0.xgate_0.ena_b s16_an_0_outn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X338 d2s_slot_0.vbn d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X339 a_57580_14782# a_57860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X340 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X341 w_19534_46450# a_21114_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X342 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X343 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X344 vss_5v0 d2s_slot_0.vbn a_3180_9640# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X345 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpc_oa oa_core_pd_0.oa_npair_slot_0.vnc vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X346 d2s_slot_0.l1 s16_an_1_vabp d2s_slot_0.l2 d2s_slot_0.l2 pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X347 pad_ref_rb_0.vref_s2d_rb_0.ni bias_dist_pd_0.en0_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X348 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X349 a_50472_43634# a_50192_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X350 vdd_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X351 dig_out[1] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X352 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X353 vdd_5v0 a_21997_40248# a_22461_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X354 vss_5v0 dig_in[0] a_29232_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X355 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X356 a_4042_65982# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X357 a_52712_43634# a_52992_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X358 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u2 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X359 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X360 s16_ctrl_0.xgate_2.ena s16_ctrl_0.xgate_2.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X361 s16_an_1_vabn d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=4u
X362 vdd_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X363 vss_5v0 d2s_slot_0.en_b d2s_slot_0.ed_x vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X364 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X365 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X366 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X367 d2s_slot_0.l1 a_3276_9596# a_3180_9640# vss_5v0 nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X368 vdd_5v0 s16_an_0_vbp w_20922_67754# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X369 vss_5v0 dig_in[1] a_30240_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X370 a_23677_31456# a_23589_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X371 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X372 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X373 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X374 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X375 d2s_slot_0.vinp s16_ctrl_0.xgate_0.ena_b s16_an_0_outp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X376 s16_ctrl_0.xgate_5.ena s16_ctrl_0.xgate_5.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X377 d2s_slot_0.ls_s1n d2s_slot_0.ls_net1 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X378 bg_core_pd_0.pmos_bg_mirror_0.ca bias_dist_pd_0.vpc_bg bg_core_pd_0.bg_npair_slot_0.g vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X379 bias_dist_pd_0.iout0 bias_dist_pd_0.en0_b bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X380 vss_5v0 a_2012_47080# a_2012_47080# vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X381 vss_5v0 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X382 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X383 bias_dist_pd_0.vpg_bg a_62060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X384 vdd_5v0 s16_an_0_vbp s16_an_0_vbp vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X385 d2s_slot_0.rt_u0 a_26272_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X386 a_2562_19750# d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X387 vss_5v0 d2s_slot_0.ni d2s_slot_0.ni vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X388 vss_5v0 d2s_slot_0.vbn a_3180_11952# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X389 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X390 a_27112_17109# a_28512_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X391 vdd_5v0 a_24141_31268# oa_core_pd_0.en_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X392 vss_5v0 d2s_slot_0.ni d2s_slot_0.vbp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X393 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X394 a_29232_41228# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X395 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X396 vdd_5v0 a_18261_31268# bias_dist_pd_0.en0_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X397 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X398 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X399 a_2780_15880# s16_an_1_vabn d2s_slot_0.l1 vss_5v0 nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=1u
X400 a_64580_14782# a_63740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X401 a_53100_14782# a_53380_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X402 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X403 vss_5v0 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X404 vdd_5v0 a_23677_31456# a_24141_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X405 vss_5v0 bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X406 vss_5v0 d2s_slot_0.vbn a_3180_9640# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X407 s16_an_0_outn d2s_slot_0.en_3v3 s16_an_0_vcm vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X408 vdd_3v3 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X409 a_27552_39212# s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X410 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X411 a_27672_17109# a_27952_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X412 a_3180_9640# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X413 vdd_5v0 a_21997_40248# a_21909_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X414 vdd_5v0 a_17797_31456# a_18261_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X415 a_3500_59318# s16_an_0_vcm w_20922_67754# w_20922_67754# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X416 a_30240_41228# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X417 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X418 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u3 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X419 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X420 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X421 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X422 bg_core_pd_0.bg_res_0.eb a_61500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X423 a_19714_61779# a_19434_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X424 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X425 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X426 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X427 vss_5v0 d2s_slot_0.ni s16_an_1_vabp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X428 s16_an_0_vref analog_bus3 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X429 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u0 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X430 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=1.92p pd=8.96u as=0 ps=0 w=4u l=1u
X431 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X432 bias_dist_pd_0.vpc_oa oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X433 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X434 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X435 bg_core_pd_0.bg_res_0.eb bg_core_pd_0.bg_npair_slot_0.g bias_dist_pd_0.vpc_bg vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X436 a_4821_40340# a_4357_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X437 d2s_slot_0.en_3v3_b bg_core_pd_0.en vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X438 vss_5v0 d2s_slot_0.en_3v3 d2s_slot_0.ls_inn vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X439 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X440 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X441 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X442 vdd_5v0 d2s_slot_0.l2 d2s_slot_0.pr vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X443 a_52540_14782# a_52820_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X444 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X445 vdd_5v0 d2s_slot_0.vbp a_3276_9596# vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X446 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X447 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X448 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X449 s16_ctrl_0.xgate_4.ena s16_ctrl_0.xgate_4.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X450 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X451 a_16748_2236# a_16748_2236# a_16228_2236# vss_5v0 nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=2u
X452 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X453 a_21997_40248# s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X454 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X455 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X456 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X457 vss_5v0 a_2012_50356# s16_an_0_y vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X458 vss_5v0 bias_dist_pd_0.en0_b s16_an_0_vcm vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X459 vss_5v0 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X460 a_69060_14782# a_69340_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X461 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_27552_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X462 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X463 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X464 a_58140_14782# a_57300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X465 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X466 bias_dist_pd_0.iout1 bias_dist_pd_0.en0_b bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X467 w_20922_67754# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X468 a_28224_40780# s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X469 s16_ctrl_0.bus1 s16_ctrl_0.xgate_4.ena_b s16_an_0_outn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X470 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bd vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X471 vss_5v0 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y a_11829_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X472 vdd_5v0 a_29557_31456# a_29469_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X473 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X474 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X475 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X476 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_31584_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X477 vss_5v0 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X478 vss_5v0 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X479 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y a_29568_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X480 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X481 d2s_slot_0.rt_u3 a_27392_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X482 s16_an_0_vbp s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X483 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X484 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X485 vdd_5v0 d2s_slot_0.l2 d2s_slot_0.pr vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X486 vdd_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X487 a_10237_40248# s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X488 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X489 dig_out[7] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X490 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X491 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X492 a_3180_11952# a_3276_9596# s16_an_1_b vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X493 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X494 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X495 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X496 d2s_slot_0.rt_u2 s16_an_0_vcm a_3180_11952# d2s_slot_0.rt_u2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X497 s16_an_0_y a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X498 a_53272_43634# a_52992_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X499 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X500 bg_core_pd_0.l2s_su_bg_0.ks bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X501 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X502 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X503 d2s_slot_0.ni d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X504 a_26552_17109# a_29072_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X505 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X506 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X507 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X508 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X509 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X510 vss_5v0 d2s_slot_0.ls_inp d2s_slot_0.ls_s1n vss_5v0 nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X511 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X512 s16_an_0_outp a_2276_57530# s16_an_0_x vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X513 a_30576_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X514 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X515 s16_an_0_y a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X516 d2s_slot_0.vbn d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X517 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X518 a_70740_14782# a_69340_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X519 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X520 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_27552_39212# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X521 vdd_5v0 d2s_slot_0.ls_s1n d2s_slot_0.ls_s2n vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X522 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X523 a_52712_43634# a_52432_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X524 vdd_5v0 a_16117_40248# a_16581_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X525 vss_5v0 d2s_slot_0.ni a_2562_19750# vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X526 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X527 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X528 bias_dist_pd_0.selbg bias_dist_pd_0.selbg_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X529 d2s_slot_0.pr a_2562_19750# s16_an_1_a vdd_5v0 pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X530 s16_an_1_vabp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X531 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X532 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.ld vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X533 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X534 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X535 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X536 oa_core_pd_0.l2s_su_oa_0.ms1 oa_core_pd_0.en_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X537 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X538 bias_dist_pd_0.ivcm bias_dist_pd_0.vpc_bg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X539 a_16581_40340# a_16117_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X540 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X541 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X542 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u3 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X543 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u1 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X544 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X545 a_3180_11952# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X546 vss_5v0 a_21997_40248# a_22461_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X547 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u0 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X548 vss_5v0 d2s_slot_0.vbn a_3180_9640# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X549 oa_core_pd_0.en oa_core_pd_0.en_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X550 vss_5v0 a_2012_50356# a_3500_59318# vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X551 vss_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X552 bias_dist_pd_0.selbg_b a_30021_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X553 a_67380_14782# a_66540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X554 a_55900_14782# a_56180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X555 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X556 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X557 s16_ctrl_0.vcm_rb bias_dist_pd_0.en0_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X558 d2s_slot_0.ls_inp d2s_slot_0.ls_inn vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X559 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X560 vss_5v0 d2s_slot_0.vbn a_3180_11952# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X561 vss_5v0 a_2012_50356# a_4532_52248# vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X562 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X563 vdd_5v0 d2s_slot_0.vbp a_3276_9596# vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X564 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X565 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X566 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X567 a_49352_43634# a_49072_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X568 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X569 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X570 vdd_5v0 a_18261_31268# bias_dist_pd_0.en0_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X571 a_3180_11952# s16_an_0_vcm d2s_slot_0.rb_u3 d2s_slot_0.rb_u3 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X572 a_64020_14782# a_64300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X573 a_21997_40248# a_21909_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X574 a_53100_14782# a_52260_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X575 d2s_slot_0.l1 s16_an_1_vabn a_2780_15880# vss_5v0 nfet_06v0 ad=1.2p pd=4.6u as=1.2p ps=4.6u w=4u l=1u
X576 a_21909_40340# s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X577 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bs vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X578 vss_5v0 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X579 vdd_5v0 a_17797_31456# a_18261_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X580 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X581 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X582 a_2276_47036# d2s_slot_0.en_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X583 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X584 vss_5v0 s16_ctrl_0.s16_mode_0.bs a_29557_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X585 bg_core_pd_0.bg_npair_slot_0.g bias_dist_pd_0.vpc_bg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X586 d2s_slot_0.rb_u2 s16_an_1_vfb a_3180_9640# d2s_slot_0.rb_u2 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X587 a_3500_59318# a_2276_57530# a_3242_65842# vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X588 vdd_5v0 s16_an_0_vbp a_2276_57530# vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X589 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y a_27552_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X590 a_66820_14782# a_65980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X591 a_55340_14782# a_55620_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X592 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X593 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X594 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X595 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs a_31584_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X596 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X597 vdd_5v0 a_3242_65842# a_4042_67602# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X598 vss_5v0 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y a_21909_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X599 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X600 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X601 vss_5v0 d2s_slot_0.en_b a_11312_2236# vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X602 a_17797_31456# a_17709_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X603 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X604 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.en vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X605 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X606 vss_5v0 a_2012_50356# s16_an_0_x vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X607 vss_5v0 a_4357_40248# a_4821_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X608 a_11917_31456# s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X609 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X610 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X611 a_29568_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X612 bias_dist_pd_0.selbg_b a_30021_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X613 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X614 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X615 vdd_3v3 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X616 a_50472_43634# a_50752_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X617 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X618 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X619 w_19534_67754# s16_an_0_outp a_4532_52248# w_19534_67754# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X620 d2s_slot_0.ls_s2n d2s_slot_0.ls_s1n vdd_5v0 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X621 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X622 a_4357_40248# a_4269_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X623 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X624 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X625 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X626 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.sb vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X627 vss_5v0 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y a_10149_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X628 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.vpg_oa vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X629 vss_5v0 a_17797_31456# a_18261_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X630 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X631 a_2780_15880# s16_an_1_vcn2 d2s_slot_0.l2 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=1u
X632 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X633 vdd_5v0 a_4357_40248# a_4821_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X634 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X635 d2s_slot_0.rt_u0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X636 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X637 a_70740_14782# a_71020_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X638 d2s_slot_0.vbp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X639 s16_an_1_b a_3276_9596# a_3180_11952# vss_5v0 nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X640 d2s_slot_0.l2 a_2562_19750# d2s_slot_0.pl vdd_5v0 pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X641 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X642 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X643 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X644 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.selbg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X645 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X646 a_3276_9596# d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X647 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X648 a_11216_4032# d2s_slot_0.en_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X649 vss_5v0 s16_ctrl_0.s16_mode_0.lx a_10237_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X650 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X651 a_62340_14782# bg_core_pd_0.bg_res_0.e2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X652 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X653 d2s_slot_0.rb_u0 a_29072_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X654 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X655 a_30576_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X656 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.vbp vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X657 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_29232_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X658 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X659 d2s_slot_0.en_b d2s_slot_0.ls_s2n vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X660 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X661 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X662 a_11312_2236# d2s_slot_0.en_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X663 a_7962_62030# a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X664 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X665 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X666 a_64580_14782# a_64860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X667 a_53660_14782# a_52820_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X668 d2s_slot_0.iref bias_dist_pd_0.en0_b bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X669 a_2012_50356# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X670 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X671 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X672 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X673 a_3276_9596# a_3276_9596# vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=12u
X674 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X675 vss_5v0 d2s_slot_0.en_b a_11312_2236# vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X676 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_30240_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X677 d2s_slot_0.en_bd d2s_slot_0.ed_x vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X678 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X679 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X680 a_2276_57530# a_2276_57530# vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X681 vss_5v0 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X682 a_23589_31548# s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X683 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X684 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X685 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X686 bias_dist_pd_0.vpg_bg bg_core_pd_0.en vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X687 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X688 a_3180_11952# d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X689 d2s_slot_0.l2 s16_an_1_vcn2 a_2780_15880# vss_5v0 nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=1u
X690 vdd_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X691 vdd_5v0 d2s_slot_0.ls_s2n d2s_slot_0.en_b vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X692 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X693 d2s_slot_0.ls_inn d2s_slot_0.en_3v3 vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X694 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X695 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X696 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X697 d2s_slot_0.ls_s2n d2s_slot_0.ls_s1n vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X698 vss_5v0 a_16117_40248# a_16581_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X699 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X700 d2s_slot_0.en_3v3 d2s_slot_0.en_3v3_b vdd_3v3 vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X701 bg_core_pd_0.l2s_su_bg_0.ms1m bias_dist_pd_0.en0_b bg_core_pd_0.l2s_su_bg_0.ks vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X702 vss_5v0 d2s_slot_0.ni d2s_slot_0.ni vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X703 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X704 a_29557_31456# a_29469_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X705 d2s_slot_0.pl a_2562_19750# d2s_slot_0.l2 vdd_5v0 pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X706 a_66820_14782# a_67100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X707 bias_dist_pd_0.selbg_b a_30021_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X708 a_3180_11952# d2s_slot_0.vinp d2s_slot_0.rt_u0 d2s_slot_0.rt_u0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X709 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X710 a_23677_31456# s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X711 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X712 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X713 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X714 vdd_5v0 s16_an_0_vbp w_19534_46450# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X715 vdd_3v3 dig_in[5] s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X716 oa_core_pd_0.en_b a_24141_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X717 a_11312_2236# d2s_slot_0.en_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X718 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X719 vss_5v0 d2s_slot_0.ni s16_an_1_vabp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X720 vdd_5v0 a_3242_65842# a_4042_65982# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X721 bias_dist_pd_0.vpg_oa bias_dist_pd_0.vpg_oa bias_dist_pd_0.vpg_oa vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=4.72p ps=23.68u w=4u l=4u
X722 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X723 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X724 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X725 d2s_slot_0.vinn s16_ctrl_0.xgate_2.ena_b s16_an_0_outp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X726 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X727 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X728 a_69620_14782# a_65420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X729 a_58140_14782# a_58420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X730 s16_an_0_outp vss_5v0 cap_nmos_06v0 c_width=10u c_length=10u
X731 a_16117_40248# a_16029_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X732 a_16029_40340# s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X733 vss_5v0 vdd_3v3 dig_out[0] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X734 d2s_slot_0.en_b d2s_slot_0.ls_s2n vss_5v0 vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X735 s16_an_1_b a_3276_9596# a_3180_11952# vss_5v0 nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X736 a_17797_31456# s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X737 vss_5v0 d2s_slot_0.ni s16_an_1_vabp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X738 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X739 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X740 bg_core_pd_0.bg_res_0.ea bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.bg_npair_slot_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X741 a_51032_43634# a_50752_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X742 vss_5v0 s16_ctrl_0.s16_mode_0.oa a_23677_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X743 a_30576_39996# dig_in[5] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X744 a_71300_14782# a_61500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X745 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X746 a_28560_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X747 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X748 a_60380_14782# a_59540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X749 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y dig_in[2] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X750 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X751 a_4042_67602# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X752 bias_dist_pd_0.selbg bias_dist_pd_0.selbg_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X753 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X754 bias_dist_pd_0.vpc_bg bias_dist_pd_0.selbg_b bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X755 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X756 a_53272_43634# a_53552_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X757 vdd_5v0 a_4357_40248# a_4269_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X758 vss_5v0 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y a_16029_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X759 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X760 s16_an_0_vref bias_dist_pd_0.en0_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X761 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X762 vdd_5v0 s16_an_0_vbp w_19534_67754# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X763 s16_ctrl_0.xgate_7.ena s16_ctrl_0.xgate_7.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X764 vss_5v0 vdd_3v3 dig_out[2] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X765 vdd_5v0 d2s_slot_0.vbp s16_an_1_vcn2 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X766 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X767 a_28224_40780# dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X768 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_30576_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X769 a_4532_52248# s16_an_0_outn w_20922_46450# w_20922_46450# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X770 s16_ctrl_0.xgate_0.ena s16_ctrl_0.xgate_0.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X771 a_10237_40248# a_10149_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X772 oa_core_pd_0.en_b a_24141_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X773 a_3180_9640# s16_an_1_vfb d2s_slot_0.rb_u2 d2s_slot_0.rb_u2 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X774 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X775 vss_5v0 s16_ctrl_0.s16_mode_0.rc a_11917_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X776 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X777 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X778 oa_core_pd_0.en oa_core_pd_0.en_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X779 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X780 vss_5v0 a_30021_31268# bias_dist_pd_0.selbg_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X781 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X782 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.vbp vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X783 bg_core_pd_0.l2s_su_bg_0.ks bias_dist_pd_0.en0_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X784 a_3180_11952# a_3276_9596# s16_an_1_b vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X785 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X786 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X787 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X788 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X789 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X790 vss_5v0 dig_in[2] a_31248_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X791 vss_5v0 a_2276_57530# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X792 a_65140_14782# a_58980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X793 a_4042_67602# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X794 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X795 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X796 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X797 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X798 d2s_slot_0.en_b d2s_slot_0.ls_s2n vdd_5v0 vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X799 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X800 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd bias_dist_pd_0.ivcm pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X801 vss_5v0 dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X802 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X803 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X804 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B a_27552_39212# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X805 bg_core_pd_0.pmos_bg_mirror_0.cb bias_dist_pd_0.vpc_bg bias_dist_pd_0.vpg_bg vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X806 s16_an_1_vabp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X807 vss_5v0 d2s_slot_0.vbn a_3180_11952# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X808 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X809 a_67380_14782# a_67660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X810 a_56460_14782# a_55620_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X811 a_4532_52248# a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X812 vdd_3v3 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X813 s16_an_0_vref s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.vref_rb vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X814 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X815 a_17797_31456# a_17709_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X816 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X817 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X818 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X819 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X820 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X821 d2s_slot_0.rb_u2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X822 a_49352_43634# a_49632_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X823 vss_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X824 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X825 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X826 a_31248_41228# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X827 a_58700_14782# a_58980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X828 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X829 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X830 vdd_5v0 a_4357_40248# a_4821_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X831 vss_5v0 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X832 vdd_3v3 d2s_slot_0.ls_inn d2s_slot_0.ls_inp vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X833 a_55900_14782# a_55060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X834 vdd_5v0 s16_an_0_vbp a_2012_50356# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X835 a_51592_43634# a_51312_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X836 a_17709_31548# s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X837 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X838 a_3180_9640# d2s_slot_0.vinn d2s_slot_0.rt_u1 d2s_slot_0.rt_u1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X839 a_2780_15880# s16_an_1_vcn2 d2s_slot_0.l2 vss_5v0 nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=1u
X840 vdd_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X841 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X842 vdd_5v0 a_16117_40248# a_16029_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X843 vss_5v0 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y a_23589_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X844 vss_5v0 vdd_3v3 dig_out[6] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X845 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X846 bg_core_pd_0.l2s_su_bg_0.ms1m bias_dist_pd_0.en0_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X847 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X848 a_30576_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X849 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X850 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X851 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X852 vss_5v0 a_2012_50356# s16_an_0_y vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X853 s16_an_0_vcm s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.vcm_rb vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X854 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X855 vss_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X856 d2s_slot_0.vbp d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X857 vss_5v0 a_2276_57530# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X858 oa_core_pd_0.en_b a_24141_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X859 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X860 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X861 bias_dist_pd_0.en0_b a_18261_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X862 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X863 a_3180_9640# s16_an_0_vcm d2s_slot_0.rb_u0 d2s_slot_0.rb_u0 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X864 a_3180_11952# s16_an_0_vcm d2s_slot_0.rb_u1 d2s_slot_0.rb_u1 pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X865 vdd_5v0 s16_an_0_vbp w_20922_46450# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X866 vdd_3v3 dig_in[0] s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X867 vdd_5v0 d2s_slot_0.vbp s16_an_1_vcn2 vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X868 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X869 d2s_slot_0.pl d2s_slot_0.l2 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X870 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X871 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X872 d2s_slot_0.rt_u0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X873 d2s_slot_0.rb_u0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X874 a_62900_14782# a_63180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X875 vss_5v0 vdd_3v3 dig_out[8] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X876 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X877 s16_ctrl_0.bus0 s16_ctrl_0.xgate_4.ena s16_an_0_outp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X878 vss_5v0 d2s_slot_0.ls_inn d2s_slot_0.ls_net1 vss_5v0 nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X879 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X880 vdd_3v3 dig_in[1] s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X881 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X882 a_30576_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X883 a_3276_9596# d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X884 a_71300_14782# a_70460_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X885 a_59820_14782# a_60100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X886 vss_5v0 a_18261_31268# bias_dist_pd_0.en0_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X887 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X888 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X889 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X890 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X891 a_28560_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X892 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X893 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X894 a_4269_40340# s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X895 s16_an_0_x a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X896 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u2 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X897 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X898 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X899 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X900 vdd_5v0 d2s_slot_0.ls_s2n d2s_slot_0.en_b vdd_5v0 pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X901 s16_an_0_x a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X902 a_31584_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X903 pad_ref_rb_0.vref_s2d_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X904 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X905 s16_ctrl_0.xgate_4.ena s16_ctrl_0.xgate_4.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X906 s16_ctrl_0.vref_rb vss_5v0 cap_nmos_06v0_b c_width=36u c_length=36u
X907 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X908 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X909 a_62340_14782# a_61780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X910 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X911 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X912 d2s_slot_0.vbp d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X913 vdd_5v0 s16_an_0_vbp w_20922_67754# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X914 a_20274_61779# a_19994_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X915 a_29232_41228# dig_in[0] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X916 oa_core_pd_0.oa_npair_slot_0.vnc bias_dist_pd_0.vpc_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X917 a_29557_31456# a_29469_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X918 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X919 dig_out[5] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X920 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X921 oa_core_pd_0.l2s_su_oa_0.ks oa_core_pd_0.en_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X922 a_3180_9640# a_3276_9596# d2s_slot_0.l1 vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X923 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X924 bias_dist_pd_0.en0_b a_18261_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X925 a_4357_40248# s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X926 a_2012_50356# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X927 vss_5v0 a_24141_31268# oa_core_pd_0.en_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X928 a_53660_14782# a_53940_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X929 vdd_5v0 s16_an_0_vbp s16_an_0_vbp vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X930 a_30240_41228# dig_in[1] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X931 vss_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X932 d2s_slot_0.vinp s16_ctrl_0.xgate_2.ena s16_an_0_outn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X933 vdd_5v0 a_23677_31456# a_23589_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X934 vss_5v0 a_2012_47080# a_7962_62030# vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X935 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X936 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X937 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X938 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X939 d2s_slot_0.vinn s16_ctrl_0.xgate_7.ena s16_ctrl_0.bus1 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X940 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X941 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X942 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=1.92p pd=8.96u as=0 ps=0 w=4u l=1u
X943 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X944 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X945 d2s_slot_0.en_3v3_b bg_core_pd_0.en vdd_3v3 vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X946 vdd_5v0 a_10237_40248# a_10149_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X947 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X948 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X949 bg_core_pd_0.pmos_bg_mirror_0.ca bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X950 a_59260_14782# a_57860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X951 vdd_5v0 a_3242_65842# a_5850_65982# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X952 a_4532_52248# a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X953 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X954 a_30021_31268# a_29557_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X955 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X956 d2s_slot_0.pl d2s_slot_0.l2 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X957 bias_dist_pd_0.vpg_oa oa_core_pd_0.en vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X958 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X959 vss_5v0 d2s_slot_0.vbn a_3180_11952# vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X960 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X961 a_2012_47080# a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X962 s16_an_1_vcn2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X963 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X964 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X965 w_19534_46450# s16_an_0_vcm a_3500_59318# w_19534_46450# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X966 vdd_5v0 a_11917_31456# a_11829_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X967 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u1 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X968 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X969 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X970 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y dig_in[5] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X971 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X972 vdd_3v3 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X973 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X974 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X975 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X976 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X977 a_5850_65982# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X978 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X979 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X980 vdd_3v3 d2s_slot_0.en_3v3 d2s_slot_0.ls_inn vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X981 a_69620_14782# a_62060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X982 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X983 a_54392_43634# a_54112_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X984 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X985 a_58700_14782# a_54500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X986 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X987 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X988 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X989 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X990 d2s_slot_0.rb_u3 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X991 d2s_slot_0.vinp s16_ctrl_0.xgate_7.ena s16_ctrl_0.bus0 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X992 d2s_slot_0.rt_u2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X993 d2s_slot_0.rb_u1 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X994 vss_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X995 vss_5v0 dig_in[5] a_30576_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X996 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X997 vdd_3v3 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X998 a_51032_43634# a_51312_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X999 vdd_5v0 a_10237_40248# a_10701_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X1000 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_28560_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X1001 bias_dist_pd_0.vpg_bg bias_dist_pd_0.vpc_bg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X1002 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X1003 a_71860_14782# a_71020_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1004 a_60380_14782# a_60660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1005 bias_dist_pd_0.vpc_oa oa_core_pd_0.l2s_su_oa_0.ks vss_5v0 vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X1006 vss_5v0 d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X1007 vss_5v0 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y a_17709_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X1008 a_3212_24880# d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=4u
X1009 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1010 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X1011 vss_5v0 d2s_slot_0.ni s16_an_1_vabp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X1012 a_53832_43634# a_53552_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1013 a_30576_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1014 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X1015 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X1016 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1017 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X1018 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X1019 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X1020 vss_5v0 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X1021 vdd_3v3 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1022 a_51980_14782# bg_core_pd_0.bg_res_0.ea vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1023 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1024 bias_dist_pd_0.en0_b a_18261_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X1025 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1026 a_16117_40248# s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X1027 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1028 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1029 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1030 vdd_5v0 d2s_slot_0.l2 d2s_slot_0.pl vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X1031 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X1032 vss_5v0 s16_ctrl_0.s16_mode_0.bd a_21997_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X1033 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1034 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X1035 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X1036 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X1037 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1038 w_19534_46450# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1039 bg_core_pd_0.pmos_bg_mirror_0.cb bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X1040 dig_out[11] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X1041 vss_5v0 a_2012_50356# a_3500_59318# vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X1042 d2s_slot_0.rt_u1 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1043 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1044 a_65140_14782# a_65420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1045 a_54220_14782# bias_dist_pd_0.vpc_bg vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1046 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X1047 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y a_30576_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1048 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u2 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X1049 vdd_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X1050 vdd_5v0 a_21997_40248# a_21909_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X1051 bg_core_pd_0.bg_res_0.eb bg_core_pd_0.bg_npair_slot_0.g bias_dist_pd_0.vpc_bg vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X1052 oa_core_pd_0.l2s_p_w2l1_0.d bias_dist_pd_0.vpc_oa oa_core_pd_0.pmos_oa_core_mirror_0.c2 vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=1u
X1053 d2s_slot_0.vinn s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.bus1 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X1054 bg_core_pd_0.bg_res_0.ea bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.bg_npair_slot_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X1055 w_20922_67754# s16_an_0_vcm a_3500_59318# w_20922_67754# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X1056 vss_5v0 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y a_4269_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X1057 a_31584_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X1058 bg_core_pd_0.pmos_bg_mirror_0.cb bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X1059 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.lx vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X1060 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X1061 a_67940_14782# a_67100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1062 a_56460_14782# a_56740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1063 vss_5v0 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X1064 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1065 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u1 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1066 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rb_u3 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1067 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1068 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_31248_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1069 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1070 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1071 a_49912_43634# a_49632_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1072 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1073 a_2276_47036# vss_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=50u
X1074 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X1075 vdd_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X1076 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X1077 vss_5v0 a_2012_47080# a_2012_47080# vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X1078 a_2276_57530# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X1079 vss_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X1080 vdd_5v0 a_17797_31456# a_17709_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X1081 s16_an_1_vcn2 s16_an_1_vcn2 a_16748_2236# vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=2u
X1082 vss_5v0 s16_ctrl_0.s16_mode_0.ld a_4357_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X1083 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X1084 vss_5v0 d2s_slot_0.ls_s2n d2s_slot_0.en_b vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X1085 vdd_5v0 a_11917_31456# a_12381_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X1086 d2s_slot_0.ls_inp d2s_slot_0.ls_inn vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X1087 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1088 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X1089 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X1090 a_51592_43634# a_51872_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1091 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1092 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.rt_u3 vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X1093 d2s_slot_0.vinp s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.bus0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X1094 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.vbn vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1095 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_30576_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X1096 d2s_slot_0.vbp d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1097 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1098 vdd_5v0 d2s_slot_0.l2 d2s_slot_0.pl vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X1099 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X1100 a_24141_31268# a_23677_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1101 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1102 a_4532_52248# s16_an_0_outp w_19534_67754# w_19534_67754# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X1103 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1104 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X1105 vdd_3v3 dig_in[6] s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1106 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1107 vss_5v0 a_29557_31456# a_30021_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X1108 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X1109 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X1110 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1111 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1112 a_71860_14782# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1113 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X1114 bias_dist_pd_0.iout0 bg_core_pd_0.en pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X1115 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X1116 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X1117 a_27552_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1118 d2s_slot_0.vinn s16_ctrl_0.xgate_0.ena s16_an_0_outn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X1119 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X1120 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X1121 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X1122 s16_an_0_x a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X1123 a_53832_43634# a_54112_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1124 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A a_28224_40780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X1125 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1126 d2s_slot_0.rb_u3 s16_an_0_vcm a_3180_11952# d2s_slot_0.rb_u3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X1127 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X1128 a_63460_14782# a_60660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1129 a_51980_14782# a_52260_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1130 a_31584_39996# dig_in[6] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1131 a_12381_31268# a_11917_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1132 vdd_5v0 d2s_slot_0.vbp s16_an_1_vabn vdd_5v0 pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X1133 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt bias_dist_pd_0.ivcm pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X1134 a_21997_40248# a_21909_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X1135 a_29568_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1136 vdd_5v0 a_23677_31456# a_23589_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X1137 vdd_3v3 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1138 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X1139 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X1140 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1141 d2s_slot_0.ni d2s_slot_0.en_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X1142 a_65700_14782# a_65980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1143 w_19534_46450# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1144 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1145 bg_core_pd_0.pmos_bg_mirror_0.ca bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X1146 a_54780_14782# a_53380_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1147 s16_an_0_outn a_7962_62030# a_4042_67602# vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X1148 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X1149 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X1150 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_31584_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X1151 vss_5v0 d2s_slot_0.ls_s2n d2s_slot_0.en_b vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X1152 a_7916_47940# a_2276_47036# d2s_slot_0.en_3v3 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X1153 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X1154 d2s_slot_0.rb_u1 s16_an_0_vcm a_3180_11952# d2s_slot_0.rb_u1 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X1155 s16_an_0_outp a_7962_62030# a_4042_65982# vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X1156 bias_dist_pd_0.ivcm a_47952_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1157 vss_5v0 a_11917_31456# a_12381_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X1158 d2s_slot_0.rb_u0 s16_an_0_vcm a_3180_9640# d2s_slot_0.rb_u0 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X1159 a_62900_14782# a_61220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1160 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1161 vss_5v0 vss_5v0 vss_5v0 vss_5v0 nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X1162 a_4042_65982# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X1163 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X1164 w_20922_46450# a_20554_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X1165 vdd_3v3 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X1166 d2s_slot_0.vinp s16_ctrl_0.xgate_0.ena s16_an_0_outp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X1167 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X1168 oa_core_pd_0.l2s_su_oa_0.ks oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X1169 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X1170 vdd_5v0 a_11917_31456# a_11829_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X1171 s16_ctrl_0.bus1 analog_bus1 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X1172 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1173 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bias_dist_pd_0.vpc_bg bias_dist_pd_0.ivcm vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X1174 vss_5v0 d2s_slot_0.vbn vss_5v0 vss_5v0 nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X1175 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X1176 vss_5v0 s16_ctrl_0.s16_mode_0.sb a_16117_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X1177 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X1178 d2s_slot_0.rt_u3 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X1179 a_67940_14782# a_68220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1180 vdd_5v0 d2s_slot_0.ed_x d2s_slot_0.en_bd vdd_5v0 pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X1181 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X1182 a_57020_14782# a_56180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1183 dig_out[3] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X1184 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X1185 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X1186 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1187 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X1188 d2s_slot_0.en_3v3 d2s_slot_0.en_3v3 a_11216_4032# vss_5v0 nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X1189 w_19534_67754# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1190 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X1191 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X1192 a_4357_40248# a_4269_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X1193 vdd_5v0 a_10237_40248# a_10701_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X1194 w_20922_46450# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X1195 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X1196 s16_an_1_vcn2 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X1197 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X1198 s16_an_0_vbp a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X1199 d2s_slot_0.ni d2s_slot_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X1200 a_70180_14782# a_68780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1201 a_59260_14782# a_59540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1202 d2s_slot_0.l1 a_3276_9596# a_3180_9640# vss_5v0 nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X1203 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1204 d2s_slot_0.rt_u3 s16_an_1_vfb a_3180_9640# d2s_slot_0.rt_u3 pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X1205 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X1206 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X1207 a_10701_40340# a_10237_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1208 s16_ctrl_0.vref_rb bias_dist_pd_0.en0_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X1209 s16_an_1_en_hvd d2s_slot_0.en_bd vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X1210 d2s_slot_0.rt_u2 a_25712_9721# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X1211 vdd_5v0 d2s_slot_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1212 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X1213 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1214 bias_dist_pd_0.selbg_b a_30021_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X1215 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X1216 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X1217 a_52152_43634# a_51872_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1218 a_29469_31548# s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X1219 vdd_5v0 d2s_slot_0.vbp d2s_slot_0.vbn vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X1220 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X1221 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X1222 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X1223 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X1224 bg_core_pd_0.en bias_dist_pd_0.en0_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X1225 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X1226 s16_ctrl_0.xgate_0.ena s16_ctrl_0.xgate_0.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
.ends

