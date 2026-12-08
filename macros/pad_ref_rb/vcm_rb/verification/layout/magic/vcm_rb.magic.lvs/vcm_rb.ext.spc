* NGSPICE file created from vcm_rb.ext - technology: gf180mcuD

.subckt vcm_rb vss vcm ivcm en_b vbp vdd
X0 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X1 a_3400_2820# a_3680_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X2 vcm vcm pmos_rb_tubs_0.bt pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X3 a_2840_2820# a_3120_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X4 a_5640_2820# a_5360_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X5 a_7320_2820# a_7600_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X6 a_2280_2820# a_2000_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X7 a_3960_2820# a_4240_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X8 a_6200_2820# a_5920_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X9 a_6760_2820# a_6480_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X10 vss pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=20.6p ps=96.48u w=1u l=6u
X11 vdd vbp pmos_rb_tubs_0.bt vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X12 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X13 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X14 a_5080_2820# a_5360_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X15 a_7880_2820# a_7600_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X16 pmos_rb_tubs_0.bt vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X17 a_7320_2820# a_7040_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X18 pmos_rb_tubs_0.BA_d pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X19 a_6200_2820# a_6480_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X20 pmos_rb_tubs_0.BA_d pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X21 vss a_8160_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X22 pmos_rb_tubs_0.BA_d pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X23 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=19.2p ps=92.56u w=2.5u l=4u
X24 a_5080_2820# a_4800_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X25 vcm pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X26 a_6760_2820# a_7040_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X27 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X28 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X29 a_7880_2820# a_8160_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X30 vcm pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X31 pmos_rb_tubs_0.bt ivcm pmos_rb_tubs_0.BA_d pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X32 vcm pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X33 vss pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=6u
X34 vdd vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X35 pmos_rb_tubs_0.bt vcm vcm pmos_rb_tubs_0.bt pfet_06v0 ad=2.6p pd=10.52u as=2.6p ps=10.52u w=10u l=1u
X36 vdd vbp pmos_rb_tubs_0.bt vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X37 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X38 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X39 a_1720_2820# a_1440_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X40 pmos_rb_tubs_0.BA_d ivcm pmos_rb_tubs_0.bt pmos_rb_tubs_0.bt pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X41 a_2840_2820# a_2560_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X42 vcm pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X43 vcm en_b vss vss nfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X44 vdd vbp vdd vdd pfet_06v0 ad=1.1p pd=5.88u as=0 ps=0 w=2.5u l=4u
X45 a_4520_2820# a_4800_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X46 ivcm a_1440_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X47 a_3960_2820# a_3680_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X48 pmos_rb_tubs_0.BA_d pmos_rb_tubs_0.BA_d vss vss nfet_06v0 ad=0.72p pd=3.96u as=0.72p ps=3.96u w=1.5u l=6u
X49 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X50 a_3400_2820# a_3120_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X51 a_5640_2820# a_5920_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X52 pmos_rb_tubs_0.bt vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X53 vcm vss cap_nmos_06v0_b c_width=12u c_length=12u
X54 a_2280_2820# a_2560_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X55 vdd vbp vdd vdd pfet_06v0 ad=0.65p pd=3.02u as=0 ps=0 w=2.5u l=4u
X56 a_1720_2820# a_2000_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
X57 a_4520_2820# a_4240_1112# vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u
.ends

