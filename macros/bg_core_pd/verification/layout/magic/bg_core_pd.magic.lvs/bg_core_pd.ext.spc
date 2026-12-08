* NGSPICE file created from bg_core_pd.ext - technology: gf180mcuD

.subckt bg_core_pd vss vdd vpg vpc en_b en
X0 vss bg_npair_slot_0.g vss vss nfet_06v0 ad=0.48p pd=2.96u as=6.98p ps=37.48u w=1u l=10u
X1 a_10560_2618# a_20360_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X2 pmos_bg_mirror_0.ca vpc bg_npair_slot_0.g vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X3 a_12240_2618# a_13080_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X4 vdd vpg pmos_bg_mirror_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X5 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=27.3184p ps=0.14272m w=1u l=4u
X6 a_15040_2618# a_14760_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X7 a_16720_2618# a_17560_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X8 a_16160_2618# a_17000_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X9 a_19520_2618# a_19240_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X11 vss a_20920_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X12 a_14480_2618# a_18680_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X13 a_16160_2618# a_15880_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 a_17280_2618# a_18120_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X15 a_19520_2618# a_20360_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 pmos_bg_mirror_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X17 a_17280_2618# a_17000_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X18 a_17840_2618# a_19240_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X19 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X20 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X21 vss a_1600_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X22 pmos_bg_mirror_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X23 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X24 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X25 a_20080_2618# a_19800_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X26 vpg l2s_su_bg_0.ks vss vss nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
X27 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X28 a_1880_2618# a_2720_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X29 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X30 pmos_bg_mirror_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X31 a_1880_2618# a_1600_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X32 vpg en vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X33 l2s_su_bg_0.ms1m en_b l2s_su_bg_0.ks vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X34 a_2440_2618# a_3840_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 a_1320_2618# a_1040_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X36 vpc bg_npair_slot_0.g bg_npair_slot_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X37 a_5800_2618# a_5520_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X38 pmos_bg_mirror_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X39 pmos_bg_mirror_0.cb vpc vpg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X40 a_2440_2618# a_2160_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X41 a_4120_2618# a_4960_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X42 a_3000_2618# a_4400_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X43 a_6920_2618# a_6640_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X45 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X46 pnp8_0.ea a_1040_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X47 a_3560_2618# a_3280_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X48 bg_npair_slot_0.g vpc pmos_bg_mirror_0.ca vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X49 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X50 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X51 a_3000_2618# a_2720_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 a_4680_2618# a_5520_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X53 l2s_su_bg_0.ks en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X54 vss vss pnp8_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X55 a_10840_2618# bg_npair_slot_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X56 a_12800_2618# a_12520_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X57 a_1320_2618# a_2160_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X58 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X59 a_4680_2618# a_4400_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X60 a_4120_2618# a_3840_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X61 a_5800_2618# a_6640_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X62 a_8600_2618# a_8320_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X63 a_10280_2618# a_11960_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X64 a_13920_2618# a_13640_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X65 pnp8_0.e2 a_11400_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X66 vpc a_3280_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X67 vpc bg_npair_slot_0.g bg_npair_slot_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X68 a_3560_2618# a_7760_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X69 a_5240_2618# a_4960_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X70 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X71 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X72 a_9720_2618# a_9440_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 a_6360_2618# a_7200_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X74 a_10560_2618# bg_npair_slot_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X75 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X76 a_9720_2618# a_12520_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X77 a_9160_2618# a_10000_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X78 a_6360_2618# a_6080_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X79 a_7480_2618# a_8880_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X80 l2s_su_bg_0.ks bg_npair_slot_0.g vss vss nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X81 a_6920_2618# a_8320_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X82 a_10840_2618# a_11400_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X83 a_11120_2618# vpg vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X84 a_12800_2618# a_13640_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X85 l2s_su_bg_0.ms1m en_b vdd vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X86 a_15600_2618# a_15320_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X87 vdd vpg pmos_bg_mirror_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X88 vss vss pnp8_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X89 a_7480_2618# a_7200_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X90 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X91 a_8600_2618# a_9440_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X92 a_10280_2618# a_10000_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X93 a_12240_2618# a_11960_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X94 a_13360_2618# a_14760_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X95 a_16720_2618# a_16440_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X96 a_8040_2618# a_14200_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X97 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X98 a_5240_2618# a_6080_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X99 a_8040_2618# a_7760_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X100 bg_npair_slot_0.g bg_npair_slot_0.g pnp8_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X101 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X102 vdd vpg pmos_bg_mirror_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X103 a_20080_2618# a_20920_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X104 a_15040_2618# a_15880_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X105 a_13360_2618# a_13080_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X106 a_13920_2618# a_15320_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X107 a_17840_2618# a_17560_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X108 bg_npair_slot_0.g bg_npair_slot_0.g pnp8_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X109 vpg vpc pmos_bg_mirror_0.cb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X110 a_18400_2618# a_19800_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X111 a_9160_2618# a_8880_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X112 vdd vpg pmos_bg_mirror_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X113 a_14480_2618# a_14200_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X114 a_15600_2618# a_16440_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X115 a_11120_2618# a_18680_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X116 vss bg_npair_slot_0.g vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=10u
X117 a_18400_2618# a_18120_910# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
.ends

