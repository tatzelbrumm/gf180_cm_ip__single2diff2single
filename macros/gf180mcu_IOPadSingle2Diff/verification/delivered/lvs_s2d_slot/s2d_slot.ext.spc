* NGSPICE file created from s2d_slot.ext - technology: gf180mcuD

.subckt s2d_slot outn outp vbp vcm x y iref en_3v3 en_3v3_b vdd vss
X0 x a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X1 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=96.28p ps=0.46448m w=1u l=4u
X2 vbp vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X3 a_3202_20902# a_2402_20762# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X4 vss a_1172_2000# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.11683n ps=0.49848m w=1.5u l=6u
X5 vss a_1436_12450# vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X6 outn a_1436_12450# y vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X7 outp a_1436_12450# x vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X8 vss a_1172_2000# a_1172_2000# vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X9 a_3692_7168# a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X10 vss a_1172_2000# vbp vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X11 a_5010_20902# a_2402_20762# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X12 vdd vdd vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X13 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X14 a_1436_12450# vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X15 a_3692_7168# outn w_20082_1370# w_20082_1370# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X16 a_3692_7168# a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X17 w_18694_22674# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X18 vss a_1172_2000# vbp vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X19 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X20 vss a_1436_12450# vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X21 a_3692_7168# a_1436_12450# vdd vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X22 a_2660_14238# vcm w_18694_1370# w_18694_1370# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X23 vdd vbp w_18694_1370# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X24 vdd vbp a_1172_5276# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X25 a_2660_14238# a_1436_12450# a_2402_20762# vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X26 vss a_1172_5276# vss vss nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X27 a_7122_16950# a_1172_2000# vss vss nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X28 x a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X29 vss a_1172_2000# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X30 w_18694_1370# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X31 vss a_1172_5276# vss vss nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X32 vss a_1172_5276# y vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X33 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X34 vss a_1172_5276# y vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X35 vss a_1436_1956# a_7076_2860# vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X36 outp a_7122_16950# a_3202_20902# vdd pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X37 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X38 a_3202_22522# a_2402_20762# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X39 vss a_1172_2000# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X40 a_1436_1956# en_3v3 vss vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X41 vdd vbp w_20082_1370# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X42 vss a_1436_12450# vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X43 vss a_1172_2000# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X44 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X45 a_2660_14238# a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X46 vss a_1172_2000# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X47 a_2660_14238# vcm w_20082_22674# w_20082_22674# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X48 a_1436_1956# vss vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=50u
X49 w_20082_1370# outn a_3692_7168# w_20082_1370# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X50 outn a_7122_16950# a_3202_22522# vdd pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X51 vss a_1436_12450# vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X52 vss a_1172_2000# a_7122_16950# vss nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X53 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X54 a_1172_2000# a_1172_2000# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X55 vss a_1172_2000# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X56 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X57 vss a_1172_5276# vss vss nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X58 vdd vbp vbp vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X59 vdd a_2402_20762# a_5010_20902# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X60 vss a_1172_2000# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X61 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X62 vdd vbp w_20082_22674# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X63 vdd vdd vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X64 vss a_1172_2000# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X65 y a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X66 vss a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X67 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X68 vdd vbp a_1436_12450# vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X69 a_7122_16950# a_7122_16950# vdd vdd pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=6u
X70 vdd a_2402_20762# a_3202_22522# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X71 outn vss cap_nmos_06v0 c_width=10u c_length=10u
X72 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X73 a_2402_20762# a_7122_16950# a_5010_20902# vdd pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X74 w_18694_1370# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X75 vss a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X76 a_1172_5276# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X77 outp en_3v3 vcm vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X78 vdd vbp w_20082_22674# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X79 a_5010_20902# a_2402_20762# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X80 vss a_1436_1956# a_1172_2000# vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X81 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X82 a_3692_7168# outp w_18694_22674# w_18694_22674# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X83 vdd a_2402_20762# a_3202_20902# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X84 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X85 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X86 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X87 a_3202_22522# a_2402_20762# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X88 w_20082_22674# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X89 vdd vbp w_20082_1370# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X90 a_1172_2000# en_3v3 iref vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X91 a_1172_2000# a_1172_2000# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X92 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X93 vdd vdd vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X94 vbp a_1172_2000# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X95 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X96 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X97 vbp a_1172_2000# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X98 w_20082_1370# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X99 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X100 vdd vbp a_1172_5276# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X101 w_20082_1370# a_19714_9311# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X102 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X103 w_18694_22674# outp a_3692_7168# w_18694_22674# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X104 vdd vbp w_18694_22674# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X105 vss a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X106 vss a_1172_5276# a_3692_7168# vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X107 a_1172_5276# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X108 a_18874_16699# a_18594_9311# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X109 vcm a_1436_1956# outp vss nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X110 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X111 outn a_1436_1956# vcm vss nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X112 vss a_1172_5276# x vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X113 vbp vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X114 a_18874_16699# a_20274_9311# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X115 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X116 outn en_3v3 vcm vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X117 vdd vbp w_18694_1370# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X118 outp vss cap_nmos_06v0 c_width=10u c_length=10u
X119 w_20082_22674# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X120 a_19434_16699# a_19714_9311# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X121 vdd vbp w_18694_22674# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X122 a_1172_5276# a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X123 vss a_1172_2000# a_1172_2000# vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X124 a_19434_16699# a_19154_9311# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X125 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X126 a_1436_12450# vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X127 a_3202_20902# a_2402_20762# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X128 w_20082_22674# vcm a_2660_14238# w_20082_22674# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X129 vss a_1172_5276# x vss nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X130 y a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X131 w_18694_22674# a_18594_9311# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X132 vdd vdd vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X133 w_18694_22674# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X134 vss a_1172_5276# y vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X135 vss a_1172_5276# a_2660_14238# vss nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X136 w_18694_1370# a_20274_9311# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X137 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X138 vdd a_2402_20762# a_3202_20902# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X139 x a_1172_5276# vss vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X140 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X141 vss a_1172_5276# a_2660_14238# vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X142 a_7076_2860# a_1436_1956# en_3v3 vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X143 w_20082_22674# a_19154_9311# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X144 vdd a_2402_20762# a_5010_20902# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X145 w_18694_1370# vcm a_2660_14238# w_18694_1370# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X146 vdd vbp vbp vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X147 w_20082_1370# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X148 a_1436_12450# a_1436_12450# vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X149 vdd a_2402_20762# a_3202_22522# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X150 vss a_1172_5276# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X151 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X152 vdd vbp a_1436_12450# vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
.ends

