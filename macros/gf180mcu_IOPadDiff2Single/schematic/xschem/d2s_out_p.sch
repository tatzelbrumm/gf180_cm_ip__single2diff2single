v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 -300 0 0 {name=p0 lab=vddo}
C {devices/ipin.sym} 0 -270 0 0 {name=p1 lab=a}
C {devices/iopin.sym} 0 -240 0 0 {name=p2 lab=pad}
C {devices/opin.sym} 0 -210 0 0 {name=p3 lab=dabp}
C {symbols/pfet_06v0_dss.sym} 300 -240 0 0 {name=OP0 L=0.7u W=120u nf=2 m=1 model=pfet_06v0_dss spiceprefix=X d_sab=2.78u s_sab=0.28u ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 -210 360 -210 {lab=pad}
C {devices/lab_pin.sym} 360 -210 0 1 {name=l12 sig_type=std_logic lab=pad}
N 280 -240 240 -240 {lab=a}
C {devices/lab_pin.sym} 240 -240 0 0 {name=l14 sig_type=std_logic lab=a}
N 320 -270 360 -270 {lab=vddo}
C {devices/lab_pin.sym} 360 -270 0 1 {name=l16 sig_type=std_logic lab=vddo}
N 320 -240 360 -240 {lab=vddo}
C {devices/lab_pin.sym} 360 -240 0 1 {name=l18 sig_type=std_logic lab=vddo}
C {symbols/pfet_06v0_dss.sym} 600 -240 0 0 {name=OP1 L=0.7u W=120u nf=2 m=1 model=pfet_06v0_dss spiceprefix=X d_sab=2.78u s_sab=0.28u ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 620 -210 660 -210 {lab=pad}
C {devices/lab_pin.sym} 660 -210 0 1 {name=l21 sig_type=std_logic lab=pad}
N 580 -240 540 -240 {lab=a}
C {devices/lab_pin.sym} 540 -240 0 0 {name=l23 sig_type=std_logic lab=a}
N 620 -270 660 -270 {lab=vddo}
C {devices/lab_pin.sym} 660 -270 0 1 {name=l25 sig_type=std_logic lab=vddo}
N 620 -240 660 -240 {lab=vddo}
C {devices/lab_pin.sym} 660 -240 0 1 {name=l27 sig_type=std_logic lab=vddo}
C {symbols/pfet_06v0_dss.sym} 900 -240 0 0 {name=OP2 L=0.7u W=120u nf=2 m=1 model=pfet_06v0_dss spiceprefix=X d_sab=2.78u s_sab=0.28u ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 920 -210 960 -210 {lab=pad}
C {devices/lab_pin.sym} 960 -210 0 1 {name=l30 sig_type=std_logic lab=pad}
N 880 -240 840 -240 {lab=a}
C {devices/lab_pin.sym} 840 -240 0 0 {name=l32 sig_type=std_logic lab=a}
N 920 -270 960 -270 {lab=vddo}
C {devices/lab_pin.sym} 960 -270 0 1 {name=l34 sig_type=std_logic lab=vddo}
N 920 -240 960 -240 {lab=vddo}
C {devices/lab_pin.sym} 960 -240 0 1 {name=l36 sig_type=std_logic lab=vddo}
C {symbols/pfet_06v0_dss.sym} 1200 -240 0 0 {name=OP3 L=0.7u W=120u nf=2 m=1 model=pfet_06v0_dss spiceprefix=X d_sab=2.78u s_sab=0.28u ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1220 -210 1260 -210 {lab=pad}
C {devices/lab_pin.sym} 1260 -210 0 1 {name=l39 sig_type=std_logic lab=pad}
N 1180 -240 1140 -240 {lab=a}
C {devices/lab_pin.sym} 1140 -240 0 0 {name=l41 sig_type=std_logic lab=a}
N 1220 -270 1260 -270 {lab=vddo}
C {devices/lab_pin.sym} 1260 -270 0 1 {name=l43 sig_type=std_logic lab=vddo}
N 1220 -240 1260 -240 {lab=vddo}
C {devices/lab_pin.sym} 1260 -240 0 1 {name=l45 sig_type=std_logic lab=vddo}
C {symbols/pfet_06v0_dss.sym} 1500 -240 0 0 {name=OP4 L=0.7u W=120u nf=2 m=1 model=pfet_06v0_dss spiceprefix=X d_sab=2.78u s_sab=0.28u ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1520 -210 1560 -210 {lab=pad}
C {devices/lab_pin.sym} 1560 -210 0 1 {name=l48 sig_type=std_logic lab=pad}
N 1480 -240 1440 -240 {lab=a}
C {devices/lab_pin.sym} 1440 -240 0 0 {name=l50 sig_type=std_logic lab=a}
N 1520 -270 1560 -270 {lab=vddo}
C {devices/lab_pin.sym} 1560 -270 0 1 {name=l52 sig_type=std_logic lab=vddo}
N 1520 -240 1560 -240 {lab=vddo}
C {devices/lab_pin.sym} 1560 -240 0 1 {name=l54 sig_type=std_logic lab=vddo}
C {symbols/pfet_06v0_dss.sym} 300 -40 0 0 {name=RP1 L=0.7u W=120u nf=2 m=1 model=pfet_06v0_dss spiceprefix=X d_sab=2.78u s_sab=0.28u ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 -10 360 -10 {lab=dabp}
C {devices/lab_pin.sym} 360 -10 0 1 {name=l57 sig_type=std_logic lab=dabp}
N 280 -40 240 -40 {lab=dabp}
C {devices/lab_pin.sym} 240 -40 0 0 {name=l59 sig_type=std_logic lab=dabp}
N 320 -70 360 -70 {lab=vddo}
C {devices/lab_pin.sym} 360 -70 0 1 {name=l61 sig_type=std_logic lab=vddo}
N 320 -40 360 -40 {lab=vddo}
C {devices/lab_pin.sym} 360 -40 0 1 {name=l63 sig_type=std_logic lab=vddo}
T {d2s_out_p (gf180mcuD, 6 V devices): drawn from netlist/source/d2s_out.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
