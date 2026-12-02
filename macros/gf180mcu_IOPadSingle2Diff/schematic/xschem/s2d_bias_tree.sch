v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {s2d_bias_tree: bias lines of the input pad from iref (vbp, vbn, vbpc, vbnc), with power-down} 60 -600 0 0 0.4 0.4 {}
T {enabled: TGN passes iref into the diode NI; NBP / NBPC mirror it into the PMOS diodes (vbp, vbpc),} 60 -555 0 0 0.25 0.25 {}
T {PBN / PBNC mirror vbp into the NMOS diodes (vbn, vbnc); the diodes are in s2d_bias_diodes (Xd).} 60 -530 0 0 0.25 0.25 {}
T {disabled: TGN open, TDN pulls ni to vss, every mirror is off; no current from iref} 60 -505 0 0 0.25 0.25 {}
C {devices/iopin.sym} 60 -460 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} 60 120 0 1 {name=p_vss lab=vss}
C {devices/ipin.sym} 60 -300 0 0 {name=p_iref lab=iref}
C {devices/iopin.sym} 1600 -140 0 0 {name=p_vbp lab=vbp}
C {devices/iopin.sym} 1600 -260 0 0 {name=p_vbn lab=vbn}
C {devices/iopin.sym} 1600 -180 0 0 {name=p_vbpc lab=vbpc}
C {devices/iopin.sym} 1600 -220 0 0 {name=p_vbnc lab=vbnc}
C {devices/ipin.sym} 60 -200 0 0 {name=p_en_3v3 lab=en_3v3}
C {devices/ipin.sym} 60 -40 0 0 {name=p_en_3v3_b lab=en_3v3_b}
N 60 -460 1140 -460 {lab=vdd}
N 60 120 1350 120 {lab=vss}
C {symbols/nfet_06v0.sym} 400 -200 0 0 {name=TGN L=1u W=2u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 240 -40 0 0 {name=TDN L=1u W=1u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 440 -40 0 1 {name=NI L=6u W=6u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
N 60 -300 420 -300 {lab=iref}
N 420 -300 420 -230 {lab=iref}
N 60 -200 380 -200 {lab=en_3v3}
N 420 -200 440 -200 {lab=vss}
N 440 -200 440 -250 {lab=vss}
N 440 -250 520 -250 {lab=vss}
C {devices/lab_pin.sym} 520 -250 0 1 {name=l1 sig_type=std_logic lab=vss}
N 420 -170 420 -70 {lab=ni}
N 60 -40 220 -40 {lab=en_3v3_b}
N 260 -10 260 120 {lab=vss}
N 260 -40 280 -40 {lab=vss}
N 280 -40 280 120 {lab=vss}
N 420 -10 420 120 {lab=vss}
N 420 -40 400 -40 {lab=vss}
N 400 -40 400 120 {lab=vss}
C {symbols/nfet_06v0.sym} 600 -40 0 0 {name=NBPC L=6u W=2.4u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 760 -40 0 0 {name=NBP L=6u W=6u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
N 620 -10 620 120 {lab=vss}
N 620 -40 640 -40 {lab=vss}
N 640 -40 640 120 {lab=vss}
N 780 -10 780 120 {lab=vss}
N 780 -40 800 -40 {lab=vss}
N 800 -40 800 120 {lab=vss}
N 260 -70 260 -100 {lab=ni}
N 260 -100 420 -100 {lab=ni}
N 420 -100 720 -100 {lab=ni}
N 460 -40 480 -40 {lab=ni}
N 480 -40 480 -100 {lab=ni}
N 580 -40 560 -40 {lab=ni}
N 560 -40 560 -100 {lab=ni}
N 740 -40 720 -40 {lab=ni}
N 720 -40 720 -100 {lab=ni}
C {devices/lab_wire.sym} 340 -100 0 0 {name=l2 sig_type=std_logic lab=ni}
C {symbols/pfet_06v0.sym} 1000 -380 0 1 {name=PBN L=4u W=20u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/pfet_06v0.sym} 1100 -380 0 0 {name=PBNC L=4u W=8u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
N 980 -410 980 -460 {lab=vdd}
N 980 -380 960 -380 {lab=vdd}
N 960 -380 960 -460 {lab=vdd}
N 1120 -410 1120 -460 {lab=vdd}
N 1120 -380 1140 -380 {lab=vdd}
N 1140 -380 1140 -460 {lab=vdd}
N 1020 -380 1080 -380 {lab=vbp}
N 1050 -380 1050 -140 {lab=vbp}
N 980 -350 980 -260 {lab=vbn}
N 980 -260 1600 -260 {lab=vbn}
N 1120 -350 1120 -220 {lab=vbnc}
N 1120 -220 1600 -220 {lab=vbnc}
N 620 -70 620 -180 {lab=vbpc}
N 620 -180 1600 -180 {lab=vbpc}
N 780 -70 780 -140 {lab=vbp}
N 780 -140 1600 -140 {lab=vbp}
C {s2d_bias_diodes.sym} 1350 -10 0 0 {name=Xd}
N 1290.0 -140 1290.0 -90.0 {lab=vbp}
N 1330.0 -180 1330.0 -90.0 {lab=vbpc}
N 1370.0 -220 1370.0 -90.0 {lab=vbnc}
N 1410.0 -260 1410.0 -90.0 {lab=vbn}
N 1350.0 70.0 1350 120 {lab=vss}
N 1230.0 -10.0 1210 -10 {lab=vdd}
C {devices/lab_pin.sym} 1210 -10 0 0 {name=l3 sig_type=std_logic lab=vdd}
