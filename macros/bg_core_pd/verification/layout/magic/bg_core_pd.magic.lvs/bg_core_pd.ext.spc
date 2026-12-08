* NGSPICE file created from bg_core_pd.ext - technology: gf180mcuD

.subckt bg_core_pd vss vdd vpg vpc en_b en
X0 a_11260_2898# vpg vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 a_12940_2898# a_13780_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X2 a_12380_2898# a_13220_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X3 a_15740_2898# a_15460_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X4 a_16860_2898# a_17700_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 vpg vpc pmos_bg_mirror_0.cb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X6 a_7060_2898# a_6780_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X7 a_8740_2898# a_9580_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X8 l2s_n_w10l1_0.d bg_npair_slot_0.g vss vss nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X9 a_7620_2898# a_9020_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X11 a_12380_2898# a_12100_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X12 a_16860_2898# a_16580_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X13 a_8180_2898# a_14340_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 a_16300_2898# a_16020_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X15 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=27.3184p ps=0.14272m w=1u l=4u
X16 a_14620_2898# a_18820_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X17 a_8180_2898# a_7900_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X18 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X19 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X20 a_19660_2898# a_20500_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X21 vdd vpg pmos_bg_mirror_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X22 a_14060_2898# a_15460_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X23 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X24 a_17980_2898# a_17700_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 bg_npair_slot_0.g bg_npair_slot_0.g bg_res_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X26 a_17420_2898# a_17140_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X27 a_18540_2898# a_19940_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X28 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X29 bg_npair_slot_0.g bg_npair_slot_0.g bg_res_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X30 a_14060_2898# a_13780_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X31 a_15740_2898# a_16580_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X32 vdd vpg pmos_bg_mirror_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X33 a_15180_2898# a_16020_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X34 a_18540_2898# a_18260_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 vdd vpg pmos_bg_mirror_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X36 a_10700_2898# a_20500_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X37 a_20220_2898# a_19940_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X38 pmos_bg_mirror_0.ca vpc bg_npair_slot_0.g vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X39 a_15180_2898# a_14900_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X40 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X41 vss bg_npair_slot_0.g vss vss nfet_06v0 ad=0.48p pd=2.96u as=6.98p ps=37.48u w=1u l=10u
X42 a_19660_2898# a_19380_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X43 a_16300_2898# a_17140_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 a_11260_2898# a_18820_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X45 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X46 vdd vpg pmos_bg_mirror_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X47 vss a_21060_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X48 a_17420_2898# a_18260_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X49 bg_npair_slot_0.g vpc pmos_bg_mirror_0.ca vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X50 vpc bg_npair_slot_0.g bg_res_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X51 a_17980_2898# a_19380_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 a_20220_2898# a_21060_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X53 l2s_su_bg_0.ms1m en_b vdd vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X54 vss a_1740_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 a_3700_2898# a_3420_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X56 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X57 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X58 a_2020_2898# a_2860_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X59 a_4820_2898# a_4540_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X60 a_1460_2898# a_2300_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X61 pmos_bg_mirror_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X62 pmos_bg_mirror_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X63 a_1460_2898# a_1180_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X64 a_2580_2898# a_3980_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X65 vss bg_npair_slot_0.g vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=10u
X66 vpc a_3420_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X67 a_5940_2898# a_5660_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X68 a_3700_2898# a_7900_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X69 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X70 vpg l2s_n_w10l1_0.d vss vss nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X71 pmos_bg_mirror_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X72 a_10700_2898# bg_res_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X74 a_2580_2898# a_2300_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X75 vpg en vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X76 a_2020_2898# a_1740_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X77 pmos_bg_mirror_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X78 vpc bg_npair_slot_0.g bg_res_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X79 a_3140_2898# a_4540_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X80 a_6500_2898# a_6220_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X81 a_10980_2898# a_11540_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X82 bg_res_0.ea a_1180_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X83 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X84 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X85 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X86 a_3140_2898# a_2860_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X87 l2s_su_bg_0.ms1m en_b l2s_n_w10l1_0.d vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X88 a_4820_2898# a_5660_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X89 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X90 a_4260_2898# a_5100_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X91 vss vss bg_res_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X92 a_7620_2898# a_7340_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X93 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X94 a_10980_2898# bg_res_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X95 a_12940_2898# a_12660_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X96 a_10420_2898# a_10140_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X97 a_13500_2898# a_14900_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X98 a_5940_2898# a_6780_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X99 a_4260_2898# a_3980_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X100 a_8740_2898# a_8460_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X101 a_5380_2898# a_6220_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X102 bg_res_0.e2 a_11540_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X103 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X104 pmos_bg_mirror_0.cb vpc vpg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X105 a_13500_2898# a_13220_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X106 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X107 a_5380_2898# a_5100_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X108 l2s_n_w10l1_0.d en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X109 a_6500_2898# a_7340_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X110 a_9860_2898# a_9580_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X111 a_9300_2898# a_9020_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X112 a_9300_2898# a_10140_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X113 a_9860_2898# a_12660_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X114 a_10420_2898# a_12100_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X115 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X116 a_14620_2898# a_14340_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X117 a_7060_2898# a_8460_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
.ends

