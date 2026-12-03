* NGSPICE file created from s2d_slot.ext - technology: gf180mcuD

.subckt s2d_slot outn outp vbp vcm x y iref en_3v3 en_3v3_b vdd vss
X0 a_21234_18494# a_2860_14242# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X1 y a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X2 vbp vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X3 w_17782_24274# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X4 a_3892_7468# outp w_16394_24274# w_16394_24274# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X5 vss a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0.11683n ps=0.49848m w=6u l=6u
X6 vdd a_2860_14242# a_22050_18494# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X7 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=96.28p ps=0.46448m w=1u l=4u
X8 vss a_1372_5576# vss vss nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X9 vdd vdd vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X10 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X11 vss a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X12 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X13 a_1636_12950# vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X14 w_16394_2970# a_17974_10911# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X15 outp vss cap_nmos_06v0 c_width=10u c_length=10u
X16 vss a_1372_5576# vss vss nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X17 vss a_1372_5576# y vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X18 w_16394_24274# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X19 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X20 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X21 vdd vbp w_16394_2970# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X22 a_1372_21256# en_3v3 iref vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X23 vdd vbp vbp vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X24 a_22050_18494# a_2860_14242# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X25 a_2860_14738# vcm w_16394_2970# w_16394_2970# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X26 a_16574_18299# a_17974_10911# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X27 vss a_1372_21256# vbp vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X28 vss a_1372_21256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X29 vss a_1636_12950# vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X30 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X31 vdd vbp a_1636_12950# vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X32 vss a_1372_21256# a_1372_21256# vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X33 w_16394_2970# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X34 vbp vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X35 vdd vbp w_16394_24274# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X36 vdd vbp a_1372_5576# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X37 w_16394_24274# a_16294_10911# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X38 vss a_1372_21256# vbp vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X39 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X40 a_3892_7468# outn w_17782_2970# w_17782_2970# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X41 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X42 a_1636_12950# vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X43 a_2572_24640# a_1372_21256# vss vss nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X44 vdd vbp w_17782_2970# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X45 vss a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X46 w_16394_24274# outp a_3892_7468# w_16394_24274# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X47 w_16394_24274# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X48 vss a_1636_12950# vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X49 vss a_1372_21256# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X50 vss a_1372_5576# a_3892_7468# vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X51 outn a_1636_12950# y vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X52 vss a_1372_5576# vss vss nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X53 outp a_1636_12950# x vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X54 vss a_1372_5576# x vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X55 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X56 a_22802_25022# a_2860_14242# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X57 a_8276_2860# a_2436_1956# en_3v3 vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X58 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X59 a_2860_14738# vcm w_17782_24274# w_17782_24274# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X60 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X61 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X62 a_1372_5576# a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X63 vss a_1372_21256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X64 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X65 vdd vdd vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X66 a_3892_7468# a_1636_12950# vdd vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X67 vdd vbp w_17782_24274# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X68 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X69 vss a_1372_5576# x vss nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X70 a_2860_14738# a_1636_12950# a_2860_14242# vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X71 vss a_1372_21256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X72 vss a_2436_1956# a_1372_21256# vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X73 y a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X74 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X75 a_16574_18299# a_16294_10911# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X76 vss a_1372_21256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X77 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X78 vss a_1372_5576# a_2860_14738# vss nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X79 vdd a_2860_14242# a_22050_18494# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X80 w_16394_2970# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X81 vss a_1372_21256# a_2572_24640# vss nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X82 w_17782_2970# outn a_3892_7468# w_17782_2970# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X83 vss a_1372_21256# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X84 vdd a_2860_14242# a_21234_18494# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X85 vss a_1372_5576# a_2860_14738# vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X86 outp en_3v3 vcm vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X87 a_1372_21256# a_1372_21256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X88 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X89 vdd a_2860_14242# a_22802_25022# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X90 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X91 vss a_1372_21256# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X92 a_22802_25022# a_2860_14242# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X93 a_2572_24640# a_2572_24640# vdd vdd pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=6u
X94 vss a_1636_12950# vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X95 vss a_1372_21256# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X96 vss a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X97 vdd vdd vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X98 a_1372_5576# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X99 a_22050_18494# a_2860_14242# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X100 vdd vbp w_17782_2970# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X101 x a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X102 a_3892_7468# a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X103 vdd vbp vbp vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X104 vss a_2436_1956# a_8276_2860# vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X105 vcm a_2436_1956# outp vss nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X106 outn a_2436_1956# vcm vss nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X107 vss a_1636_12950# vss vss nfet_06v0 ad=2.4p pd=10.96u as=0 ps=0 w=5u l=2u
X108 w_17782_24274# a_16854_10911# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X109 a_3892_7468# a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X110 w_16394_2970# vcm a_2860_14738# w_16394_2970# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X111 a_2436_1956# en_3v3 vss vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X112 vdd vbp a_1636_12950# vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X113 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X114 w_17782_2970# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X115 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X116 x a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X117 vdd vbp w_16394_24274# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X118 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X119 vbp a_1372_21256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X120 outn vss cap_nmos_06v0 c_width=10u c_length=10u
X121 vdd vbp a_1372_5576# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X122 a_1372_21256# a_1372_21256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X123 a_17134_18299# a_16854_10911# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X124 vss a_1372_5576# y vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X125 vbp a_1372_21256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X126 w_17782_24274# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X127 vdd vbp w_16394_2970# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X128 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X129 vss a_1372_5576# y vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X130 a_1372_5576# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X131 outn en_3v3 vcm vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X132 outp a_2572_24640# a_21234_18494# vdd pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X133 vdd vdd vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X134 x a_1372_5576# vss vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X135 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X136 a_17134_18299# a_17414_10911# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X137 a_1636_12950# a_1636_12950# vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X138 a_2860_14738# a_1372_5576# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X139 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X140 w_17782_24274# vcm a_2860_14738# w_17782_24274# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X141 a_21234_18494# a_2860_14242# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X142 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X143 a_2436_1956# vss vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=50u
X144 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X145 outn a_2572_24640# a_22802_25022# vdd pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X146 vdd vbp w_17782_24274# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X147 a_2860_14242# a_2572_24640# a_22050_18494# vdd pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X148 vss a_1372_21256# a_1372_21256# vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X149 vdd a_2860_14242# a_22802_25022# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X150 w_17782_2970# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X151 w_17782_2970# a_17414_10911# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X152 vdd a_2860_14242# a_21234_18494# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
.ends

