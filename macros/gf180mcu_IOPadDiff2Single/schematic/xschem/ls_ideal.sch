v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/ipin.sym} 0 -300 0 0 {name=p0 lab=in}
C {devices/opin.sym} 0 -270 0 0 {name=p1 lab=out}
C {devices/iopin.sym} 0 -240 0 0 {name=p2 lab=vdd}
C {devices/iopin.sym} 0 -210 0 0 {name=p3 lab=vss}
C {devices/iopin.sym} 0 -180 0 0 {name=p4 lab=dvdd}
C {devices/iopin.sym} 0 -150 0 0 {name=p5 lab=dvss}
C {devices/bsource.sym} 300 -240 0 0 {name=BLS VAR=V FUNC="v(dvdd,dvss) * 0.5 * (1 + tanh(40 * (v(in,vss) - 0.5 * v(vdd,vss))))"}
N 300 -270 340 -270 {lab=out}
C {devices/lab_pin.sym} 340 -270 0 1 {name=l14 sig_type=std_logic lab=out}
N 300 -210 340 -210 {lab=dvss}
C {devices/lab_pin.sym} 340 -210 0 1 {name=l16 sig_type=std_logic lab=dvss}
T {ls_ideal (gf180mcuD, 6 V devices): drawn from netlist/source/gf180mcu_IOPadDiff2Single.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
