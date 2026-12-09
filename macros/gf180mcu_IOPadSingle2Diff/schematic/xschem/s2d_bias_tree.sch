v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {s2d_bias_tree: bias lines of the input pad from iref (vbp, vbn, vbpc, vbnc), with power-down} 60 -600 0 0 0.4 0.4 {}
T {enabled: TGN passes iref into the diode NI; NBP / NBPC mirror it into the PMOS diodes (vbp, vbpc),} 60 -555 0 0 0.25 0.25 {}
T {PBN / PBNC mirror vbp into the NMOS diodes (vbn, vbnc); the diodes are in s2d_bias_diodes (Xd).} 60 -530 0 0 0.25 0.25 {}
T {disabled: TGN open, TDN pulls ni to vss, every mirror is off; no current from iref} 60 -505 0 0 0.25 0.25 {}
N 380 -300 380 -230 {lab=iref}
N 380 -200 400 -200 {lab=vss}
N 420 -100 420 -70 {lab=ni}
N 60 -40 220 -40 {lab=en_3v3_b}
N 260 -10 260 120 {lab=vss}
N 260 -40 280 -40 {lab=vss}
N 280 -40 280 120 {lab=vss}
N 420 -10 420 120 {lab=vss}
N 400 -40 420 -40 {lab=vss}
N 400 -40 400 120 {lab=vss}
N 940 -10 940 120 {lab=vss}
N 940 -40 960 -40 {lab=vss}
N 960 -40 960 120 {lab=vss}
N 760 -10 760 120 {lab=vss}
N 760 -40 780 -40 {lab=vss}
N 780 -40 780 120 {lab=vss}
N 260 -100 260 -70 {lab=ni}
N 380 -100 420 -100 {lab=ni}
N 460 -40 480 -40 {lab=ni}
N 480 -100 480 -40 {lab=ni}
N 880 -40 900 -40 {lab=ni}
N 880 -100 880 -40 {lab=ni}
N 700 -40 720 -40 {lab=ni}
N 700 -100 700 -40 {lab=ni}
N 820 -460 820 -410 {lab=vdd}
N 820 -380 840 -380 {lab=vdd}
N 840 -460 840 -380 {lab=vdd}
N 1060 -460 1060 -410 {lab=vdd}
N 1060 -380 1080 -380 {lab=vdd}
N 1080 -460 1080 -380 {lab=vdd}
N 820 -350 820 60 {lab=vbn}
N 60 120 260 120 {lab=vss}
N 260 120 280 120 {lab=vss}
N 400 120 420 120 {lab=vss}
N 280 120 400 120 {lab=vss}
N 420 120 760 120 {lab=vss}
N 380 -170 380 -100 {lab=ni}
N 420 -100 480 -100 {lab=ni}
N 480 -100 700 -100 {lab=ni}
N 60 -300 380 -300 {lab=iref}
N 260 -100 380 -100 {lab=ni}
N 60 -200 340 -200 {lab=en_3v3}
N 400 -200 400 -40 {lab=vss}
N 760 -380 780 -380 {lab=vbp}
N 760 -320 760 -70 {lab=vbp}
N 1000 -380 1020 -380 {lab=vbp}
N 760 120 780 120 {lab=vss}
N 60 -460 820 -460 {lab=vdd}
N 820 -460 840 -460 {lab=vdd}
N 1180 -460 1180 -220 {lab=vdd}
N 1180 -60 1180 120 {lab=vss}
N 780 120 940 120 {lab=vss}
N 940 120 960 120 {lab=vss}
N 700 -100 880 -100 {lab=ni}
N 940 -300 940 -70 {lab=vbp}
N 1000 -380 1000 -320 {lab=vbp}
N 760 -380 760 -320 {lab=vbp}
N 840 -460 1060 -460 {lab=vdd}
N 1060 -460 1080 -460 {lab=vdd}
N 760 -320 1000 -320 {lab=vbp}
N 1000 -320 1100 -320 {lab=vbp}
N 1080 -460 1180 -460 {lab=vdd}
N 960 120 1180 120 {lab=vss}
N 1100 -180 1120 -180 {lab=vbp}
N 1100 -320 1100 -180 {lab=vbp}
N 1080 -300 1080 -160 {lab=vbp}
N 1080 -160 1120 -160 {lab=vbp}
N 1060 -120 1060 40 {lab=vbnc}
N 1060 -120 1120 -120 {lab=vbnc}
N 940 -300 1080 -300 {lab=vbp}
N 1060 -350 1060 -120 {lab=vbnc}
N 1100 -100 1120 -100 {lab=vbn}
N 1100 -100 1100 60 {lab=vbn}
N 1100 60 1260 60 {lab=vbn}
N 1060 40 1260 40 {lab=vbnc}
N 820 60 1100 60 {lab=vbn}
N 1100 -320 1260 -320 {lab=vbp}
N 1080 -300 1260 -300 {lab=vbp}
C {devices/iopin.sym} 60 -460 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} 60 120 0 1 {name=p_vss lab=vss}
C {devices/ipin.sym} 60 -300 0 0 {name=p_iref lab=iref}
C {devices/iopin.sym} 1260 -320 0 0 {name=p_vbp lab=vbp}
C {devices/iopin.sym} 1260 60 0 0 {name=p_vbn lab=vbn}
C {devices/iopin.sym} 1260 -300 0 0 {name=p_vbpc lab=vbpc}
C {devices/iopin.sym} 1260 40 0 0 {name=p_vbnc lab=vbnc}
C {devices/ipin.sym} 60 -200 0 0 {name=p_en_3v3 lab=en_3v3}
C {devices/ipin.sym} 60 -40 0 0 {name=p_en_3v3_b lab=en_3v3_b}
C {symbols/nfet_06v0.sym} 360 -200 0 0 {name=TGN L=1u W=2u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 240 -40 0 0 {name=TDN L=1u W=1u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 440 -40 0 1 {name=NI L=6u W=6u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 920 -40 0 0 {name=NBPC L=6u W=2.4u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 740 -40 0 0 {name=NBP L=6u W=6u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {devices/lab_wire.sym} 340 -100 0 0 {name=l2 sig_type=std_logic lab=ni}
C {symbols/pfet_06v0.sym} 800 -380 0 0 {name=PBN L=4u W=20u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/pfet_06v0.sym} 1040 -380 0 0 {name=PBNC L=4u W=8u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {s2d_bias_diodes.sym} 1180 -140 0 0 {name=Xd}
