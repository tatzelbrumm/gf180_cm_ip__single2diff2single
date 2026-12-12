v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {s2d_bias_diodes: the four bias diodes of the input pad (vbp, vbpc, vbn, vbnc)} 60 -560 0 0 0.4 0.4 {}
T {fed by the mirrors of s2d_bias_tree; one diode per bias line} 60 -515 0 0 0.25 0.25 {}
T {BNK (= one fold cascode CX) cascodes the vbn diode BN: BN sees the fold sinks' drain voltage (floor redesign, 12 Dec)} 60 -490 0 0 0.25 0.25 {}
N 300 -420 320 -420 {lab=vdd}
N 300 -20 320 -20 {lab=vss}
N 160 -420 160 -350 {lab=vdd}
N 160 -320 180 -320 {lab=vdd}
N 180 -420 180 -320 {lab=vdd}
N 100 -320 120 -320 {lab=vbp}
N 300 -420 300 -350 {lab=vdd}
N 300 -320 320 -320 {lab=vdd}
N 320 -420 320 -320 {lab=vdd}
N 240 -220 300 -220 {lab=vbpc}
N 240 -320 260 -320 {lab=vbpc}
N 160 -50 160 -20 {lab=vss}
N 160 -80 180 -80 {lab=vss}
N 180 -80 180 -20 {lab=vss}
N 100 -80 120 -80 {lab=vbn}
N 300 -80 320 -80 {lab=vss}
N 320 -80 320 -20 {lab=vss}
N 240 -80 260 -80 {lab=vbnc}
N 100 -140 100 -80 {lab=vbn}
N 160 -420 180 -420 {lab=vdd}
N 160 -20 180 -20 {lab=vss}
N 240 -320 240 -220 {lab=vbpc}
N 300 -290 300 -220 {lab=vbpc}
N 100 -320 100 -260 {lab=vbp}
N 240 -180 300 -180 {lab=vbnc}
N 240 -180 240 -80 {lab=vbnc}
N 300 -50 300 -20 {lab=vss}
N 300 -180 300 -110 {lab=vbnc}
N 100 -260 160 -260 {lab=vbp}
N 160 -290 160 -260 {lab=vbp}
N 180 -420 300 -420 {lab=vdd}
N 180 -20 300 -20 {lab=vss}
N 60 -420 160 -420 {lab=vdd}
N 60 -220 240 -220 {lab=vbpc}
N 60 -20 160 -20 {lab=vss}
N 60 -140 100 -140 {lab=vbn}
N 60 -260 100 -260 {lab=vbp}
N 60 -180 240 -180 {lab=vbnc}
C {devices/iopin.sym} 60 -420 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} 60 -20 0 1 {name=p_vss lab=vss}
C {devices/iopin.sym} 60 -260 0 1 {name=p_vbp lab=vbp}
C {devices/iopin.sym} 60 -140 0 1 {name=p_vbn lab=vbn}
C {devices/iopin.sym} 60 -220 0 1 {name=p_vbpc lab=vbpc}
C {devices/iopin.sym} 60 -180 0 1 {name=p_vbnc lab=vbnc}
C {symbols/pfet_06v0.sym} 140 -320 0 0 {name=BP L=4u W=20u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/pfet_06v0.sym} 280 -320 0 0 {name=BPC L=6u W=2u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 140 -80 0 0 {name=BN L=6u W=12.15u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 280 -80 0 0 {name=BNC L=6u W=1u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
N 160 -110 160 -130 {lab=bnx}
N 460 -180 460 -200 {lab=vbn}
N 460 -120 460 -100 {lab=bnx}
N 460 -150 560 -150 {lab=vss}
N 420 -150 400 -150 {lab=vbnc}
C {symbols/nfet_06v0.sym} 440 -150 0 0 {name=BNK L=3u W=30u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {devices/lab_pin.sym} 160 -130 0 1 {name=l_bnx1 sig_type=std_logic lab=bnx}
C {devices/lab_pin.sym} 460 -200 0 1 {name=l_vbn1 sig_type=std_logic lab=vbn}
C {devices/lab_pin.sym} 460 -100 0 1 {name=l_bnx2 sig_type=std_logic lab=bnx}
C {devices/lab_pin.sym} 560 -150 0 1 {name=l_vss1 sig_type=std_logic lab=vss}
C {devices/lab_pin.sym} 400 -150 0 0 {name=l_vbnc1 sig_type=std_logic lab=vbnc}
