* NGSPICE file created from bg_core_pd.ext - technology: gf180mcuD

.subckt bg_core_pd vss vpg vpc en_b vdd en
X0 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=27.3584p ps=0.1428m w=1u l=4u
X1 a_11680_2198# a_11400_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X2 a_16720_2198# a_16440_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X3 a_10280_2198# a_10840_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X4 a_5240_2198# a_6080_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 a_10560_2198# vpg vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X6 vss vss bgs_pnp_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X7 a_15600_2198# a_15320_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X8 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X9 a_10000_2198# bgs_npair_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 vdd vpg bgs_casc_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X11 vss bgs_casc_0.g vss vss nfet_06v0 ad=0.48p pd=2.96u as=7.44p ps=37.72u w=1u l=10u
X12 vpg vpc bgs_casc_0.cb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X13 a_8600_2198# a_9440_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 a_13920_2198# a_13640_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X15 a_8040_2198# a_8880_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 a_1880_2198# a_3280_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X17 vss a_20360_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X18 vdd vpg bgs_casc_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X19 a_6920_2198# a_8320_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X20 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X21 vdd vpg bgs_casc_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X22 a_12800_2198# a_12520_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X23 a_6360_2198# a_7760_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X24 a_1320_2198# a_2160_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 bgs_su_0.ms1m en_b bgs_su_0.ks vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X26 a_3000_2198# a_7200_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X27 a_5800_2198# a_6640_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X28 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X29 vdd vpg bgs_casc_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X30 a_17840_2198# a_19240_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X31 vss a_1040_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X32 vss vss bgs_pnp_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X33 a_17280_2198# a_18680_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X34 a_12240_2198# a_13080_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 a_4680_2198# a_5520_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X36 vss vss bgs_pnp_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X37 a_13920_2198# a_18120_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X38 a_4120_2198# a_4960_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X39 bgs_casc_0.g vpc bgs_casc_0.ca vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X40 a_16720_2198# a_17560_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X41 bgs_casc_0.g bgs_casc_0.g bgs_npair_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X42 a_3560_2198# a_4400_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X43 a_16160_2198# a_17000_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 vss vss bgs_pnp_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X45 a_2440_2198# a_3840_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X46 a_15600_2198# a_16440_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X47 bgs_su_0.ks bgs_casc_0.g vss vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=1u
X48 vss vss bgs_pnp_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X49 bgs_su_0.ks en_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X50 a_15040_2198# a_15880_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X51 vss bgs_casc_0.g vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=10u
X52 a_10280_2198# bgs_npair_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X53 vpc a_2720_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X54 a_14480_2198# a_15320_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 bgs_casc_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X56 a_13360_2198# a_14760_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X57 vpc bgs_casc_0.g bgs_npair_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X58 a_18960_2198# a_19800_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X59 a_760_2198# a_1600_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X60 a_12800_2198# a_14200_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X61 a_9160_2198# a_8880_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X62 a_7480_2198# a_13640_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X63 bgs_casc_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X64 a_19520_2198# a_20360_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X65 bgs_casc_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X66 a_8040_2198# a_7760_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X67 a_760_2198# a_480_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X68 a_11680_2198# a_12520_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X69 a_7480_2198# a_7200_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X70 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X71 vss vss bgs_pnp_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X72 a_9160_2198# a_11960_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 vpg en vdd vdd pfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X74 bgs_casc_0.cb vpc vpg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X75 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X76 vss bgs_su_0.ks vpg vss nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=2u
X77 bgs_casc_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X78 vss vss bgs_pnp_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X79 a_9720_2198# a_11400_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X80 vss vss bgs_npair_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X81 a_6360_2198# a_6080_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X82 bgs_su_0.ms1m en_b vdd vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X83 bgs_pnp_0.e2 a_10840_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X84 vss vss bgs_pnp_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X85 a_5240_2198# a_4960_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X86 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X87 a_4680_2198# a_4400_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X88 a_17280_2198# a_17000_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X89 a_9720_2198# a_9440_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X90 vpc bgs_casc_0.g bgs_npair_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X91 a_4120_2198# a_3840_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X92 a_3560_2198# a_3280_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X93 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X94 a_16160_2198# a_15880_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X95 a_8600_2198# a_8320_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X96 a_3000_2198# a_2720_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X97 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X98 a_2440_2198# a_2160_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X99 a_15040_2198# a_14760_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X100 bgs_casc_0.ca vpc bgs_casc_0.g vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X101 a_1880_2198# a_1600_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X102 a_14480_2198# a_14200_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X103 a_6920_2198# a_6640_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X104 a_19520_2198# a_19240_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X105 a_1320_2198# a_1040_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X106 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X107 a_18960_2198# a_18680_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X108 a_13360_2198# a_13080_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X109 a_5800_2198# a_5520_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X110 a_10000_2198# a_19800_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X111 a_10560_2198# a_18120_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X112 a_17840_2198# a_17560_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X113 bgs_npair_0.ea a_480_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X114 bgs_casc_0.g bgs_casc_0.g bgs_npair_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X115 a_12240_2198# a_11960_490# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
.ends

