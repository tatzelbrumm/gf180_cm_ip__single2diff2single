v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 -300 0 0 {name=p0 lab=pad}
C {devices/opin.sym} 0 -270 0 0 {name=p1 lab=ana}
C {devices/iopin.sym} 0 -240 0 0 {name=p2 lab=dvdd}
C {devices/iopin.sym} 0 -210 0 0 {name=p3 lab=dvss}
C {symbols/ppolyf_u.sym} 300 -240 0 0 {name=R206 W=2.5u L=2.8u model=ppolyf_u spiceprefix=X m=1}
N 300 -210 340 -210 {lab=pad}
C {devices/lab_pin.sym} 340 -210 0 1 {name=l12 sig_type=std_logic lab=pad}
N 300 -270 340 -270 {lab=ana}
C {devices/lab_pin.sym} 340 -270 0 1 {name=l14 sig_type=std_logic lab=ana}
N 280 -240 240 -240 {lab=dvdd}
C {devices/lab_pin.sym} 240 -240 0 0 {name=l16 sig_type=std_logic lab=dvdd}
C {symbols/ppolyf_u.sym} 600 -240 0 0 {name=R207 W=2.5u L=2.8u model=ppolyf_u spiceprefix=X m=1}
N 600 -210 640 -210 {lab=pad}
C {devices/lab_pin.sym} 640 -210 0 1 {name=l19 sig_type=std_logic lab=pad}
N 600 -270 640 -270 {lab=ana}
C {devices/lab_pin.sym} 640 -270 0 1 {name=l21 sig_type=std_logic lab=ana}
N 580 -240 540 -240 {lab=dvdd}
C {devices/lab_pin.sym} 540 -240 0 0 {name=l23 sig_type=std_logic lab=dvdd}
C {symbols/ppolyf_u.sym} 900 -240 0 0 {name=R209 W=2.5u L=2.8u model=ppolyf_u spiceprefix=X m=1}
N 900 -210 940 -210 {lab=pad}
C {devices/lab_pin.sym} 940 -210 0 1 {name=l26 sig_type=std_logic lab=pad}
N 900 -270 940 -270 {lab=ana}
C {devices/lab_pin.sym} 940 -270 0 1 {name=l28 sig_type=std_logic lab=ana}
N 880 -240 840 -240 {lab=dvdd}
C {devices/lab_pin.sym} 840 -240 0 0 {name=l30 sig_type=std_logic lab=dvdd}
C {symbols/ppolyf_u.sym} 1200 -240 0 0 {name=R1 W=2.5u L=2.8u model=ppolyf_u spiceprefix=X m=1}
N 1200 -210 1240 -210 {lab=pad}
C {devices/lab_pin.sym} 1240 -210 0 1 {name=l33 sig_type=std_logic lab=pad}
N 1200 -270 1240 -270 {lab=ana}
C {devices/lab_pin.sym} 1240 -270 0 1 {name=l35 sig_type=std_logic lab=ana}
N 1180 -240 1140 -240 {lab=dvdd}
C {devices/lab_pin.sym} 1140 -240 0 0 {name=l37 sig_type=std_logic lab=dvdd}
C {symbols/diode_nd2ps_06v0.sym} 1500 -240 0 0 {name=D3 model=diode_nd2ps_06v0 r_w=1u r_l=20u m=2}
N 1500 -270 1540 -270 {lab=dvss}
C {devices/lab_pin.sym} 1540 -270 0 1 {name=l40 sig_type=std_logic lab=dvss}
N 1500 -210 1540 -210 {lab=ana}
C {devices/lab_pin.sym} 1540 -210 0 1 {name=l42 sig_type=std_logic lab=ana}
C {symbols/diode_pd2nw_06v0.sym} 300 -40 0 0 {name=D2 model=diode_pd2nw_06v0 r_w=1u r_l=20u m=2}
N 300 -70 340 -70 {lab=ana}
C {devices/lab_pin.sym} 340 -70 0 1 {name=l45 sig_type=std_logic lab=ana}
N 300 -10 340 -10 {lab=dvdd}
C {devices/lab_pin.sym} 340 -10 0 1 {name=l47 sig_type=std_logic lab=dvdd}
T {pad_cdm_block (gf180mcuD, 6 V devices): drawn from netlist/source/gf180mcu_IOPadDiff2Single.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
