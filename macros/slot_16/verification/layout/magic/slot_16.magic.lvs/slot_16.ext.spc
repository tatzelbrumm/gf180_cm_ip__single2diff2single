* NGSPICE file created from slot_16.ext - technology: gf180mcuD

.subckt slot_16 s16_an_0_outn s16_an_0_outp s16_an_0_vref s16_an_0_vbp s16_an_0_vcm
+ s16_an_0_x s16_an_0_y s16_an_1_vinp s16_an_1_vinn s16_an_1_iref s16_an_1_en_3v3
+ s16_an_1_en_3v3_b analog_bus3 analog_bus2 analog_bus1 analog_bus0 vbias ibias0 ibias1
+ dig_out[0] dig_out[1] dig_out[2] dig_out[3] dig_out[4] dig_out[5] dig_out[6] dig_out[7]
+ dig_out[8] dig_out[9] dig_out[10] dig_out[11] dig_in[0] dig_in[1] dig_in[2] dig_in[3]
+ dig_in[4] dig_in[5] dig_in[6] dig_in[7] dig_in[8] dig_in[9] dig_in[10] dig_in[11]
+ dig_in[12] dig_in[13] dig_in[14] dig_in[15] dig_in[16] dig_in[17] dig_in[18] dig_in[19]
+ dig_in[20] dig_in[21] dig_in[22] dig_in[23] reset enable clk vdd_3v3 vss_5v0 vdd_5v0
X0 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X2 vdd_5v0 s16_an_0_vbp w_17234_48050# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X3 vdd_5v0 s16_an_0_vbp s16_an_0_vbp vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X4 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X5 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0.34052n ps=1.57908m w=1.665u l=2u
X6 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X7 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X8 vdd_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X9 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X10 w_18622_48050# a_18254_55991# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X11 a_54392_43634# a_54672_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X12 vss_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X13 vss_5v0 a_3276_47036# a_2212_66336# vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X14 a_27552_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X15 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.38446n ps=1.95532m w=1u l=4u
X16 bias_dist_pd_0.vpg_bg bg_core_pd_0.l2s_su_bg_0.ks vss_5v0 vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X17 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X18 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.oa vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X19 a_29557_31456# s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X20 vss_5v0 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X21 vdd_5v0 a_11917_31456# a_12381_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X22 vss_5v0 a_2476_58030# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X23 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X24 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X25 a_31584_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X26 s16_ctrl_0.bus1 s16_ctrl_0.xgate_4.ena s16_an_0_outn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X27 a_60940_14782# a_60100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X28 bias_dist_pd_0.vpc_bg s16_ctrl_0.bs5 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X29 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X30 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X31 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X32 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X33 a_10149_40340# s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X34 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X35 a_18261_31268# a_17797_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X36 s16_an_0_vcm analog_bus2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X37 a_2212_50656# a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X38 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X39 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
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
X53 a_68500_14782# a_68780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X54 a_57580_14782# a_56740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 a_31584_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X56 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X57 a_16117_40248# a_16029_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X58 vss_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X59 vss_5v0 s16_ctrl_0.s16_mode_0.en a_17797_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X60 vdd_5v0 a_30021_31268# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X61 vdd_5v0 a_17797_31456# a_17709_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X62 s16_ctrl_0.bus0 s16_ctrl_0.xgate_4.ena_b s16_an_0_outp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X63 a_49912_43634# a_50192_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X64 a_65700_14782# a_64300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X65 a_54220_14782# a_54500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X66 vss_5v0 a_2212_50656# s16_an_0_x vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X67 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X68 vdd_5v0 a_29557_31456# a_30021_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X69 a_22461_40340# a_21997_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X70 dig_out[9] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X71 vss_5v0 a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X72 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X73 w_18622_48050# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X74 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X75 s16_an_0_outp s16_an_1_en_3v3 s16_an_0_vcm vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X76 s16_an_0_vcm a_3276_47036# s16_an_0_outp vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X77 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X78 vdd_5v0 a_3700_59322# a_22074_63574# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X79 a_2476_58030# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X80 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X81 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X82 a_31248_41228# dig_in[2] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X83 vdd_5v0 s16_an_0_vbp w_17234_69354# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X84 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X85 vdd_5v0 a_3700_59322# a_23642_70102# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X86 s16_an_0_vbp a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X87 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X88 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X89 vdd_3v3 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X90 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X91 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X92 s16_an_1_vinp s16_ctrl_0.xgate_2.ena_b s16_an_0_outn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X93 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X94 vss_5v0 a_2212_50656# s16_an_0_y vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X95 s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X96 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X97 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=24u c_length=24u
X98 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X99 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X100 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X101 vdd_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X102 vss_5v0 a_2212_66336# a_2212_66336# vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X103 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y dig_in[6] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X104 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X105 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X106 vdd_5v0 a_21997_40248# a_22461_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X107 s16_ctrl_0.oa5_b a_24141_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X108 vss_5v0 a_10237_40248# a_10701_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X109 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X110 a_60940_14782# a_61220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X111 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X112 a_23677_31456# a_23589_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X113 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A a_27552_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X114 s16_ctrl_0.xgate_5.ena s16_ctrl_0.xgate_5.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X115 vss_5v0 bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X116 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X117 vss_5v0 a_30021_31268# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X118 vdd_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X119 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X120 vss_5v0 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y a_29469_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X121 vdd_5v0 a_4357_40248# a_4269_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X122 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X123 a_48792_43634# a_48512_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X124 vss_5v0 dig_in[6] a_31584_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X125 vss_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X126 a_63460_14782# a_63740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X127 a_52540_14782# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X128 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X129 a_10237_40248# a_10149_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X130 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_29568_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X131 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X132 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X133 a_2212_66336# s16_an_1_en_3v3 bias_dist_pd_0.iout1 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X134 a_27552_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X135 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_30576_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X136 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X137 a_3700_59818# a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X138 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X139 s16_an_1_en_3v3 s16_an_1_en_3v3_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X140 s16_ctrl_0.vcm_rb vss_5v0 cap_nmos_06v0_b c_width=12u c_length=12u
X141 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X142 a_31584_38800# s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X143 vss_5v0 a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X144 a_69060_14782# a_68220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X145 bias_dist_pd_0.vpc_oa bias_dist_pd_0.vpc_oa bias_dist_pd_0.vpg_oa vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X146 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X147 vss_5v0 vdd_3v3 dig_out[4] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X148 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X149 pad_ref_rb_0.vref_s2d_rb_0.vbnc pad_ref_rb_0.vref_s2d_rb_0.vbnc vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=15u
X150 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] a_28224_40780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X151 w_18622_69354# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X152 oa_core_pd_0.pmos_oa_core_mirror_0.c2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X153 a_3412_69720# a_3412_69720# vdd_5v0 vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=6u
X154 oa_core_pd_0.l2s_su_oa_0.ms1 s16_ctrl_0.oa5_b oa_core_pd_0.l2s_su_oa_0.ks vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X155 s16_an_0_vbp a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X156 vss_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X157 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X158 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X159 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X160 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X161 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X162 s16_ctrl_0.en5 s16_ctrl_0.en5_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X163 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni s16_ctrl_0.vref_rb vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=6u
X164 a_68500_14782# a_67660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X165 a_57020_14782# a_57300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X166 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X167 s16_an_0_y a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X168 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B a_31584_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X169 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X170 vdd_5v0 a_30021_31268# s16_ctrl_0.bs5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X171 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X172 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X173 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X174 vdd_5v0 a_24141_31268# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X175 a_70180_14782# a_70460_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X176 a_59820_14782# a_58420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X177 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X178 vdd_5v0 a_29557_31456# a_29469_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X179 a_17414_63379# a_18814_55991# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X180 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X181 vdd_5v0 s16_an_0_vbp w_18622_48050# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X182 w_18622_48050# s16_an_0_outn a_4732_52548# w_18622_48050# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X183 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B dig_in[4] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X184 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X185 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X186 vdd_5v0 a_29557_31456# a_30021_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X187 a_27552_39212# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X188 vdd_5v0 a_23677_31456# a_24141_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X189 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X190 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X191 a_52152_43634# a_52432_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X192 s16_an_0_outn a_3276_47036# s16_an_0_vcm vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X193 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X194 bg_core_pd_0.bg_res_0.eb a_61780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X195 vdd_5v0 a_16117_40248# a_16029_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X196 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X197 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X198 a_11917_31456# a_11829_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X199 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X200 pad_ref_rb_0.vref_s2d_rb_0.ni s16_ctrl_0.en5_b pad_ref_rb_0.iref vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X201 s16_an_0_vref s16_ctrl_0.xgate_5.ena s16_ctrl_0.vref_rb vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X202 vss_5v0 a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X203 vss_5v0 a_2212_50656# a_3700_59818# vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X204 vss_5v0 a_18261_31268# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X205 a_17974_63379# a_18254_55991# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X206 vss_5v0 a_54672_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X207 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_27552_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X208 vdd_5v0 s16_an_0_vbp a_2476_58030# vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X209 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X210 a_23642_70102# a_3700_59322# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X211 s16_an_1_vinn s16_ctrl_0.xgate_2.ena s16_an_0_outp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X212 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X213 pad_ref_rb_0.vref_s2d_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X214 s16_ctrl_0.xgate_7.ena s16_ctrl_0.xgate_7.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X215 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X216 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X217 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X218 s16_ctrl_0.bus0 analog_bus0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X219 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X220 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X221 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_31584_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X222 a_48792_43634# a_49072_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X223 a_11829_31548# s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X224 a_64020_14782# a_63180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X225 vdd_5v0 a_3700_59322# a_23642_70102# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X226 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X227 vdd_5v0 a_10237_40248# a_10149_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X228 vdd_3v3 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X229 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X230 vdd_5v0 a_16117_40248# a_16581_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X231 s16_ctrl_0.en5_b a_18261_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X232 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X233 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X234 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X235 vdd_5v0 a_3700_59322# a_22074_63574# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X236 s16_ctrl_0.xgate_2.ena s16_ctrl_0.xgate_2.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X237 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y dig_in[0] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X238 a_66260_14782# a_66540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X239 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X240 a_55340_14782# a_53940_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X241 vss_5v0 a_24141_31268# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X242 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X243 vss_5v0 a_2212_50656# s16_an_0_y vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X244 a_3276_47036# s16_an_1_en_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X245 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X246 s16_an_0_vcm s16_ctrl_0.xgate_5.ena s16_ctrl_0.vcm_rb vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X247 vdd_5v0 s16_an_0_vbp a_2212_50656# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X248 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X249 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X250 vss_5v0 vdd_3v3 dig_out[10] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X251 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X252 a_48232_43634# a_48512_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X253 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y dig_in[1] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X254 s16_an_1_vinn s16_ctrl_0.xgate_0.ena_b s16_an_0_outn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X255 a_57580_14782# a_57860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X256 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X257 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X258 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X259 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpc_oa oa_core_pd_0.oa_npair_slot_0.vnc vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X260 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X261 pad_ref_rb_0.vref_s2d_rb_0.ni s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X262 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X263 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X264 a_50472_43634# a_50192_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X265 vdd_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X266 dig_out[1] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X267 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X268 s16_an_0_y a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X269 vdd_5v0 a_21997_40248# a_22461_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X270 vss_5v0 dig_in[0] a_29232_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X271 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X272 a_52712_43634# a_52992_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X273 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X274 s16_ctrl_0.xgate_2.ena s16_ctrl_0.xgate_2.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X275 vdd_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X276 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X277 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X278 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X279 vss_5v0 dig_in[1] a_30240_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X280 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X281 a_23677_31456# a_23589_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X282 vdd_5v0 s16_an_0_vbp w_18622_69354# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X283 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X284 s16_an_1_vinp s16_ctrl_0.xgate_0.ena_b s16_an_0_outp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X285 bg_core_pd_0.pmos_bg_mirror_0.ca bias_dist_pd_0.vpc_bg bg_core_pd_0.bg_npair_slot_0.g vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X286 pad_ref_rb_0.iref s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X287 s16_ctrl_0.xgate_5.ena s16_ctrl_0.xgate_5.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X288 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X289 vss_5v0 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X290 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X291 bias_dist_pd_0.vpg_bg a_62060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X292 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X293 vss_5v0 a_2212_66336# s16_an_0_vbp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X294 vdd_5v0 a_24141_31268# s16_ctrl_0.oa5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X295 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X296 a_29232_41228# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X297 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X298 vdd_5v0 a_18261_31268# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X299 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X300 a_64580_14782# a_63740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X301 a_53100_14782# a_53380_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X302 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X303 vss_5v0 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X304 vss_5v0 bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X305 vdd_5v0 a_23677_31456# a_24141_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X306 vdd_3v3 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X307 a_27552_39212# s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X308 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X309 vdd_5v0 a_21997_40248# a_21909_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X310 vdd_5v0 a_17797_31456# a_18261_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X311 a_30240_41228# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X312 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X313 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X314 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X315 bg_core_pd_0.bg_res_0.eb a_61500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X316 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X317 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X318 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X319 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X320 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X321 vss_5v0 a_2212_50656# a_4732_52548# vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X322 s16_an_0_vref analog_bus3 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X323 a_2476_58030# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X324 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X325 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X326 bias_dist_pd_0.vpc_oa oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X327 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X328 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X329 bg_core_pd_0.bg_res_0.eb bg_core_pd_0.bg_npair_slot_0.g bias_dist_pd_0.vpc_bg vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X330 a_4821_40340# a_4357_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X331 s16_an_1_en_3v3_b s16_ctrl_0.en5 vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X332 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X333 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X334 a_52540_14782# a_52820_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X335 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X336 s16_ctrl_0.xgate_4.ena s16_ctrl_0.xgate_4.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X337 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X338 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X339 a_21997_40248# s16_ctrl_0.s16_mode_0.bd vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X340 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X341 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X342 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X343 vss_5v0 s16_ctrl_0.en5_b s16_an_0_vcm vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X344 vss_5v0 dig_in[3] s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X345 a_69060_14782# a_69340_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X346 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_27552_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X347 a_58140_14782# a_57300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X348 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X349 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X350 w_17234_48050# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X351 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X352 bias_dist_pd_0.iout1 s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X353 a_2212_66336# a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X354 s16_an_0_vbp s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X355 a_28224_40780# s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X356 s16_ctrl_0.bus1 s16_ctrl_0.xgate_4.ena_b s16_an_0_outn vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X357 vss_5v0 a_2212_50656# s16_an_0_x vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X358 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bd vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X359 vss_5v0 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y a_11829_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X360 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X361 vdd_5v0 a_29557_31456# a_29469_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X362 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_31584_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X363 vss_5v0 a_2476_58030# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X364 vss_5v0 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X365 vss_5v0 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X366 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y a_29568_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X367 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X368 a_22074_63574# a_3700_59322# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X369 a_4732_52548# s16_an_0_outp w_17234_69354# w_17234_69354# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X370 s16_an_0_outn a_2476_58030# s16_an_0_y vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X371 s16_an_0_outn s16_an_1_en_3v3 s16_an_0_vcm vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X372 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt s16_ctrl_0.vcm_rb s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X373 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X374 vss_5v0 a_2212_66336# s16_an_0_vbp vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X375 vdd_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X376 a_10237_40248# s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X377 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X378 dig_out[7] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X379 s16_an_0_outp a_3412_69720# a_22074_63574# vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X380 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X381 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X382 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X383 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X384 a_53272_43634# a_52992_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X385 bg_core_pd_0.l2s_su_bg_0.ks bg_core_pd_0.bg_npair_slot_0.g vss_5v0 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X386 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X387 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X388 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X389 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X390 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X391 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X392 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X393 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X394 a_30576_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X395 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X396 a_70740_14782# a_69340_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X397 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X398 vss_5v0 a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X399 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X400 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_27552_39212# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X401 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X402 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X403 a_52712_43634# a_52432_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X404 vdd_5v0 a_16117_40248# a_16581_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X405 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X406 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X407 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X408 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X409 s16_ctrl_0.bs5 s16_ctrl_0.bs5_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X410 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.ld vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X411 vss_5v0 a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X412 w_18622_69354# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X413 oa_core_pd_0.l2s_su_oa_0.ms1 s16_ctrl_0.oa5_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=50u
X414 oa_core_pd_0.l2s_p_w2l1_0.d oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=17.5u
X415 pad_ref_rb_0.ivcm bias_dist_pd_0.vpc_bg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X416 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X417 a_16581_40340# a_16117_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X418 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X419 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X420 w_17234_48050# a_18814_55991# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X421 vss_5v0 a_21997_40248# a_22461_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X422 vss_5v0 a_2476_58030# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X423 s16_ctrl_0.oa5 s16_ctrl_0.oa5_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X424 vss_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X425 a_67380_14782# a_66540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X426 a_55900_14782# a_56180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X427 s16_ctrl_0.bs5_b a_30021_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X428 a_4732_52548# a_2476_58030# vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X429 vss_5v0 a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X430 s16_ctrl_0.vcm_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X431 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X432 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X433 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X434 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X435 a_49352_43634# a_49072_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X436 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.ld vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X437 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X438 a_64020_14782# a_64300_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X439 vdd_5v0 a_18261_31268# s16_ctrl_0.en5_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X440 a_21997_40248# a_21909_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X441 a_53100_14782# a_52260_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X442 a_21909_40340# s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X443 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bs vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X444 w_17234_69354# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X445 vss_5v0 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X446 vdd_5v0 a_17797_31456# a_18261_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X447 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.oa vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X448 a_22074_63574# a_3700_59322# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X449 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X450 bg_core_pd_0.bg_npair_slot_0.g bias_dist_pd_0.vpc_bg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X451 vss_5v0 s16_ctrl_0.s16_mode_0.bs a_29557_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X452 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y a_27552_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X453 a_66820_14782# a_65980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X454 a_55340_14782# a_55620_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X455 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X456 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X457 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X458 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs a_31584_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X459 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X460 vss_5v0 s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y a_21909_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X461 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X462 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X463 a_17797_31456# a_17709_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X464 a_3276_47036# vss_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=50u
X465 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.en vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X466 vss_5v0 a_4357_40248# a_4821_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X467 a_11917_31456# s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X468 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X469 a_29568_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X470 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X471 s16_ctrl_0.bs5_b a_30021_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X472 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X473 s16_an_0_outn a_3412_69720# a_23642_70102# vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X474 vdd_5v0 s16_an_0_vbp w_17234_48050# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X475 vdd_3v3 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X476 vss_5v0 a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X477 a_50472_43634# a_50752_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X478 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X479 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X480 a_3700_59818# s16_an_0_vcm w_18622_69354# w_18622_69354# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X481 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X482 a_4357_40248# a_4269_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X483 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X484 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X485 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X486 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.sb vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X487 vss_5v0 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y a_10149_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X488 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.vpg_oa vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X489 vss_5v0 a_17797_31456# a_18261_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X490 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X491 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X492 vdd_5v0 a_4357_40248# a_4821_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X493 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X494 a_70740_14782# a_71020_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X495 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X496 vdd_5v0 s16_an_0_vbp s16_an_0_vbp vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X497 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X498 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl s16_ctrl_0.bs5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X499 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X500 vss_5v0 s16_ctrl_0.s16_mode_0.lx a_10237_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X501 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X502 a_62340_14782# bg_core_pd_0.bg_res_0.e2 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X503 vss_5v0 oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=17.5u
X504 a_2476_58030# a_2476_58030# vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X505 a_30576_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X506 s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_29232_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X507 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X508 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X509 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X510 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X511 a_64580_14782# a_64860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X512 a_53660_14782# a_52820_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X513 s16_an_1_iref s16_ctrl_0.en5_b bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.76p ps=8.88u w=4u l=1u
X514 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X515 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X516 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X517 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X518 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X519 s16_an_0_outn vss_5v0 cap_nmos_06v0 c_width=10u c_length=10u
X520 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X521 s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_30240_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X522 a_4732_52548# a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X523 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X524 vss_5v0 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X525 a_23589_31548# s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X526 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X527 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X528 bias_dist_pd_0.vpg_bg s16_ctrl_0.en5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X529 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X530 vdd_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X531 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X532 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X533 vss_5v0 a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X534 s16_ctrl_0.xgate_2.ena_b a_10701_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X535 vss_5v0 a_16117_40248# a_16581_40340# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X536 s16_ctrl_0.s16_ls5_0.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.rc vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X537 s16_an_1_en_3v3 s16_an_1_en_3v3_b vdd_3v3 vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X538 bg_core_pd_0.l2s_su_bg_0.ms1m s16_ctrl_0.en5_b bg_core_pd_0.l2s_su_bg_0.ks vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X539 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X540 a_66820_14782# a_67100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X541 a_29557_31456# a_29469_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X542 w_18622_48050# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X543 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X544 s16_ctrl_0.bs5_b a_30021_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X545 a_23677_31456# s16_ctrl_0.s16_mode_0.oa vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X546 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X547 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X548 vdd_3v3 dig_in[5] s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X549 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X550 s16_ctrl_0.oa5_b a_24141_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X551 bias_dist_pd_0.vpg_oa bias_dist_pd_0.vpg_oa bias_dist_pd_0.vpg_oa vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=4.72p ps=23.68u w=4u l=4u
X552 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X553 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.en vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X554 s16_an_1_vinn s16_ctrl_0.xgate_2.ena_b s16_an_0_outp vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X555 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A dig_in[3] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X556 a_69620_14782# a_65420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X557 a_58140_14782# a_58420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X558 a_16117_40248# a_16029_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X559 a_16029_40340# s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X560 vss_5v0 vdd_3v3 dig_out[0] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X561 vss_5v0 a_2212_50656# s16_an_0_y vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X562 a_17797_31456# s16_ctrl_0.s16_mode_0.en vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X563 vdd_5v0 a_3700_59322# a_22890_63574# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X564 vss_5v0 a_2212_66336# a_2212_66336# vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X565 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.lx vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X566 bg_core_pd_0.bg_res_0.ea bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.bg_npair_slot_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X567 vss_5v0 a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X568 a_51032_43634# a_50752_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X569 vss_5v0 s16_ctrl_0.s16_mode_0.oa a_23677_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X570 a_30576_39996# dig_in[5] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X571 a_71300_14782# a_61500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X572 a_28560_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X573 a_60380_14782# a_59540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X574 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X575 vdd_5v0 s16_an_0_vbp w_17234_69354# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X576 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y dig_in[2] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X577 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X578 bias_dist_pd_0.vpc_bg s16_ctrl_0.bs5_b bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X579 s16_ctrl_0.bs5 s16_ctrl_0.bs5_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X580 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X581 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X582 a_53272_43634# a_53552_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X583 vdd_5v0 a_4357_40248# a_4269_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X584 vss_5v0 s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y a_16029_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X585 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X586 s16_an_0_vref s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X587 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X588 w_17234_69354# a_17134_55991# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X589 s16_ctrl_0.xgate_7.ena s16_ctrl_0.xgate_7.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X590 vss_5v0 vdd_3v3 dig_out[2] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X591 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X592 a_28224_40780# dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X593 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_30576_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X594 s16_ctrl_0.xgate_0.ena s16_ctrl_0.xgate_0.ena_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X595 a_10237_40248# a_10149_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X596 s16_ctrl_0.oa5_b a_24141_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X597 a_23642_70102# a_3700_59322# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X598 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X599 vss_5v0 s16_ctrl_0.s16_mode_0.rc a_11917_31456# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X600 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X601 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X602 s16_ctrl_0.oa5 s16_ctrl_0.oa5_b vdd_5v0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X603 a_3700_59322# a_3412_69720# a_22890_63574# vdd_5v0 pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X604 s16_an_0_x a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X605 vss_5v0 a_30021_31268# s16_ctrl_0.bs5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X606 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X607 a_2212_50656# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X608 bg_core_pd_0.l2s_su_bg_0.ks s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X609 s16_an_0_x a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X610 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X611 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X612 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X613 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X614 s16_an_0_vbp s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X615 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X616 vss_5v0 dig_in[2] a_31248_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X617 a_65140_14782# a_58980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X618 s16_ctrl_0.xgate_5.ena_b a_12381_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X619 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X620 vdd_5v0 bias_dist_pd_0.vpg_bg bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X621 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X622 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X623 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.ivcm pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X624 vss_5v0 dig_in[4] s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X625 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X626 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X627 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.B a_27552_39212# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X628 bg_core_pd_0.pmos_bg_mirror_0.cb bias_dist_pd_0.vpc_bg bias_dist_pd_0.vpg_bg vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X629 a_3412_69720# a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X630 a_67380_14782# a_67660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X631 a_56460_14782# a_55620_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X632 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X633 vdd_3v3 s16_ctrl_0.s16_mode_0.lx s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X634 s16_an_0_vref s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.vref_rb vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X635 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X636 a_17797_31456# a_17709_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X637 s16_ctrl_0.xgate_7.ena_b a_22461_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X638 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X639 w_17234_69354# s16_an_0_outp a_4732_52548# w_17234_69354# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X640 a_4732_52548# a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X641 s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.std_nand2_2_4.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X642 a_3700_59818# s16_an_0_vcm w_17234_48050# w_17234_48050# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X643 a_49352_43634# a_49632_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X644 vss_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X645 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X646 a_31248_41228# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X647 a_58700_14782# a_58980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X648 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X649 vss_5v0 a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X650 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X651 vdd_5v0 a_4357_40248# a_4821_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X652 vss_5v0 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X653 a_55900_14782# a_55060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X654 a_51592_43634# a_51312_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X655 a_17709_31548# s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X656 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X657 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X658 vdd_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X659 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X660 vdd_5v0 a_16117_40248# a_16029_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X661 vss_5v0 s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y a_23589_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X662 vss_5v0 vdd_3v3 dig_out[6] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X663 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X664 bg_core_pd_0.l2s_su_bg_0.ms1m s16_ctrl_0.en5_b vdd_5v0 vdd_5v0 pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X665 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X666 a_30576_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X667 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X668 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X669 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X670 w_18622_69354# a_17694_55991# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X671 s16_an_0_vcm s16_ctrl_0.xgate_5.ena_b s16_ctrl_0.vcm_rb vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X672 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X673 vss_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X674 vss_5v0 a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X675 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X676 s16_ctrl_0.oa5_b a_24141_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X677 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X678 s16_ctrl_0.en5_b a_18261_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X679 s16_an_0_x a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X680 vdd_3v3 dig_in[0] s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X681 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X682 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X683 vdd_5v0 s16_an_0_vbp w_18622_48050# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X684 s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X685 a_62900_14782# a_63180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X686 vss_5v0 vdd_3v3 dig_out[8] vss_5v0 nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X687 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X688 vdd_5v0 s16_an_0_vbp a_2476_58030# vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X689 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X690 s16_ctrl_0.bus0 s16_ctrl_0.xgate_4.ena s16_an_0_outp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X691 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X692 vdd_3v3 dig_in[1] s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X693 a_22890_63574# a_3700_59322# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X694 w_17234_69354# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X695 a_30576_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X696 a_71300_14782# a_70460_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X697 a_59820_14782# a_60100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X698 vss_5v0 a_18261_31268# s16_ctrl_0.en5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X699 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X700 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X701 a_28560_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y s16_ctrl_0.s16_mode_0.lx vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X702 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X703 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X704 a_4269_40340# s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X705 s16_an_0_outp a_2476_58030# s16_an_0_x vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X706 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X707 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X708 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X709 a_31584_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X710 pad_ref_rb_0.vref_s2d_rb_0.vbnc pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X711 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X712 s16_ctrl_0.xgate_4.ena s16_ctrl_0.xgate_4.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X713 a_62340_14782# a_61780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X714 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X715 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X716 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X717 s16_ctrl_0.vref_rb vss_5v0 cap_nmos_06v0_b c_width=36u c_length=36u
X718 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X719 vss_5v0 a_2212_50656# a_3700_59818# vss_5v0 nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X720 a_29232_41228# dig_in[0] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X721 oa_core_pd_0.oa_npair_slot_0.vnc bias_dist_pd_0.vpc_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X722 a_9116_47940# a_3276_47036# s16_an_1_en_3v3 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X723 dig_out[5] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X724 a_29557_31456# a_29469_31548# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X725 vdd_5v0 a_3700_59322# a_22890_63574# vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X726 oa_core_pd_0.l2s_su_oa_0.ks s16_ctrl_0.oa5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X727 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X728 s16_ctrl_0.en5_b a_18261_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X729 a_4357_40248# s16_ctrl_0.s16_mode_0.ld vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X730 vss_5v0 a_24141_31268# s16_ctrl_0.oa5_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X731 a_53660_14782# a_53940_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X732 a_30240_41228# dig_in[1] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X733 vss_5v0 a_22461_40340# s16_ctrl_0.xgate_7.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X734 s16_an_1_vinp s16_ctrl_0.xgate_2.ena s16_an_0_outn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X735 vdd_5v0 a_23677_31456# a_23589_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X736 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X737 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X738 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X739 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X740 s16_an_1_vinn s16_ctrl_0.xgate_7.ena s16_ctrl_0.bus1 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X741 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X742 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X743 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X744 s16_an_1_en_3v3_b s16_ctrl_0.en5 vdd_3v3 vdd_3v3 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X745 vdd_5v0 s16_an_0_vbp a_2212_50656# vdd_5v0 pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X746 vdd_5v0 a_10237_40248# a_10149_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X747 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X748 bg_core_pd_0.pmos_bg_mirror_0.ca bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X749 a_59260_14782# a_57860_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X750 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X751 bias_dist_pd_0.vpg_oa s16_ctrl_0.oa5 vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X752 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X753 a_30021_31268# a_29557_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X754 vss_5v0 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X755 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X756 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X757 bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d2 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X758 vdd_5v0 a_11917_31456# a_11829_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X759 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X760 a_4732_52548# s16_an_0_outn w_18622_48050# w_18622_48050# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X761 s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y dig_in[5] vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X762 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X763 vdd_3v3 enable s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X764 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X765 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=6u
X766 a_3700_59818# a_2476_58030# a_3700_59322# vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X767 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X768 s16_ctrl_0.xgate_4.ena_b a_16581_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X769 a_69620_14782# a_62060_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X770 vdd_5v0 s16_an_0_vbp w_18622_69354# vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X771 a_54392_43634# a_54112_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X772 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y s16_ctrl_0.s16_mode_0.sb vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X773 a_58700_14782# a_54500_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X774 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X775 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X776 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X777 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X778 s16_an_1_vinp s16_ctrl_0.xgate_7.ena s16_ctrl_0.bus0 vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X779 vss_5v0 a_4821_40340# s16_ctrl_0.xgate_0.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X780 vss_5v0 dig_in[5] a_30576_39996# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X781 s16_ctrl_0.s16_mode_0.bs s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X782 vdd_3v3 s16_ctrl_0.s16_mode_0.oa s16_ctrl_0.s16_ls5_2.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X783 a_51032_43634# a_51312_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X784 vdd_5v0 a_10237_40248# a_10701_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X785 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_28560_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X786 bias_dist_pd_0.vpg_bg bias_dist_pd_0.vpc_bg bg_core_pd_0.pmos_bg_mirror_0.cb vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X787 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X788 a_71860_14782# a_71020_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X789 a_60380_14782# a_60660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X790 bias_dist_pd_0.vpc_oa oa_core_pd_0.l2s_su_oa_0.ks vss_5v0 vss_5v0 nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X791 vss_5v0 s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y a_17709_31548# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X792 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X793 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X794 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X795 a_53832_43634# a_53552_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X796 a_30576_38800# s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.bd vdd_3v3 pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X797 vdd_5v0 bias_dist_pd_0.vpg_bg bg_core_pd_0.pmos_bg_mirror_0.ca vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X798 a_17414_63379# a_17134_55991# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X799 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X800 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X801 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X802 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X803 vdd_5v0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X804 vss_5v0 s16_ctrl_0.s16_mode_0.ld s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X805 vdd_3v3 s16_ctrl_0.s16_mode_0.bd s16_ctrl_0.s16_ls5_5.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X806 a_51980_14782# bg_core_pd_0.bg_res_0.ea vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X807 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X808 s16_ctrl_0.en5_b a_18261_31268# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X809 a_16117_40248# s16_ctrl_0.s16_mode_0.sb vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X810 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X811 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X812 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X813 vss_5v0 s16_ctrl_0.s16_mode_0.bd a_21997_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X814 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X815 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X816 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_1.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X817 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X818 bg_core_pd_0.pmos_bg_mirror_0.cb bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X819 dig_out[11] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X820 a_65140_14782# a_65420_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X821 a_54220_14782# bias_dist_pd_0.vpc_bg vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X822 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.rc vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X823 s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y s16_ctrl_0.s16_mode_0.std_nand2_2_2.Y a_30576_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X824 vss_5v0 a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X825 vdd_5v0 a_10701_40340# s16_ctrl_0.xgate_2.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X826 vdd_5v0 a_21997_40248# a_21909_40340# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X827 bg_core_pd_0.bg_res_0.eb bg_core_pd_0.bg_npair_slot_0.g bias_dist_pd_0.vpc_bg vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X828 oa_core_pd_0.l2s_p_w2l1_0.d bias_dist_pd_0.vpc_oa oa_core_pd_0.pmos_oa_core_mirror_0.c2 vdd_5v0 pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=1u
X829 s16_an_1_vinn s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.bus1 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X830 w_17234_48050# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X831 bg_core_pd_0.bg_res_0.ea bg_core_pd_0.bg_npair_slot_0.g bg_core_pd_0.bg_npair_slot_0.g vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X832 vss_5v0 s16_ctrl_0.s16_ls5_4.std_inv_2_0.Y a_4269_40340# vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X833 a_31584_39660# s16_ctrl_0.s16_mode_0.std_nand2_2_4.B s16_ctrl_0.s16_mode_0.std_nand2_2_4.Y vss_5v0 nfet_03v3 ad=0.515p pd=3.03u as=0.26p ps=1.52u w=1u l=0.28u
X834 bg_core_pd_0.pmos_bg_mirror_0.cb bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X835 s16_ctrl_0.s16_ls5_7.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.lx vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X836 a_67940_14782# a_67100_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X837 a_56460_14782# a_56740_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X838 vss_5v0 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X839 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X840 vss_5v0 a_2212_66336# a_3412_69720# vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X841 a_22890_63574# a_3700_59322# vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X842 s16_an_0_outp vss_5v0 cap_nmos_06v0 c_width=10u c_length=10u
X843 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_0.B a_31248_41228# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X844 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X845 a_49912_43634# a_49632_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X846 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y s16_ctrl_0.s16_mode_0.std_nand2_2_3.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X847 vss_5v0 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0 ps=0 w=1.2u l=6u
X848 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X849 vdd_5v0 a_12381_31268# s16_ctrl_0.xgate_5.ena_b vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X850 vss_5v0 a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X851 vss_5v0 a_16581_40340# s16_ctrl_0.xgate_4.ena_b vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X852 vdd_5v0 a_17797_31456# a_17709_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X853 vss_5v0 s16_ctrl_0.s16_mode_0.ld a_4357_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X854 pad_ref_rb_0.vcm_rb_0.vbp pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X855 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X856 vdd_5v0 a_11917_31456# a_12381_31268# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X857 a_2212_50656# s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X858 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X859 a_2212_66336# a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X860 a_51592_43634# a_51872_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X861 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nand2_2_7.A s16_ctrl_0.s16_mode_0.std_nand2_2_7.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X862 s16_an_1_vinp s16_ctrl_0.xgate_7.ena_b s16_ctrl_0.bus0 vdd_5v0 pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X863 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A a_30576_38800# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X864 bias_dist_pd_0.pmos_oa_cascodes_0.d0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X865 bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X866 a_24141_31268# a_23677_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X867 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X868 vdd_5v0 bias_dist_pd_0.vpg_oa oa_core_pd_0.pmos_oa_core_mirror_0.c8 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X869 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X870 s16_ctrl_0.vcm_rb pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X871 vdd_3v3 dig_in[6] s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X872 vss_5v0 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A s16_ctrl_0.s16_mode_0.lx vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X873 vss_5v0 a_29557_31456# a_30021_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X874 a_17974_63379# a_17694_55991# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X875 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_6.Y s16_ctrl_0.s16_mode_0.bs vss_5v0 nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X876 a_71860_14782# vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X877 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X878 vdd_5v0 s16_an_0_vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X879 pad_ref_rb_0.iref s16_ctrl_0.en5 pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X880 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X881 w_18622_69354# s16_an_0_vcm a_3700_59818# w_18622_69354# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X882 pad_ref_rb_0.vref_s2d_rb_0.ni pad_ref_rb_0.vref_s2d_rb_0.ni vss_5v0 vss_5v0 nfet_06v0 ad=0.576p pd=3.36u as=0.576p ps=3.36u w=1.2u l=6u
X883 a_27552_39996# s16_ctrl_0.s16_mode_0.std_nand2_2_7.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X884 s16_an_1_vinn s16_ctrl_0.xgate_0.ena s16_an_0_outn vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X885 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X886 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X887 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X888 a_53832_43634# a_54112_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X889 vdd_3v3 s16_ctrl_0.s16_mode_0.std_nor2_2_1.A a_28224_40780# vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X890 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X891 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_oa_cascodes_0.d0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X892 a_63460_14782# a_60660_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X893 a_51980_14782# a_52260_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X894 vss_5v0 a_2212_50656# vss_5v0 vss_5v0 nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X895 a_31584_39996# dig_in[6] vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X896 a_12381_31268# a_11917_31456# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X897 pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pad_ref_rb_0.ivcm pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.pmos_vcm_tail_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X898 a_21997_40248# a_21909_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X899 a_29568_38800# s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X900 vdd_5v0 a_23677_31456# a_23589_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X901 vdd_3v3 s16_ctrl_0.s16_mode_0.en s16_ctrl_0.s16_ls5_1.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X902 s16_ctrl_0.xgate_0.ena_b a_4821_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X903 s16_ctrl_0.s16_mode_0.rc s16_ctrl_0.s16_mode_0.std_nor2_2_0.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X904 vdd_5v0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X905 a_65700_14782# a_65980_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X906 bg_core_pd_0.pmos_bg_mirror_0.ca bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X907 a_54780_14782# a_53380_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X908 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X909 w_17234_48050# s16_an_0_vcm a_3700_59818# w_17234_48050# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X910 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X911 vss_5v0 vss_5v0 bg_core_pd_0.bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X912 vss_5v0 s16_ctrl_0.s16_mode_0.std_nand2_2_0.Y a_31584_39660# vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X913 vss_5v0 a_2212_66336# vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X914 s16_ctrl_0.vref_rb pad_ref_rb_0.vref_s2d_rb_0.vbnc vdd_5v0 vss_5v0 nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X915 pad_ref_rb_0.ivcm a_47952_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X916 vss_5v0 a_11917_31456# a_12381_31268# vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X917 a_62900_14782# a_61220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X918 vss_5v0 vss_5v0 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X919 oa_core_pd_0.oa_npair_slot_0.vres oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.d10 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X920 vdd_5v0 vdd_5v0 vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X921 vdd_3v3 s16_ctrl_0.s16_mode_0.sb s16_ctrl_0.s16_ls5_6.std_inv_2_0.Y vdd_3v3 pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X922 s16_an_1_vinp s16_ctrl_0.xgate_0.ena s16_an_0_outp vss_5v0 nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X923 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X924 oa_core_pd_0.l2s_su_oa_0.ks oa_core_pd_0.l2s_p_w2l1_0.d vss_5v0 vss_5v0 nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X925 s16_ctrl_0.s16_mode_0.std_nand2_2_0.B s16_ctrl_0.s16_mode_0.std_nor2_2_1.A vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X926 bias_dist_pd_0.pmos_dist_bg_mirror_0.cbv bias_dist_pd_0.vpc_bg pad_ref_rb_0.ivcm vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X927 bias_dist_pd_0.pmos_dist_oa_mirror_0.co0 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X928 s16_ctrl_0.bus1 analog_bus1 vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=50u
X929 vdd_5v0 a_11917_31456# a_11829_31548# vdd_5v0 pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X930 vss_5v0 a_2476_58030# vss_5v0 vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X931 vss_5v0 s16_ctrl_0.s16_mode_0.sb a_16117_40248# vss_5v0 nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X932 bias_dist_pd_0.pmos_oa_cascodes_0.d2 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb2 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X933 a_67940_14782# a_68220_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X934 a_57020_14782# a_56180_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X935 vdd_5v0 bias_dist_pd_0.vpg_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co2 vdd_5v0 pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=4u
X936 dig_out[3] vdd_3v3 vss_5v0 vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X937 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X938 bias_dist_pd_0.pmos_oa_cascodes_0.d1 bias_dist_pd_0.vpc_oa bias_dist_pd_0.pmos_dist_oa_mirror_0.co1 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X939 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X940 oa_core_pd_0.pmos_oa_core_mirror_0.c8 bias_dist_pd_0.vpg_oa vdd_5v0 vdd_5v0 pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=4u
X941 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb0 bias_dist_pd_0.vpg_bg vdd_5v0 vdd_5v0 pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X942 a_4357_40248# a_4269_40340# vdd_5v0 vdd_5v0 pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X943 vdd_5v0 a_10237_40248# a_10701_40340# vdd_5v0 pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X944 s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y s16_ctrl_0.s16_mode_0.bs vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X945 vss_5v0 a_3276_47036# a_9116_47940# vss_5v0 nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X946 a_70180_14782# a_68780_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X947 a_59260_14782# a_59540_13074# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X948 a_10701_40340# a_10237_40248# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X949 s16_ctrl_0.vref_rb s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X950 bias_dist_pd_0.pmos_dist_bg_cascodes_0.cb1 bias_dist_pd_0.pmos_dist_bg_cascodes_0.vpcl bias_dist_pd_0.pmos_oa_cascodes_0.d1 vdd_5v0 pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X951 s16_ctrl_0.bs5_b a_30021_31268# vss_5v0 vss_5v0 nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X952 pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd pad_ref_rb_0.vcm_rb_0.nmirror_bd_slot_0.bd vss_5v0 vss_5v0 nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X953 vss_5v0 oa_core_pd_0.oa_npair_slot_0.vnc vss_5v0 vss_5v0 nfet_06v0 ad=0.7992p pd=4.29u as=0 ps=0 w=1.665u l=2u
X954 a_52152_43634# a_51872_41926# vss_5v0 ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X955 a_29469_31548# s16_ctrl_0.s16_ls5_3.std_inv_2_0.Y vss_5v0 vss_5v0 nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X956 vdd_5v0 pad_ref_rb_0.vcm_rb_0.vbp vdd_5v0 vdd_5v0 pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X957 s16_ctrl_0.s16_mode_0.std_nor2_2_0.B s16_ctrl_0.s16_mode_0.std_nand2_2_5.Y vss_5v0 vss_5v0 nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X958 s16_ctrl_0.s16_mode_0.std_nor2_2_0.A enable vdd_3v3 vdd_3v3 pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X959 s16_ctrl_0.en5 s16_ctrl_0.en5_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X960 oa_core_pd_0.oa_npair_slot_0.d10 oa_core_pd_0.oa_npair_slot_0.vnc oa_core_pd_0.oa_npair_slot_0.vres vss_5v0 nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=2u
X961 s16_ctrl_0.xgate_0.ena s16_ctrl_0.xgate_0.ena_b vss_5v0 vss_5v0 nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
.ends

