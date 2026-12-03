v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/opin.sym} 0 -300 0 0 {name=p0 lab=x}
C {devices/opin.sym} 0 -270 0 0 {name=p1 lab=y}
C {devices/ipin.sym} 0 -240 0 0 {name=p2 lab=gp}
C {devices/ipin.sym} 0 -210 0 0 {name=p3 lab=gn}
C {devices/iopin.sym} 0 -180 0 0 {name=p4 lab=vdd}
C {devices/iopin.sym} 0 -150 0 0 {name=p5 lab=vss}
C {devices/ipin.sym} 0 -120 0 0 {name=p6 lab=vbp}
C {symbols/pfet_06v0.sym} 300 -240 0 0 {name=Ta L=4u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 -210 360 -210 {lab=sa}
C {devices/lab_pin.sym} 360 -210 0 1 {name=l15 sig_type=std_logic lab=sa}
N 280 -240 240 -240 {lab=vbp}
C {devices/lab_pin.sym} 240 -240 0 0 {name=l17 sig_type=std_logic lab=vbp}
N 320 -270 360 -270 {lab=vdd}
C {devices/lab_pin.sym} 360 -270 0 1 {name=l19 sig_type=std_logic lab=vdd}
N 320 -240 360 -240 {lab=vdd}
C {devices/lab_pin.sym} 360 -240 0 1 {name=l21 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 600 -240 0 0 {name=Tb L=4u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 620 -210 660 -210 {lab=sb}
C {devices/lab_pin.sym} 660 -210 0 1 {name=l24 sig_type=std_logic lab=sb}
N 580 -240 540 -240 {lab=vbp}
C {devices/lab_pin.sym} 540 -240 0 0 {name=l26 sig_type=std_logic lab=vbp}
N 620 -270 660 -270 {lab=vdd}
C {devices/lab_pin.sym} 660 -270 0 1 {name=l28 sig_type=std_logic lab=vdd}
N 620 -240 660 -240 {lab=vdd}
C {devices/lab_pin.sym} 660 -240 0 1 {name=l30 sig_type=std_logic lab=vdd}
C {symbols/ppolyf_u_1k_6p0.sym} 900 -240 0 0 {name=R3 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 900 -210 940 -210 {lab=sa}
C {devices/lab_pin.sym} 940 -210 0 1 {name=l33 sig_type=std_logic lab=sa}
N 900 -270 940 -270 {lab=n1}
C {devices/lab_pin.sym} 940 -270 0 1 {name=l35 sig_type=std_logic lab=n1}
N 880 -240 840 -240 {lab=vss}
C {devices/lab_pin.sym} 840 -240 0 0 {name=l37 sig_type=std_logic lab=vss}
C {symbols/ppolyf_u_1k_6p0.sym} 1200 -240 0 0 {name=R2 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 1200 -210 1240 -210 {lab=n1}
C {devices/lab_pin.sym} 1240 -210 0 1 {name=l40 sig_type=std_logic lab=n1}
N 1200 -270 1240 -270 {lab=n2}
C {devices/lab_pin.sym} 1240 -270 0 1 {name=l42 sig_type=std_logic lab=n2}
N 1180 -240 1140 -240 {lab=vss}
C {devices/lab_pin.sym} 1140 -240 0 0 {name=l44 sig_type=std_logic lab=vss}
C {symbols/ppolyf_u_1k_6p0.sym} 1500 -240 0 0 {name=R1 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 1500 -210 1540 -210 {lab=n2}
C {devices/lab_pin.sym} 1540 -210 0 1 {name=l47 sig_type=std_logic lab=n2}
N 1500 -270 1540 -270 {lab=n3}
C {devices/lab_pin.sym} 1540 -270 0 1 {name=l49 sig_type=std_logic lab=n3}
N 1480 -240 1440 -240 {lab=vss}
C {devices/lab_pin.sym} 1440 -240 0 0 {name=l51 sig_type=std_logic lab=vss}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -40 0 0 {name=R0 W=1u L=36.3u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 300 -10 340 -10 {lab=n3}
C {devices/lab_pin.sym} 340 -10 0 1 {name=l54 sig_type=std_logic lab=n3}
N 300 -70 340 -70 {lab=sb}
C {devices/lab_pin.sym} 340 -70 0 1 {name=l56 sig_type=std_logic lab=sb}
N 280 -40 240 -40 {lab=vss}
C {devices/lab_pin.sym} 240 -40 0 0 {name=l58 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 600 -40 0 0 {name=Ma L=1u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 620 -10 660 -10 {lab=y}
C {devices/lab_pin.sym} 660 -10 0 1 {name=l61 sig_type=std_logic lab=y}
N 580 -40 540 -40 {lab=gp}
C {devices/lab_pin.sym} 540 -40 0 0 {name=l63 sig_type=std_logic lab=gp}
N 620 -70 660 -70 {lab=sa}
C {devices/lab_pin.sym} 660 -70 0 1 {name=l65 sig_type=std_logic lab=sa}
N 620 -40 660 -40 {lab=sa}
C {devices/lab_pin.sym} 660 -40 0 1 {name=l67 sig_type=std_logic lab=sa}
C {symbols/pfet_06v0.sym} 900 -40 0 0 {name=Mb L=1u W=20u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 920 -10 960 -10 {lab=x}
C {devices/lab_pin.sym} 960 -10 0 1 {name=l70 sig_type=std_logic lab=x}
N 880 -40 840 -40 {lab=gn}
C {devices/lab_pin.sym} 840 -40 0 0 {name=l72 sig_type=std_logic lab=gn}
N 920 -70 960 -70 {lab=sb}
C {devices/lab_pin.sym} 960 -70 0 1 {name=l74 sig_type=std_logic lab=sb}
N 920 -40 960 -40 {lab=sb}
C {devices/lab_pin.sym} 960 -40 0 1 {name=l76 sig_type=std_logic lab=sb}
T {d2s_unit_r2 (gf180mcuD, 6 V devices): drawn from netlist/source/units.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
