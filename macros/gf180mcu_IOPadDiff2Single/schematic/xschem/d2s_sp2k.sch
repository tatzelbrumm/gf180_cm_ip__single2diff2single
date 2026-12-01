v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/opin.sym} 0 -300 0 0 {name=p0 lab=core}
C {devices/iopin.sym} 0 -270 0 0 {name=p1 lab=vdd}
C {devices/iopin.sym} 0 -240 0 0 {name=p2 lab=vss}
C {devices/iopin.sym} 0 -210 0 0 {name=p3 lab=pad}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -240 0 0 {name=R0 W=2u L=4u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 300 -210 340 -210 {lab=pad}
C {devices/lab_pin.sym} 340 -210 0 1 {name=l12 sig_type=std_logic lab=pad}
N 300 -270 340 -270 {lab=core}
C {devices/lab_pin.sym} 340 -270 0 1 {name=l14 sig_type=std_logic lab=core}
N 280 -240 240 -240 {lab=vdd}
C {devices/lab_pin.sym} 240 -240 0 0 {name=l16 sig_type=std_logic lab=vdd}
C {symbols/diode_nd2ps_06v0.sym} 600 -240 0 0 {name=D1 model=diode_nd2ps_06v0 r_w=1u r_l=2u m=1}
N 600 -270 640 -270 {lab=vss}
C {devices/lab_pin.sym} 640 -270 0 1 {name=l19 sig_type=std_logic lab=vss}
N 600 -210 640 -210 {lab=core}
C {devices/lab_pin.sym} 640 -210 0 1 {name=l21 sig_type=std_logic lab=core}
C {symbols/diode_pd2nw_06v0.sym} 900 -240 0 0 {name=D0 model=diode_pd2nw_06v0 r_w=1u r_l=2u m=1}
N 900 -270 940 -270 {lab=core}
C {devices/lab_pin.sym} 940 -270 0 1 {name=l24 sig_type=std_logic lab=core}
N 900 -210 940 -210 {lab=vdd}
C {devices/lab_pin.sym} 940 -210 0 1 {name=l26 sig_type=std_logic lab=vdd}
T {d2s_sp2k (gf180mcuD, 6 V devices): drawn from netlist/source/gf180mcu_IOPadDiff2Single.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
