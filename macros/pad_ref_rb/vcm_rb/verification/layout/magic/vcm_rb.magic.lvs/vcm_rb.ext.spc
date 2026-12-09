* NGSPICE file created from vcm_rb.ext - technology: gf180mcuD

.subckt vcm_rb vss vcm ivcm en_b vbp vdd
X0 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 a_3400_2820# a_3680_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X2 pmos_rb_tubs_0.BA_d pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X3 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=19.2p ps=92.56u w=2.5u l=4u
X4 a_2840_2820# a_3120_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 a_5640_2820# a_5360_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X6 a_7320_2820# a_7600_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X7 vcm pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X8 vcm vss cap_nmos_06v0_b c_width=12u c_length=12u
X9 a_2280_2820# a_2000_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 a_3960_2820# a_4240_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X11 a_6200_2820# a_5920_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X12 a_6760_2820# a_6480_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X13 vss pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=21.56p ps=0.10048m w=1.5u l=6u
X14 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X15 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 a_5080_2820# a_5360_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X17 a_7880_2820# a_7600_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X18 vcm pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X19 a_7320_2820# a_7040_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X20 vcm en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X21 vdd vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X22 vdd vbp pmos_rb_tubs_0.BA_s vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X23 pmos_rb_tubs_0.BA_s vcm vcm pmos_rb_tubs_0.BA_s pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X24 a_6200_2820# a_6480_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 vss a_8160_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X26 vss pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X27 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X28 a_5080_2820# a_4800_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X29 a_6760_2820# a_7040_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X30 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X31 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X32 pmos_rb_tubs_0.BA_s ivcm pmos_rb_tubs_0.BA_d pmos_rb_tubs_0.BA_s pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X33 a_7880_2820# a_8160_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X34 vdd vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X35 vcm pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X36 vcm pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X37 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X38 pmos_rb_tubs_0.BA_s vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X39 pmos_rb_tubs_0.BA_d pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X40 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X41 a_1720_2820# a_1440_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X42 vdd vbp pmos_rb_tubs_0.BA_s vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X43 a_2840_2820# a_2560_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X44 a_4520_2820# a_4800_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X45 pmos_rb_tubs_0.BA_s vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X46 pmos_rb_tubs_0.BA_d ivcm pmos_rb_tubs_0.BA_s pmos_rb_tubs_0.BA_s pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X47 ivcm a_1440_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X48 a_3960_2820# a_3680_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X49 a_3400_2820# a_3120_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X50 a_5640_2820# a_5920_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X51 a_2280_2820# a_2560_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 pmos_rb_tubs_0.BA_d pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X53 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X54 vcm vcm pmos_rb_tubs_0.BA_s pmos_rb_tubs_0.BA_s pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X55 a_1720_2820# a_2000_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X56 a_4520_2820# a_4240_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X57 pmos_rb_tubs_0.BA_d pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
.ends

