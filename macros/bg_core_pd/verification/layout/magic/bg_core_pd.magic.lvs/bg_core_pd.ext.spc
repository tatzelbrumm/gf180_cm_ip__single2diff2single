* NGSPICE file created from bg_core_pd.ext - technology: gf180mcuD

.subckt bg_core_pd vss vdd vpg vpc en_b en
X0 a_2580_2618# a_2300_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 a_2020_2618# a_1740_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X2 a_3140_2618# a_4540_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X3 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=27.3184p ps=0.14272m w=1u l=4u
X4 a_6500_2618# a_6220_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 l2s_su_bg_0.ks bg_npair_slot_0.g vss vss nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X6 a_10980_2618# a_11540_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X7 pnp8_0.ea a_1180_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X8 a_3140_2618# a_2860_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X9 a_4820_2618# a_5660_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X11 a_7620_2618# a_7340_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X12 a_4260_2618# a_5100_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X13 vss vss pnp8_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X14 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X15 a_10980_2618# bg_npair_slot_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 a_12940_2618# a_12660_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X17 a_10420_2618# a_10140_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X18 a_13500_2618# a_14900_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X19 a_5940_2618# a_6780_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X20 a_4260_2618# a_3980_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X21 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X22 a_8740_2618# a_8460_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X23 a_5380_2618# a_6220_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X24 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X25 pnp8_0.e2 a_11540_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X26 a_13500_2618# a_13220_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X27 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X28 a_5380_2618# a_5100_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X29 a_6500_2618# a_7340_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X30 a_9860_2618# a_9580_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X31 vpg vpc pmos_bg_mirror_0.cb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X32 a_9300_2618# a_9020_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X33 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X34 a_9300_2618# a_10140_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 a_9860_2618# a_12660_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X36 a_10420_2618# a_12100_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X37 a_14620_2618# a_14340_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X38 a_7060_2618# a_8460_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X39 a_11260_2618# vpg vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X40 pmos_bg_mirror_0.ca vpc bg_npair_slot_0.g vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X41 a_12940_2618# a_13780_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X42 l2s_su_bg_0.ms1m en_b vdd vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X43 a_15740_2618# a_15460_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 a_12380_2618# a_13220_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X45 vdd vpg pmos_bg_mirror_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X46 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X47 a_16860_2618# a_17700_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X48 a_7060_2618# a_6780_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X49 a_8740_2618# a_9580_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X50 a_7620_2618# a_9020_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X51 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 a_12380_2618# a_12100_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X53 a_16860_2618# a_16580_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X54 a_8180_2618# a_14340_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X56 a_16300_2618# a_16020_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X57 a_14620_2618# a_18820_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X58 a_8180_2618# a_7900_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X59 bg_npair_slot_0.g bg_npair_slot_0.g pnp8_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X60 vdd vpg pmos_bg_mirror_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X61 a_19660_2618# a_20500_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X62 a_14060_2618# a_15460_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X63 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X64 bg_npair_slot_0.g bg_npair_slot_0.g pnp8_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X65 a_17980_2618# a_17700_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X66 a_17420_2618# a_17140_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X67 a_18540_2618# a_19940_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X68 vdd vpg pmos_bg_mirror_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X69 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X70 a_14060_2618# a_13780_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X71 a_15740_2618# a_16580_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X72 a_15180_2618# a_16020_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 a_18540_2618# a_18260_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X74 vss bg_npair_slot_0.g vss vss nfet_06v0 ad=0.48p pd=2.96u as=6.98p ps=37.48u w=1u l=10u
X75 a_10700_2618# a_20500_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X76 a_20220_2618# a_19940_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X77 vdd vpg pmos_bg_mirror_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X78 a_15180_2618# a_14900_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X79 vpg l2s_su_bg_0.ks vss vss nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X80 a_19660_2618# a_19380_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X81 a_16300_2618# a_17140_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X82 a_11260_2618# a_18820_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X83 vss a_21060_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X84 a_17420_2618# a_18260_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X85 vpc bg_npair_slot_0.g bg_npair_slot_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X86 pmos_bg_mirror_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X87 pmos_bg_mirror_0.cb vpc vpg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X88 a_17980_2618# a_19380_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X89 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X90 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X91 a_20220_2618# a_21060_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X92 vss a_1740_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X93 pmos_bg_mirror_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X94 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X95 a_3700_2618# a_3420_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X96 bg_npair_slot_0.g vpc pmos_bg_mirror_0.ca vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X97 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X98 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X99 l2s_su_bg_0.ks en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X100 a_2020_2618# a_2860_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X101 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X102 pmos_bg_mirror_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X103 a_4820_2618# a_4540_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X104 a_1460_2618# a_2300_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X105 vss bg_npair_slot_0.g vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=10u
X106 l2s_su_bg_0.ms1m en_b l2s_su_bg_0.ks vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X107 vpg en vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X108 a_1460_2618# a_1180_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X109 a_2580_2618# a_3980_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X110 vpc a_3420_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X111 a_5940_2618# a_5660_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X112 vpc bg_npair_slot_0.g bg_npair_slot_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X113 a_3700_2618# a_7900_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X114 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X115 pmos_bg_mirror_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X116 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X117 a_10700_2618# bg_npair_slot_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
.ends

