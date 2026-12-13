v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
N 60 -200 700 -200 {lab=vdd}
N 60 200 500 200 {lab=vss}
N 60 80 280 80 {lab=iin}
N 280 80 280 110 {lab=iin}
N 280 80 370 80 {lab=iin}
N 370 80 370 140 {lab=iin}
N 320 140 420 140 {lab=iin}
N 280 170 280 200 {lab=vss}
N 280 140 240 140 {lab=vss}
N 240 140 240 200 {lab=vss}
N 460 170 460 200 {lab=vss}
N 460 140 500 140 {lab=vss}
N 460 20 500 20 {lab=vss}
N 500 20 500 200 {lab=vss}
N 460 50 460 110 {lab=n2}
N 60 20 420 20 {lab=en}
N 240 -140 240 20 {lab=en}
N 240 -140 280 -140 {lab=en}
N 460 -110 460 -10 {lab=p1}
N 460 -80 560 -80 {lab=p1}
N 560 -80 560 -140 {lab=p1}
N 500 -140 620 -140 {lab=p1}
N 320 -110 320 -80 {lab=p1}
N 320 -80 460 -80 {lab=p1}
N 460 -170 460 -200 {lab=vdd}
N 460 -140 420 -140 {lab=vdd}
N 420 -140 420 -200 {lab=vdd}
N 660 -170 660 -200 {lab=vdd}
N 660 -140 700 -140 {lab=vdd}
N 700 -140 700 -200 {lab=vdd}
N 320 -170 320 -200 {lab=vdd}
N 320 -140 360 -140 {lab=vdd}
N 360 -140 360 -200 {lab=vdd}
N 660 -110 660 0 {lab=iout}
N 660 0 800 0 {lab=iout}
C {symbols/nfet_06v0.sym} 300 140 0 1 {name=MN1
L=6u
W=6u
nf=1
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'"
nrs="'0.18u / W'"
sa=0
sb=0
sd=0
model=nfet_06v0
spiceprefix=X}

C {symbols/nfet_06v0.sym} 440 140 0 0 {name=MN2
L=6u
W=6u
nf=1
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'"
nrs="'0.18u / W'"
sa=0
sb=0
sd=0
model=nfet_06v0
spiceprefix=X}

C {symbols/nfet_06v0.sym} 440 20 0 0 {name=MSN
L=1u
W=1u
nf=1
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'"
nrs="'0.18u / W'"
sa=0
sb=0
sd=0
model=nfet_06v0
spiceprefix=X}

C {symbols/pfet_06v0.sym} 480 -140 0 1 {name=MP1
L=4u
W=20u
nf=2
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'"
nrs="'0.18u / W'"
sa=0
sb=0
sd=0
model=pfet_06v0
spiceprefix=X}

C {symbols/pfet_06v0.sym} 640 -140 0 0 {name=MP2
L=4u
W=20u
nf=2
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'"
nrs="'0.18u / W'"
sa=0
sb=0
sd=0
model=pfet_06v0
spiceprefix=X}

C {symbols/pfet_06v0.sym} 300 -140 0 0 {name=MSP
L=1u
W=1u
nf=1
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'"
nrs="'0.18u / W'"
sa=0
sb=0
sd=0
model=pfet_06v0
spiceprefix=X}

C {devices/iopin.sym} 60 -200 0 1 {name=p1 lab=vdd}
C {devices/ipin.sym} 60 20 0 0 {name=p2 lab=en}
C {devices/iopin.sym} 60 80 0 1 {name=p3 lab=iin}
C {devices/iopin.sym} 800 0 0 0 {name=p4 lab=iout}
C {devices/iopin.sym} 60 200 0 1 {name=p5 lab=vss}
C {devices/lab_wire.sym} 520 -80 0 0 {name=l1 sig_type=std_logic lab=p1}
C {devices/lab_wire.sym} 460 80 0 1 {name=l2 sig_type=std_logic lab=n2}
T {s16_bias_rx: harness / external bias current receiver (5 V domain)
iin: the current sourced into the slot (harness ibias0/1, or the external
current line) sinks into the NMOS diode MN1; MN2 mirrors it 1:1, and the
PMOS mirror MP1/MP2 sources it from vdd out of iout into the consumer's
NMOS input diode (s2d/d2s iref, irb), through the switch-matrix xgates.
en (5 V, from s16_ls5) high: MSN on, MSP off -> iout = I(iin).
en low: MSN opens the mirror leg, MSP pulls p1 to vdd -> MP2 off.
MN1 always loads iin (a diode to vss), enabled or not.} 60 -460 0 0 0.3 0.3 {}
