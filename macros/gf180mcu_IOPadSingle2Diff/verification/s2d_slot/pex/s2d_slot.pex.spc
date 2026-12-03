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
C0 w_18694_22674# w_20082_22674# 0.91012f
C1 w_18694_22674# w_20082_1370# 0
C2 w_18694_22674# a_1436_1956# 0.24419f
C3 w_18694_22674# a_3692_7168# 0.84036f
C4 w_18694_22674# a_2660_14238# 0.25338f
C5 w_18694_22674# a_18874_16699# 0.09623f
C6 w_18694_22674# a_19434_16699# 0.00791f
C7 w_18694_22674# vdd 0.81289f
C8 w_18694_22674# vbp 1.96162f
C9 w_18694_22674# outp 1.54777f
C10 w_18694_22674# vcm 0.27121f
C11 w_20082_22674# w_18694_1370# 0
C12 w_20082_22674# w_20082_1370# 0.0024f
C13 w_20082_22674# a_1436_1956# 0.00833f
C14 w_20082_22674# a_3692_7168# 0.0065f
C15 w_20082_22674# a_2660_14238# 0.93835f
C16 w_20082_22674# a_18874_16699# 0.15756f
C17 w_20082_22674# a_19434_16699# 0.11588f
C18 w_20082_22674# vdd 1.29381f
C19 w_20082_22674# vbp 2.00239f
C20 w_20082_22674# outp 0.00162f
C21 w_20082_22674# vcm 1.86274f
C22 w_18694_1370# w_20082_1370# 1.57729f
C23 w_18694_1370# a_1436_1956# 0.14404f
C24 w_18694_1370# a_3692_7168# 0.27234f
C25 w_18694_1370# a_2660_14238# 1.10021f
C26 w_18694_1370# a_18874_16699# 0.17034f
C27 w_18694_1370# a_19434_16699# 0.07511f
C28 w_18694_1370# a_19714_9311# 0.00427f
C29 w_18694_1370# a_20274_9311# 0.04384f
C30 w_18694_1370# vdd 0.96919f
C31 w_18694_1370# vbp 2.35934f
C32 w_18694_1370# vcm 1.48322f
C33 w_18694_1370# outn 0.22359f
C34 w_20082_1370# a_1436_1956# 0
C35 w_20082_1370# a_3692_7168# 0.91008f
C36 w_20082_1370# a_2660_14238# 0.04448f
C37 w_20082_1370# a_18594_9311# 0.00176f
C38 w_20082_1370# a_18874_16699# 0.05273f
C39 w_20082_1370# a_19154_9311# 0.00599f
C40 w_20082_1370# a_19434_16699# 0.19781f
C41 w_20082_1370# a_19714_9311# 0.04392f
C42 w_20082_1370# a_20274_9311# 0.00443f
C43 w_20082_1370# vdd 1.19328f
C44 w_20082_1370# vbp 1.9908f
C45 w_20082_1370# vcm 0.00162f
C46 w_20082_1370# outn 1.48183f
C47 a_1436_1956# a_1172_2000# 1.01622f
C48 a_1436_1956# a_7122_16950# 0.02168f
C49 a_1436_1956# a_3692_7168# 0.61507f
C50 a_1436_1956# a_2660_14238# 0.40913f
C51 a_1436_1956# a_1436_12450# 3.54413f
C52 a_1436_1956# a_1172_5276# 0.00193f
C53 a_1436_1956# a_18594_9311# 0.00408f
C54 a_1436_1956# a_18874_16699# 0.00674f
C55 a_1436_1956# a_19154_9311# 0.0014f
C56 a_1436_1956# a_19434_16699# 0.00322f
C57 a_1436_1956# a_19714_9311# 0
C58 a_1436_1956# a_7076_2860# 0.41908f
C59 a_1436_1956# vdd 3.02402f
C60 a_1436_1956# vbp 3.62985f
C61 a_1436_1956# outp 2.26727f
C62 a_1436_1956# vcm 3.15638f
C63 a_1436_1956# outn 0.8293f
C64 a_1436_1956# en_3v3 5.9399f
C65 a_1436_1956# iref 0.05203f
C66 a_1436_1956# en_3v3_b 0
C67 a_2402_20762# a_3202_22522# 1.72823f
C68 a_2402_20762# a_5010_20902# 6.81979f
C69 a_2402_20762# a_3202_20902# 5.27809f
C70 a_2402_20762# a_7122_16950# 0.74727f
C71 a_2402_20762# a_3692_7168# 0.31697f
C72 a_2402_20762# a_2660_14238# 0.66639f
C73 a_2402_20762# a_1436_12450# 0.9436f
C74 a_2402_20762# vdd 26.5077f
C75 a_2402_20762# vbp 0.12099f
C76 a_2402_20762# outp 0.87281f
C77 a_2402_20762# vcm 0
C78 a_2402_20762# outn 1.07979f
C79 a_3202_22522# a_5010_20902# 0.23334f
C80 a_3202_22522# a_3202_20902# 9.89525f
C81 a_3202_22522# a_1172_2000# 0
C82 a_3202_22522# a_7122_16950# 0.65221f
C83 a_3202_22522# a_3692_7168# 0.00739f
C84 a_3202_22522# vdd 8.57281f
C85 a_3202_22522# outp 0.59765f
C86 a_3202_22522# outn 0.57558f
C87 a_5010_20902# a_3202_20902# 10.1839f
C88 a_5010_20902# a_7122_16950# 1.53785f
C89 a_5010_20902# a_3692_7168# 0
C90 a_5010_20902# vdd 4.79981f
C91 a_5010_20902# vbp 0.00174f
C92 a_5010_20902# outp 0.68216f
C93 a_5010_20902# outn 1.67843f
C94 a_3202_20902# a_1172_2000# 0
C95 a_3202_20902# a_7122_16950# 0.49911f
C96 a_3202_20902# a_3692_7168# 0
C97 a_3202_20902# vdd 4.6348f
C98 a_3202_20902# outp 1.19401f
C99 a_3202_20902# outn 0.66907f
C100 a_1172_2000# a_7122_16950# 2.31413f
C101 a_1172_2000# a_3692_7168# 2.59759f
C102 a_1172_2000# a_2660_14238# 0.30062f
C103 a_1172_2000# a_1436_12450# 3.06459f
C104 a_1172_2000# a_1172_5276# 0.00319f
C105 a_1172_2000# vdd 4.17854f
C106 a_1172_2000# vbp 2.61726f
C107 a_1172_2000# outp 2.60114f
C108 a_1172_2000# vcm 1.39704f
C109 a_1172_2000# outn 0.7955f
C110 a_1172_2000# en_3v3 0.10472f
C111 a_1172_2000# x 0
C112 a_1172_2000# y 0
C113 a_1172_2000# iref 3.07937f
C114 a_7122_16950# a_3692_7168# 2.03359f
C115 a_7122_16950# a_1436_12450# 0.00117f
C116 a_7122_16950# vdd 4.83385f
C117 a_7122_16950# vbp 0.25035f
C118 a_7122_16950# outp 1.30397f
C119 a_7122_16950# vcm 0.08695f
C120 a_7122_16950# outn 2.02683f
C121 a_7122_16950# en_3v3 0.01107f
C122 a_3692_7168# a_2660_14238# 25.373f
C123 a_3692_7168# a_1436_12450# 5.44092f
C124 a_3692_7168# a_1172_5276# 1.18977f
C125 a_3692_7168# vdd 2.14101f
C126 a_3692_7168# vbp 0.53351f
C127 a_3692_7168# outp 7.94671f
C128 a_3692_7168# vcm 2.31789f
C129 a_3692_7168# outn 1.12499f
C130 a_3692_7168# en_3v3 1.23128f
C131 a_3692_7168# x 5.76338f
C132 a_3692_7168# y 1.51788f
C133 a_2660_14238# a_1436_12450# 3.39439f
C134 a_2660_14238# a_1172_5276# 9.78911f
C135 a_2660_14238# vdd 1.66961f
C136 a_2660_14238# vbp 1.14874f
C137 a_2660_14238# outp 0.15792f
C138 a_2660_14238# vcm 10.668f
C139 a_2660_14238# outn 3.35212f
C140 a_2660_14238# en_3v3 2.81632f
C141 a_2660_14238# x 0.3568f
C142 a_2660_14238# y 7.18622f
C143 a_1436_12450# a_1172_5276# 0.0348f
C144 a_1436_12450# a_7076_2860# 0
C145 a_1436_12450# vdd 6.57479f
C146 a_1436_12450# vbp 2.23909f
C147 a_1436_12450# outp 1.16714f
C148 a_1436_12450# vcm 0.82123f
C149 a_1436_12450# outn 4.05022f
C150 a_1436_12450# en_3v3 3.0206f
C151 a_1436_12450# x 0.37396f
C152 a_1436_12450# y 0.30268f
C153 a_1436_12450# iref 1.49353f
C154 a_1436_12450# en_3v3_b 0.01431f
C155 a_1172_5276# vdd 0.43801f
C156 a_1172_5276# vbp 1.57751f
C157 a_1172_5276# outp 0.0753f
C158 a_1172_5276# vcm 0.00113f
C159 a_1172_5276# outn 2.54699f
C160 a_1172_5276# en_3v3 1.15734f
C161 a_1172_5276# x 5.06947f
C162 a_1172_5276# y 8.98791f
C163 a_18594_9311# a_19154_9311# 0.04901f
C164 a_18594_9311# vdd 0.0027f
C165 a_18874_16699# a_19434_16699# 0.4471f
C166 a_18874_16699# vdd 0.00565f
C167 a_18874_16699# vbp 0.00823f
C168 a_19154_9311# a_19714_9311# 0.04901f
C169 a_19154_9311# vdd 0.00239f
C170 a_19154_9311# vbp 0.00133f
C171 a_19434_16699# vdd 0.00383f
C172 a_19434_16699# vbp 0.00576f
C173 a_19714_9311# a_20274_9311# 0.04901f
C174 a_19714_9311# vdd 0.00239f
C175 a_19714_9311# vbp 0.00133f
C176 a_20274_9311# vdd 0.0027f
C177 a_20274_9311# vbp 0.00125f
C178 a_7076_2860# outp 0
C179 a_7076_2860# vcm 0.05658f
C180 a_7076_2860# outn 0
C181 a_7076_2860# en_3v3 2.77813f
C182 vdd vbp 98.5198f
C183 vdd outp 1.35017f
C184 vdd vcm 1.89087f
C185 vdd outn 3.31815f
C186 vdd en_3v3 1.9958f
C187 vbp outp 1.12895f
C188 vbp vcm 4.64336f
C189 vbp outn 0.22301f
C190 vbp en_3v3 1.5512f
C191 vbp x 0
C192 vbp y 0
C193 outp vcm 10.98f
C194 outp outn 9.49578f
C195 outp en_3v3 0.74095f
C196 outp x 0.53971f
C197 outp y 0.42393f
C198 outp iref 0.1341f
C199 vcm outn 7.63916f
C200 vcm en_3v3 3.79742f
C201 vcm x 0.14782f
C202 vcm y 0.06534f
C203 vcm iref 0.10971f
C204 outn en_3v3 5.05504f
C205 outn x 2.59324f
C206 outn y 0.2776f
C207 outn iref 1.88626f
C208 en_3v3 iref 0.07707f
C209 x y 16.3829f
C210 en_3v3_b vss 0.1048f
C211 iref vss 2.48978f
C212 y vss 12.3587f
C213 x vss 18.2494f
C214 en_3v3 vss 11.0452f
C215 outn vss 21.9539f
C216 vcm vss 11.7657f
C217 outp vss 19.1228f
C218 vbp vss 17.2244f
C219 vdd vss 0.37311p
C220 a_7076_2860# vss 3.63791f
C221 a_20274_9311# vss 0.57362f
C222 a_19714_9311# vss 0.52219f
C223 a_19434_16699# vss 0.78888f
C224 a_19154_9311# vss 0.52219f
C225 a_18874_16699# vss 1.10123f
C226 a_18594_9311# vss 0.57362f
C227 a_1172_5276# vss 65.3863f
C228 a_1436_12450# vss 26.2759f
C229 a_2660_14238# vss 17.7484f
C230 a_3692_7168# vss 20.0642f
C231 a_7122_16950# vss 8.32022f
C232 a_1172_2000# vss 47.8793f
C233 a_3202_20902# vss 4.65316f
C234 a_5010_20902# vss 0.94889f
C235 a_3202_22522# vss 1.72594f
C236 a_2402_20762# vss 3.0371f
C237 a_1436_1956# vss 30.3154f
C238 w_20082_1370# vss 11.4957f
C239 w_18694_1370# vss 10.7436f
C240 w_20082_22674# vss 9.85155f
C241 w_18694_22674# vss 9.72813f
.ends

