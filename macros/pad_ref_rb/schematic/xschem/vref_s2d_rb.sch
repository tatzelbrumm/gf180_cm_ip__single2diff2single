v {xschem version=3.4.5 file_version=1.2}
C {devices/iopin.sym} 100 -720 0 1 {name=p0
lab=vdd}
C {devices/iopin.sym} 100 -100 0 1 {name=p1
lab=vss}
C {devices/ipin.sym} 100 -300 0 0 {name=p2
lab=ni}
C {devices/ipin.sym} 100 -630 0 0 {name=p3
lab=vbnc}
C {devices/opin.sym} 1020 -460 0 0 {name=p4
lab=vref}
C {devices/ipin.sym} 100 -360 0 0 {name=p5
lab=en_b}
G {}
K {}
V {}
S {}
F {}
E {}
P 10 5 265 -595 975 -595 975 -430 265 -430 265 -595 {dash=6}
P 10 5 450 -270 570 -270 570 -140 450 -140 450 -270 {dash=6}
P 10 5 165 -270 440 -270 440 -140 165 -140 165 -270 {dash=6}
T {[1] x-node replica} 884 -618.5 0 0 0.35 0.35 {layer=10}
T {[1]} 465 -293.5 0 0 0.35 0.35 {layer=10}
T {[2] disable} 170 -293.5 0 0 0.35 0.35 {layer=10}
N 520 -460 520 -250 {lab=vref}
N 400 -460 400 -250 {lab=vref}
N 420 -220 420 -100 {lab=vss}
N 680 -460 720 -460 {lab=vref}
N 400 -520 440 -520 {lab=vbnc}
N 400 -100 420 -100 {lab=vss}
N 800 -460 880 -460 {lab=vref}
N 520 -100 540 -100 {lab=vss}
N 100 -100 340 -100 {lab=vss}
N 100 -630 440 -630 {lab=vbnc}
N 340 -520 360 -520 {lab=vss}
N 520 -220 540 -220 {lab=vss}
N 520 -190 520 -100 {lab=vss}
N 460 -220 480 -220 {lab=ni}
N 400 -460 520 -460 {lab=vref}
N 420 -100 520 -100 {lab=vss}
N 540 -220 540 -100 {lab=vss}
N 440 -630 440 -520 {lab=vbnc}
N 340 -520 340 -100 {lab=vss}
N 360 -490 360 -460 {lab=vref}
N 400 -220 420 -220 {lab=vss}
N 400 -190 400 -100 {lab=vss}
N 340 -100 400 -100 {lab=vss}
N 360 -460 400 -460 {lab=vref}
N 300 -220 360 -220 {lab=en_b}
N 460 -300 460 -220 {lab=ni}
N 100 -300 460 -300 {lab=ni}
N 720 -460 800 -460 {lab=vref}
N 520 -460 680 -460 {lab=vref}
N 880 -460 1020 -460 {lab=vref}
N 360 -720 360 -550 {lab=vdd}
N 100 -720 360 -720 {lab=vdd}
N 300 -360 300 -220 {lab=en_b}
N 100 -360 300 -360 {lab=en_b}
C {symbols/nfet_06v0.sym} 380 -520 0 1 {name=F
L=2u
W=40u
nf=4
m=1
ad=\
model=nfet_06v0
spiceprefix=X}
C {symbols/nfet_06v0.sym} 500 -220 0 0 {name=SF
L=6u
W=2u
nf=2
m=1
ad=\
model=nfet_06v0
spiceprefix=X}
C {symbols/nfet_06v0.sym} 380 -220 0 0 {name=SPD
L=1u
W=1u
nf=1
m=1
ad=\
model=nfet_06v0
spiceprefix=X}
C {devices/lab_wire.sym} 320 -630 0 0 {name=l3
sig_type=std_logic
lab=vbnc}
C {devices/lab_wire.sym} 420 -460 0 0 {name=l4
sig_type=std_logic
lab=vref}
C {devices/title.sym} 160 -40 0 0 {name=l0
author="C. Maier (IHP) / g2-slot"}
T {vref_s2d_rb (gf180mcuD): the S2D pad's vref = vbnc - Vgs(F), F a source follower (nfet_06v0 40/2 um, nf 4) on vdd,} 60 -860 0 0 0.3 0.3 {}
T {loaded by SF (gate ni, a copy of the tree's NMOS current); SPD pulls vref to vss when disabled (en_b high).} 60 -834 0 0 0.3 0.3 {}
T {Ported from the hand-drawn IHP sheet (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, claude/c4-replica-bias)} 60 -808 0 0 0.3 0.3 {}
T {by scripts/g2slot/port_sheets.py: same placement and wiring, gf180 devices and sizes from macros/pad_ref_rb/netlist/source/pad_ref_rb.spice. F drawn once (IHP: 4 x F1..F4), no dummies.} 60 -782 0 0 0.3 0.3 {}
