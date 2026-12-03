v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {en_delay: delayed release of the clamps SA / SB / SABP / SABN (gf180 only)} 0 -620 0 0 0.45 0.45 {}
T {Disabled (en_b high): XDIN pulls x low at once, en_bd high, en_hvd low. Enabled: XDLP (1/10 of BP on vbp) charges} 0 -575 0 0 0.25 0.25 {}
T {the gate of XDC (nfet 10u x 10u, about 0.3 pF) through XDIP, so the clamps let go after the bias tree runs;} 0 -550 0 0 0.25 0.25 {}
T {XD2 / XD3 square the ramp. All on the ring DVDD / DVSS.} 0 -525 0 0 0.25 0.25 {}
T {Netlist reference: ../../netlist/source/gf180mcu_IOPadDiff2Single.spice (.subckt en_delay); placement after the IHP sheet of the same cell.} 0 -500 0 0 0.25 0.25 {}
C {devices/ipin.sym} 60 -140 0 0 {name=p1 lab=en_b}
C {devices/ipin.sym} 60 -320 0 0 {name=p2 lab=vbp}
C {devices/opin.sym} 1400 -160 0 0 {name=p3 lab=en_hvd}
C {devices/opin.sym} 1400 100 0 0 {name=p4 lab=en_bd}
C {devices/iopin.sym} 60 -400 0 1 {name=p5 lab=dvdd}
C {devices/iopin.sym} 60 200 0 1 {name=p6 lab=dvss}
N 60 -400 1310 -400 {lab=dvdd}
N 60 200 1310 200 {lab=dvss}
C {symbols/pfet_06v0.sym} 280 -320 0 0 {name=DLP L=4u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 280 -200 0 0 {name=DIP L=0.7u W=1u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 280 -80 0 0 {name=DIN L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 300 -350 300 -400 {lab=dvdd}
N 300 -320 430 -320 {lab=dvdd}
N 300 -200 430 -200 {lab=dvdd}
N 430 -200 430 -400 {lab=dvdd}
N 300 -290 300 -230 {lab=xs}
C {devices/lab_wire.sym} 300 -260 0 1 {name=l7 sig_type=std_logic lab=xs}
N 300 -170 300 -110 {lab=x}
N 300 -50 300 200 {lab=dvss}
N 300 -80 430 -80 {lab=dvss}
N 430 -80 430 200 {lab=dvss}
N 60 -320 260 -320 {lab=vbp}
N 60 -140 220 -140 {lab=en_b}
N 260 -200 220 -200 {lab=en_b}
N 220 -200 220 -80 {lab=en_b}
N 220 -80 260 -80 {lab=en_b}
N 300 -140 500 -140 {lab=x}
C {devices/lab_wire.sym} 380 -140 0 1 {name=l8 sig_type=std_logic lab=x}
C {symbols/nfet_06v0.sym} 520 -140 0 0 {name=DC L=10u W=10u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 540 -170 670 -170 {lab=dvss}
N 670 -170 670 200 {lab=dvss}
N 540 -140 670 -140 {lab=dvss}
N 540 -110 670 -110 {lab=dvss}
N 480 -140 480 -250 {lab=x}
N 480 -250 840 -250 {lab=x}
C {symbols/pfet_06v0.sym} 880 -280 0 0 {name=D2P L=0.7u W=1u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 880 -40 0 0 {name=D2N L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 900 -310 900 -400 {lab=dvdd}
N 900 -280 1030 -280 {lab=dvdd}
N 1030 -280 1030 -400 {lab=dvdd}
N 900 -10 900 200 {lab=dvss}
N 900 -40 1030 -40 {lab=dvss}
N 1030 -40 1030 200 {lab=dvss}
N 900 -250 900 -70 {lab=en_bd}
N 860 -280 840 -280 {lab=x}
N 840 -280 840 -40 {lab=x}
N 840 -40 860 -40 {lab=x}
C {symbols/pfet_06v0.sym} 1160 -280 0 0 {name=D3P L=0.7u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1160 -40 0 0 {name=D3N L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1180 -310 1180 -400 {lab=dvdd}
N 1180 -280 1310 -280 {lab=dvdd}
N 1310 -280 1310 -400 {lab=dvdd}
N 1180 -10 1180 200 {lab=dvss}
N 1180 -40 1310 -40 {lab=dvss}
N 1310 -40 1310 200 {lab=dvss}
N 1180 -250 1180 -70 {lab=en_hvd}
N 1140 -280 1120 -280 {lab=en_bd}
N 1120 -280 1120 -40 {lab=en_bd}
N 1120 -40 1140 -40 {lab=en_bd}
N 900 -160 1120 -160 {lab=en_bd}
N 1060 -160 1060 100 {lab=en_bd}
N 1060 100 1400 100 {lab=en_bd}
N 1180 -160 1400 -160 {lab=en_hvd}
