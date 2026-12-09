v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {s2d_en: fail-safe enable on the ring (en_3v3 low alone turns the pad off)} 60 -560 0 0 0.4 0.4 {}
T {en_b = NOT en_3v3, ratioed: IN 2u/1u against the always-on IP 1u/50u; no static current while disabled} 60 -515 0 0 0.25 0.25 {}
T {keeper KP1 + KP2 (1u/25u each) pulls en_3v3 low while en_b is high (slot unpowered or driver off)} 60 -490 0 0 0.25 0.25 {}
C {devices/iopin.sym} 60 -420 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} 60 40 0 1 {name=p_vss lab=vss}
C {devices/ipin.sym} 60 -260 0 0 {name=p_en_3v3 lab=en_3v3}
C {devices/opin.sym} 900 -210 0 0 {name=p_en_b lab=en_b}
N 60 -420 620 -420 {lab=vdd}
N 60 40 700 40 {lab=vss}
C {symbols/nfet_06v0.sym} 340 -200 0 1 {name=KP1 L=25u W=1u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 340 -60 0 1 {name=KP2 L=25u W=1u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
N 320 -30 320 40 {lab=vss}
N 320 -200 300 -200 {lab=vss}
N 300 -200 300 40 {lab=vss}
N 320 -60 300 -60 {lab=vss}
N 320 -170 320 -90 {lab=kpm}
C {devices/lab_wire.sym} 320 -130 0 1 {name=l1 sig_type=std_logic lab=kpm}
C {symbols/pfet_06v0.sym} 640 -320 0 1 {name=IP L=50u W=1u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 600 -100 0 0 {name=IN L=1u W=2u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
N 620 -350 620 -420 {lab=vdd}
N 620 -320 600 -320 {lab=vdd}
N 600 -320 600 -420 {lab=vdd}
N 620 -70 620 40 {lab=vss}
N 620 -100 640 -100 {lab=vss}
N 640 -100 640 40 {lab=vss}
N 660 -320 700 -320 {lab=vss}
N 700 -320 700 40 {lab=vss}
N 620 -290 620 -130 {lab=en_b}
N 620 -210 900 -210 {lab=en_b}
N 60 -260 560 -260 {lab=en_3v3}
N 560 -260 560 -100 {lab=en_3v3}
N 560 -100 580 -100 {lab=en_3v3}
N 320 -230 320 -260 {lab=en_3v3}
N 620 -180 400 -180 {lab=en_b}
N 400 -180 400 -60 {lab=en_b}
N 400 -60 360 -60 {lab=en_b}
N 360 -200 400 -200 {lab=en_b}
N 400 -200 400 -180 {lab=en_b}
