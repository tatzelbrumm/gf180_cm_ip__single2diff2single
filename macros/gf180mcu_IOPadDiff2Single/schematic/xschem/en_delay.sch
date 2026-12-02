v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/ipin.sym} 0 -300 0 0 {name=p0 lab=en_b}
C {devices/ipin.sym} 0 -270 0 0 {name=p1 lab=vbp}
C {devices/opin.sym} 0 -240 0 0 {name=p2 lab=en_hvd}
C {devices/opin.sym} 0 -210 0 0 {name=p3 lab=en_bd}
C {devices/iopin.sym} 0 -180 0 0 {name=p4 lab=dvdd}
C {devices/iopin.sym} 0 -150 0 0 {name=p5 lab=dvss}
C {symbols/pfet_06v0.sym} 300 -240 0 0 {name=DLP L=4u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 -210 360 -210 {lab=xs}
C {devices/lab_pin.sym} 360 -210 0 1 {name=l14 sig_type=std_logic lab=xs}
N 280 -240 240 -240 {lab=vbp}
C {devices/lab_pin.sym} 240 -240 0 0 {name=l16 sig_type=std_logic lab=vbp}
N 320 -270 360 -270 {lab=dvdd}
C {devices/lab_pin.sym} 360 -270 0 1 {name=l18 sig_type=std_logic lab=dvdd}
N 320 -240 360 -240 {lab=dvdd}
C {devices/lab_pin.sym} 360 -240 0 1 {name=l20 sig_type=std_logic lab=dvdd}
C {symbols/pfet_06v0.sym} 600 -240 0 0 {name=DIP L=0.7u W=1u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 620 -210 660 -210 {lab=x}
C {devices/lab_pin.sym} 660 -210 0 1 {name=l23 sig_type=std_logic lab=x}
N 580 -240 540 -240 {lab=en_b}
C {devices/lab_pin.sym} 540 -240 0 0 {name=l25 sig_type=std_logic lab=en_b}
N 620 -270 660 -270 {lab=xs}
C {devices/lab_pin.sym} 660 -270 0 1 {name=l27 sig_type=std_logic lab=xs}
N 620 -240 660 -240 {lab=dvdd}
C {devices/lab_pin.sym} 660 -240 0 1 {name=l29 sig_type=std_logic lab=dvdd}
C {symbols/nfet_06v0.sym} 900 -240 0 0 {name=DIN L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 920 -270 960 -270 {lab=x}
C {devices/lab_pin.sym} 960 -270 0 1 {name=l32 sig_type=std_logic lab=x}
N 880 -240 840 -240 {lab=en_b}
C {devices/lab_pin.sym} 840 -240 0 0 {name=l34 sig_type=std_logic lab=en_b}
N 920 -210 960 -210 {lab=dvss}
C {devices/lab_pin.sym} 960 -210 0 1 {name=l36 sig_type=std_logic lab=dvss}
N 920 -240 960 -240 {lab=dvss}
C {devices/lab_pin.sym} 960 -240 0 1 {name=l38 sig_type=std_logic lab=dvss}
C {symbols/nfet_06v0.sym} 1200 -240 0 0 {name=DC L=10u W=10u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1220 -270 1260 -270 {lab=dvss}
C {devices/lab_pin.sym} 1260 -270 0 1 {name=l41 sig_type=std_logic lab=dvss}
N 1180 -240 1140 -240 {lab=x}
C {devices/lab_pin.sym} 1140 -240 0 0 {name=l43 sig_type=std_logic lab=x}
N 1220 -210 1260 -210 {lab=dvss}
C {devices/lab_pin.sym} 1260 -210 0 1 {name=l45 sig_type=std_logic lab=dvss}
N 1220 -240 1260 -240 {lab=dvss}
C {devices/lab_pin.sym} 1260 -240 0 1 {name=l47 sig_type=std_logic lab=dvss}
C {symbols/pfet_06v0.sym} 1500 -240 0 0 {name=D2P L=0.7u W=1u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1520 -210 1560 -210 {lab=en_bd}
C {devices/lab_pin.sym} 1560 -210 0 1 {name=l50 sig_type=std_logic lab=en_bd}
N 1480 -240 1440 -240 {lab=x}
C {devices/lab_pin.sym} 1440 -240 0 0 {name=l52 sig_type=std_logic lab=x}
N 1520 -270 1560 -270 {lab=dvdd}
C {devices/lab_pin.sym} 1560 -270 0 1 {name=l54 sig_type=std_logic lab=dvdd}
N 1520 -240 1560 -240 {lab=dvdd}
C {devices/lab_pin.sym} 1560 -240 0 1 {name=l56 sig_type=std_logic lab=dvdd}
C {symbols/nfet_06v0.sym} 300 -40 0 0 {name=D2N L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 -70 360 -70 {lab=en_bd}
C {devices/lab_pin.sym} 360 -70 0 1 {name=l59 sig_type=std_logic lab=en_bd}
N 280 -40 240 -40 {lab=x}
C {devices/lab_pin.sym} 240 -40 0 0 {name=l61 sig_type=std_logic lab=x}
N 320 -10 360 -10 {lab=dvss}
C {devices/lab_pin.sym} 360 -10 0 1 {name=l63 sig_type=std_logic lab=dvss}
N 320 -40 360 -40 {lab=dvss}
C {devices/lab_pin.sym} 360 -40 0 1 {name=l65 sig_type=std_logic lab=dvss}
C {symbols/pfet_06v0.sym} 600 -40 0 0 {name=D3P L=0.7u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 620 -10 660 -10 {lab=en_hvd}
C {devices/lab_pin.sym} 660 -10 0 1 {name=l68 sig_type=std_logic lab=en_hvd}
N 580 -40 540 -40 {lab=en_bd}
C {devices/lab_pin.sym} 540 -40 0 0 {name=l70 sig_type=std_logic lab=en_bd}
N 620 -70 660 -70 {lab=dvdd}
C {devices/lab_pin.sym} 660 -70 0 1 {name=l72 sig_type=std_logic lab=dvdd}
N 620 -40 660 -40 {lab=dvdd}
C {devices/lab_pin.sym} 660 -40 0 1 {name=l74 sig_type=std_logic lab=dvdd}
C {symbols/nfet_06v0.sym} 900 -40 0 0 {name=D3N L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 920 -70 960 -70 {lab=en_hvd}
C {devices/lab_pin.sym} 960 -70 0 1 {name=l77 sig_type=std_logic lab=en_hvd}
N 880 -40 840 -40 {lab=en_bd}
C {devices/lab_pin.sym} 840 -40 0 0 {name=l79 sig_type=std_logic lab=en_bd}
N 920 -10 960 -10 {lab=dvss}
C {devices/lab_pin.sym} 960 -10 0 1 {name=l81 sig_type=std_logic lab=dvss}
N 920 -40 960 -40 {lab=dvss}
C {devices/lab_pin.sym} 960 -40 0 1 {name=l83 sig_type=std_logic lab=dvss}
T {en_delay (gf180mcuD, 6 V devices): drawn from netlist/source/gf180mcu_IOPadDiff2Single.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
