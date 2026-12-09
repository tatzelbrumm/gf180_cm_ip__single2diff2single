v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {d2s_sp2k: 2 kOhm protection stage in front of CMA / CMB (2 instances)} 0 -475 0 0 0.45 0.45 {}
T {XR0 ppolyf_u_1k_6p0 2u x 4u (body on vss = DVSS: the p-substrate, layout back-annotation item 2);} 0 -430 0 0 0.25 0.25 {}
T {D0 diode_pd2nw_06v0 core -> vdd, D1 diode_nd2ps_06v0 vss -> core (2 um x 1 um each).} 0 -405 0 0 0.25 0.25 {}
T {Netlist reference: ../../netlist/source/gf180mcu_IOPadDiff2Single.spice (.subckt d2s_sp2k); placement after the IHP sheet of the same cell.} 0 -380 0 0 0.25 0.25 {}
C {devices/iopin.sym} 560 -100 0 0 {name=p1 lab=core}
C {devices/iopin.sym} 60 -300 0 1 {name=p2 lab=vdd}
C {devices/iopin.sym} 60 100 0 1 {name=p3 lab=vss}
C {devices/iopin.sym} 60 -100 0 1 {name=p4 lab=pad}
N 60 -300 360 -300 {lab=vdd}
N 60 100 360 100 {lab=vss}
C {symbols/ppolyf_u_1k_6p0.sym} 220 -100 1 1 {name=R0 W=2u L=4u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 60 -100 190 -100 {lab=pad}
N 250 -100 560 -100 {lab=core}
N 220 -80 220 100 {lab=vss}
C {symbols/diode_pd2nw_06v0.sym} 360 -200 2 0 {name=D0 model=diode_pd2nw_06v0 r_w=1u r_l=2u m=1}
N 360 -230 360 -300 {lab=vdd}
N 360 -170 360 -100 {lab=core}
C {symbols/diode_nd2ps_06v0.sym} 360 0 2 0 {name=D1 model=diode_nd2ps_06v0 r_w=1u r_l=2u m=1}
N 360 -30 360 -100 {lab=core}
N 360 30 360 100 {lab=vss}
