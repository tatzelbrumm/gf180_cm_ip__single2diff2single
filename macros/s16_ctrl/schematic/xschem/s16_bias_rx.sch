v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
N 60 -200 560 -200 {lab=vdd}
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
N 460 60 500 60 {lab=vss}
N 500 60 500 200 {lab=vss}
N 460 90 460 110 {lab=n2}
N 60 60 420 60 {lab=en}
N 240 -140 240 60 {lab=en}
N 240 -140 280 -140 {lab=en}
N 460 -110 460 -70 {lab=vpg}
N 500 -140 540 -140 {lab=vpg}
N 540 -140 540 -90 {lab=vpg}
N 460 -90 540 -90 {lab=vpg}
N 320 -110 320 -90 {lab=vpg}
N 320 -90 460 -90 {lab=vpg}
N 540 -90 800 -90 {lab=vpg}
N 460 -10 460 30 {lab=vpc}
N 500 -40 540 -40 {lab=vpc}
N 540 -40 540 0 {lab=vpc}
N 460 0 540 0 {lab=vpc}
N 540 0 800 0 {lab=vpc}
N 460 -40 420 -40 {lab=vdd}
N 420 -40 420 -140 {lab=vdd}
N 460 -170 460 -200 {lab=vdd}
N 460 -140 420 -140 {lab=vdd}
N 420 -140 420 -200 {lab=vdd}
N 320 -170 320 -200 {lab=vdd}
N 320 -140 360 -140 {lab=vdd}
N 360 -140 360 -200 {lab=vdd}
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

C {symbols/nfet_06v0.sym} 440 60 0 0 {name=MSN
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

C {symbols/pfet_06v0.sym} 480 -140 0 1 {name=MPR
L=4u
W=24u
nf=4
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

C {symbols/pfet_06v0.sym} 480 -40 0 1 {name=MPRC
L=1u
W=12u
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
C {devices/ipin.sym} 60 60 0 0 {name=p2 lab=en}
C {devices/iopin.sym} 60 80 0 1 {name=p3 lab=iin}
C {devices/opin.sym} 800 -90 0 0 {name=p4 lab=vpg}
C {devices/opin.sym} 800 0 0 0 {name=p6 lab=vpc}
C {devices/iopin.sym} 60 200 0 1 {name=p5 lab=vss}
C {devices/lab_wire.sym} 460 100 0 1 {name=l2 sig_type=std_logic lab=n2}
T {s16_bias_rx: bias current receiver (harness ibias0 / ibias1, or the external current line), 5 V domain
iin: the current sourced into the slot sinks into the NMOS diode MN1; MN2 mirrors it 1:1 into the stacked
PMOS diodes MPR (24u/4u nf 4) and MPRC (12u/1u nf 2), which set the gate lines vpg / vpc for the 1:1 cascoded
PMOS legs in bias_dist_pd (same sizes as a bandgap leg: PB / PBC). Each selected leg carries its own copy.
en (5 V, from s16_ls5) high: MSN on, MSP off. en low: MSN open, MSP pulls vpg to vdd -> every leg off.
MN1 always loads iin (a diode to vss), enabled or not.} 60 -460 0 0 0.3 0.3 {}
