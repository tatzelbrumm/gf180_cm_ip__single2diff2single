* NGSPICE file created from gf180mcu_IOPadDiff2Single.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadDiff2Single PAD vinp vinn vref iref en_3v3 en_3v3_b
X0 a_n6866_39864# a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X1 a_n6384_44644# PAD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD ppolyf_u r_width=2.5u r_length=2.8u
X2 w_n3880_44480# vref a_n6866_34584# w_n3880_44480# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
D0 a_6440_47616# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD diode_pd2nw_06v0 pj=6u area=2p
X3 a_2136_43732# a_1448_43688# w_9254_42770# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=1u
X4 w_n6656_66584# vref a_n6866_34584# w_n6656_66584# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X5 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.56p pd=6.52u as=0.33928n ps=1.23344m w=6u l=4u
X6 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=65.75999p ps=0.32192m w=1u l=4u
X7 w_9254_42770# a_8522_45970# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
X8 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X9 w_n7760_47332# a_n7576_47604# w_n6656_66584# w_n7760_47332# pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X10 a_8442_42934# a_8522_45970# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.7u
X11 Xinv1_std_inv_2_0.VPW a_16368_68184# a_8522_45970# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X12 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# a_1448_43688# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X13 a_1448_43688# a_1448_43688# a_18862_45176# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=2u
X14 w_9660_48160# a_8662_46014# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X15 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD w_9254_42770# PAD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X16 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.96p pd=4.96u as=0.23089n ps=0.90532m w=2u l=1u
X17 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X18 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X19 Xinv1_std_inv_2_0.VPW a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X20 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_16368_66572# a_16464_68032# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X21 a_n6866_34584# vref w_n2492_44480# w_n2492_44480# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X22 Xinv2_std_inv_2_0.VNW en_3v3 a_17128_66528# Xinv2_std_inv_2_0.VNW pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X23 a_16728_61528# a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X24 a_3528_63772# a_8442_42934# w_8170_42770# w_8170_42770# pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X25 a_6685_26690# a_6685_26690# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X26 w_n6656_66584# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X27 w_n6656_66584# a_n6488_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X28 a_n6866_39864# a_2928_63728# a_3528_63772# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X29 a_1448_43688# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X30 a_16368_66572# a_16464_66528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X31 a_n5088_60089# a_n3688_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X32 Xinv1_std_inv_2_0.VPW a_n7018_32064# a_n6866_39864# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X33 a_3528_63772# a_2928_63728# a_n6866_39864# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X34 w_n5268_44480# vref a_n6866_39864# w_n5268_44480# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X35 w_n5268_66584# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X36 w_n5268_66584# a_n5928_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X37 Xinv1_std_inv_2_0.VPW a_17128_66528# a_16464_66528# Xinv1_std_inv_2_0.VPW nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X38 PAD w_9254_42770# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X39 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD w_8170_42770# a_18154_25454# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X40 a_n7018_32064# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X41 Xinv1_std_inv_2_0.VPW a_16728_61528# a_8442_42934# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X42 a_n7018_32064# a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X43 a_n6866_34584# a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X44 a_n6384_44644# PAD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD ppolyf_u r_width=2.5u r_length=2.8u
X45 a_1352_44944# a_1448_44792# a_1352_43732# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.2p pd=4.6u as=1.2p ps=4.6u w=4u l=1u
X46 Xinv1_std_inv_2_0.VPW a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X47 a_16464_68032# a_16368_66572# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X48 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD w_9254_42770# PAD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X49 a_16728_61528# a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X50 w_n5268_44480# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X51 a_n6866_39864# a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X52 PAD w_9660_48160# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X53 a_18862_45176# a_18862_45176# a_18862_44656# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=2u
X54 Xinv1_std_inv_2_0.VPW a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X55 w_9254_42770# w_940_48160# cap_nmos_06v0_b c_width=20u c_length=20u
X56 w_8170_42770# a_1448_43688# a_1352_43732# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=1u
X57 a_n4528_60089# a_n4248_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X58 Xinv1_std_inv_2_0.VPW a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X59 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X60 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X61 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X62 PAD w_940_48160# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=2u r_length=4u
X63 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD w_8170_42770# a_16434_25454# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X64 a_8442_42934# a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X65 a_n6208_60089# a_n6488_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X66 Xinv1_std_inv_2_0.VPW a_n7018_32064# a_n6866_34584# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X67 Xinv1_std_inv_2_0.VPW a_n7018_32064# a_n7018_32064# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X68 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# a_2928_63728# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X69 Xinv1_std_inv_2_0.VPW a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X70 a_10190_46170# a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X71 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD w_9254_42770# PAD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X72 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X73 Xinv1_std_inv_2_0.VPW w_9660_48160# PAD Xinv1_std_inv_2_0.VPW nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X74 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X75 Xinv1_std_inv_2_0.VPW a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X76 w_9660_48160# a_8442_42934# w_9254_42770# w_9254_42770# pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X77 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X78 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X79 a_1448_44792# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=4u
X80 w_n2492_44480# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X81 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X82 a_n7576_47604# a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X83 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X84 w_n3880_44480# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X85 a_n6866_39864# a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X86 a_n6384_44644# PAD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD ppolyf_u r_width=2.5u r_length=2.8u
X87 a_1352_43732# a_1448_44792# a_1352_44944# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=1u
X88 a_8662_46014# a_8522_45970# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X89 a_n6866_34584# vref w_n6656_66584# w_n6656_66584# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X90 a_18862_44656# a_18862_44656# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=2u
X91 w_n3880_66584# vinn a_n6866_39864# w_n3880_66584# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X92 w_n7760_47332# a_n7576_47604# w_n2492_66584# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X93 w_n2492_44480# a_n4248_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X94 Xinv1_std_inv_2_0.VPW a_16728_61528# a_n7576_47604# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X95 w_n7760_47332# a_n7576_47604# w_n3880_66584# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X96 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X97 Xinv1_std_inv_2_0.VPW a_16728_61528# a_16728_61528# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X98 a_8442_42934# a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X99 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X100 a_n6384_44644# PAD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD ppolyf_u r_width=2.5u r_length=2.8u
X101 Xinv1_std_inv_2_0.VPW w_9660_48160# PAD Xinv1_std_inv_2_0.VPW nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X102 w_n7760_47332# a_n7576_47604# w_n5268_66584# w_n7760_47332# pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X103 w_8170_42770# a_1448_43688# a_1352_43732# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=1u
X104 a_8522_45970# a_16368_68184# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.3p pd=1.6u as=0.3p ps=1.6u w=1u l=0.7u
X105 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# a_n7018_32064# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X106 Xinv1_std_inv_2_0.VPW a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X107 a_3528_63772# a_2928_63728# a_n6866_39864# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
D1 a_n6384_44644# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD diode_pd2nw_06v0 pj=42u area=20p
X108 PAD w_9254_42770# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X109 a_1448_44792# a_8662_46014# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.7u
X110 w_n7760_47332# a_n7576_47604# w_n2492_44480# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X111 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD w_9254_42770# PAD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X112 a_16434_25454# w_8170_42770# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X113 w_n7760_47332# a_n7576_47604# w_n3880_44480# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X114 a_2136_43732# a_1448_44792# w_9660_48160# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X115 Xinv1_std_inv_2_0.VPW a_n7018_32064# a_n6866_39864# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X116 a_n6208_60089# a_n2568_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X117 Xinv1_std_inv_2_0.VPW a_n7018_32064# a_n6866_34584# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X118 Xinv1_std_inv_2_0.VPW a_n7018_32064# a_n7018_32064# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X119 a_n6866_39864# a_n6384_44644# w_n2492_66584# w_n2492_66584# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X120 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X121 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X122 a_8442_42934# a_8442_42934# a_6685_26690# a_6685_26690# pfet_06v0 ad=2.86p pd=13.88u as=2.86p ps=13.88u w=6.5u l=1u
X123 a_16434_25454# w_8170_42770# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X124 Xinv1_std_inv_2_0.VPW en_3v3 a_17128_66528# Xinv1_std_inv_2_0.VPW nfet_03v3 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.28u
X125 w_n5268_66584# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X126 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X127 w_9254_42770# a_1448_43688# a_2136_43732# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=1u
X128 a_10190_46170# a_10190_46170# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=4u
X129 a_n7018_32064# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X130 a_17128_66528# en_3v3 Xinv2_std_inv_2_0.VNW Xinv2_std_inv_2_0.VNW pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
D2 Xinv1_std_inv_2_0.VPW a_n6384_44644# diode_nd2ps_06v0 pj=42u area=20p
X131 Xinv1_std_inv_2_0.VPW a_16464_66528# a_16368_66572# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X132 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_16368_68184# a_8522_45970# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X133 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X134 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X135 w_n5268_66584# vinp a_n6866_34584# w_n5268_66584# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X136 Xinv1_std_inv_2_0.VPW a_n7018_32064# a_n6866_39864# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X137 Xinv1_std_inv_2_0.VPW a_17128_66528# a_16464_68032# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=0.7u
X138 a_n7576_47604# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X139 en_3v3 en_3v3 a_16534_50664# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X140 a_1352_43732# a_1448_43688# w_8170_42770# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=1u
X141 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X142 w_n7760_47332# a_n7576_47604# w_n2492_44480# w_n7760_47332# pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X143 w_n6656_44480# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X144 w_n7760_47332# a_n7576_47604# w_n3880_44480# w_n7760_47332# pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
D3 Xinv1_std_inv_2_0.VPW a_6440_47616# diode_nd2ps_06v0 pj=6u area=2p
X145 a_16728_61528# a_8522_45970# iref Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.7u
X146 a_16464_66528# a_17128_66528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X147 Xinv1_std_inv_2_0.VPW a_16728_61528# a_8442_42934# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X148 a_n6866_34584# a_2928_63728# w_9660_48160# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
D4 w_940_48160# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD diode_pd2nw_06v0 pj=6u area=2p
X149 PAD w_9660_48160# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X150 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X151 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# a_1448_44792# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=4u
X152 w_n7760_47332# a_n7576_47604# w_n6656_66584# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X153 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# a_1448_43688# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X154 Xinv1_std_inv_2_0.VPW a_n7018_32064# a_n6866_39864# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X155 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X156 a_n5088_60089# a_n5368_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X157 a_n6866_34584# a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X158 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X159 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.56p pd=7.46u as=0 ps=0 w=3.25u l=1u
X160 a_8522_45970# a_16368_68184# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X161 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_16464_68032# a_16368_66572# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.55u
X162 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X163 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X164 a_n4528_60089# a_n4808_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X165 w_n7760_47332# a_n7576_47604# w_n6656_44480# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X166 a_n6866_34584# a_2928_63728# w_9660_48160# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X167 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
X168 PAD w_9254_42770# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X169 Xinv1_std_inv_2_0.VPW a_6432_14690# a_6432_14690# Xinv1_std_inv_2_0.VPW nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X170 Xinv2_std_inv_2_0.VNW a_17128_66528# a_16464_66528# Xinv2_std_inv_2_0.VNW pfet_03v3 ad=0.6072p pd=3.64u as=0.3588p ps=1.9u w=1.38u l=0.28u
X171 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X172 a_1448_44792# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X173 a_n6866_34584# vref w_n3880_44480# w_n3880_44480# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X174 PAD w_9254_42770# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X175 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X176 a_1352_43732# a_1448_43688# w_8170_42770# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=1u
X177 Xinv1_std_inv_2_0.VPW a_n7018_32064# a_n6866_34584# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X178 a_18842_25454# a_10190_46170# a_18154_25454# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X179 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X180 a_16534_50664# en_3v3 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=50u
X181 w_n6656_44480# a_n2568_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X182 a_6432_14690# a_6432_14690# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X183 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_16368_68184# a_8522_45970# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.55u
X184 a_16368_66572# a_16464_68032# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.55u
X185 a_2928_63728# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X186 Xinv1_std_inv_2_0.VPW a_16728_61528# a_16728_61528# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X187 a_8662_46014# a_8522_45970# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
X188 w_n7760_47332# a_n7576_47604# w_n6656_44480# w_n7760_47332# pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X189 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X190 a_8442_42934# a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X191 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X192 a_2136_43732# a_1448_43688# w_9254_42770# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=1u
X193 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_6685_26690# a_6685_26690# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X194 a_16368_68184# a_16464_68032# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X195 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X196 Xinv1_std_inv_2_0.VPW a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X197 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X198 a_n6866_39864# vref w_n5268_44480# w_n5268_44480# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X199 Xinv1_std_inv_2_0.VPW w_9660_48160# PAD Xinv1_std_inv_2_0.VPW nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X200 w_n2492_44480# vref a_n6866_34584# w_n2492_44480# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X201 Xinv1_std_inv_2_0.VPW a_16728_61528# a_10190_46170# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X202 w_n2492_66584# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X203 w_n3880_66584# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X204 Xinv1_std_inv_2_0.VPW a_n7018_32064# a_n6866_34584# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X205 a_8522_45970# a_16368_68184# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X206 a_n6866_39864# a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X207 PAD w_9254_42770# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X208 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD w_8170_42770# a_16434_25454# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X209 w_9660_48160# a_2928_63728# a_n6866_34584# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X210 a_n7576_47604# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X211 w_n3880_66584# a_n5368_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X212 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X213 PAD w_9660_48160# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X214 a_2928_63728# a_2928_63728# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=12u
X215 Xinv1_std_inv_2_0.VPW a_16728_61528# a_n7576_47604# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X216 Xinv1_std_inv_2_0.VPW a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X217 w_n6656_44480# a_n6384_44644# a_n6866_39864# w_n6656_44480# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X218 a_17128_66528# en_3v3 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X219 a_8442_42934# a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X220 w_n2492_66584# a_n4808_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X221 w_n3880_44480# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X222 w_n2492_44480# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X223 a_8522_45970# a_16368_68184# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=0.7u
X224 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X225 Xinv1_std_inv_2_0.VPW a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X226 Xinv1_std_inv_2_0.VPW a_16728_61528# a_8442_42934# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X227 w_n5268_44480# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X228 a_18154_25454# a_10190_46170# a_18842_25454# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X229 Xinv1_std_inv_2_0.VPW a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X230 w_9660_48160# a_2928_63728# a_n6866_34584# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=2.25p pd=8.1u as=3.6p ps=15.96u w=7.5u l=3u
X231 Xinv1_std_inv_2_0.VPW a_8662_46014# a_16728_61528# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=0.7u
X232 w_n7760_47332# a_n7576_47604# w_n5268_66584# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X233 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# a_n7018_32064# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X234 a_1448_44792# a_1448_44792# a_2920_45094# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.56p pd=7.46u as=1.56p ps=7.46u w=3.25u l=1u
X235 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD w_8170_42770# a_18154_25454# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X236 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# a_2928_63728# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X237 Xinv1_std_inv_2_0.VPW a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X238 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.92p pd=8.96u as=0 ps=0 w=4u l=1u
X239 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD w_9254_42770# PAD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X240 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X241 a_n6866_34584# a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X242 a_16464_68032# a_17128_66528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.92p pd=8.96u as=1.2p ps=4.6u w=4u l=0.7u
X243 a_n7018_32064# a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X244 Xinv1_std_inv_2_0.VPW a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X245 a_n5648_60089# a_n3128_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X246 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X247 w_n7760_47332# a_n7576_47604# w_n5268_44480# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
D5 a_n6384_44644# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD diode_pd2nw_06v0 pj=42u area=20p
X248 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X249 a_n6866_39864# vinn w_n3880_66584# w_n3880_66584# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X250 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_16464_68032# a_16368_68184# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=0.55u
X251 w_8170_42770# a_10190_46170# a_16434_25454# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=3.9p pd=15.52u as=6.6p ps=30.88u w=15u l=3u
X252 w_n6656_66584# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X253 Xinv1_std_inv_2_0.VPW a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
X254 a_18154_25454# w_8170_42770# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X255 a_1448_43688# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X256 a_16464_66528# a_17128_66528# Xinv2_std_inv_2_0.VNW Xinv2_std_inv_2_0.VNW pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X257 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X258 a_2928_63728# a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X259 Xinv1_std_inv_2_0.VPW a_16728_61528# a_8442_42934# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X260 w_n7760_47332# a_n7576_47604# w_n3880_66584# w_n7760_47332# pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X261 w_n7760_47332# a_n7576_47604# w_n2492_66584# w_n7760_47332# pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X262 Xinv1_std_inv_2_0.VPW a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=0 ps=0 w=4.5u l=6u
D6 Xinv1_std_inv_2_0.VPW a_n6384_44644# diode_nd2ps_06v0 pj=42u area=20p
X263 w_9254_42770# a_1448_43688# a_2136_43732# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=1u
X264 a_n7576_47604# a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X265 Xinv1_std_inv_2_0.VPW a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X266 a_n6866_39864# a_2928_63728# a_3528_63772# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=3.6p pd=15.96u as=2.25p ps=8.1u w=7.5u l=3u
X267 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X268 w_n6656_44480# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X269 a_6440_47616# w_9660_48160# cap_nmos_06v0_b c_width=20u c_length=20u
X270 a_16434_25454# a_10190_46170# w_8170_42770# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=6.6p pd=30.88u as=3.9p ps=15.52u w=15u l=3u
X271 w_n5268_44480# a_n3128_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X272 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X273 a_18154_25454# w_8170_42770# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X274 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X275 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# a_1448_44792# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=4u
X276 w_n7760_47332# a_n7576_47604# w_n5268_44480# w_n7760_47332# pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
D7 Xinv1_std_inv_2_0.VPW w_940_48160# diode_nd2ps_06v0 pj=6u area=2p
X277 a_n5648_60089# a_n5928_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X278 a_1352_43732# a_1448_44792# a_1352_44944# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.2p pd=4.6u as=1.92p ps=8.96u w=4u l=1u
X279 Xinv1_std_inv_2_0.VPW a_16728_61528# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X280 a_16368_68184# a_16464_68032# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=0.55u
X281 w_n3880_66584# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X282 w_n2492_66584# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X283 Xinv1_std_inv_2_0.VPW a_16464_68032# a_16368_68184# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X284 gf180_cm_io__asig_out_w4_4_gutted_0.DVDD a_n7576_47604# gf180_cm_io__asig_out_w4_4_gutted_0.DVDD gf180_cm_io__asig_out_w4_4_gutted_0.DVDD pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X285 a_n6866_34584# vinp w_n5268_66584# w_n5268_66584# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X286 a_n6866_34584# a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=1.35p pd=5.1u as=1.35p ps=5.1u w=4.5u l=6u
X287 w_n2492_66584# a_n6384_44644# a_n6866_39864# w_n2492_66584# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X288 Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=3.6p pd=15.96u as=0 ps=0 w=7.5u l=3u
X289 Xinv1_std_inv_2_0.VPW a_16368_68184# a_8522_45970# Xinv1_std_inv_2_0.VPW nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=0.7u
X290 w_n3880_44480# a_n3688_52701# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X291 w_n7760_47332# a_n7576_47604# w_n7760_47332# w_n7760_47332# pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X292 a_n6866_39864# a_n6384_44644# w_n6656_44480# w_n6656_44480# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X293 Xinv1_std_inv_2_0.VPW a_n7018_32064# Xinv1_std_inv_2_0.VPW Xinv1_std_inv_2_0.VPW nfet_06v0 ad=2.16p pd=9.96u as=0 ps=0 w=4.5u l=6u
X294 PAD a_6440_47616# Xinv1_std_inv_2_0.VPW ppolyf_u_1k_6p0 r_width=2u r_length=4u
.ends

