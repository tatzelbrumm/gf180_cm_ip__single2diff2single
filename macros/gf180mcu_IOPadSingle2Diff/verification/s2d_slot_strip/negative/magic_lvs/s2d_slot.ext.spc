* NGSPICE file created from s2d_slot.ext - technology: gf180mcuD

.subckt s2d_slot outn outp vref vbp vcm x y iref en_3v3 en_3v3_b vss vdd
X0 a_27606_8934# a_21066_5482# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X1 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=96.28p ps=0.46448m w=1u l=4u
X2 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X3 outn vss cap_nmos_06v0 c_width=10u c_length=10u
X4 vss a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0.10147n ps=0.43448m w=6u l=6u
X5 a_1274_10706# a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X6 vdd vbp a_1172_1976# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X7 x a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X8 vdd vbp vbp vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X9 w_970_10234# outp a_1274_10706# w_970_10234# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X10 a_1172_1976# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X11 a_1274_10706# a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X12 outn en_3v3 vcm vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X13 w_970_10234# a_16717_10134# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X14 vss a_1172_1976# vss vss nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X15 vss a_1172_1976# vss vss nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X16 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X17 x a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X18 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X19 w_22274_11622# a_16717_11254# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X20 vbp a_13478_1256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X21 vss a_1172_1976# y vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X22 a_20642_4190# a_20642_4190# vss vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=15u
X23 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X24 a_13478_1256# en_3v3 iref vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X25 a_13478_1256# a_13478_1256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X26 a_26790_8934# a_21066_5482# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X27 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X28 vdd vbp a_20642_4190# vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X29 vss a_13478_1256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X30 vss a_1172_1976# y vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X31 a_25974_8934# a_21066_5482# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X32 vbp a_13478_1256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X33 a_1274_10706# outn w_22274_11622# w_22274_11622# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X34 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X35 outn a_20642_4190# y vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X36 a_1274_12094# a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X37 outp a_20642_4190# x vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X38 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X39 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X40 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X41 vss a_20642_4190# vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X42 a_1274_10706# outp w_970_10234# w_970_10234# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X43 vdd a_21066_5482# a_26790_8934# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X44 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X45 a_1274_10706# a_20642_4190# vdd vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X46 a_20152_3064# a_20248_2004# en_3v3 vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X47 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X48 a_14678_4640# a_13478_1256# vss vss nfet_06v0 ad=0.36p pd=1.8u as=0.576p ps=3.36u w=1.2u l=6u
X49 vdd a_21066_5482# a_26790_8934# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X50 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X51 a_1274_12094# a_20642_4190# a_21066_5482# vss nfet_06v0 ad=4.8p pd=20.96u as=4.8p ps=20.96u w=10u l=2u
X52 w_22274_10234# vcm a_1274_12094# w_22274_10234# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X53 vss a_20642_4190# vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X54 vss a_13478_1256# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X55 y a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X56 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X57 vss a_1172_1976# vss vss nfet_06v0 ad=1.8p pd=6.6u as=0 ps=0 w=6u l=6u
X58 w_970_11622# vcm a_1274_12094# w_970_11622# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X59 a_9329_10974# a_16717_10694# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X60 vbp vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X61 vdd vdd vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X62 vss a_13478_1256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X63 vss a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X64 vss a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X65 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X66 outp vss cap_nmos_06v0 c_width=10u c_length=10u
X67 vdd vbp a_1172_1976# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X68 vss a_13478_1256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X69 a_27606_8934# a_21066_5482# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X70 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X71 a_20248_2004# vss vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=50u
X72 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X73 vss a_13478_1256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0 ps=0 w=1.5u l=6u
X74 a_26790_8934# a_21066_5482# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X75 a_9329_10414# a_16717_11814# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X76 outp a_14678_4640# a_25974_8934# vdd pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X77 vss a_20642_4190# vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X78 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X79 w_22274_10234# a_16717_11814# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X80 outn a_14678_4640# a_27606_8934# vdd pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X81 vss a_20642_4190# vss vss nfet_06v0 ad=0.48p pd=2.96u as=0 ps=0 w=1u l=2u
X82 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X83 a_20642_4190# vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=4u
X84 vdd vbp vbp vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X85 vss a_13478_1256# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X86 a_20248_2004# en_3v3 vss vss nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=1u
X87 vss a_13478_1256# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X88 vss a_20248_2004# a_20152_3064# vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=25u
X89 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X90 vss a_13478_1256# a_13478_1256# vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X91 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X92 a_1274_12094# vcm w_22274_10234# w_22274_10234# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X93 vss a_13478_1256# vss vss nfet_06v0 ad=0.72p pd=3.96u as=0 ps=0 w=1.5u l=6u
X94 vdd vbp w_970_10234# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X95 w_22274_10234# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X96 vbp vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X97 vdd vbp w_22274_10234# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X98 outp en_3v3 vcm vdd pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=1u
X99 a_25974_8934# a_21066_5482# vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X100 vdd vbp w_22274_10234# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X101 vss a_1172_1976# x vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X102 w_970_11622# a_16717_10694# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X103 a_21066_5482# a_14678_4640# a_26790_8934# vdd pfet_06v0 ad=4.4p pd=20.88u as=4.4p ps=20.88u w=10u l=2u
X104 vss a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=0 ps=0 w=6u l=6u
X105 vdd vbp w_970_11622# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X106 w_22274_11622# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X107 vss a_1172_1976# a_1274_10706# vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X108 vdd vdd vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
X109 vdd vbp vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X110 w_22274_11622# outn a_1274_10706# w_22274_11622# pfet_06v0 ad=4.4p pd=20.88u as=2.6p ps=10.52u w=10u l=1u
X111 vdd vbp w_22274_11622# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X112 vss a_20248_2004# a_13478_1256# vss nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=1u
X113 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X114 vdd vbp w_22274_11622# vdd pfet_06v0 ad=2.2p pd=10.88u as=1.3p ps=5.52u w=5u l=4u
X115 a_14678_4640# a_14678_4640# vdd vdd pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=6u
X116 vdd vbp a_20642_4190# vdd pfet_06v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=4u
X117 w_970_10234# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X118 a_9329_10414# a_16717_10134# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X119 vss a_1172_1976# x vss nfet_06v0 ad=1.8p pd=6.6u as=1.8p ps=6.6u w=6u l=6u
X120 w_22274_10234# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X121 a_1172_1976# a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X122 vdd a_21066_5482# a_25974_8934# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X123 vdd vbp w_970_10234# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X124 a_1172_1976# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X125 a_9329_10974# a_16717_11254# vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X126 w_970_10234# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X127 vss a_13478_1256# vbp vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X128 vss a_1172_1976# a_1274_12094# vss nfet_06v0 ad=2.88p pd=12.96u as=2.88p ps=12.96u w=6u l=6u
X129 vdd a_21066_5482# a_27606_8934# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X130 w_970_11622# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X131 a_20642_4190# vbp vdd vdd pfet_06v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=4u
X132 y a_1172_1976# vss vss nfet_06v0 ad=2.88p pd=12.96u as=1.8p ps=6.6u w=6u l=6u
X133 vdd a_21066_5482# a_25974_8934# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X134 w_22274_11622# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X135 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X136 vss a_13478_1256# a_13478_1256# vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X137 vdd a_21066_5482# a_27606_8934# vdd pfet_06v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=4u
X138 x a_1172_1976# vss vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X139 vdd vbp w_970_11622# vdd pfet_06v0 ad=1.3p pd=5.52u as=1.3p ps=5.52u w=5u l=4u
X140 vss a_1172_1976# y vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X141 w_970_11622# vbp vdd vdd pfet_06v0 ad=1.3p pd=5.52u as=2.2p ps=10.88u w=5u l=4u
X142 vss a_13478_1256# vbp vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X143 a_1274_12094# vcm w_970_11622# w_970_11622# pfet_06v0 ad=2.6p pd=10.52u as=4.4p ps=20.88u w=10u l=1u
X144 vdd vbp vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X145 vss a_13478_1256# a_14678_4640# vss nfet_06v0 ad=0.576p pd=3.36u as=0.36p ps=1.8u w=1.2u l=6u
X146 vss a_1172_1976# a_1274_12094# vss nfet_06v0 ad=1.8p pd=6.6u as=2.88p ps=12.96u w=6u l=6u
X147 vdd vdd vdd vdd pfet_06v0 ad=2.64p pd=12.88u as=0 ps=0 w=6u l=4u
X148 vcm a_20248_2004# outp vss nfet_06v0 ad=0.3p pd=1.6u as=0.48p ps=2.96u w=1u l=1u
X149 outn a_20248_2004# vcm vss nfet_06v0 ad=0.48p pd=2.96u as=0.3p ps=1.6u w=1u l=1u
X150 vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
X151 a_13478_1256# a_13478_1256# vss vss nfet_06v0 ad=0.45p pd=2.1u as=0.45p ps=2.1u w=1.5u l=6u
X152 vdd vdd vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=0 ps=0 w=6u l=4u
.ends

