* NGSPICE file created from bg_core_pd.ext - technology: gf180mcuD

.subckt bg_core_pd vss vdd vpg vpc en_b en
X0 a_11260_2898# vpg vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 a_12940_2898# a_13780_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X2 l2s_su_bg_0.ms1m en_b vdd vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X3 a_12380_2898# a_13220_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X4 a_15740_2898# a_15460_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 a_16860_2898# a_17700_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X6 a_7060_2898# a_6780_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X7 a_8740_2898# a_9580_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X8 a_7620_2898# a_9020_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X9 pmos_bg_mirror_0.ca vpc bg_npair_slot_0.g vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X10 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X11 a_12380_2898# a_12100_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X12 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=27.3184p ps=0.14272m w=1u l=4u
X13 a_16860_2898# a_16580_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 a_8180_2898# a_14340_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X15 a_16300_2898# a_16020_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 a_14620_2898# a_18820_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X17 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X18 a_8180_2898# a_7900_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X19 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X20 a_19660_2898# a_20500_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X21 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X22 a_14060_2898# a_15460_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X23 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X24 a_17980_2898# a_17700_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 vpg vpc pmos_bg_mirror_0.cb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X26 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X27 bg_npair_slot_0.g bg_npair_slot_0.g pnp8_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X28 a_17420_2898# a_17140_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X29 a_18540_2898# a_19940_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X30 vdd vpg pmos_bg_mirror_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X31 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X32 bg_npair_slot_0.g bg_npair_slot_0.g pnp8_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X33 a_14060_2898# a_13780_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X34 a_15740_2898# a_16580_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 a_15180_2898# a_16020_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X36 a_18540_2898# a_18260_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X37 a_10700_2898# a_20500_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X38 vdd vpg pmos_bg_mirror_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X39 a_20220_2898# a_19940_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X40 vdd vpg pmos_bg_mirror_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X41 a_15180_2898# a_14900_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X42 vss bg_npair_slot_0.g vss vss nfet_06v0 ad=0.48p pd=2.96u as=6.98p ps=37.48u w=1u l=10u
X43 a_19660_2898# a_19380_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 a_16300_2898# a_17140_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X45 a_11260_2898# a_18820_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X46 vss a_21060_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X47 vpg l2s_su_bg_0.ks vss vss nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X48 vdd vpg pmos_bg_mirror_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X49 a_17420_2898# a_18260_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X50 vpc bg_npair_slot_0.g bg_npair_slot_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X51 a_17980_2898# a_19380_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 a_20220_2898# a_21060_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X53 vss a_1740_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X54 a_3700_2898# a_3420_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X56 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X57 a_2020_2898# a_2860_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X58 bg_npair_slot_0.g vpc pmos_bg_mirror_0.ca vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X59 a_4820_2898# a_4540_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X60 a_1460_2898# a_2300_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X61 l2s_su_bg_0.ks en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X62 vpg en vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X63 pmos_bg_mirror_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X64 a_1460_2898# a_1180_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X65 a_2580_2898# a_3980_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X66 vss bg_npair_slot_0.g vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=10u
X67 vpc a_3420_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X68 pmos_bg_mirror_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X69 a_5940_2898# a_5660_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X70 a_3700_2898# a_7900_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X71 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X72 l2s_su_bg_0.ms1m en_b l2s_su_bg_0.ks vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X73 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X74 pmos_bg_mirror_0.cb vpc vpg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X75 a_10700_2898# bg_npair_slot_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X76 a_2580_2898# a_2300_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X77 a_2020_2898# a_1740_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X78 vpc bg_npair_slot_0.g bg_npair_slot_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X79 a_3140_2898# a_4540_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X80 pmos_bg_mirror_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X81 a_6500_2898# a_6220_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X82 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X83 l2s_su_bg_0.ks bg_npair_slot_0.g vss vss nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X84 pmos_bg_mirror_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X85 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X86 a_10980_2898# a_11540_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X87 pnp8_0.ea a_1180_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X88 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X89 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X90 a_3140_2898# a_2860_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X91 a_4820_2898# a_5660_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X92 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X93 a_4260_2898# a_5100_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X94 vss vss pnp8_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X95 a_7620_2898# a_7340_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X96 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X97 a_10980_2898# bg_npair_slot_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X98 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X99 a_12940_2898# a_12660_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X100 a_10420_2898# a_10140_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X101 a_13500_2898# a_14900_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X102 a_5940_2898# a_6780_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X103 a_4260_2898# a_3980_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X104 a_8740_2898# a_8460_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X105 a_5380_2898# a_6220_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X106 pnp8_0.e2 a_11540_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X107 a_13500_2898# a_13220_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X108 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X109 a_5380_2898# a_5100_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X110 a_6500_2898# a_7340_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X111 a_9860_2898# a_9580_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X112 a_9300_2898# a_9020_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X113 a_9300_2898# a_10140_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X114 a_9860_2898# a_12660_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X115 a_10420_2898# a_12100_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X116 a_14620_2898# a_14340_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X117 a_7060_2898# a_8460_1190# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
.ends

