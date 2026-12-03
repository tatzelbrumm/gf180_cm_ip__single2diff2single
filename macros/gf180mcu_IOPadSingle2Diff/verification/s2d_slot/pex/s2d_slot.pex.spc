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
C0 w_16394_24274# w_17782_24274# 0.83118f
C1 w_16394_24274# w_17782_2970# 0
C2 w_16394_24274# a_2572_24640# 0.21275f
C3 w_16394_24274# a_3892_7468# 1.41383f
C4 w_16394_24274# a_2860_14738# 0.04342f
C5 w_16394_24274# a_2860_14242# 0.00126f
C6 w_16394_24274# a_16574_18299# 0.09585f
C7 w_16394_24274# a_17134_18299# 0
C8 w_16394_24274# vdd 0.77872f
C9 w_16394_24274# outp 2.49666f
C10 w_16394_24274# vcm 0.00707f
C11 w_16394_24274# vbp 2.09498f
C12 w_16394_24274# outn 0.17135f
C13 w_17782_24274# w_16394_2970# 0
C14 w_17782_24274# w_17782_2970# 0.0024f
C15 w_17782_24274# a_2572_24640# 0.27287f
C16 w_17782_24274# a_3892_7468# 0.16983f
C17 w_17782_24274# a_2860_14738# 0.79445f
C18 w_17782_24274# a_2860_14242# 0.00126f
C19 w_17782_24274# a_16574_18299# 0.15557f
C20 w_17782_24274# a_17134_18299# 0.11352f
C21 w_17782_24274# vdd 1.20732f
C22 w_17782_24274# outp 0.06666f
C23 w_17782_24274# vcm 1.99048f
C24 w_17782_24274# vbp 2.36646f
C25 w_17782_24274# outn 0.27736f
C26 w_16394_2970# w_17782_2970# 1.5639f
C27 w_16394_2970# a_3892_7468# 0.42283f
C28 w_16394_2970# a_2860_14738# 0.81794f
C29 w_16394_2970# a_1636_12950# 0.09961f
C30 w_16394_2970# a_1372_5576# 0.29197f
C31 w_16394_2970# a_16574_18299# 0.17034f
C32 w_16394_2970# a_17134_18299# 0.07511f
C33 w_16394_2970# a_17414_10911# 0.00427f
C34 w_16394_2970# a_17974_10911# 0.04384f
C35 w_16394_2970# vdd 0.97851f
C36 w_16394_2970# outp 0
C37 w_16394_2970# vcm 1.9919f
C38 w_16394_2970# vbp 2.36591f
C39 w_16394_2970# outn 0.03833f
C40 w_16394_2970# en_3v3 0
C41 w_17782_2970# a_3892_7468# 1.16533f
C42 w_17782_2970# a_2860_14738# 0.00461f
C43 w_17782_2970# a_1636_12950# 0.24237f
C44 w_17782_2970# a_1372_5576# 0.24929f
C45 w_17782_2970# a_16294_10911# 0.00176f
C46 w_17782_2970# a_16574_18299# 0.05273f
C47 w_17782_2970# a_16854_10911# 0.00599f
C48 w_17782_2970# a_17134_18299# 0.19781f
C49 w_17782_2970# a_17414_10911# 0.04392f
C50 w_17782_2970# a_17974_10911# 0.00443f
C51 w_17782_2970# vdd 1.19328f
C52 w_17782_2970# outp 0
C53 w_17782_2970# vcm 0.25743f
C54 w_17782_2970# vbp 1.99089f
C55 w_17782_2970# outn 1.43732f
C56 w_17782_2970# en_3v3 0.00571f
C57 a_2436_1956# a_1372_21256# 2.97008f
C58 a_2436_1956# a_2572_24640# 0.11078f
C59 a_2436_1956# a_3892_7468# 1.49772f
C60 a_2436_1956# a_2860_14738# 3.96571f
C61 a_2436_1956# a_2860_14242# 0
C62 a_2436_1956# a_1636_12950# 2.78786f
C63 a_2436_1956# a_1372_5576# 0.11643f
C64 a_2436_1956# a_8276_2860# 0.40909f
C65 a_2436_1956# vdd 1.07592f
C66 a_2436_1956# outp 0.21277f
C67 a_2436_1956# vcm 3.64239f
C68 a_2436_1956# vbp 0.10224f
C69 a_2436_1956# outn 1.4599f
C70 a_2436_1956# x 0
C71 a_2436_1956# y 0
C72 a_2436_1956# en_3v3 7.78006f
C73 a_2436_1956# iref 0.05272f
C74 a_2436_1956# en_3v3_b 0.0053f
C75 a_1372_21256# a_2572_24640# 1.05829f
C76 a_1372_21256# a_3892_7468# 3.58828f
C77 a_1372_21256# a_2860_14738# 1.63955f
C78 a_1372_21256# a_2860_14242# 2.10745f
C79 a_1372_21256# a_1636_12950# 2.32286f
C80 a_1372_21256# a_1372_5576# 0.08183f
C81 a_1372_21256# vdd 0.14652f
C82 a_1372_21256# outp 2.83591f
C83 a_1372_21256# vcm 0.48958f
C84 a_1372_21256# vbp 4.08523f
C85 a_1372_21256# outn 0.16714f
C86 a_1372_21256# en_3v3 0.06255f
C87 a_1372_21256# iref 2.97811f
C88 a_2572_24640# a_3892_7468# 0.49976f
C89 a_2572_24640# a_2860_14738# 0.15624f
C90 a_2572_24640# a_2860_14242# 1.73792f
C91 a_2572_24640# a_22802_25022# 1.0197f
C92 a_2572_24640# a_22050_18494# 2.24601f
C93 a_2572_24640# a_21234_18494# 1.58825f
C94 a_2572_24640# vdd 6.72198f
C95 a_2572_24640# outp 1.55498f
C96 a_2572_24640# vcm 1.42156f
C97 a_2572_24640# vbp 0.03402f
C98 a_2572_24640# outn 1.81555f
C99 a_2572_24640# en_3v3 0.13916f
C100 a_3892_7468# a_2860_14738# 21.9619f
C101 a_3892_7468# a_2860_14242# 0.03762f
C102 a_3892_7468# a_1636_12950# 0.94168f
C103 a_3892_7468# a_1372_5576# 1.79428f
C104 a_3892_7468# vdd 3.03382f
C105 a_3892_7468# outp 1.49045f
C106 a_3892_7468# vcm 0.82629f
C107 a_3892_7468# vbp 1.05562f
C108 a_3892_7468# outn 1.35508f
C109 a_3892_7468# x 5.73836f
C110 a_3892_7468# y 1.51791f
C111 a_3892_7468# en_3v3 0.02264f
C112 a_2860_14738# a_2860_14242# 0.28776f
C113 a_2860_14738# a_1636_12950# 0.58648f
C114 a_2860_14738# a_1372_5576# 9.35272f
C115 a_2860_14738# vdd 3.40687f
C116 a_2860_14738# outp 0.20814f
C117 a_2860_14738# vcm 3.01772f
C118 a_2860_14738# vbp 0.08732f
C119 a_2860_14738# outn 0.22415f
C120 a_2860_14738# x 0.28624f
C121 a_2860_14738# y 7.21147f
C122 a_2860_14738# en_3v3 0.00113f
C123 a_2860_14242# a_22802_25022# 1.62803f
C124 a_2860_14242# a_22050_18494# 6.66036f
C125 a_2860_14242# a_21234_18494# 1.4559f
C126 a_2860_14242# a_1636_12950# 0.68765f
C127 a_2860_14242# vdd 36.0436f
C128 a_2860_14242# outp 0.51527f
C129 a_2860_14242# vcm 0.07353f
C130 a_2860_14242# vbp 0.15985f
C131 a_2860_14242# outn 0.55194f
C132 a_22802_25022# a_22050_18494# 0.45323f
C133 a_22802_25022# a_21234_18494# 11.4885f
C134 a_22802_25022# vdd 9.05004f
C135 a_22802_25022# outp 0.0435f
C136 a_22802_25022# vcm 0.69004f
C137 a_22802_25022# outn 0.19098f
C138 a_22802_25022# en_3v3 0.28884f
C139 a_22050_18494# a_21234_18494# 12.5466f
C140 a_22050_18494# vdd 3.11342f
C141 a_22050_18494# outp 1.10464f
C142 a_22050_18494# outn 0.23151f
C143 a_22050_18494# en_3v3 0.02712f
C144 a_21234_18494# vdd 4.8418f
C145 a_21234_18494# outp 2.0755f
C146 a_21234_18494# vcm 0.27934f
C147 a_21234_18494# outn 0.12648f
C148 a_21234_18494# en_3v3 0.07234f
C149 a_1636_12950# a_1372_5576# 1.43538f
C150 a_1636_12950# a_16294_10911# 0.00645f
C151 a_1636_12950# a_16854_10911# 0.00645f
C152 a_1636_12950# a_17414_10911# 0.00179f
C153 a_1636_12950# a_17974_10911# 0.00218f
C154 a_1636_12950# a_8276_2860# 0
C155 a_1636_12950# vdd 6.79723f
C156 a_1636_12950# outp 2.5322f
C157 a_1636_12950# vcm 2.30117f
C158 a_1636_12950# vbp 1.78157f
C159 a_1636_12950# outn 6.05544f
C160 a_1636_12950# x 0.9387f
C161 a_1636_12950# y 1.27595f
C162 a_1636_12950# en_3v3 2.12086f
C163 a_1636_12950# iref 2.04796f
C164 a_1372_5576# vdd 2.2212f
C165 a_1372_5576# outp 0.28249f
C166 a_1372_5576# vcm 4.83375f
C167 a_1372_5576# vbp 1.60942f
C168 a_1372_5576# outn 0.03622f
C169 a_1372_5576# x 4.74813f
C170 a_1372_5576# y 8.95051f
C171 a_16294_10911# a_16854_10911# 0.04901f
C172 a_16294_10911# vdd 0.0027f
C173 a_16294_10911# vbp 0.00211f
C174 a_16574_18299# a_17134_18299# 0.4471f
C175 a_16574_18299# vdd 0
C176 a_16574_18299# outp 0
C177 a_16574_18299# vbp 0.01775f
C178 a_16574_18299# outn 0.06788f
C179 a_16854_10911# a_17414_10911# 0.04901f
C180 a_16854_10911# vdd 0.00239f
C181 a_16854_10911# vbp 0.00192f
C182 a_17134_18299# vdd 0
C183 a_17134_18299# outp 0
C184 a_17134_18299# vbp 0.00513f
C185 a_17134_18299# outn 0.08637f
C186 a_17414_10911# a_17974_10911# 0.04901f
C187 a_17414_10911# vdd 0.00239f
C188 a_17414_10911# vbp 0.00133f
C189 a_17974_10911# vdd 0.0027f
C190 a_17974_10911# vbp 0.00125f
C191 a_8276_2860# vcm 0.0415f
C192 a_8276_2860# outn 0.02904f
C193 a_8276_2860# en_3v3 2.78274f
C194 vdd outp 3.20392f
C195 vdd vcm 4.7431f
C196 vdd vbp 98.37051f
C197 vdd outn 2.9911f
C198 vdd en_3v3 2.13808f
C199 outp vcm 5.53854f
C200 outp vbp 5.85768f
C201 outp outn 21.1807f
C202 outp x 0.39209f
C203 outp y 1.52245f
C204 outp en_3v3 1.40932f
C205 outp iref 1.19037f
C206 vcm vbp 0.61733f
C207 vcm outn 5.76803f
C208 vcm x 2.38503f
C209 vcm y 0.13018f
C210 vcm en_3v3 2.34505f
C211 vcm iref 0.10758f
C212 vbp outn 6.3122f
C213 vbp en_3v3 0.52437f
C214 outn x 4.00701f
C215 outn y 0.71219f
C216 outn en_3v3 7.01987f
C217 outn iref 1.32063f
C218 x y 13.0848f
C219 en_3v3 iref 0.07162f
C220 en_3v3_b vss 0.10842f
C221 iref vss 1.72105f
C222 en_3v3 vss 12.2167f
C223 y vss 12.4242f
C224 x vss 14.9382f
C225 outn vss 21.9321f
C226 vbp vss 20.424f
C227 vcm vss 15.4618f
C228 outp vss 16.0313f
C229 vdd vss 0.37151p
C230 a_8276_2860# vss 3.64225f
C231 a_17974_10911# vss 0.57362f
C232 a_17414_10911# vss 0.52219f
C233 a_17134_18299# vss 0.73316f
C234 a_16854_10911# vss 0.52219f
C235 a_16574_18299# vss 1.02798f
C236 a_16294_10911# vss 0.57362f
C237 a_1372_5576# vss 66.1657f
C238 a_1636_12950# vss 33.6126f
C239 a_21234_18494# vss 1.47992f
C240 a_22050_18494# vss 2.14546f
C241 a_22802_25022# vss 2.96576f
C242 a_2860_14242# vss 9.38638f
C243 a_2860_14738# vss 20.1873f
C244 a_3892_7468# vss 26.3551f
C245 a_2572_24640# vss 9.079f
C246 a_1372_21256# vss 53.4836f
C247 a_2436_1956# vss 28.3261f
C248 w_17782_2970# vss 11.3602f
C249 w_16394_2970# vss 10.8016f
C250 w_17782_24274# vss 9.67495f
C251 w_16394_24274# vss 9.55233f
.ends

