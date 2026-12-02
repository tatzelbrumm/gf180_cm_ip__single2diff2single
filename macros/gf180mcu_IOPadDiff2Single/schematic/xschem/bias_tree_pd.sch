v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 -300 0 0 {name=p0 lab=vdd}
C {devices/iopin.sym} 0 -270 0 0 {name=p1 lab=vss}
C {devices/ipin.sym} 0 -240 0 0 {name=p2 lab=iref}
C {devices/opin.sym} 0 -210 0 0 {name=p3 lab=vbp}
C {devices/opin.sym} 0 -180 0 0 {name=p4 lab=vbn}
C {devices/opin.sym} 0 -150 0 0 {name=p5 lab=vbpc}
C {devices/opin.sym} 0 -120 0 0 {name=p6 lab=vbnc}
C {devices/opin.sym} 0 -90 0 0 {name=p7 lab=vabp}
C {devices/opin.sym} 0 -60 0 0 {name=p8 lab=vabn}
C {devices/opin.sym} 0 -30 0 0 {name=p9 lab=vcn2}
C {devices/ipin.sym} 0 0 0 0 {name=p10 lab=en_hv}
C {devices/ipin.sym} 0 30 0 0 {name=p11 lab=en_b}
C {symbols/nfet_06v0.sym} 300 -240 0 0 {name=TGN L=0.7u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 -270 360 -270 {lab=iref}
C {devices/lab_pin.sym} 360 -270 0 1 {name=l20 sig_type=std_logic lab=iref}
N 280 -240 240 -240 {lab=en_hv}
C {devices/lab_pin.sym} 240 -240 0 0 {name=l22 sig_type=std_logic lab=en_hv}
N 320 -210 360 -210 {lab=ni}
C {devices/lab_pin.sym} 360 -210 0 1 {name=l24 sig_type=std_logic lab=ni}
N 320 -240 360 -240 {lab=vss}
C {devices/lab_pin.sym} 360 -240 0 1 {name=l26 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 600 -240 0 0 {name=TDN L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 620 -270 660 -270 {lab=ni}
C {devices/lab_pin.sym} 660 -270 0 1 {name=l29 sig_type=std_logic lab=ni}
N 580 -240 540 -240 {lab=en_b}
C {devices/lab_pin.sym} 540 -240 0 0 {name=l31 sig_type=std_logic lab=en_b}
N 620 -210 660 -210 {lab=vss}
C {devices/lab_pin.sym} 660 -210 0 1 {name=l33 sig_type=std_logic lab=vss}
N 620 -240 660 -240 {lab=vss}
C {devices/lab_pin.sym} 660 -240 0 1 {name=l35 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 900 -240 0 0 {name=TDI L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 920 -270 960 -270 {lab=iref}
C {devices/lab_pin.sym} 960 -270 0 1 {name=l38 sig_type=std_logic lab=iref}
N 880 -240 840 -240 {lab=en_b}
C {devices/lab_pin.sym} 840 -240 0 0 {name=l40 sig_type=std_logic lab=en_b}
N 920 -210 960 -210 {lab=vss}
C {devices/lab_pin.sym} 960 -210 0 1 {name=l42 sig_type=std_logic lab=vss}
N 920 -240 960 -240 {lab=vss}
C {devices/lab_pin.sym} 960 -240 0 1 {name=l44 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 1200 -240 0 0 {name=NI L=6u W=6u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1220 -270 1260 -270 {lab=ni}
C {devices/lab_pin.sym} 1260 -270 0 1 {name=l47 sig_type=std_logic lab=ni}
N 1180 -240 1140 -240 {lab=ni}
C {devices/lab_pin.sym} 1140 -240 0 0 {name=l49 sig_type=std_logic lab=ni}
N 1220 -210 1260 -210 {lab=vss}
C {devices/lab_pin.sym} 1260 -210 0 1 {name=l51 sig_type=std_logic lab=vss}
N 1220 -240 1260 -240 {lab=vss}
C {devices/lab_pin.sym} 1260 -240 0 1 {name=l53 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 1500 -240 0 0 {name=NBP L=6u W=6u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1520 -270 1560 -270 {lab=vbp}
C {devices/lab_pin.sym} 1560 -270 0 1 {name=l56 sig_type=std_logic lab=vbp}
N 1480 -240 1440 -240 {lab=ni}
C {devices/lab_pin.sym} 1440 -240 0 0 {name=l58 sig_type=std_logic lab=ni}
N 1520 -210 1560 -210 {lab=vss}
C {devices/lab_pin.sym} 1560 -210 0 1 {name=l60 sig_type=std_logic lab=vss}
N 1520 -240 1560 -240 {lab=vss}
C {devices/lab_pin.sym} 1560 -240 0 1 {name=l62 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 300 -40 0 0 {name=NBPC L=6u W=2.4u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 -70 360 -70 {lab=vbpc}
C {devices/lab_pin.sym} 360 -70 0 1 {name=l65 sig_type=std_logic lab=vbpc}
N 280 -40 240 -40 {lab=ni}
C {devices/lab_pin.sym} 240 -40 0 0 {name=l67 sig_type=std_logic lab=ni}
N 320 -10 360 -10 {lab=vss}
C {devices/lab_pin.sym} 360 -10 0 1 {name=l69 sig_type=std_logic lab=vss}
N 320 -40 360 -40 {lab=vss}
C {devices/lab_pin.sym} 360 -40 0 1 {name=l71 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 600 -40 0 0 {name=NABP L=6u W=12u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 620 -70 660 -70 {lab=vabp}
C {devices/lab_pin.sym} 660 -70 0 1 {name=l74 sig_type=std_logic lab=vabp}
N 580 -40 540 -40 {lab=ni}
C {devices/lab_pin.sym} 540 -40 0 0 {name=l76 sig_type=std_logic lab=ni}
N 620 -10 660 -10 {lab=vss}
C {devices/lab_pin.sym} 660 -10 0 1 {name=l78 sig_type=std_logic lab=vss}
N 620 -40 660 -40 {lab=vss}
C {devices/lab_pin.sym} 660 -40 0 1 {name=l80 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 900 -40 0 0 {name=PBN L=4u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 920 -10 960 -10 {lab=vbn}
C {devices/lab_pin.sym} 960 -10 0 1 {name=l83 sig_type=std_logic lab=vbn}
N 880 -40 840 -40 {lab=vbp}
C {devices/lab_pin.sym} 840 -40 0 0 {name=l85 sig_type=std_logic lab=vbp}
N 920 -70 960 -70 {lab=vdd}
C {devices/lab_pin.sym} 960 -70 0 1 {name=l87 sig_type=std_logic lab=vdd}
N 920 -40 960 -40 {lab=vdd}
C {devices/lab_pin.sym} 960 -40 0 1 {name=l89 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1200 -40 0 0 {name=PBNC L=4u W=8u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1220 -10 1260 -10 {lab=vbnc}
C {devices/lab_pin.sym} 1260 -10 0 1 {name=l92 sig_type=std_logic lab=vbnc}
N 1180 -40 1140 -40 {lab=vbp}
C {devices/lab_pin.sym} 1140 -40 0 0 {name=l94 sig_type=std_logic lab=vbp}
N 1220 -70 1260 -70 {lab=vdd}
C {devices/lab_pin.sym} 1260 -70 0 1 {name=l96 sig_type=std_logic lab=vdd}
N 1220 -40 1260 -40 {lab=vdd}
C {devices/lab_pin.sym} 1260 -40 0 1 {name=l98 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1500 -40 0 0 {name=PABN L=4u W=40u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1520 -10 1560 -10 {lab=vabn}
C {devices/lab_pin.sym} 1560 -10 0 1 {name=l101 sig_type=std_logic lab=vabn}
N 1480 -40 1440 -40 {lab=vbp}
C {devices/lab_pin.sym} 1440 -40 0 0 {name=l103 sig_type=std_logic lab=vbp}
N 1520 -70 1560 -70 {lab=vdd}
C {devices/lab_pin.sym} 1560 -70 0 1 {name=l105 sig_type=std_logic lab=vdd}
N 1520 -40 1560 -40 {lab=vdd}
C {devices/lab_pin.sym} 1560 -40 0 1 {name=l107 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 300 160 0 0 {name=BP L=4u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 190 360 190 {lab=vbp}
C {devices/lab_pin.sym} 360 190 0 1 {name=l110 sig_type=std_logic lab=vbp}
N 280 160 240 160 {lab=vbp}
C {devices/lab_pin.sym} 240 160 0 0 {name=l112 sig_type=std_logic lab=vbp}
N 320 130 360 130 {lab=vdd}
C {devices/lab_pin.sym} 360 130 0 1 {name=l114 sig_type=std_logic lab=vdd}
N 320 160 360 160 {lab=vdd}
C {devices/lab_pin.sym} 360 160 0 1 {name=l116 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 600 160 0 0 {name=BN L=6u W=6u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 620 130 660 130 {lab=vbn}
C {devices/lab_pin.sym} 660 130 0 1 {name=l119 sig_type=std_logic lab=vbn}
N 580 160 540 160 {lab=vbn}
C {devices/lab_pin.sym} 540 160 0 0 {name=l121 sig_type=std_logic lab=vbn}
N 620 190 660 190 {lab=vss}
C {devices/lab_pin.sym} 660 190 0 1 {name=l123 sig_type=std_logic lab=vss}
N 620 160 660 160 {lab=vss}
C {devices/lab_pin.sym} 660 160 0 1 {name=l125 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 900 160 0 0 {name=BNC L=12u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 920 130 960 130 {lab=vbnc}
C {devices/lab_pin.sym} 960 130 0 1 {name=l128 sig_type=std_logic lab=vbnc}
N 880 160 840 160 {lab=vbnc}
C {devices/lab_pin.sym} 840 160 0 0 {name=l130 sig_type=std_logic lab=vbnc}
N 920 190 960 190 {lab=vss}
C {devices/lab_pin.sym} 960 190 0 1 {name=l132 sig_type=std_logic lab=vss}
N 920 160 960 160 {lab=vss}
C {devices/lab_pin.sym} 960 160 0 1 {name=l134 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1200 160 0 0 {name=BPC L=4u W=1u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1220 190 1260 190 {lab=vbpc}
C {devices/lab_pin.sym} 1260 190 0 1 {name=l137 sig_type=std_logic lab=vbpc}
N 1180 160 1140 160 {lab=vbpc}
C {devices/lab_pin.sym} 1140 160 0 0 {name=l139 sig_type=std_logic lab=vbpc}
N 1220 130 1260 130 {lab=vdd}
C {devices/lab_pin.sym} 1260 130 0 1 {name=l141 sig_type=std_logic lab=vdd}
N 1220 160 1260 160 {lab=vdd}
C {devices/lab_pin.sym} 1260 160 0 1 {name=l143 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1500 160 0 0 {name=PCN2 L=4u W=8u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1520 190 1560 190 {lab=vcn2}
C {devices/lab_pin.sym} 1560 190 0 1 {name=l146 sig_type=std_logic lab=vcn2}
N 1480 160 1440 160 {lab=vbp}
C {devices/lab_pin.sym} 1440 160 0 0 {name=l148 sig_type=std_logic lab=vbp}
N 1520 130 1560 130 {lab=vdd}
C {devices/lab_pin.sym} 1560 130 0 1 {name=l150 sig_type=std_logic lab=vdd}
N 1520 160 1560 160 {lab=vdd}
C {devices/lab_pin.sym} 1560 160 0 1 {name=l152 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 300 360 0 0 {name=DC3 L=2u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 330 360 330 {lab=vcn2}
C {devices/lab_pin.sym} 360 330 0 1 {name=l155 sig_type=std_logic lab=vcn2}
N 280 360 240 360 {lab=vcn2}
C {devices/lab_pin.sym} 240 360 0 0 {name=l157 sig_type=std_logic lab=vcn2}
N 320 390 360 390 {lab=dc2}
C {devices/lab_pin.sym} 360 390 0 1 {name=l159 sig_type=std_logic lab=dc2}
N 320 360 360 360 {lab=vss}
C {devices/lab_pin.sym} 360 360 0 1 {name=l161 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 600 360 0 0 {name=DC2 L=2u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 620 330 660 330 {lab=dc2}
C {devices/lab_pin.sym} 660 330 0 1 {name=l164 sig_type=std_logic lab=dc2}
N 580 360 540 360 {lab=dc2}
C {devices/lab_pin.sym} 540 360 0 0 {name=l166 sig_type=std_logic lab=dc2}
N 620 390 660 390 {lab=dc1}
C {devices/lab_pin.sym} 660 390 0 1 {name=l168 sig_type=std_logic lab=dc1}
N 620 360 660 360 {lab=vss}
C {devices/lab_pin.sym} 660 360 0 1 {name=l170 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 900 360 0 0 {name=DC1 L=2u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 920 330 960 330 {lab=dc1}
C {devices/lab_pin.sym} 960 330 0 1 {name=l173 sig_type=std_logic lab=dc1}
N 880 360 840 360 {lab=dc1}
C {devices/lab_pin.sym} 840 360 0 0 {name=l175 sig_type=std_logic lab=dc1}
N 920 390 960 390 {lab=vss}
C {devices/lab_pin.sym} 960 390 0 1 {name=l177 sig_type=std_logic lab=vss}
N 920 360 960 360 {lab=vss}
C {devices/lab_pin.sym} 960 360 0 1 {name=l179 sig_type=std_logic lab=vss}
T {bias_tree_pd (gf180mcuD, 6 V devices): drawn from netlist/source/bias_tree_pd.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
