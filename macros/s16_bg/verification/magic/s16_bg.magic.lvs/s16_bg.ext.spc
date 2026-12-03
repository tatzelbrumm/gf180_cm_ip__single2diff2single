* NGSPICE file created from s16_bg.ext - technology: gf180mcuD

.subckt s16_bg vss vdd vpg_bg vpc_bg bg5_b ivcm d0 d1 d2 vpcl
X0 a_13540_2438# a_13260_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 vdd vpg_bg pmos_bg_leg_cascodes_0.cb0 vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X2 a_30100_2320# a_30380_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X3 a_28420_2320# a_28700_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X4 a_20260_2438# a_19980_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 a_12980_2438# a_12700_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X6 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X7 vdd vpg_bg pmos_bg_cascodes_0.ca vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X8 l2s_su_bg_0.ms1m bg5_b l2s_su_bg_0.ks vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X9 vdd vdd vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=54.3984p ps=0.23568m w=6u l=4u
X10 a_12420_2438# a_12140_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X11 a_6540_2438# a_7380_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X12 ivcm vpc_bg pmos_bg_cascodes_0.cbv vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X13 d1 vpcl pmos_bg_leg_cascodes_0.cb1 vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X14 a_11020_2438# a_11580_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X15 a_16900_2438# a_16620_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 pmos_bg_cascodes_0.cb vpc_bg vpg_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X17 a_11300_2438# vpg_bg vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X18 pmos_bg_cascodes_0.cb vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X19 pmos_bg_leg_cascodes_0.cb0 vpcl d0 vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X20 a_5420_2438# a_6260_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X21 a_10740_2438# bg_npair_slot_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X22 vdd vdd vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X23 pmos_bg_cascodes_0.cb vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X24 a_25620_2320# a_25900_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 pmos_bg_leg_cascodes_0.cb1 vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X26 a_4300_2438# a_5140_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X27 pmos_bg_cascodes_0.cbv vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X28 bg_npair_slot_0.ea bg_npair_slot_0.g bg_npair_slot_0.g vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X29 a_3180_2438# a_4580_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X30 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X31 a_16340_2438# a_17180_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X32 pmos_bg_leg_cascodes_0.cb2 vpcl d2 vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X33 a_8780_2438# a_9620_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X34 a_2620_2438# a_4020_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X35 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X36 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X37 vpc_bg a_3460_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X38 a_30660_2320# a_30940_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X39 a_26180_2320# a_25900_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X40 a_10740_2438# a_20540_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X41 a_15220_2438# a_16060_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X42 a_7100_2438# a_8500_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X43 a_3740_2438# a_7940_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 vdd vpg_bg pmos_bg_leg_cascodes_0.cb1 vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X45 a_1500_2438# a_2340_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X46 a_25060_2320# a_24780_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X47 vss a_1780_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X48 a_18580_2438# a_19980_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X49 a_8220_2438# a_14380_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X50 pmos_bg_cascodes_0.cbv vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X51 a_5980_2438# a_6820_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 a_29540_2320# a_29260_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X53 bg_npair_slot_0.ea a_1220_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X54 a_18020_2438# a_19420_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 vpg_bg l2s_su_bg_0.ks vss vss nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=2u
X56 a_28980_2320# a_28700_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X57 pmos_bg_leg_cascodes_0.cb2 vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X58 a_14660_2438# a_18860_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X59 a_12420_2438# a_13260_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X60 a_4860_2438# a_5700_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X61 a_28420_2320# a_28140_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X62 a_17460_2438# a_18300_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X63 vdd vpg_bg pmos_bg_leg_cascodes_0.cb0 vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X64 a_27860_2320# a_27580_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X65 a_16900_2438# a_17740_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X66 a_10460_2438# a_12140_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X67 a_27300_2320# a_27020_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X68 bg_res_0.e2 a_11580_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X69 vdd vpg_bg pmos_bg_cascodes_0.cbv vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X70 a_26740_2320# a_26460_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X71 a_15780_2438# a_16620_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X72 a_11020_2438# bg_npair_slot_0.eb vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X73 vdd vpg_bg pmos_bg_leg_cascodes_0.cb2 vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X74 vdd vpg_bg pmos_bg_cascodes_0.cb vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X75 vpg_bg vpc_bg pmos_bg_cascodes_0.cb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X76 l2s_su_bg_0.ms1m bg5_b vdd vdd pfet_06v0 ad=0.1584p pd=1.6u as=0.1584p ps=1.6u w=0.36u l=30u
X77 d0 vpcl pmos_bg_leg_cascodes_0.cb0 vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X78 a_10460_2438# a_10180_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X79 a_2060_2438# a_2900_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X80 vdd vpg_bg pmos_bg_cascodes_0.cb vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X81 a_25620_2320# a_25340_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X82 a_14100_2438# a_15500_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X83 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X84 pmos_bg_cascodes_0.ca vpc_bg bg_npair_slot_0.g vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X85 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X86 a_13540_2438# a_14940_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X87 l2s_su_bg_0.ks bg5_b vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X88 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X89 vss vss bg_npair_slot_0.ea pnp_05p00x05p00
**devattr s=1000000,4000
X90 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X91 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X92 a_24500_2320# a_24220_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X93 pmos_bg_cascodes_0.ca vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X94 a_9340_2438# a_9060_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X95 vdd vdd vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X96 l2s_su_bg_0.ks bg_npair_slot_0.g vss vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=1u
X97 vss a_30940_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X98 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X99 a_20260_2438# a_21100_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X100 a_12980_2438# a_13820_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X101 pmos_bg_leg_cascodes_0.cb2 vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X102 a_8780_2438# a_8500_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X103 d2 vpcl pmos_bg_leg_cascodes_0.cb2 vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X104 a_3180_2438# a_2900_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X105 pmos_bg_leg_cascodes_0.cb0 vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X106 a_30660_2320# a_30380_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X107 a_19700_2438# a_20540_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X108 pmos_bg_cascodes_0.cbv vpc_bg ivcm vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X109 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X110 a_8220_2438# a_7940_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X111 pmos_bg_leg_cascodes_0.cb1 vpcl d1 vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X112 pmos_bg_cascodes_0.ca vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X113 bg_npair_slot_0.eb bg_npair_slot_0.g vpc_bg vss nfet_06v0 ad=2.4p pd=10.96u as=1.5p ps=5.6u w=5u l=10u
X114 a_30100_2320# a_29820_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X115 a_9900_2438# a_12700_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X116 a_7660_2438# a_7380_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X117 a_2060_2438# a_1780_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X118 vss vss vss vss nfet_06v0 ad=2.4p pd=10.96u as=15.12p ps=69.72u w=5u l=10u
X119 vdd vdd vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X120 vss vss vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=10u
X121 a_7100_2438# a_6820_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X122 vpc_bg bg_npair_slot_0.g bg_npair_slot_0.eb vss nfet_06v0 ad=1.5p pd=5.6u as=2.4p ps=10.96u w=5u l=10u
X123 a_6540_2438# a_6260_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X124 a_28980_2320# a_29260_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X125 a_11300_2438# a_18860_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X126 vdd vpg_bg pmos_bg_leg_cascodes_0.cb2 vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X127 a_5980_2438# a_5700_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X128 a_18580_2438# a_18300_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X129 a_5420_2438# a_5140_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X130 a_27860_2320# a_28140_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X131 a_18020_2438# a_17740_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X132 a_4860_2438# a_4580_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X133 a_27300_2320# a_27580_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X134 a_17460_2438# a_17180_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X135 pmos_bg_leg_cascodes_0.cb1 vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X136 a_9900_2438# a_9620_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X137 a_4300_2438# a_4020_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X138 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X139 a_26740_2320# a_27020_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X140 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X141 a_3740_2438# a_3460_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X142 a_26180_2320# a_26460_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X143 a_16340_2438# a_16060_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X144 pmos_bg_leg_cascodes_0.cb0 vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X145 a_15780_2438# a_15500_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X146 a_9340_2438# a_10180_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X147 a_2620_2438# a_2340_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X148 a_25060_2320# a_25340_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X149 a_15220_2438# a_14940_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X150 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X151 bg_npair_slot_0.g bg_npair_slot_0.g bg_npair_slot_0.ea vss nfet_06v0 ad=2.4p pd=10.96u as=2.4p ps=10.96u w=5u l=10u
X152 a_24500_2320# a_24780_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X153 a_14660_2438# a_14380_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X154 vss vss bg_res_0.e2 pnp_05p00x05p00
**devattr s=1000000,4000
X155 vdd vpg_bg pmos_bg_leg_cascodes_0.cb1 vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X156 bg_npair_slot_0.g vpc_bg pmos_bg_cascodes_0.ca vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X157 a_1500_2438# a_1220_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X158 a_29540_2320# a_29820_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X159 a_19700_2438# a_19420_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X160 vdd vpg_bg pmos_bg_cascodes_0.cbv vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X161 ivcm a_24220_612# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X162 vss a_21100_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X163 a_14100_2438# a_13820_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X164 vdd vpg_bg pmos_bg_cascodes_0.ca vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X165 a_7660_2438# a_9060_730# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X166 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
.ends

