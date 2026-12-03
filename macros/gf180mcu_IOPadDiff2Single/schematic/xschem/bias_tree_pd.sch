v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {bias_tree_pd: bias lines from iref, with power down} 0 -1280 0 0 0.45 0.45 {}
T {iref (5 uA, sourced into the pin) -> TGN (gate en_hv) -> NI diode on ni; NBP / NBPC / NABP mirror ni down; BP / BPC diodes, PBN / PBNC / PABN mirror vbp.} 0 -1235 0 0 0.25 0.25 {}
T {Disabled: TDN pulls ni to vss, XTDI takes a still-running iref leg to vss. vcn2: 2 uA from PCN2 into three stacked NMOS diodes (gate line of NCA / NCL).} 0 -1210 0 0 0.25 0.25 {}
T {All devices 6 V (nfet_06v0 / pfet_06v0); every PMOS on vbp at L 4 um like the unit tails.} 0 -1185 0 0 0.25 0.25 {}
T {Netlist reference: ../../netlist/source/bias_tree_pd.spice (.subckt bias_tree_pd); placement after the IHP sheet of the same cell.} 0 -1160 0 0 0.25 0.25 {}
C {devices/iopin.sym} 100 -1060 0 1 {name=p1 lab=vdd}
C {devices/iopin.sym} 100 -160 0 1 {name=p2 lab=vss}
C {devices/iopin.sym} 100 -620 0 1 {name=p3 lab=iref}
C {devices/opin.sym} 1900 -800 0 0 {name=p4 lab=vbp}
C {devices/opin.sym} 1900 -440 0 0 {name=p5 lab=vbn}
C {devices/opin.sym} 1900 -760 0 0 {name=p6 lab=vbpc}
C {devices/opin.sym} 1900 -480 0 0 {name=p7 lab=vbnc}
C {devices/opin.sym} 1900 -720 0 0 {name=p8 lab=vabp}
C {devices/opin.sym} 1900 -520 0 0 {name=p9 lab=vabn}
C {devices/opin.sym} 1900 -700 0 0 {name=p10 lab=vcn2}
C {devices/ipin.sym} 100 -420 0 0 {name=p11 lab=en_hv}
C {devices/ipin.sym} 100 -540 0 0 {name=p12 lab=en_b}
N 100 -1060 1620 -1060 {lab=vdd}
N 100 -160 1620 -160 {lab=vss}
C {symbols/nfet_06v0.sym} 200 -420 0 0 {name=TGN L=0.7u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 200 -260 0 0 {name=TDN L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 280 -540 0 0 {name=TDI L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 100 -620 300 -620 {lab=iref}
N 220 -620 220 -450 {lab=iref}
N 300 -620 300 -570 {lab=iref}
N 100 -420 180 -420 {lab=en_hv}
N 100 -540 160 -540 {lab=en_b}
N 160 -540 260 -540 {lab=en_b}
N 160 -540 160 -260 {lab=en_b}
N 160 -260 180 -260 {lab=en_b}
N 220 -420 240 -420 {lab=vss}
N 240 -420 240 -260 {lab=vss}
N 220 -260 240 -260 {lab=vss}
N 240 -260 240 -160 {lab=vss}
N 220 -230 220 -160 {lab=vss}
N 300 -510 340 -510 {lab=vss}
N 300 -540 340 -540 {lab=vss}
N 340 -540 340 -160 {lab=vss}
N 220 -390 220 -290 {lab=ni}
N 220 -360 860 -360 {lab=ni}
C {devices/lab_wire.sym} 250 -360 0 1 {name=l13 sig_type=std_logic lab=ni}
C {symbols/nfet_06v0.sym} 440 -260 0 1 {name=NI L=6u W=6u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 420 -360 420 -290 {lab=ni}
N 460 -360 460 -260 {lab=ni}
N 420 -260 400 -260 {lab=vss}
N 400 -260 400 -160 {lab=vss}
N 420 -230 420 -160 {lab=vss}
C {symbols/nfet_06v0.sym} 560 -260 0 0 {name=NABP L=6u W=12u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 540 -360 540 -260 {lab=ni}
N 580 -230 580 -160 {lab=vss}
N 580 -260 600 -260 {lab=vss}
N 600 -260 600 -160 {lab=vss}
N 580 -290 580 -720 {lab=vabp}
C {devices/lab_wire.sym} 580 -720 0 0 {name=l14 sig_type=std_logic lab=vabp}
C {symbols/nfet_06v0.sym} 720 -260 0 0 {name=NBPC L=6u W=2.4u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 700 -360 700 -260 {lab=ni}
N 740 -230 740 -160 {lab=vss}
N 740 -260 760 -260 {lab=vss}
N 760 -260 760 -160 {lab=vss}
N 740 -290 740 -760 {lab=vbpc}
C {devices/lab_wire.sym} 740 -760 0 0 {name=l15 sig_type=std_logic lab=vbpc}
C {symbols/nfet_06v0.sym} 880 -260 0 0 {name=NBP L=6u W=6u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 860 -360 860 -260 {lab=ni}
N 900 -230 900 -160 {lab=vss}
N 900 -260 920 -260 {lab=vss}
N 920 -260 920 -160 {lab=vss}
N 900 -290 900 -800 {lab=vbp}
C {devices/lab_wire.sym} 900 -800 0 0 {name=l16 sig_type=std_logic lab=vbp}
N 580 -720 1900 -720 {lab=vabp}
N 740 -760 1900 -760 {lab=vbpc}
N 900 -800 1900 -800 {lab=vbp}
C {symbols/pfet_06v0.sym} 760 -980 0 1 {name=BPC L=4u W=1u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 740 -1060 740 -1010 {lab=vdd}
N 740 -980 720 -980 {lab=vdd}
N 720 -980 720 -1060 {lab=vdd}
N 740 -950 740 -760 {lab=vbpc}
N 780 -980 780 -760 {lab=vbpc}
C {symbols/pfet_06v0.sym} 920 -980 0 1 {name=BP L=4u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 900 -1060 900 -1010 {lab=vdd}
N 900 -980 880 -980 {lab=vdd}
N 880 -980 880 -1060 {lab=vdd}
N 900 -950 900 -800 {lab=vbp}
N 940 -980 940 -800 {lab=vbp}
C {symbols/pfet_06v0.sym} 1060 -980 0 0 {name=PABN L=4u W=40u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1080 -1060 1080 -1010 {lab=vdd}
N 1080 -980 1100 -980 {lab=vdd}
N 1100 -980 1100 -1060 {lab=vdd}
N 1040 -980 1040 -800 {lab=vbp}
N 1080 -950 1080 -520 {lab=vabn}
C {devices/lab_wire.sym} 1080 -520 0 0 {name=l17 sig_type=std_logic lab=vabn}
N 1080 -520 1900 -520 {lab=vabn}
C {symbols/pfet_06v0.sym} 1200 -980 0 0 {name=PBNC L=4u W=8u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1220 -1060 1220 -1010 {lab=vdd}
N 1220 -980 1240 -980 {lab=vdd}
N 1240 -980 1240 -1060 {lab=vdd}
N 1180 -980 1180 -800 {lab=vbp}
N 1220 -950 1220 -480 {lab=vbnc}
C {devices/lab_wire.sym} 1220 -480 0 0 {name=l18 sig_type=std_logic lab=vbnc}
N 1220 -480 1900 -480 {lab=vbnc}
C {symbols/pfet_06v0.sym} 1360 -980 0 0 {name=PBN L=4u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1380 -1060 1380 -1010 {lab=vdd}
N 1380 -980 1400 -980 {lab=vdd}
N 1400 -980 1400 -1060 {lab=vdd}
N 1340 -980 1340 -800 {lab=vbp}
N 1380 -950 1380 -440 {lab=vbn}
C {devices/lab_wire.sym} 1380 -440 0 0 {name=l19 sig_type=std_logic lab=vbn}
N 1380 -440 1900 -440 {lab=vbn}
C {symbols/nfet_06v0.sym} 1240 -260 0 1 {name=BNC L=12u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1220 -480 1220 -290 {lab=vbnc}
N 1260 -260 1260 -480 {lab=vbnc}
N 1260 -480 1220 -480 {lab=vbnc}
N 1220 -230 1220 -160 {lab=vss}
N 1220 -260 1200 -260 {lab=vss}
N 1200 -260 1200 -160 {lab=vss}
C {symbols/nfet_06v0.sym} 1400 -260 0 1 {name=BN L=6u W=6u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1380 -440 1380 -290 {lab=vbn}
N 1420 -260 1420 -440 {lab=vbn}
N 1420 -440 1380 -440 {lab=vbn}
N 1380 -230 1380 -160 {lab=vss}
N 1380 -260 1360 -260 {lab=vss}
N 1360 -260 1360 -160 {lab=vss}
C {symbols/pfet_06v0.sym} 1560 -980 0 0 {name=PCN2 L=4u W=8u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1580 -1060 1580 -1010 {lab=vdd}
N 1580 -980 1620 -980 {lab=vdd}
N 1620 -980 1620 -1060 {lab=vdd}
N 1540 -980 1540 -800 {lab=vbp}
N 1580 -950 1580 -670 {lab=vcn2}
N 1580 -700 1900 -700 {lab=vcn2}
C {devices/lab_wire.sym} 1700 -700 0 0 {name=l20 sig_type=std_logic lab=vcn2}
C {symbols/nfet_06v0.sym} 1560 -640 0 0 {name=DC3 L=2u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1540 -640 1540 -680 {lab=vcn2}
N 1540 -680 1580 -680 {lab=vcn2}
N 1580 -640 1620 -640 {lab=vss}
C {symbols/nfet_06v0.sym} 1560 -380 0 0 {name=DC2 L=2u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1540 -380 1540 -420 {lab=dc2}
N 1540 -420 1580 -420 {lab=dc2}
N 1580 -380 1620 -380 {lab=vss}
C {symbols/nfet_06v0.sym} 1560 -260 0 0 {name=DC1 L=2u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1540 -260 1540 -300 {lab=dc1}
N 1540 -300 1580 -300 {lab=dc1}
N 1580 -260 1620 -260 {lab=vss}
N 1620 -640 1620 -160 {lab=vss}
N 1580 -610 1580 -410 {lab=dc2}
C {devices/lab_wire.sym} 1580 -580 0 1 {name=l21 sig_type=std_logic lab=dc2}
N 1580 -350 1580 -290 {lab=dc1}
C {devices/lab_wire.sym} 1580 -320 0 1 {name=l22 sig_type=std_logic lab=dc1}
N 1580 -230 1580 -160 {lab=vss}
