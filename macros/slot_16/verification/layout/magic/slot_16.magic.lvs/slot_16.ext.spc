* NGSPICE file created from slot_16.ext - technology: gf180mcuD

.subckt slot_16 s16_an_1_vinp s16_an_1_vinn s16_an_1_iref s16_an_1_en_3v3 s16_an_1_en_3v3_b
+ s16_an_0_outn s16_an_0_outp s16_an_0_vref s16_an_0_vbp s16_an_0_vcm s16_an_0_x s16_an_0_y
+ analog_bus3 analog_bus2 analog_bus1 analog_bus0 vbias ibias0 ibias1 dig_out[0] dig_out[1]
+ dig_out[2] dig_out[3] dig_out[4] dig_out[5] dig_out[6] dig_out[7] dig_out[8] dig_out[9]
+ dig_out[10] dig_out[11] dig_in[0] dig_in[1] dig_in[2] dig_in[3] dig_in[4] dig_in[5]
+ dig_in[6] dig_in[7] dig_in[8] dig_in[9] dig_in[10] dig_in[11] dig_in[12] dig_in[13]
+ dig_in[14] dig_in[15] dig_in[16] dig_in[17] dig_in[18] dig_in[19] dig_in[20] dig_in[21]
+ dig_in[22] dig_in[23] reset enable clk vdd_3v3 vss_5v0 vdd_5v0
X0 s16_an_0_vbp a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X1 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X2 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X3 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X4 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0.34052n ps=1.57908m w=1.665u l=2u
X5 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X6 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X7 vdd_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X8 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X9 a_54392_43634# a_54672_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 vss_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X11 vdd_5v0 s16_an_0_vbp w_19534_46450# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X12 a_27552_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X13 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.38446n ps=1.95532m w=1u l=4u
X14 bias_dist_pd_0.vpg_bg bg_core_pd_0.l2s_su_bg_0.ks vss_5v0 vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X15 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X16 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.oa vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X17 a_29557_31456# s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X18 vss_5v0 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X19 vdd_5v0 a_11917_31456# a_12381_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X20 vdd_5v0 s16_an_0_vbp a_2276_57530# vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X21 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X22 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X23 a_31584_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X24 s16_ctrl_0.bus1 s16_ctrl_0.xgate_4.ena s16_an_0_outn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X25 a_60940_14782# a_60100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X26 bias_dist_pd_0.vpc_bg s16_ctrl_0.bs5 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X27 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X28 s16_an_0_outp s16_an_1_en_3v3 s16_an_0_vcm vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X29 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X30 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X31 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X32 a_10149_40340# s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X33 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X34 a_18261_31268# a_17797_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X35 s16_an_0_vcm analog_bus2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X36 vss_5v0 a_2276_47036# a_2012_47080# vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X37 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X38 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X39 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X40 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X41 vss_5v0 a_23677_31456# a_24141_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X42 a_11917_31456# a_11829_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X43 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X44 a_66260_14782# a_64860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X45 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.rc vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X46 a_54780_14782# a_55060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X47 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X48 a_27552_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X49 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_30576_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X50 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y a_28560_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X51 a_48232_43634# a_47952_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 vdd_3v3 dig_in[2] s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X53 vss_5v0 a_2276_57530# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X54 a_68500_14782# a_68780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 a_57580_14782# a_56740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X56 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X57 a_31584_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X58 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X59 a_16117_40248# a_16029_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X60 vss_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X61 s16_an_0_outn a_2276_57530# s16_an_0_y vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X62 vss_5v0 s16_ctrl_0.s16_mode_0.en a_17797_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X63 vdd_5v0 a_30021_31268# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X64 vdd_5v0 a_17797_31456# a_17709_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X65 s16_ctrl_0.bus0 s16_ctrl_0.xgate_4.ena_b s16_an_0_outp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X66 a_49912_43634# a_50192_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X67 a_65700_14782# a_64300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X68 a_54220_14782# a_54500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X69 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X70 vdd_5v0 a_29557_31456# a_30021_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X71 a_3242_65842# a_7962_62030# a_5850_65982# vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X72 w_20922_46450# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X73 a_22461_40340# a_21997_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X74 dig_out[9] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X75 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X76 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X77 vdd_5v0 a_3242_65842# a_5850_65982# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X78 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X79 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X80 vss_5v0 a_2012_47080# s16_an_0_vbp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X81 a_31248_41228# dig_in[2] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X82 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X83 a_5850_65982# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X84 a_2276_57530# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X85 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X86 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X87 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X88 vdd_3v3 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X89 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X90 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X91 s16_an_0_vcm a_2276_47036# s16_an_0_outp vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X92 s16_an_1_vinp s16_ctrl_0.xgate_2.ena_b s16_an_0_outn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X93 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X94 vss_5v0 a_2012_47080# s16_an_0_vbp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X95 s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X96 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X97 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=24u c_length=24u
X98 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X99 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X100 w_20922_67754# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X101 vdd_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X102 a_7962_62030# a_7962_62030# vdd_5v0 vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=6u
X103 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X104 vss_5v0 a_2276_57530# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X105 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y dig_in[6] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X106 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X107 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X108 vdd_5v0 a_21997_40248# a_22461_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X109 a_4532_52248# a_2276_57530# vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X110 vdd_5v0 s16_an_0_vbp a_2012_50356# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X111 s16_ctrl_0.oa5_b a_24141_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X112 vss_5v0 a_10237_40248# a_10701_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X113 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X114 a_60940_14782# a_61220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X115 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X116 a_23677_31456# a_23589_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X117 w_19534_67754# a_19434_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X118 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A a_27552_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X119 s16_ctrl_0.xgate_5.ena s16_ctrl_0.xgate_5.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X120 vss_5v0 bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X121 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X122 vss_5v0 a_30021_31268# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X123 vdd_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X124 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X125 vss_5v0 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y a_29469_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X126 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X127 vdd_5v0 a_4357_40248# a_4269_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X128 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X129 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X130 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X131 a_48792_43634# a_48512_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X132 vss_5v0 dig_in[6] a_31584_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X133 vss_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X134 a_63460_14782# a_63740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X135 a_52540_14782# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X136 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X137 a_2012_50356# a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X138 a_10237_40248# a_10149_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X139 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_29568_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X140 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X141 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X142 a_27552_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X143 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_30576_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X144 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X145 a_19714_61779# a_21114_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X146 vdd_5v0 s16_an_0_vbp w_20922_46450# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X147 w_20922_46450# s16_an_0_outn a_4532_52248# w_20922_46450# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X148 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X149 s16_an_1_en_3v3 s16_an_1_en_3v3_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X150 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X151 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=12u c_length=12u
X152 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X153 a_31584_38800# s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X154 a_69060_14782# a_68220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X155 bias_dist_pd_0.vpc_oa bias_dist_pd_0.vpc_oa bias_dist_pd_0.vpg_oa vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X156 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X157 vss_5v0 vdd_3v3 dig_out[4] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X158 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X159 pad_ref_rb_0.vref_s2d_rb_0.vbnc pad_ref_rb_0.vref_s2d_rb_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=15u
X160 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] a_28224_40780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X161 a_2012_47080# s16_an_1_en_3v3 bias_dist_pd_0.iout1 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X162 oa_core_pd_0.pmos_oa_core_mirror_0.c2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X163 vdd_5v0 a_3242_65842# a_4042_65982# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X164 oa_core_pd_0.l2s_su_oa_0.ms1 s16_ctrl_0.oa5_b oa_core_pd_0.l2s_su_oa_0.ks vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X165 vdd_5v0 s16_an_0_vbp w_19534_67754# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X166 a_20274_61779# a_20554_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X167 vss_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X168 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X169 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X170 s16_an_0_vbp s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X171 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X172 vss_5v0 a_2012_50356# s16_an_0_x vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X173 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X174 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X175 s16_ctrl_0.en5 s16_ctrl_0.en5_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X176 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X177 a_68500_14782# a_67660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X178 a_57020_14782# a_57300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X179 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X180 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X181 vss_5v0 a_2276_47036# a_7916_47940# vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X182 a_3500_59318# s16_an_0_vcm w_19534_46450# w_19534_46450# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X183 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B a_31584_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X184 vdd_5v0 a_30021_31268# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X185 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X186 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X187 vdd_5v0 a_24141_31268# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X188 a_70180_14782# a_70460_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X189 a_59820_14782# a_58420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X190 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X191 vdd_5v0 a_29557_31456# a_29469_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X192 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X193 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X194 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X195 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X196 vdd_5v0 a_29557_31456# a_30021_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X197 a_27552_39212# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X198 vdd_5v0 a_23677_31456# a_24141_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X199 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X200 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X201 a_2012_47080# a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X202 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X203 a_52152_43634# a_52432_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X204 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X205 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X206 bg_core_pd_0.bg_res_0.eb a_61780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X207 vss_5v0 a_2012_50356# s16_an_0_y vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X208 vdd_5v0 a_16117_40248# a_16029_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X209 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X210 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X211 w_20922_67754# a_19994_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X212 a_11917_31456# a_11829_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X213 pad_ref_rb_0.vref_s2d_rb_0.ni s16_ctrl_0.en5_b pad_ref_rb_0.iref vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X214 s16_an_0_vref s16_ctrl_0.xgate_5.ena s16_ctrl_0.vref_rb vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X215 vss_5v0 a_18261_31268# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X216 vss_5v0 a_54672_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X217 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_27552_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X218 s16_an_1_vinn s16_ctrl_0.xgate_2.ena s16_an_0_outp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X219 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X220 pad_ref_rb_0.vref_s2d_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X221 s16_ctrl_0.xgate_7.ena s16_ctrl_0.xgate_7.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X222 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X223 s16_an_0_outn a_2276_47036# s16_an_0_vcm vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X224 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X225 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X226 s16_ctrl_0.bus0 analog_bus0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X227 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X228 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X229 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_31584_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X230 a_48792_43634# a_49072_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X231 a_11829_31548# s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X232 a_64020_14782# a_63180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X233 w_19534_67754# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X234 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X235 vdd_5v0 a_10237_40248# a_10149_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X236 vdd_3v3 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X237 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X238 s16_an_0_outn vss_5v0 cap_nmos_06v0 c_width=10u c_length=10u
X239 vdd_5v0 a_16117_40248# a_16581_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X240 s16_ctrl_0.en5_b a_18261_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X241 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X242 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X243 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X244 a_3500_59318# a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X245 s16_ctrl_0.xgate_2.ena s16_ctrl_0.xgate_2.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X246 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y dig_in[0] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X247 a_66260_14782# a_66540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X248 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X249 a_55340_14782# a_53940_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X250 vss_5v0 a_24141_31268# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X251 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X252 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X253 s16_an_0_vcm s16_ctrl_0.xgate_5.ena s16_ctrl_0.vcm_rb vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X254 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X255 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X256 vss_5v0 vdd_3v3 dig_out[10] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X257 vdd_5v0 a_3242_65842# a_4042_67602# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X258 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X259 a_48232_43634# a_48512_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X260 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y dig_in[1] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X261 s16_an_1_vinn s16_ctrl_0.xgate_0.ena_b s16_an_0_outn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X262 a_57580_14782# a_57860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X263 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X264 w_19534_46450# a_21114_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X265 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X266 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X267 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpc_oa oa_core_pd_0.oa_npair_slot_0.vnc vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X268 pad_ref_rb_0.vref_s2d_rb_0.ni s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X269 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X270 a_50472_43634# a_50192_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X271 vdd_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X272 dig_out[1] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X273 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X274 vdd_5v0 a_21997_40248# a_22461_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X275 vss_5v0 dig_in[0] a_29232_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X276 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X277 a_4042_65982# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X278 a_52712_43634# a_52992_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X279 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X280 s16_ctrl_0.xgate_2.ena s16_ctrl_0.xgate_2.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X281 vdd_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X282 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X283 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X284 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X285 vdd_5v0 s16_an_0_vbp w_20922_67754# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X286 vss_5v0 dig_in[1] a_30240_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X287 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X288 a_23677_31456# a_23589_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X289 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X290 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X291 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X292 s16_an_1_vinp s16_ctrl_0.xgate_0.ena_b s16_an_0_outp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X293 bg_core_pd_0.pmos_bg_mirror_0.ca bias_dist_pd_0.vpc_bg bg_core_pd_0.bg_npair_slot_0.g vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X294 pad_ref_rb_0.iref s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X295 s16_ctrl_0.xgate_5.ena s16_ctrl_0.xgate_5.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X296 vss_5v0 a_2012_47080# a_2012_47080# vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X297 vss_5v0 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X298 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X299 bias_dist_pd_0.vpg_bg a_62060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X300 vdd_5v0 s16_an_0_vbp s16_an_0_vbp vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X301 vdd_5v0 a_24141_31268# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X302 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X303 a_29232_41228# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X304 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X305 vdd_5v0 a_18261_31268# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X306 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X307 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X308 a_64580_14782# a_63740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X309 a_53100_14782# a_53380_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X310 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X311 vss_5v0 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X312 vss_5v0 bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X313 vdd_5v0 a_23677_31456# a_24141_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X314 s16_an_0_outn s16_an_1_en_3v3 s16_an_0_vcm vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X315 vdd_3v3 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X316 a_27552_39212# s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X317 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X318 vdd_5v0 a_21997_40248# a_21909_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X319 vdd_5v0 a_17797_31456# a_18261_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X320 a_3500_59318# s16_an_0_vcm w_20922_67754# w_20922_67754# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X321 a_30240_41228# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X322 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X323 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X324 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X325 bg_core_pd_0.bg_res_0.eb a_61500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X326 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X327 a_19714_61779# a_19434_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X328 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X329 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X330 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X331 s16_an_0_vref analog_bus3 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X332 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X333 bias_dist_pd_0.vpc_oa oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X334 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X335 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X336 bg_core_pd_0.bg_res_0.eb bg_core_pd_0.bg_npair_slot_0.g bias_dist_pd_0.vpc_bg vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X337 a_4821_40340# a_4357_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X338 s16_an_1_en_3v3_b s16_ctrl_0.en5 vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X339 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X340 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X341 a_52540_14782# a_52820_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X342 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X343 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X344 s16_ctrl_0.xgate_4.ena s16_ctrl_0.xgate_4.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X345 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X346 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X347 a_21997_40248# s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X348 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X349 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X350 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X351 vss_5v0 a_2012_50356# s16_an_0_y vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X352 vss_5v0 s16_ctrl_0.en5_b s16_an_0_vcm vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X353 vss_5v0 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X354 a_69060_14782# a_69340_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X355 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_27552_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X356 a_58140_14782# a_57300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X357 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X358 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X359 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X360 bias_dist_pd_0.iout1 s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X361 w_20922_67754# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X362 a_28224_40780# s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X363 s16_ctrl_0.bus1 s16_ctrl_0.xgate_4.ena_b s16_an_0_outn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X364 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bd vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X365 vss_5v0 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y a_11829_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X366 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X367 vdd_5v0 a_29557_31456# a_29469_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X368 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X369 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_31584_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X370 vss_5v0 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X371 vss_5v0 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X372 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y a_29568_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X373 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X374 s16_an_0_vbp s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X375 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X376 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X377 vdd_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X378 a_10237_40248# s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X379 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X380 dig_out[7] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X381 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X382 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X383 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X384 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X385 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X386 s16_an_0_y a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X387 a_53272_43634# a_52992_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X388 bg_core_pd_0.l2s_su_bg_0.ks bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X389 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X390 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X391 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X392 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X393 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X394 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X395 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X396 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X397 s16_an_0_outp a_2276_57530# s16_an_0_x vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X398 a_30576_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X399 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X400 s16_an_0_y a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X401 a_70740_14782# a_69340_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X402 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X403 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_27552_39212# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X404 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X405 a_52712_43634# a_52432_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X406 vdd_5v0 a_16117_40248# a_16581_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X407 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X408 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X409 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X410 s16_ctrl_0.bs5 s16_ctrl_0.bs5_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X411 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.ld vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X412 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X413 oa_core_pd_0.l2s_su_oa_0.ms1 s16_ctrl_0.oa5_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X414 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X415 pad_ref_rb_0.ivcm bias_dist_pd_0.vpc_bg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X416 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X417 a_16581_40340# a_16117_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X418 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X419 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X420 vss_5v0 a_21997_40248# a_22461_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X421 s16_ctrl_0.oa5 s16_ctrl_0.oa5_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X422 vss_5v0 a_2012_50356# a_3500_59318# vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X423 vss_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X424 a_67380_14782# a_66540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X425 a_55900_14782# a_56180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X426 s16_ctrl_0.bs5_b a_30021_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X427 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X428 s16_ctrl_0.vcm_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X429 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X430 vss_5v0 a_2012_50356# a_4532_52248# vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X431 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X432 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X433 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X434 a_49352_43634# a_49072_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X435 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X436 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X437 a_64020_14782# a_64300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X438 vdd_5v0 a_18261_31268# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X439 a_21997_40248# a_21909_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X440 a_53100_14782# a_52260_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X441 a_21909_40340# s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X442 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bs vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X443 vss_5v0 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X444 vdd_5v0 a_17797_31456# a_18261_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X445 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X446 a_2276_47036# s16_an_1_en_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X447 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X448 bg_core_pd_0.bg_npair_slot_0.g bias_dist_pd_0.vpc_bg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X449 vss_5v0 s16_ctrl_0.s16_mode_0.bs a_29557_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X450 a_3500_59318# a_2276_57530# a_3242_65842# vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X451 vdd_5v0 s16_an_0_vbp a_2276_57530# vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X452 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y a_27552_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X453 a_66820_14782# a_65980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X454 a_55340_14782# a_55620_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X455 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X456 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X457 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X458 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs a_31584_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X459 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X460 vdd_5v0 a_3242_65842# a_4042_67602# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X461 vss_5v0 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y a_21909_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X462 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X463 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X464 a_17797_31456# a_17709_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X465 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.en vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X466 vss_5v0 a_2012_50356# s16_an_0_x vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X467 vss_5v0 a_4357_40248# a_4821_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X468 a_11917_31456# s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X469 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X470 a_29568_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X471 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X472 s16_ctrl_0.bs5_b a_30021_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X473 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X474 vdd_3v3 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X475 a_50472_43634# a_50752_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X476 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X477 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X478 w_19534_67754# s16_an_0_outp a_4532_52248# w_19534_67754# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X479 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X480 a_4357_40248# a_4269_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X481 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X482 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X483 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X484 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.sb vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X485 vss_5v0 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y a_10149_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X486 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.vpg_oa vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X487 vss_5v0 a_17797_31456# a_18261_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X488 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X489 vdd_5v0 a_4357_40248# a_4821_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X490 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X491 a_70740_14782# a_71020_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X492 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X493 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X494 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X495 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl s16_ctrl_0.bs5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X496 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X497 vss_5v0 s16_ctrl_0.s16_mode_0.lx a_10237_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X498 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X499 a_62340_14782# bg_core_pd_0.bg_res_0.e2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X500 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X501 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X502 a_30576_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X503 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_29232_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X504 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X505 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X506 a_7962_62030# a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X507 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X508 a_64580_14782# a_64860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X509 a_53660_14782# a_52820_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X510 s16_an_1_iref s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X511 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X512 a_2012_50356# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X513 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X514 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X515 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X516 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X517 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_30240_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X518 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X519 a_2276_57530# a_2276_57530# vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X520 vss_5v0 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X521 a_23589_31548# s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X522 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X523 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X524 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X525 bias_dist_pd_0.vpg_bg s16_ctrl_0.en5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X526 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X527 vdd_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X528 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X529 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X530 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X531 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X532 vss_5v0 a_16117_40248# a_16581_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X533 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X534 s16_an_1_en_3v3 s16_an_1_en_3v3_b vdd_3v3 vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X535 bg_core_pd_0.l2s_su_bg_0.ms1m s16_ctrl_0.en5_b bg_core_pd_0.l2s_su_bg_0.ks vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X536 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X537 a_66820_14782# a_67100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X538 a_29557_31456# a_29469_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X539 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X540 s16_ctrl_0.bs5_b a_30021_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X541 a_23677_31456# s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X542 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X543 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X544 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X545 vdd_5v0 s16_an_0_vbp w_19534_46450# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X546 vdd_3v3 dig_in[5] s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X547 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X548 s16_ctrl_0.oa5_b a_24141_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X549 vdd_5v0 a_3242_65842# a_4042_65982# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X550 bias_dist_pd_0.vpg_oa bias_dist_pd_0.vpg_oa bias_dist_pd_0.vpg_oa vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=4.72p ps=23.68u w=4u l=4u
X551 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X552 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X553 s16_an_1_vinn s16_ctrl_0.xgate_2.ena_b s16_an_0_outp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X554 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X555 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X556 a_69620_14782# a_65420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X557 a_58140_14782# a_58420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X558 s16_an_0_outp vss_5v0 cap_nmos_06v0 c_width=10u c_length=10u
X559 a_16117_40248# a_16029_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X560 a_16029_40340# s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X561 vss_5v0 vdd_3v3 dig_out[0] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X562 a_17797_31456# s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X563 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X564 bg_core_pd_0.bg_res_0.ea bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.bg_npair_slot_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X565 a_51032_43634# a_50752_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X566 vss_5v0 s16_ctrl_0.s16_mode_0.oa a_23677_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X567 a_30576_39996# dig_in[5] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X568 a_71300_14782# a_61500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X569 a_28560_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X570 a_60380_14782# a_59540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X571 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X572 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y dig_in[2] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X573 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X574 a_4042_67602# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X575 bias_dist_pd_0.vpc_bg s16_ctrl_0.bs5_b bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X576 s16_ctrl_0.bs5 s16_ctrl_0.bs5_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X577 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X578 a_53272_43634# a_53552_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X579 vdd_5v0 a_4357_40248# a_4269_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X580 vss_5v0 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y a_16029_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X581 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X582 s16_an_0_vref s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X583 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X584 vdd_5v0 s16_an_0_vbp w_19534_67754# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X585 s16_ctrl_0.xgate_7.ena s16_ctrl_0.xgate_7.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X586 vss_5v0 vdd_3v3 dig_out[2] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X587 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X588 a_28224_40780# dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X589 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_30576_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X590 a_4532_52248# s16_an_0_outn w_20922_46450# w_20922_46450# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X591 s16_ctrl_0.xgate_0.ena s16_ctrl_0.xgate_0.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X592 a_10237_40248# a_10149_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X593 s16_ctrl_0.oa5_b a_24141_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X594 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X595 vss_5v0 s16_ctrl_0.s16_mode_0.rc a_11917_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X596 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X597 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X598 s16_ctrl_0.oa5 s16_ctrl_0.oa5_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X599 vss_5v0 a_30021_31268# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X600 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X601 bg_core_pd_0.l2s_su_bg_0.ks s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X602 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X603 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X604 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X605 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X606 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X607 vss_5v0 dig_in[2] a_31248_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X608 vss_5v0 a_2276_57530# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X609 a_65140_14782# a_58980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X610 a_4042_67602# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X611 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X612 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X613 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X614 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X615 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X616 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.ivcm pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X617 vss_5v0 dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X618 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X619 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X620 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B a_27552_39212# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X621 bg_core_pd_0.pmos_bg_mirror_0.cb bias_dist_pd_0.vpc_bg bias_dist_pd_0.vpg_bg vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X622 a_67380_14782# a_67660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X623 a_56460_14782# a_55620_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X624 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X625 a_4532_52248# a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X626 vdd_3v3 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X627 s16_an_0_vref s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.vref_rb vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X628 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X629 a_17797_31456# a_17709_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X630 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X631 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X632 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X633 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X634 a_49352_43634# a_49632_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X635 vss_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X636 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X637 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X638 a_31248_41228# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X639 a_58700_14782# a_58980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X640 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X641 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X642 vdd_5v0 a_4357_40248# a_4821_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X643 vss_5v0 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X644 a_55900_14782# a_55060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X645 vdd_5v0 s16_an_0_vbp a_2012_50356# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X646 a_51592_43634# a_51312_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X647 a_17709_31548# s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X648 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X649 vdd_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X650 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X651 vdd_5v0 a_16117_40248# a_16029_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X652 vss_5v0 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y a_23589_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X653 vss_5v0 vdd_3v3 dig_out[6] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X654 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X655 bg_core_pd_0.l2s_su_bg_0.ms1m s16_ctrl_0.en5_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X656 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X657 a_30576_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X658 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X659 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X660 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X661 vss_5v0 a_2012_50356# s16_an_0_y vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X662 s16_an_0_vcm s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.vcm_rb vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X663 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X664 vss_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X665 vss_5v0 a_2276_57530# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X666 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X667 s16_ctrl_0.oa5_b a_24141_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X668 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X669 s16_ctrl_0.en5_b a_18261_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X670 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X671 vdd_5v0 s16_an_0_vbp w_20922_46450# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X672 vdd_3v3 dig_in[0] s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X673 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X674 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X675 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X676 a_62900_14782# a_63180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X677 vss_5v0 vdd_3v3 dig_out[8] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X678 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X679 s16_ctrl_0.bus0 s16_ctrl_0.xgate_4.ena s16_an_0_outp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X680 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X681 vdd_3v3 dig_in[1] s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X682 a_30576_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X683 a_71300_14782# a_70460_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X684 a_59820_14782# a_60100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X685 vss_5v0 a_18261_31268# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X686 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X687 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X688 a_28560_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X689 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X690 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X691 a_4269_40340# s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X692 s16_an_0_x a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X693 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X694 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X695 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X696 s16_an_0_x a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X697 a_31584_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X698 pad_ref_rb_0.vref_s2d_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X699 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X700 s16_ctrl_0.xgate_4.ena s16_ctrl_0.xgate_4.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X701 a_62340_14782# a_61780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X702 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X703 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X704 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X705 s16_ctrl_0.vref_rb vss_5v0 cap_nmos_06v0_b c_width=36u c_length=36u
X706 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X707 vdd_5v0 s16_an_0_vbp w_20922_67754# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X708 a_20274_61779# a_19994_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X709 a_29232_41228# dig_in[0] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X710 oa_core_pd_0.oa_npair_slot_0.vnc bias_dist_pd_0.vpc_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X711 dig_out[5] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X712 a_29557_31456# a_29469_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X713 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X714 oa_core_pd_0.l2s_su_oa_0.ks s16_ctrl_0.oa5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X715 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X716 s16_ctrl_0.en5_b a_18261_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X717 a_4357_40248# s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X718 a_2012_50356# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X719 vss_5v0 a_24141_31268# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X720 a_53660_14782# a_53940_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X721 vdd_5v0 s16_an_0_vbp s16_an_0_vbp vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X722 a_30240_41228# dig_in[1] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X723 vss_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X724 s16_an_1_vinp s16_ctrl_0.xgate_2.ena s16_an_0_outn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X725 vdd_5v0 a_23677_31456# a_23589_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X726 vss_5v0 a_2012_47080# a_7962_62030# vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X727 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X728 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X729 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X730 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X731 s16_an_1_vinn s16_ctrl_0.xgate_7.ena s16_ctrl_0.bus1 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X732 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X733 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X734 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X735 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X736 s16_an_1_en_3v3_b s16_ctrl_0.en5 vdd_3v3 vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X737 vdd_5v0 a_10237_40248# a_10149_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X738 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X739 bg_core_pd_0.pmos_bg_mirror_0.ca bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X740 a_59260_14782# a_57860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X741 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X742 vdd_5v0 a_3242_65842# a_5850_65982# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X743 a_4532_52248# a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X744 bias_dist_pd_0.vpg_oa s16_ctrl_0.oa5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X745 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X746 a_30021_31268# a_29557_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X747 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X748 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X749 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X750 a_2012_47080# a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X751 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X752 w_19534_46450# s16_an_0_vcm a_3500_59318# w_19534_46450# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X753 vdd_5v0 a_11917_31456# a_11829_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X754 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X755 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X756 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y dig_in[5] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X757 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X758 vdd_3v3 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X759 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X760 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X761 a_5850_65982# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X762 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X763 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X764 a_69620_14782# a_62060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X765 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X766 a_54392_43634# a_54112_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X767 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X768 a_58700_14782# a_54500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X769 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X770 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X771 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X772 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X773 s16_an_1_vinp s16_ctrl_0.xgate_7.ena s16_ctrl_0.bus0 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X774 vss_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X775 vss_5v0 dig_in[5] a_30576_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X776 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X777 vdd_3v3 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X778 a_51032_43634# a_51312_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X779 vdd_5v0 a_10237_40248# a_10701_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X780 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_28560_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X781 bias_dist_pd_0.vpg_bg bias_dist_pd_0.vpc_bg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X782 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X783 a_71860_14782# a_71020_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X784 a_60380_14782# a_60660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X785 bias_dist_pd_0.vpc_oa oa_core_pd_0.l2s_su_oa_0.ks vss_5v0 vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X786 vss_5v0 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y a_17709_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X787 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X788 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X789 a_53832_43634# a_53552_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X790 a_30576_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X791 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X792 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X793 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X794 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X795 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X796 vss_5v0 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X797 vdd_3v3 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X798 a_51980_14782# bg_core_pd_0.bg_res_0.ea vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X799 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X800 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X801 s16_ctrl_0.en5_b a_18261_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X802 a_16117_40248# s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X803 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X804 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X805 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X806 vss_5v0 s16_ctrl_0.s16_mode_0.bd a_21997_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X807 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X808 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X809 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X810 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X811 w_19534_46450# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X812 bg_core_pd_0.pmos_bg_mirror_0.cb bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X813 dig_out[11] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X814 vss_5v0 a_2012_50356# a_3500_59318# vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X815 a_65140_14782# a_65420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X816 a_54220_14782# bias_dist_pd_0.vpc_bg vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X817 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X818 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y a_30576_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X819 vdd_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X820 vdd_5v0 a_21997_40248# a_21909_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X821 bg_core_pd_0.bg_res_0.eb bg_core_pd_0.bg_npair_slot_0.g bias_dist_pd_0.vpc_bg vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X822 oa_core_pd_0.l2s_p_w2l1_0.d bias_dist_pd_0.vpc_oa oa_core_pd_0.pmos_oa_core_mirror_0.c2 vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=1u
X823 s16_an_1_vinn s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.bus1 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X824 bg_core_pd_0.bg_res_0.ea bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.bg_npair_slot_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X825 w_20922_67754# s16_an_0_vcm a_3500_59318# w_20922_67754# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X826 vss_5v0 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y a_4269_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X827 a_31584_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X828 bg_core_pd_0.pmos_bg_mirror_0.cb bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X829 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.lx vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X830 a_67940_14782# a_67100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X831 a_56460_14782# a_56740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X832 vss_5v0 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X833 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X834 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_31248_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X835 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X836 a_49912_43634# a_49632_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X837 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X838 a_2276_47036# vss_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=50u
X839 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X840 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X841 vdd_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X842 vss_5v0 a_2012_47080# a_2012_47080# vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X843 a_2276_57530# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X844 vss_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X845 vdd_5v0 a_17797_31456# a_17709_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X846 vss_5v0 s16_ctrl_0.s16_mode_0.ld a_4357_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X847 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X848 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X849 vdd_5v0 a_11917_31456# a_12381_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X850 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X851 a_51592_43634# a_51872_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X852 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X853 s16_an_1_vinp s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.bus0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X854 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_30576_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X855 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X856 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X857 a_24141_31268# a_23677_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X858 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X859 a_4532_52248# s16_an_0_outp w_19534_67754# w_19534_67754# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X860 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X861 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X862 vdd_3v3 dig_in[6] s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X863 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X864 vss_5v0 a_29557_31456# a_30021_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X865 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X866 a_71860_14782# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X867 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X868 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X869 pad_ref_rb_0.iref s16_ctrl_0.en5 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X870 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X871 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X872 a_27552_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X873 s16_an_1_vinn s16_ctrl_0.xgate_0.ena s16_an_0_outn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X874 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X875 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X876 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X877 s16_an_0_x a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X878 a_53832_43634# a_54112_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X879 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A a_28224_40780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X880 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X881 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X882 a_63460_14782# a_60660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X883 a_51980_14782# a_52260_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X884 a_31584_39996# dig_in[6] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X885 a_12381_31268# a_11917_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X886 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.ivcm pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X887 a_21997_40248# a_21909_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X888 a_29568_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X889 vdd_5v0 a_23677_31456# a_23589_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X890 vdd_3v3 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X891 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X892 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X893 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X894 a_65700_14782# a_65980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X895 w_19534_46450# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X896 bg_core_pd_0.pmos_bg_mirror_0.ca bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X897 a_54780_14782# a_53380_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X898 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X899 s16_an_0_outn a_7962_62030# a_4042_67602# vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X900 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X901 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X902 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_31584_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X903 a_7916_47940# a_2276_47036# s16_an_1_en_3v3 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X904 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X905 s16_an_0_outp a_7962_62030# a_4042_65982# vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X906 pad_ref_rb_0.ivcm a_47952_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X907 vss_5v0 a_11917_31456# a_12381_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X908 a_62900_14782# a_61220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X909 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X910 a_4042_65982# a_3242_65842# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X911 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X912 w_20922_46450# a_20554_54391# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X913 vdd_3v3 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X914 s16_an_1_vinp s16_ctrl_0.xgate_0.ena s16_an_0_outp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X915 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X916 oa_core_pd_0.l2s_su_oa_0.ks oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X917 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X918 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bias_dist_pd_0.vpc_bg pad_ref_rb_0.ivcm vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X919 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X920 s16_ctrl_0.bus1 analog_bus1 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X921 vdd_5v0 a_11917_31456# a_11829_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X922 vss_5v0 a_2012_50356# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X923 vss_5v0 s16_ctrl_0.s16_mode_0.sb a_16117_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X924 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X925 a_67940_14782# a_68220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X926 a_57020_14782# a_56180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X927 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X928 dig_out[3] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X929 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X930 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X931 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X932 w_19534_67754# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X933 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X934 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X935 a_4357_40248# a_4269_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X936 vdd_5v0 a_10237_40248# a_10701_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X937 w_20922_46450# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X938 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X939 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X940 s16_an_0_vbp a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X941 a_70180_14782# a_68780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X942 a_59260_14782# a_59540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X943 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X944 vss_5v0 a_2012_47080# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X945 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X946 a_10701_40340# a_10237_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X947 s16_ctrl_0.vref_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X948 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X949 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X950 s16_ctrl_0.bs5_b a_30021_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X951 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X952 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X953 a_52152_43634# a_51872_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X954 a_29469_31548# s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X955 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X956 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X957 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X958 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X959 s16_ctrl_0.en5 s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X960 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X961 s16_ctrl_0.xgate_0.ena s16_ctrl_0.xgate_0.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
.ends

