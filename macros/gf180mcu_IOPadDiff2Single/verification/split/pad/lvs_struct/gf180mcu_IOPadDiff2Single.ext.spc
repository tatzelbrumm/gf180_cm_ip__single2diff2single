* NGSPICE file created from gf180mcu_IOPadDiff2Single.ext - technology: gf180mcuD

.subckt gf180mcu_IOPadDiff2Single DVDD DVSS PAD VDD VSS en_hvd vfb vabp a vcn2 b vabn
X0 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
D0 pb DVDD diode_pd2nw_06v0 pj=6u area=2p
X1 DVSS DVSS DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.12396n ps=0.44152m w=2u l=1u
X2 DVDD ag PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X3 vabp vabp dabp dabp pfet_06v0 ad=2.86p pd=13.88u as=2.86p ps=13.88u w=6.5u l=1u
X4 a_1100_60572# en_hvd en_hvd DVSS nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=30u
X5 a_1260_42880# vcn2 ag DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.6p ps=2.6u w=2u l=1u
X6 dabp dabp DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X7 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X8 PAD ag DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X9 ag vcn2 a_1260_42880# DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.96p ps=4.96u w=2u l=1u
X10 DVDD ag PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X11 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X12 ag pa cap_nmos_06v0_b c_width=20u c_length=20u
X13 PAD pa DVSS ppolyf_u_1k_6p0 r_width=2u r_length=4u
X14 a en_bdp ag DVDD pfet_06v0 ad=3.84p pd=16.96u as=2.4p ps=8.6u w=8u l=0.7u
X15 DVDD ag PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X16 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X17 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X18 vabn en_bdp DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
X19 vfb PAD DVDD ppolyf_u r_width=2.5u r_length=2.8u
X20 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X21 a_1100_60572# en_hvd DVSS DVSS nfet_06v0 ad=0.24p pd=1.96u as=0.24p ps=1.96u w=0.5u l=30u
D1 vfb DVDD diode_pd2nw_06v0 pj=42u area=20p
X22 DVDD ag PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X23 PAD ag DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X24 a_1260_42880# vcn2 ag DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=1u
X25 en_bdp en_hvd DVSS DVSS nfet_06v0 ad=0.48p pd=2.96u as=0.48p ps=2.96u w=1u l=0.7u
D2 DVSS vfb diode_nd2ps_06v0 pj=42u area=20p
D3 DVSS pb diode_nd2ps_06v0 pj=6u area=2p
D4 pa DVDD diode_pd2nw_06v0 pj=6u area=2p
X26 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X27 PAD ag DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X28 DVSS dabn dabn DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X29 ag en_bdp a DVDD pfet_06v0 ad=2.4p pd=8.6u as=2.4p ps=8.6u w=8u l=0.7u
X30 PAD ag DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X31 dabn dabn DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X32 ag en_bdp a DVDD pfet_06v0 ad=2.4p pd=8.6u as=2.4p ps=8.6u w=8u l=0.7u
X33 ag vcn2 a_1260_42880# DVSS nfet_06v0 ad=0.6p pd=2.6u as=0.6p ps=2.6u w=2u l=1u
X34 ag en_hvd DVDD DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
X35 DVDD dabp dabp DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
X36 DVSS b PAD DVSS nfet_06v0_dss d_sab=0.28u s_sab=3.78u ad=10.36p pd=74.56u as=0.13986n ps=81.56u w=37u l=0.8u
X37 en_bdp en_hvd DVDD DVDD pfet_06v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.7u
X38 b vabp ag ag pfet_06v0 ad=3.52p pd=16.88u as=3.52p ps=16.88u w=8u l=1u
X39 PAD ag DVDD DVDD pfet_06v0_dss d_sab=2.78u s_sab=0.28u ad=0.1668n pd=0.12556m as=16.8p ps=0.12056m w=60u l=0.7u
X40 PAD b DVSS DVSS nfet_06v0_dss d_sab=3.78u s_sab=0.28u ad=0.13986n pd=81.56u as=10.36p ps=74.56u w=37u l=0.8u
X41 DVSS DVSS DVSS DVSS nfet_06v0 ad=1.92p pd=8.96u as=0 ps=0 w=4u l=1u
X42 DVSS DVSS DVSS DVSS nfet_06v0 ad=1.56p pd=7.46u as=0 ps=0 w=3.25u l=1u
X43 DVDD ag PAD DVDD pfet_06v0_dss d_sab=0.28u s_sab=2.78u ad=16.8p pd=0.12056m as=0.1668n ps=0.12556m w=60u l=0.7u
D5 vfb DVDD diode_pd2nw_06v0 pj=42u area=20p
X44 DVSS DVSS DVSS DVSS nfet_06v0 ad=0.96p pd=4.96u as=0 ps=0 w=2u l=1u
D6 DVSS vfb diode_nd2ps_06v0 pj=42u area=20p
X45 DVSS en_bdp b DVSS nfet_06v0 ad=0.96p pd=4.96u as=0.96p ps=4.96u w=2u l=0.7u
X46 pb b cap_nmos_06v0_b c_width=20u c_length=20u
X47 vabp en_hvd DVDD DVDD pfet_06v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.7u
D7 DVSS pa diode_nd2ps_06v0 pj=6u area=2p
X48 a_1260_42880# vabn b DVSS nfet_06v0 ad=1.92p pd=8.96u as=1.92p ps=8.96u w=4u l=1u
X49 vabn vabn dabn DVSS nfet_06v0 ad=1.56p pd=7.46u as=1.56p ps=7.46u w=3.25u l=1u
X50 a en_bdp ag DVDD pfet_06v0 ad=2.4p pd=8.6u as=2.4p ps=8.6u w=8u l=0.7u
X51 PAD pb DVSS ppolyf_u_1k_6p0 r_width=2u r_length=4u
X52 a en_bdp ag DVDD pfet_06v0 ad=2.4p pd=8.6u as=3.84p ps=16.96u w=8u l=0.7u
.ends

