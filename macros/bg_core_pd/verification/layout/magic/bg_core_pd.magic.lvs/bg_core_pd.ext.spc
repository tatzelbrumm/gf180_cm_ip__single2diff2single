* NGSPICE file created from bg_core_pd.ext - technology: gf180mcuD

.subckt bg_core_pd vss vdd vpg vpc en_b en
X0 a_3960_2938# a_3680_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 a_5080_2938# a_5920_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X2 a_3400_2938# a_3120_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X3 pmos_bg_mirror_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X4 a_1720_2938# a_2560_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 vdd vpg pmos_bg_mirror_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X6 pmos_bg_mirror_0.ca vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X7 a_4520_2938# a_4240_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X8 vss a_2000_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X9 bg_npair_slot_0.g vpc pmos_bg_mirror_0.ca vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X10 bg_npair_slot_0.g bg_npair_slot_0.g bg_res_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X11 bg_res_0.e2 a_11800_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X12 vpc a_3680_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X13 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 pmos_bg_mirror_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X15 a_5640_2938# a_5360_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 a_2280_2938# a_3120_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X17 a_6760_2938# a_7600_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X18 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X19 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=27.3184p ps=0.14272m w=1u l=4u
X20 a_10960_2938# bg_res_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X21 a_9560_2938# a_10400_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X22 a_10120_2938# a_12920_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X23 a_2280_2938# a_2000_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X24 a_2840_2938# a_4240_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 a_6760_2938# a_6480_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X26 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X27 a_6200_2938# a_5920_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X28 a_7320_2938# a_8720_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X29 l2s_n_w10l1_0.d en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X30 vss vss bg_res_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X31 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X32 a_11520_2938# vpg vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X33 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X34 bg_npair_slot_0.g bg_npair_slot_0.g bg_res_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X35 pmos_bg_mirror_0.cb vpc vpg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X36 a_7880_2938# a_7600_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X37 a_4520_2938# a_5360_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X38 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X39 a_9000_2938# a_9840_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X40 a_7320_2938# a_7040_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X41 a_10680_2938# a_10400_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X42 a_12640_2938# a_12360_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X43 a_10120_2938# a_9840_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X45 a_8440_2938# a_14600_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X46 a_5640_2938# a_6480_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X47 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X48 a_8440_2938# a_8160_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X49 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X50 vss bg_npair_slot_0.g vss vss nfet_06v0 ad=2.4p pd=10.96u as=14.66p ps=69.48u w=5u l=10u
X51 a_13760_2938# a_13480_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 a_11240_2938# bg_res_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X53 a_13200_2938# a_12920_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X54 a_14320_2938# a_15720_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X56 a_5080_2938# a_4800_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X57 a_6200_2938# a_7040_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X58 a_9560_2938# a_9280_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X59 a_9000_2938# a_8720_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X60 l2s_n_w10l1_0.d bg_npair_slot_0.g vss vss nfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=1u
X61 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X62 a_10680_2938# a_12360_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X63 vdd vpg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X64 a_14880_2938# a_14600_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X65 a_14320_2938# a_14040_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X66 a_16000_2938# a_16840_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X67 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X68 a_18800_2938# a_18520_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X69 a_3960_2938# a_8160_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X70 a_12640_2938# a_13480_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X71 vdd vpg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X72 a_17120_2938# a_17960_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 a_15440_2938# a_15160_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X74 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X75 a_19920_2938# a_19640_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X76 a_16560_2938# a_17400_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X77 a_7880_2938# a_9280_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X78 vss a_21320_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X79 a_11240_2938# a_11800_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X80 a_16560_2938# a_16280_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X81 a_13200_2938# a_14040_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X82 pmos_bg_mirror_0.ca vpc bg_npair_slot_0.g vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X83 a_17680_2938# a_18520_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X84 a_16000_2938# a_15720_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X85 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X86 l2s_su_bg_0.ms1m en_b l2s_n_w10l1_0.d vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X87 a_19920_2938# a_20760_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X88 a_18800_2938# a_20200_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X89 vpg en vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X90 a_13760_2938# a_15160_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X91 a_17680_2938# a_17400_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X92 a_17120_2938# a_16840_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X93 a_18240_2938# a_19640_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X94 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X95 a_20480_2938# a_21320_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X96 a_15440_2938# a_16280_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X97 a_18240_2938# a_17960_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X98 vpg vpc pmos_bg_mirror_0.cb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X99 a_20480_2938# a_20200_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X100 vpc bg_npair_slot_0.g bg_res_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X101 a_11520_2938# a_19080_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X102 a_10960_2938# a_20760_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X103 vpc bg_npair_slot_0.g bg_res_0.eb vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X104 a_1720_2938# a_1440_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X105 vdd vpg pmos_bg_mirror_0.cb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X106 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X107 a_2840_2938# a_2560_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X108 a_14880_2938# a_19080_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X109 a_3400_2938# a_4800_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X110 l2s_su_bg_0.ms1m en_b vdd vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X111 vdd vpg pmos_bg_mirror_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X112 pmos_bg_mirror_0.cb vpg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X113 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X114 vss bg_npair_slot_0.g vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X115 vdd vpg pmos_bg_mirror_0.ca vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X116 bg_res_0.ea a_1440_1230# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X117 vpg l2s_n_w10l1_0.d vss vss nfet_06v0 ad=0.22p pd=1.88u as=0.22p ps=1.88u w=0.5u l=2u
.ends

