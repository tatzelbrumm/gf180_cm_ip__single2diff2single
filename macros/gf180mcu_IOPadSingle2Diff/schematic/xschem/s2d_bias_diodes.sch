v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {s2d_bias_diodes: the four bias diodes of the input pad (vbp, vbpc, vbn, vbnc)} 60 -560 0 0 0.4 0.4 {}
T {fed by the mirrors of s2d_bias_tree; one diode per bias line} 60 -515 0 0 0.25 0.25 {}
C {devices/iopin.sym} 60 -420 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} 60 40 0 1 {name=p_vss lab=vss}
C {devices/iopin.sym} 60 -250 0 1 {name=p_vbp lab=vbp}
C {devices/iopin.sym} 60 -110 0 1 {name=p_vbn lab=vbn}
C {devices/iopin.sym} 60 -210 0 1 {name=p_vbpc lab=vbpc}
C {devices/iopin.sym} 60 -150 0 1 {name=p_vbnc lab=vbnc}
N 60 -420 620 -420 {lab=vdd}
N 60 40 620 40 {lab=vss}
C {symbols/pfet_06v0.sym} 300 -320 0 0 {name=BP L=4u W=20u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
N 320 -350 320 -420 {lab=vdd}
N 320 -320 340 -320 {lab=vdd}
N 340 -320 340 -420 {lab=vdd}
N 320 -290 320 -270 {lab=vbp}
N 320 -270 240 -270 {lab=vbp}
N 240 -270 240 -320 {lab=vbp}
N 240 -320 280 -320 {lab=vbp}
C {symbols/pfet_06v0.sym} 580 -320 0 0 {name=BPC L=6u W=2u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
N 600 -350 600 -420 {lab=vdd}
N 600 -320 620 -320 {lab=vdd}
N 620 -320 620 -420 {lab=vdd}
N 600 -290 600 -210 {lab=vbpc}
N 600 -270 520 -270 {lab=vbpc}
N 520 -270 520 -320 {lab=vbpc}
N 520 -320 560 -320 {lab=vbpc}
C {symbols/nfet_06v0.sym} 300 -20 0 0 {name=BN L=6u W=6u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
N 320 10 320 40 {lab=vss}
N 320 -20 340 -20 {lab=vss}
N 340 -20 340 40 {lab=vss}
N 320 -50 320 -70 {lab=vbn}
N 320 -70 240 -70 {lab=vbn}
N 240 -70 240 -20 {lab=vbn}
N 240 -20 280 -20 {lab=vbn}
C {symbols/nfet_06v0.sym} 580 -20 0 0 {name=BNC L=15u W=1u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
N 600 10 600 40 {lab=vss}
N 600 -20 620 -20 {lab=vss}
N 620 -20 620 40 {lab=vss}
N 600 -50 600 -150 {lab=vbnc}
N 600 -70 520 -70 {lab=vbnc}
N 520 -70 520 -20 {lab=vbnc}
N 520 -20 560 -20 {lab=vbnc}
N 60 -250 240 -250 {lab=vbp}
N 240 -250 240 -270 {lab=vbp}
N 60 -210 600 -210 {lab=vbpc}
N 60 -110 240 -110 {lab=vbn}
N 240 -110 240 -70 {lab=vbn}
N 60 -150 600 -150 {lab=vbnc}
