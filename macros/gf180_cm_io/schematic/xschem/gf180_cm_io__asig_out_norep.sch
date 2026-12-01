v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 60 -1000 0 1 {name=p1 lab=PAD}
C {devices/iopin.sym} 60 -960 0 1 {name=p2 lab=ana}
C {devices/iopin.sym} 60 -920 0 1 {name=p3 lab=ng0}
C {devices/iopin.sym} 60 -880 0 1 {name=p4 lab=ng1}
C {devices/iopin.sym} 60 -840 0 1 {name=p5 lab=ng2}
C {devices/iopin.sym} 60 -800 0 1 {name=p6 lab=ng3}
C {devices/iopin.sym} 60 -760 0 1 {name=p7 lab=ng4}
C {devices/iopin.sym} 60 -720 0 1 {name=p8 lab=ng5}
C {devices/iopin.sym} 60 -680 0 1 {name=p9 lab=ng6}
C {devices/iopin.sym} 60 -640 0 1 {name=p10 lab=ng7}
C {devices/iopin.sym} 60 -600 0 1 {name=p11 lab=pg0}
C {devices/iopin.sym} 60 -560 0 1 {name=p12 lab=pg1}
C {devices/iopin.sym} 60 -520 0 1 {name=p13 lab=pg2}
C {devices/iopin.sym} 60 -480 0 1 {name=p14 lab=pg3}
C {devices/iopin.sym} 60 -440 0 1 {name=p15 lab=pg4}
C {devices/iopin.sym} 60 -400 0 1 {name=p16 lab=pg5}
C {devices/iopin.sym} 60 -360 0 1 {name=p17 lab=pg6}
C {devices/iopin.sym} 60 -320 0 1 {name=p18 lab=pg7}
C {devices/iopin.sym} 60 -280 0 1 {name=p19 lab=DVDD}
C {devices/iopin.sym} 60 -240 0 1 {name=p20 lab=DVSS}
C {devices/iopin.sym} 60 -200 0 1 {name=p21 lab=VDD}
C {devices/iopin.sym} 60 -160 0 1 {name=p22 lab=VSS}
C {symbols/nfet_06v0_dss.sym} 300 -250 0 0 {name=MN0
L=0.8u
W=37u
nf=1
m=1
d_sab=3.78u
s_sab=0.28u
ad=152.07p
pd=45.22u
as=29.23p
ps=75.58u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=nfet_06v0_dss
spiceprefix=X
}
N 320 -280 320 -310 {lab=PAD}
C {devices/lab_pin.sym} 320 -310 0 1 {name=l1 sig_type=std_logic lab=PAD}
N 280 -250 250 -250 {lab=ng0}
C {devices/lab_pin.sym} 250 -250 0 0 {name=l2 sig_type=std_logic lab=ng0}
N 320 -220 320 -190 {lab=DVSS}
C {devices/lab_pin.sym} 320 -190 0 1 {name=l3 sig_type=std_logic lab=DVSS}
N 320 -250 350 -250 {lab=DVSS}
C {devices/lab_pin.sym} 350 -250 0 1 {name=l4 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0_dss.sym} 500 -250 0 0 {name=MN1
L=0.8u
W=37u
nf=1
m=1
d_sab=3.78u
s_sab=0.28u
ad=152.07p
pd=45.22u
as=22.57p
ps=38.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=nfet_06v0_dss
spiceprefix=X
}
N 520 -280 520 -310 {lab=PAD}
C {devices/lab_pin.sym} 520 -310 0 1 {name=l5 sig_type=std_logic lab=PAD}
N 480 -250 450 -250 {lab=ng1}
C {devices/lab_pin.sym} 450 -250 0 0 {name=l6 sig_type=std_logic lab=ng1}
N 520 -220 520 -190 {lab=DVSS}
C {devices/lab_pin.sym} 520 -190 0 1 {name=l7 sig_type=std_logic lab=DVSS}
N 520 -250 550 -250 {lab=DVSS}
C {devices/lab_pin.sym} 550 -250 0 1 {name=l8 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0_dss.sym} 700 -250 0 0 {name=MN2
L=0.8u
W=37u
nf=1
m=1
d_sab=3.78u
s_sab=0.28u
ad=152.07p
pd=45.22u
as=22.57p
ps=38.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=nfet_06v0_dss
spiceprefix=X
}
N 720 -280 720 -310 {lab=PAD}
C {devices/lab_pin.sym} 720 -310 0 1 {name=l9 sig_type=std_logic lab=PAD}
N 680 -250 650 -250 {lab=ng2}
C {devices/lab_pin.sym} 650 -250 0 0 {name=l10 sig_type=std_logic lab=ng2}
N 720 -220 720 -190 {lab=DVSS}
C {devices/lab_pin.sym} 720 -190 0 1 {name=l11 sig_type=std_logic lab=DVSS}
N 720 -250 750 -250 {lab=DVSS}
C {devices/lab_pin.sym} 750 -250 0 1 {name=l12 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0_dss.sym} 900 -250 0 0 {name=MN3
L=0.8u
W=37u
nf=1
m=1
d_sab=3.78u
s_sab=0.28u
ad=152.07p
pd=45.22u
as=22.57p
ps=38.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=nfet_06v0_dss
spiceprefix=X
}
N 920 -280 920 -310 {lab=PAD}
C {devices/lab_pin.sym} 920 -310 0 1 {name=l13 sig_type=std_logic lab=PAD}
N 880 -250 850 -250 {lab=ng3}
C {devices/lab_pin.sym} 850 -250 0 0 {name=l14 sig_type=std_logic lab=ng3}
N 920 -220 920 -190 {lab=DVSS}
C {devices/lab_pin.sym} 920 -190 0 1 {name=l15 sig_type=std_logic lab=DVSS}
N 920 -250 950 -250 {lab=DVSS}
C {devices/lab_pin.sym} 950 -250 0 1 {name=l16 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0_dss.sym} 1100 -250 0 0 {name=MN4
L=0.8u
W=37u
nf=1
m=1
d_sab=3.78u
s_sab=0.28u
ad=152.07p
pd=45.22u
as=22.57p
ps=38.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=nfet_06v0_dss
spiceprefix=X
}
N 1120 -280 1120 -310 {lab=PAD}
C {devices/lab_pin.sym} 1120 -310 0 1 {name=l17 sig_type=std_logic lab=PAD}
N 1080 -250 1050 -250 {lab=ng4}
C {devices/lab_pin.sym} 1050 -250 0 0 {name=l18 sig_type=std_logic lab=ng4}
N 1120 -220 1120 -190 {lab=DVSS}
C {devices/lab_pin.sym} 1120 -190 0 1 {name=l19 sig_type=std_logic lab=DVSS}
N 1120 -250 1150 -250 {lab=DVSS}
C {devices/lab_pin.sym} 1150 -250 0 1 {name=l20 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0_dss.sym} 1300 -250 0 0 {name=MN5
L=0.8u
W=37u
nf=1
m=1
d_sab=3.78u
s_sab=0.28u
ad=152.07p
pd=45.22u
as=22.57p
ps=38.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=nfet_06v0_dss
spiceprefix=X
}
N 1320 -280 1320 -310 {lab=PAD}
C {devices/lab_pin.sym} 1320 -310 0 1 {name=l21 sig_type=std_logic lab=PAD}
N 1280 -250 1250 -250 {lab=ng5}
C {devices/lab_pin.sym} 1250 -250 0 0 {name=l22 sig_type=std_logic lab=ng5}
N 1320 -220 1320 -190 {lab=DVSS}
C {devices/lab_pin.sym} 1320 -190 0 1 {name=l23 sig_type=std_logic lab=DVSS}
N 1320 -250 1350 -250 {lab=DVSS}
C {devices/lab_pin.sym} 1350 -250 0 1 {name=l24 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0_dss.sym} 1500 -250 0 0 {name=MN6
L=0.8u
W=37u
nf=1
m=1
d_sab=3.78u
s_sab=0.28u
ad=152.07p
pd=45.22u
as=22.57p
ps=38.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=nfet_06v0_dss
spiceprefix=X
}
N 1520 -280 1520 -310 {lab=PAD}
C {devices/lab_pin.sym} 1520 -310 0 1 {name=l25 sig_type=std_logic lab=PAD}
N 1480 -250 1450 -250 {lab=ng6}
C {devices/lab_pin.sym} 1450 -250 0 0 {name=l26 sig_type=std_logic lab=ng6}
N 1520 -220 1520 -190 {lab=DVSS}
C {devices/lab_pin.sym} 1520 -190 0 1 {name=l27 sig_type=std_logic lab=DVSS}
N 1520 -250 1550 -250 {lab=DVSS}
C {devices/lab_pin.sym} 1550 -250 0 1 {name=l28 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0_dss.sym} 1700 -250 0 0 {name=MN7
L=0.8u
W=37u
nf=1
m=1
d_sab=3.78u
s_sab=0.28u
ad=152.07p
pd=45.22u
as=29.23p
ps=75.58u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=nfet_06v0_dss
spiceprefix=X
}
N 1720 -280 1720 -310 {lab=PAD}
C {devices/lab_pin.sym} 1720 -310 0 1 {name=l29 sig_type=std_logic lab=PAD}
N 1680 -250 1650 -250 {lab=ng7}
C {devices/lab_pin.sym} 1650 -250 0 0 {name=l30 sig_type=std_logic lab=ng7}
N 1720 -220 1720 -190 {lab=DVSS}
C {devices/lab_pin.sym} 1720 -190 0 1 {name=l31 sig_type=std_logic lab=DVSS}
N 1720 -250 1750 -250 {lab=DVSS}
C {devices/lab_pin.sym} 1750 -250 0 1 {name=l32 sig_type=std_logic lab=DVSS}
C {symbols/pfet_06v0_dss.sym} 300 -700 0 0 {name=MP0
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=47.4p
ps=121.58u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 320 -670 320 -640 {lab=PAD}
C {devices/lab_pin.sym} 320 -640 0 1 {name=l33 sig_type=std_logic lab=PAD}
N 280 -700 250 -700 {lab=pg0}
C {devices/lab_pin.sym} 250 -700 0 0 {name=l34 sig_type=std_logic lab=pg0}
N 320 -730 320 -760 {lab=DVDD}
C {devices/lab_pin.sym} 320 -760 0 1 {name=l35 sig_type=std_logic lab=DVDD}
N 320 -700 350 -700 {lab=DVDD}
C {devices/lab_pin.sym} 350 -700 0 1 {name=l36 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 500 -700 0 0 {name=MP1
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=36.6p
ps=61.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 520 -670 520 -640 {lab=PAD}
C {devices/lab_pin.sym} 520 -640 0 1 {name=l37 sig_type=std_logic lab=PAD}
N 480 -700 450 -700 {lab=pg0}
C {devices/lab_pin.sym} 450 -700 0 0 {name=l38 sig_type=std_logic lab=pg0}
N 520 -730 520 -760 {lab=DVDD}
C {devices/lab_pin.sym} 520 -760 0 1 {name=l39 sig_type=std_logic lab=DVDD}
N 520 -700 550 -700 {lab=DVDD}
C {devices/lab_pin.sym} 550 -700 0 1 {name=l40 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 700 -700 0 0 {name=MP2
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=36.6p
ps=61.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 720 -670 720 -640 {lab=PAD}
C {devices/lab_pin.sym} 720 -640 0 1 {name=l41 sig_type=std_logic lab=PAD}
N 680 -700 650 -700 {lab=pg1}
C {devices/lab_pin.sym} 650 -700 0 0 {name=l42 sig_type=std_logic lab=pg1}
N 720 -730 720 -760 {lab=DVDD}
C {devices/lab_pin.sym} 720 -760 0 1 {name=l43 sig_type=std_logic lab=DVDD}
N 720 -700 750 -700 {lab=DVDD}
C {devices/lab_pin.sym} 750 -700 0 1 {name=l44 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 900 -700 0 0 {name=MP3
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=36.6p
ps=61.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 920 -670 920 -640 {lab=PAD}
C {devices/lab_pin.sym} 920 -640 0 1 {name=l45 sig_type=std_logic lab=PAD}
N 880 -700 850 -700 {lab=pg2}
C {devices/lab_pin.sym} 850 -700 0 0 {name=l46 sig_type=std_logic lab=pg2}
N 920 -730 920 -760 {lab=DVDD}
C {devices/lab_pin.sym} 920 -760 0 1 {name=l47 sig_type=std_logic lab=DVDD}
N 920 -700 950 -700 {lab=DVDD}
C {devices/lab_pin.sym} 950 -700 0 1 {name=l48 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 1100 -700 0 0 {name=MP4
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=36.6p
ps=61.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 1120 -670 1120 -640 {lab=PAD}
C {devices/lab_pin.sym} 1120 -640 0 1 {name=l49 sig_type=std_logic lab=PAD}
N 1080 -700 1050 -700 {lab=pg3}
C {devices/lab_pin.sym} 1050 -700 0 0 {name=l50 sig_type=std_logic lab=pg3}
N 1120 -730 1120 -760 {lab=DVDD}
C {devices/lab_pin.sym} 1120 -760 0 1 {name=l51 sig_type=std_logic lab=DVDD}
N 1120 -700 1150 -700 {lab=DVDD}
C {devices/lab_pin.sym} 1150 -700 0 1 {name=l52 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 1300 -700 0 0 {name=MP5
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=36.6p
ps=61.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 1320 -670 1320 -640 {lab=PAD}
C {devices/lab_pin.sym} 1320 -640 0 1 {name=l53 sig_type=std_logic lab=PAD}
N 1280 -700 1250 -700 {lab=pg3}
C {devices/lab_pin.sym} 1250 -700 0 0 {name=l54 sig_type=std_logic lab=pg3}
N 1320 -730 1320 -760 {lab=DVDD}
C {devices/lab_pin.sym} 1320 -760 0 1 {name=l55 sig_type=std_logic lab=DVDD}
N 1320 -700 1350 -700 {lab=DVDD}
C {devices/lab_pin.sym} 1350 -700 0 1 {name=l56 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 1500 -700 0 0 {name=MP6
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=36.6p
ps=61.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 1520 -670 1520 -640 {lab=PAD}
C {devices/lab_pin.sym} 1520 -640 0 1 {name=l57 sig_type=std_logic lab=PAD}
N 1480 -700 1450 -700 {lab=pg4}
C {devices/lab_pin.sym} 1450 -700 0 0 {name=l58 sig_type=std_logic lab=pg4}
N 1520 -730 1520 -760 {lab=DVDD}
C {devices/lab_pin.sym} 1520 -760 0 1 {name=l59 sig_type=std_logic lab=DVDD}
N 1520 -700 1550 -700 {lab=DVDD}
C {devices/lab_pin.sym} 1550 -700 0 1 {name=l60 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 1700 -700 0 0 {name=MP7
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=36.6p
ps=61.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 1720 -670 1720 -640 {lab=PAD}
C {devices/lab_pin.sym} 1720 -640 0 1 {name=l61 sig_type=std_logic lab=PAD}
N 1680 -700 1650 -700 {lab=pg4}
C {devices/lab_pin.sym} 1650 -700 0 0 {name=l62 sig_type=std_logic lab=pg4}
N 1720 -730 1720 -760 {lab=DVDD}
C {devices/lab_pin.sym} 1720 -760 0 1 {name=l63 sig_type=std_logic lab=DVDD}
N 1720 -700 1750 -700 {lab=DVDD}
C {devices/lab_pin.sym} 1750 -700 0 1 {name=l64 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 1900 -700 0 0 {name=MP8
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=36.6p
ps=61.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 1920 -670 1920 -640 {lab=PAD}
C {devices/lab_pin.sym} 1920 -640 0 1 {name=l65 sig_type=std_logic lab=PAD}
N 1880 -700 1850 -700 {lab=pg5}
C {devices/lab_pin.sym} 1850 -700 0 0 {name=l66 sig_type=std_logic lab=pg5}
N 1920 -730 1920 -760 {lab=DVDD}
C {devices/lab_pin.sym} 1920 -760 0 1 {name=l67 sig_type=std_logic lab=DVDD}
N 1920 -700 1950 -700 {lab=DVDD}
C {devices/lab_pin.sym} 1950 -700 0 1 {name=l68 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 2100 -700 0 0 {name=MP9
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=36.6p
ps=61.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 2120 -670 2120 -640 {lab=PAD}
C {devices/lab_pin.sym} 2120 -640 0 1 {name=l69 sig_type=std_logic lab=PAD}
N 2080 -700 2050 -700 {lab=pg6}
C {devices/lab_pin.sym} 2050 -700 0 0 {name=l70 sig_type=std_logic lab=pg6}
N 2120 -730 2120 -760 {lab=DVDD}
C {devices/lab_pin.sym} 2120 -760 0 1 {name=l71 sig_type=std_logic lab=DVDD}
N 2120 -700 2150 -700 {lab=DVDD}
C {devices/lab_pin.sym} 2150 -700 0 1 {name=l72 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 2300 -700 0 0 {name=MP10
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=36.6p
ps=61.22u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 2320 -670 2320 -640 {lab=PAD}
C {devices/lab_pin.sym} 2320 -640 0 1 {name=l73 sig_type=std_logic lab=PAD}
N 2280 -700 2250 -700 {lab=pg7}
C {devices/lab_pin.sym} 2250 -700 0 0 {name=l74 sig_type=std_logic lab=pg7}
N 2320 -730 2320 -760 {lab=DVDD}
C {devices/lab_pin.sym} 2320 -760 0 1 {name=l75 sig_type=std_logic lab=DVDD}
N 2320 -700 2350 -700 {lab=DVDD}
C {devices/lab_pin.sym} 2350 -700 0 1 {name=l76 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0_dss.sym} 2500 -700 0 0 {name=MP11
L=0.7u
W=60u
nf=1
m=1
d_sab=2.78u
s_sab=0.28u
ad=186.6p
pd=66.22u
as=47.4p
ps=121.58u
nrd=0 nrs=0
sa=0 sb=0 sd=0
model=pfet_06v0_dss
spiceprefix=X
}
N 2520 -670 2520 -640 {lab=PAD}
C {devices/lab_pin.sym} 2520 -640 0 1 {name=l77 sig_type=std_logic lab=PAD}
N 2480 -700 2450 -700 {lab=pg7}
C {devices/lab_pin.sym} 2450 -700 0 0 {name=l78 sig_type=std_logic lab=pg7}
N 2520 -730 2520 -760 {lab=DVDD}
C {devices/lab_pin.sym} 2520 -760 0 1 {name=l79 sig_type=std_logic lab=DVDD}
N 2520 -700 2550 -700 {lab=DVDD}
C {devices/lab_pin.sym} 2550 -700 0 1 {name=l80 sig_type=std_logic lab=DVDD}
C {symbols/ppolyf_u.sym} 300 150 0 0 {name=R1
W=2.5e-6
L=2.8e-6
model=ppolyf_u
spiceprefix=X
m=1}
N 300 180 300 210 {lab=ana}
C {devices/lab_pin.sym} 300 210 0 1 {name=l81 sig_type=std_logic lab=ana}
N 300 120 300 90 {lab=PAD}
C {devices/lab_pin.sym} 300 90 0 1 {name=l82 sig_type=std_logic lab=PAD}
N 280 150 250 150 {lab=DVDD}
C {devices/lab_pin.sym} 250 150 0 0 {name=l83 sig_type=std_logic lab=DVDD}
C {symbols/ppolyf_u.sym} 500 150 0 0 {name=R2
W=2.5e-6
L=2.8e-6
model=ppolyf_u
spiceprefix=X
m=1}
N 500 180 500 210 {lab=ana}
C {devices/lab_pin.sym} 500 210 0 1 {name=l84 sig_type=std_logic lab=ana}
N 500 120 500 90 {lab=PAD}
C {devices/lab_pin.sym} 500 90 0 1 {name=l85 sig_type=std_logic lab=PAD}
N 480 150 450 150 {lab=DVDD}
C {devices/lab_pin.sym} 450 150 0 0 {name=l86 sig_type=std_logic lab=DVDD}
C {symbols/ppolyf_u.sym} 700 150 0 0 {name=R3
W=2.5e-6
L=2.8e-6
model=ppolyf_u
spiceprefix=X
m=1}
N 700 180 700 210 {lab=ana}
C {devices/lab_pin.sym} 700 210 0 1 {name=l87 sig_type=std_logic lab=ana}
N 700 120 700 90 {lab=PAD}
C {devices/lab_pin.sym} 700 90 0 1 {name=l88 sig_type=std_logic lab=PAD}
N 680 150 650 150 {lab=DVDD}
C {devices/lab_pin.sym} 650 150 0 0 {name=l89 sig_type=std_logic lab=DVDD}
C {symbols/ppolyf_u.sym} 900 150 0 0 {name=R4
W=2.5e-6
L=2.8e-6
model=ppolyf_u
spiceprefix=X
m=1}
N 900 180 900 210 {lab=ana}
C {devices/lab_pin.sym} 900 210 0 1 {name=l90 sig_type=std_logic lab=ana}
N 900 120 900 90 {lab=PAD}
C {devices/lab_pin.sym} 900 90 0 1 {name=l91 sig_type=std_logic lab=PAD}
N 880 150 850 150 {lab=DVDD}
C {devices/lab_pin.sym} 850 150 0 0 {name=l92 sig_type=std_logic lab=DVDD}
C {symbols/diode_nd2ps_06v0.sym} 1100 150 0 0 {name=DN1
model=diode_nd2ps_06v0
r_w=20u
r_l=1u
m=1}
N 1100 120 1100 90 {lab=DVSS}
C {devices/lab_pin.sym} 1100 90 0 1 {name=l93 sig_type=std_logic lab=DVSS}
N 1100 180 1100 210 {lab=ana}
C {devices/lab_pin.sym} 1100 210 0 1 {name=l94 sig_type=std_logic lab=ana}
C {symbols/diode_pd2nw_06v0.sym} 1300 150 0 0 {name=DP1
model=diode_pd2nw_06v0
r_w=20u
r_l=1u
m=1}
N 1300 120 1300 90 {lab=ana}
C {devices/lab_pin.sym} 1300 90 0 1 {name=l95 sig_type=std_logic lab=ana}
N 1300 180 1300 210 {lab=DVDD}
C {devices/lab_pin.sym} 1300 210 0 1 {name=l96 sig_type=std_logic lab=DVDD}
C {symbols/diode_nd2ps_06v0.sym} 1500 150 0 0 {name=DN2
model=diode_nd2ps_06v0
r_w=20u
r_l=1u
m=1}
N 1500 120 1500 90 {lab=DVSS}
C {devices/lab_pin.sym} 1500 90 0 1 {name=l97 sig_type=std_logic lab=DVSS}
N 1500 180 1500 210 {lab=ana}
C {devices/lab_pin.sym} 1500 210 0 1 {name=l98 sig_type=std_logic lab=ana}
C {symbols/diode_pd2nw_06v0.sym} 1700 150 0 0 {name=DP2
model=diode_pd2nw_06v0
r_w=20u
r_l=1u
m=1}
N 1700 120 1700 90 {lab=ana}
C {devices/lab_pin.sym} 1700 90 0 1 {name=l99 sig_type=std_logic lab=ana}
N 1700 180 1700 210 {lab=DVDD}
C {devices/lab_pin.sym} 1700 210 0 1 {name=l100 sig_type=std_logic lab=DVDD}
T {gf180_cm_io__asig_out_norep: gutted pad, devices only. Label draft generated by scripts/make_pad_views.py; reference netlist netlist/schematic/gf180_cm_io__asig_out_norep.spice} 200 -1100 0 0 0.4 0.4 {}
