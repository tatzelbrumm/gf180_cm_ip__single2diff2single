v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {std_mux4_2: gf180mcu_as_sc_mcu7t3v3__mux4_2 with its well tap tap_2 (glue library, macros/glue/scripts/make_std_macro.py)} -200 -200 0 0 0.3 0.3 {}
C {mux4_2_portfix.sym} 0 0 0 0 {name=x1 VDD=VDD VNW=VDD VPW=VSS VSS=VSS prefix=gf180mcu_as_sc_mcu7t3v3__ }
C {tap_2.sym} -150 -100 0 0 {name=x0 VDD=VDD VSS=VSS prefix=gf180mcu_as_sc_mcu7t3v3__ }
C {iopin.sym} -200 120 0 0 {name=p_vdd lab=VDD}
C {iopin.sym} -200 150 0 0 {name=p_vss lab=VSS}
C {ipin.sym} -40 -60 0 0 {name=p1 lab=A}
C {ipin.sym} -40 -20 0 0 {name=p2 lab=B}
C {ipin.sym} -40 20 0 0 {name=p3 lab=C}
C {ipin.sym} -40 60 0 0 {name=p4 lab=D}
C {ipin.sym} -40 100 0 0 {name=p5 lab=S0}
C {ipin.sym} -40 130 0 0 {name=p6 lab=S1}
C {opin.sym} 40 0 0 0 {name=p7 lab=Y}
