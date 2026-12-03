v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {d2s_unit_r2 (IHP: unit_r2): split-tail PMOS pair, ppolyf_u_1k_6p0 degeneration (unit of d2s_mpdda_pd)} 0 -600 0 0 0.45 0.45 {}
T {Ta / Tb pfet_06v0 20u / 4u nf 2 (tails, 5 uA each); Ma / Mb pfet_06v0 20u / 1u nf 2 in their own n-wells (bulk = source).} 0 -555 0 0 0.25 0.25 {}
T {R: 4 x ppolyf_u_1k_6p0 1u x 36.3u in series sa -> n1 -> n2 -> n3 -> sb (rl default; about 155 kOhm), bodies on vss.} 0 -530 0 0 0.25 0.25 {}
T {gp drains to y, gn drains to x; x and y go to the folding nodes.} 0 -505 0 0 0.25 0.25 {}
T {Netlist reference: ../../netlist/source/units.spice (.subckt d2s_unit_r2); placement after the IHP sheet of the same cell.} 0 -480 0 0 0.25 0.25 {}
C {devices/opin.sym} 520 -20 0 0 {name=p1 lab=x}
C {devices/opin.sym} 520 20 0 0 {name=p2 lab=y}
C {devices/ipin.sym} 60 -140 0 0 {name=p3 lab=gp}
C {devices/ipin.sym} 60 -60 0 0 {name=p4 lab=gn}
C {devices/iopin.sym} 60 -400 0 1 {name=p5 lab=vdd}
C {devices/iopin.sym} 60 100 0 1 {name=p6 lab=vss}
C {devices/ipin.sym} 60 -280 0 0 {name=p7 lab=vbp}
C {symbols/pfet_06v0.sym} 240 -340 0 1 {name=Ta L=4u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 380 -340 0 0 {name=Tb L=4u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 60 -400 420 -400 {lab=vdd}
N 220 -400 220 -370 {lab=vdd}
N 200 -400 200 -340 {lab=vdd}
N 200 -340 220 -340 {lab=vdd}
N 400 -400 400 -370 {lab=vdd}
N 420 -400 420 -340 {lab=vdd}
N 420 -340 400 -340 {lab=vdd}
N 60 -280 260 -280 {lab=vbp}
N 260 -280 260 -340 {lab=vbp}
N 260 -340 360 -340 {lab=vbp}
C {symbols/pfet_06v0.sym} 200 -140 0 0 {name=Ma L=1u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 420 -140 0 1 {name=Mb L=1u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 220 -310 220 -170 {lab=sa}
N 220 -220 240 -220 {lab=sa}
N 240 -220 240 -140 {lab=sa}
N 240 -140 220 -140 {lab=sa}
N 400 -310 400 -170 {lab=sb}
N 400 -220 380 -220 {lab=sb}
N 380 -220 380 -140 {lab=sb}
N 380 -140 400 -140 {lab=sb}
C {devices/lab_wire.sym} 240 -220 0 0 {name=l8 sig_type=std_logic lab=sa}
C {devices/lab_wire.sym} 380 -220 0 1 {name=l9 sig_type=std_logic lab=sb}
N 60 -140 180 -140 {lab=gp}
N 60 -60 460 -60 {lab=gn}
N 460 -60 460 -140 {lab=gn}
N 460 -140 440 -140 {lab=gn}
N 220 -110 220 20 {lab=y}
N 220 20 520 20 {lab=y}
N 400 -110 400 -20 {lab=x}
N 400 -20 520 -20 {lab=x}
C {symbols/ppolyf_u_1k_6p0.sym} 700 -220 1 1 {name=R3 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 700 -200 700 100 {lab=vss}
C {symbols/ppolyf_u_1k_6p0.sym} 820 -220 1 1 {name=R2 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 820 -200 820 100 {lab=vss}
C {symbols/ppolyf_u_1k_6p0.sym} 940 -220 1 1 {name=R1 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 940 -200 940 100 {lab=vss}
C {symbols/ppolyf_u_1k_6p0.sym} 1060 -220 1 1 {name=R0 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 1060 -200 1060 100 {lab=vss}
N 640 -220 670 -220 {lab=sa}
C {devices/lab_pin.sym} 640 -220 0 0 {name=l10 sig_type=std_logic lab=sa}
N 730 -220 790 -220 {lab=n1}
C {devices/lab_wire.sym} 760 -220 0 1 {name=l11 sig_type=std_logic lab=n1}
N 850 -220 910 -220 {lab=n2}
C {devices/lab_wire.sym} 880 -220 0 1 {name=l12 sig_type=std_logic lab=n2}
N 970 -220 1030 -220 {lab=n3}
C {devices/lab_wire.sym} 1000 -220 0 1 {name=l13 sig_type=std_logic lab=n3}
N 1090 -220 1120 -220 {lab=sb}
C {devices/lab_pin.sym} 1120 -220 0 1 {name=l14 sig_type=std_logic lab=sb}
N 60 100 1060 100 {lab=vss}
