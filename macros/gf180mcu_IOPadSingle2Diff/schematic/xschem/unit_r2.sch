v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {unit_r2: split-tail PMOS pair, poly degeneration (unit of s2d_mpdda)} 60 -540 0 0 0.4 0.4 {}
T {gp drains to y, gn drains to x; x and y go to the folding nodes} 60 -495 0 0 0.25 0.25 {}
T {4 x ppolyf_u_1k_6p0 1u / 36.3u in series (150 kOhm), sa -> n1 -> n2 -> n3 -> sb, body vss} 60 -470 0 0 0.25 0.25 {}
C {devices/opin.sym} 900 -20 0 0 {name=p_x lab=x}
C {devices/opin.sym} 900 20 0 0 {name=p_y lab=y}
C {devices/ipin.sym} 60 -140 0 0 {name=p_gp lab=gp}
C {devices/ipin.sym} 60 -60 0 0 {name=p_gn lab=gn}
C {devices/iopin.sym} 60 -400 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} 60 100 0 1 {name=p_vss lab=vss}
C {devices/ipin.sym} 60 -280 0 0 {name=p_vbp lab=vbp}
C {symbols/pfet_06v0.sym} 240 -340 0 1 {name=Ta L=4u W=20u nf=4 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/pfet_06v0.sym} 740 -340 0 0 {name=Tb L=4u W=20u nf=4 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/pfet_06v0.sym} 200 -140 0 0 {name=Ma L=1u W=20u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/pfet_06v0.sym} 780 -140 0 1 {name=Mb L=1u W=20u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/ppolyf_u_1k_6p0.sym} 340 -240 1 1 {name=R3 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 440 -240 1 1 {name=R2 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 540 -240 1 1 {name=R1 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 640 -240 1 1 {name=R0 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 60 -400 780 -400 {lab=vdd}
N 220 -370 220 -400 {lab=vdd}
N 220 -340 200 -340 {lab=vdd}
N 200 -340 200 -400 {lab=vdd}
N 760 -370 760 -400 {lab=vdd}
N 760 -340 780 -340 {lab=vdd}
N 780 -340 780 -400 {lab=vdd}
N 60 -280 280 -280 {lab=vbp}
N 280 -280 280 -340 {lab=vbp}
N 280 -340 720 -340 {lab=vbp}
N 260 -340 280 -340 {lab=vbp}
N 220 -310 220 -170 {lab=sa}
N 220 -140 240 -140 {lab=sa}
N 240 -140 240 -240 {lab=sa}
N 240 -240 310 -240 {lab=sa}
N 220 -240 240 -240 {lab=sa}
N 760 -310 760 -170 {lab=sb}
N 760 -140 740 -140 {lab=sb}
N 740 -140 740 -240 {lab=sb}
N 740 -240 670 -240 {lab=sb}
N 760 -240 740 -240 {lab=sb}
C {devices/lab_wire.sym} 280 -240 0 0 {name=l1 sig_type=std_logic lab=sa}
C {devices/lab_wire.sym} 700 -240 0 1 {name=l2 sig_type=std_logic lab=sb}
N 370 -240 410 -240 {lab=n1}
N 470 -240 510 -240 {lab=n2}
N 570 -240 610 -240 {lab=n3}
C {devices/lab_wire.sym} 380 -240 0 0 {name=l3 sig_type=std_logic lab=n1}
C {devices/lab_wire.sym} 480 -240 0 0 {name=l4 sig_type=std_logic lab=n2}
C {devices/lab_wire.sym} 580 -240 0 0 {name=l5 sig_type=std_logic lab=n3}
N 340 -220 640 -220 {lab=vss}
N 490 -220 490 100 {lab=vss}
N 60 100 490 100 {lab=vss}
N 60 -140 180 -140 {lab=gp}
N 60 -60 820 -60 {lab=gn}
N 820 -60 820 -140 {lab=gn}
N 820 -140 800 -140 {lab=gn}
N 220 -110 220 20 {lab=y}
N 220 20 900 20 {lab=y}
N 760 -110 760 -20 {lab=x}
N 760 -20 900 -20 {lab=x}
