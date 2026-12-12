v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 450 -120 630 -120 { lab=vss}
N 430 -160 430 -120 { lab=vss}
N 220 -190 240 -190 { lab=vss}
N 240 -190 240 -120 { lab=vss}
N 430 -190 450 -190 { lab=vss}
N 450 -190 450 -120 { lab=vss}
N 430 -120 450 -120 { lab=vss}
N 370 -190 390 -190 { lab=in_n}
N 220 -400 220 -380 { lab=vdd}
N 430 -400 430 -380 { lab=vdd}
N 430 -350 450 -350 { lab=vdd}
N 450 -400 450 -350 { lab=vdd}
N 430 -400 450 -400 { lab=vdd}
N 370 -350 390 -350 { lab=S1_P}
N 430 -280 570 -280 { lab=S1_N}
N 570 -350 570 -280 { lab=S1_N}
N 570 -350 590 -350 { lab=S1_N}
N 630 -400 630 -380 { lab=vdd}
N 570 -280 570 -190 { lab=S1_N}
N 570 -190 590 -190 { lab=S1_N}
N 630 -280 630 -220 { lab=S2_N}
N 630 -160 630 -120 { lab=vss}
N 630 -350 650 -350 { lab=vdd}
N 650 -400 650 -350 { lab=vdd}
N 630 -400 650 -400 { lab=vdd}
N 630 -190 650 -190 { lab=vss}
N 650 -190 650 -120 { lab=vss}
N 630 -120 650 -120 { lab=vss}
N 750 -350 750 -280 { lab=S2_N}
N 750 -350 770 -350 { lab=S2_N}
N 810 -400 810 -380 { lab=vdd}
N 750 -280 750 -190 { lab=S2_N}
N 750 -190 770 -190 { lab=S2_N}
N 810 -160 810 -120 { lab=vss}
N 810 -350 830 -350 { lab=vdd}
N 830 -400 830 -350 { lab=vdd}
N 810 -400 830 -400 { lab=vdd}
N 810 -190 830 -190 { lab=vss}
N 830 -190 830 -120 { lab=vss}
N 810 -120 830 -120 { lab=vss}
N 650 -400 810 -400 { lab=vdd}
N 650 -120 810 -120 { lab=vss}
N 630 -280 750 -280 { lab=S2_N}
N 220 -160 220 -120 { lab=vss}
N 220 -120 240 -120 { lab=vss}
N 450 -400 630 -400 { lab=vdd}
N 430 -260 430 -220 { lab=S1_N}
N 220 -260 220 -220 { lab=S1_P}
N 430 -320 430 -280 { lab=S1_N}
N 630 -320 630 -280 { lab=S2_N}
N 280 -350 370 -260 {lab=S1_N}
N 370 -260 430 -260 {lab=S1_N}
N 430 -280 430 -260 { lab=S1_N}
N 280 -260 370 -350 {lab=S1_P}
N 220 -320 220 -260 { lab=S1_P}
N 200 -350 220 -350 {lab=vdd}
N 200 -400 200 -350 {lab=vdd}
N 200 -400 220 -400 {lab=vdd}
N 810 -280 810 -220 { lab=out}
N 810 -280 860 -280 {lab=out}
N 810 -320 810 -280 { lab=out}
N 120 -190 180 -190 {lab=in_p}
N 370 -230 370 -190 {lab=in_n}
N 120 -120 220 -120 {lab=vss}
N 120 -400 200 -400 {lab=vdd}
N 240 -120 430 -120 { lab=vss}
N 220 -400 430 -400 { lab=vdd}
N 260 -350 280 -350 {lab=S1_N}
N 220 -260 280 -260 {lab=S1_P}
N 120 -230 370 -230 {lab=in_n}
C {devices/ipin.sym} 120 -230 0 0 {name=p6 lab=in_n}
C {devices/ipin.sym} 120 -190 0 0 {name=p5 lab=in_p}
C {devices/lab_wire.sym} 530 -280 0 0 {name=l18 sig_type=std_logic lab=S1_N
}
C {devices/lab_wire.sym} 710 -280 0 0 {name=l19 sig_type=std_logic lab=S2_N}
C {devices/opin.sym} 860 -280 0 0 {name=p4 lab=out}
C {gf180mcu_fd_pr/nfet_05v0.sym} 200 -190 0 0 {name=M8
L=0.6u
W=4.0u
nf=1
m=2
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=nfet_05v0
spiceprefix=X
}
C {gf180mcu_fd_pr/pfet_05v0.sym} 240 -350 0 1 {name=M10
L=0.5u
W=1.0u
nf=1
m=2
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_05v0
spiceprefix=X
}
C {gf180mcu_fd_pr/pfet_05v0.sym} 790 -350 0 0 {name=M2
L=0.5u
W=2.0u
nf=1
m=4
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_05v0
spiceprefix=X
}
C {gf180mcu_fd_pr/pfet_05v0.sym} 410 -350 0 0 {name=M9
L=0.5u
W=1.0u
nf=1
m=2
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_05v0
spiceprefix=X
}
C {gf180mcu_fd_pr/pfet_05v0.sym} 610 -350 0 0 {name=M4
L=0.5u
W=2.0u
nf=1
m=2
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_05v0
spiceprefix=X
}
C {gf180mcu_fd_pr/nfet_05v0.sym} 410 -190 0 0 {name=M1
L=0.6u
W=4.0u
nf=1
m=2
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=nfet_05v0
spiceprefix=X
}
C {gf180mcu_fd_pr/nfet_05v0.sym} 610 -190 0 0 {name=M3
L=0.6u
W=1.0u
nf=1
m=2
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=nfet_05v0
spiceprefix=X
}
C {gf180mcu_fd_pr/nfet_05v0.sym} 790 -190 0 0 {name=M5
L=0.6u
W=1.0u
nf=1
m=4
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=nfet_05v0
spiceprefix=X
}
C {iopin.sym} 120 -120 0 1 {name=p1 lab=vss}
C {iopin.sym} 120 -400 0 1 {name=p2 lab=vdd}
C {title.sym} 160 -40 0 0 {name=l1 author="R Timothy Edwards (?)"}
C {devices/lab_wire.sym} 270 -260 0 0 {name=l2 sig_type=std_logic lab=S1_P
}
