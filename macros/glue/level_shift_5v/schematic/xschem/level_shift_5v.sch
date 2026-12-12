v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 240 -120 460 -120 { lab=vss}
N 460 -160 460 -120 { lab=vss}
N 220 -190 240 -190 { lab=vss}
N 240 -190 240 -120 { lab=vss}
N 460 -190 480 -190 { lab=vss}
N 480 -190 480 -120 { lab=vss}
N 460 -120 480 -120 { lab=vss}
N 400 -190 420 -190 { lab=in_n}
N 220 -400 220 -380 { lab=vdd5}
N 460 -400 460 -380 { lab=vdd5}
N 460 -350 480 -350 { lab=vdd5}
N 480 -400 480 -350 { lab=vdd5}
N 460 -400 480 -400 { lab=vdd5}
N 400 -350 420 -350 { lab=#net1}
N 460 -280 600 -280 { lab=S1_N}
N 600 -350 600 -280 { lab=S1_N}
N 600 -350 620 -350 { lab=S1_N}
N 480 -400 660 -400 { lab=vdd5}
N 660 -400 660 -380 { lab=vdd5}
N 600 -280 600 -190 { lab=S1_N}
N 600 -190 620 -190 { lab=S1_N}
N 660 -280 660 -220 { lab=S2_N}
N 660 -160 660 -120 { lab=vss}
N 480 -120 660 -120 { lab=vss}
N 660 -350 680 -350 { lab=vdd5}
N 680 -400 680 -350 { lab=vdd5}
N 660 -400 680 -400 { lab=vdd5}
N 660 -190 680 -190 { lab=vss}
N 680 -190 680 -120 { lab=vss}
N 660 -120 680 -120 { lab=vss}
N 780 -350 780 -280 { lab=S2_N}
N 780 -350 800 -350 { lab=S2_N}
N 840 -400 840 -380 { lab=vdd5}
N 780 -280 780 -190 { lab=S2_N}
N 780 -190 800 -190 { lab=S2_N}
N 840 -160 840 -120 { lab=vss}
N 840 -350 860 -350 { lab=vdd5}
N 860 -400 860 -350 { lab=vdd5}
N 840 -400 860 -400 { lab=vdd5}
N 840 -190 860 -190 { lab=vss}
N 860 -190 860 -120 { lab=vss}
N 840 -120 860 -120 { lab=vss}
N 680 -400 840 -400 { lab=vdd5}
N 680 -120 840 -120 { lab=vss}
N 660 -280 780 -280 { lab=S2_N}
N 220 -160 220 -120 { lab=vss}
N 220 -120 240 -120 { lab=vss}
N 220 -400 460 -400 { lab=vdd5}
N 460 -260 460 -220 { lab=S1_N}
N 220 -260 220 -220 { lab=#net1}
N 460 -320 460 -280 { lab=S1_N}
N 660 -320 660 -280 { lab=S2_N}
N 310 -350 400 -260 {lab=S1_N}
N 260 -350 310 -350 {lab=S1_N}
N 400 -260 460 -260 {lab=S1_N}
N 460 -280 460 -260 { lab=S1_N}
N 310 -260 400 -350 {lab=#net1}
N 220 -260 310 -260 {lab=#net1}
N 220 -320 220 -260 { lab=#net1}
N 200 -350 220 -350 {lab=vdd5}
N 200 -400 200 -350 {lab=vdd5}
N 200 -400 220 -400 {lab=vdd5}
N 840 -280 840 -220 { lab=out}
N 840 -280 890 -280 {lab=out}
N 840 -320 840 -280 { lab=out}
N 120 -190 180 -190 {lab=in_p}
N 400 -230 400 -190 {lab=in_n}
N 120 -230 400 -230 {lab=in_n}
N 120 -120 220 -120 {lab=vss}
N 120 -400 200 -400 {lab=vdd5}
C {devices/ipin.sym} 120 -230 0 0 {name=p6 lab=in_n}
C {devices/ipin.sym} 120 -190 0 0 {name=p5 lab=in_p}
C {devices/lab_wire.sym} 560 -280 0 0 {name=l18 sig_type=std_logic lab=S1_N
}
C {devices/lab_wire.sym} 740 -280 0 0 {name=l19 sig_type=std_logic lab=S2_N}
C {devices/opin.sym} 890 -280 0 0 {name=p4 lab=out}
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
C {gf180mcu_fd_pr/pfet_05v0.sym} 820 -350 0 0 {name=M2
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
C {gf180mcu_fd_pr/pfet_05v0.sym} 440 -350 0 0 {name=M9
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
C {gf180mcu_fd_pr/pfet_05v0.sym} 640 -350 0 0 {name=M4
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
C {gf180mcu_fd_pr/nfet_05v0.sym} 440 -190 0 0 {name=M1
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
C {gf180mcu_fd_pr/nfet_05v0.sym} 640 -190 0 0 {name=M3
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
C {gf180mcu_fd_pr/nfet_05v0.sym} 820 -190 0 0 {name=M5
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
C {iopin.sym} 120 -400 0 1 {name=p2 lab=vdd5}
C {title.sym} 160 -40 0 0 {name=l1 author="R Timothy Edwards (?)"}
