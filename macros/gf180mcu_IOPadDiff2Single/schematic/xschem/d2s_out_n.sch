v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 -300 0 0 {name=p0 lab=vsso}
C {devices/ipin.sym} 0 -270 0 0 {name=p1 lab=b}
C {devices/iopin.sym} 0 -240 0 0 {name=p2 lab=pad}
C {devices/opin.sym} 0 -210 0 0 {name=p3 lab=dabn}
C {symbols/nfet_06v0_dss.sym} 300 -240 0 0 {name=ON0 L=0.8u W=74u nf=2 m=1 model=nfet_06v0_dss spiceprefix=X d_sab=3.78u s_sab=0.28u ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 -270 360 -270 {lab=pad}
C {devices/lab_pin.sym} 360 -270 0 1 {name=l12 sig_type=std_logic lab=pad}
N 280 -240 240 -240 {lab=b}
C {devices/lab_pin.sym} 240 -240 0 0 {name=l14 sig_type=std_logic lab=b}
N 320 -210 360 -210 {lab=vsso}
C {devices/lab_pin.sym} 360 -210 0 1 {name=l16 sig_type=std_logic lab=vsso}
N 320 -240 360 -240 {lab=vsso}
C {devices/lab_pin.sym} 360 -240 0 1 {name=l18 sig_type=std_logic lab=vsso}
C {symbols/nfet_06v0_dss.sym} 600 -240 0 0 {name=ON1 L=0.8u W=74u nf=2 m=1 model=nfet_06v0_dss spiceprefix=X d_sab=3.78u s_sab=0.28u ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 620 -270 660 -270 {lab=pad}
C {devices/lab_pin.sym} 660 -270 0 1 {name=l21 sig_type=std_logic lab=pad}
N 580 -240 540 -240 {lab=b}
C {devices/lab_pin.sym} 540 -240 0 0 {name=l23 sig_type=std_logic lab=b}
N 620 -210 660 -210 {lab=vsso}
C {devices/lab_pin.sym} 660 -210 0 1 {name=l25 sig_type=std_logic lab=vsso}
N 620 -240 660 -240 {lab=vsso}
C {devices/lab_pin.sym} 660 -240 0 1 {name=l27 sig_type=std_logic lab=vsso}
C {symbols/nfet_06v0_dss.sym} 900 -240 0 0 {name=ON2 L=0.8u W=74u nf=2 m=1 model=nfet_06v0_dss spiceprefix=X d_sab=3.78u s_sab=0.28u ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 920 -270 960 -270 {lab=pad}
C {devices/lab_pin.sym} 960 -270 0 1 {name=l30 sig_type=std_logic lab=pad}
N 880 -240 840 -240 {lab=b}
C {devices/lab_pin.sym} 840 -240 0 0 {name=l32 sig_type=std_logic lab=b}
N 920 -210 960 -210 {lab=vsso}
C {devices/lab_pin.sym} 960 -210 0 1 {name=l34 sig_type=std_logic lab=vsso}
N 920 -240 960 -240 {lab=vsso}
C {devices/lab_pin.sym} 960 -240 0 1 {name=l36 sig_type=std_logic lab=vsso}
C {symbols/nfet_06v0_dss.sym} 1200 -240 0 0 {name=RN1 L=0.8u W=74u nf=2 m=1 model=nfet_06v0_dss spiceprefix=X d_sab=3.78u s_sab=0.28u ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1220 -270 1260 -270 {lab=dabn}
C {devices/lab_pin.sym} 1260 -270 0 1 {name=l39 sig_type=std_logic lab=dabn}
N 1180 -240 1140 -240 {lab=dabn}
C {devices/lab_pin.sym} 1140 -240 0 0 {name=l41 sig_type=std_logic lab=dabn}
N 1220 -210 1260 -210 {lab=vsso}
C {devices/lab_pin.sym} 1260 -210 0 1 {name=l43 sig_type=std_logic lab=vsso}
N 1220 -240 1260 -240 {lab=vsso}
C {devices/lab_pin.sym} 1260 -240 0 1 {name=l45 sig_type=std_logic lab=vsso}
T {d2s_out_n (gf180mcuD, 6 V devices): drawn from netlist/source/d2s_out.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
