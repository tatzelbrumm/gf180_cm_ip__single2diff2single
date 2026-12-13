v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {output irb (select group irb)  output switch PS_irb gate en_rb_b} 400 -120 0 0 0.35 0.35 {}
C {symbols/pfet_06v0.sym} 500 0 0 0 {name=PM_irb_oa
L=4u
W=80u
nf=20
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
N 520 -30 520 -50 {lab=vdd}
C {devices/lab_pin.sym} 520 -50 0 1 {name=l1 sig_type=std_logic lab=vdd}
N 520 30 520 50 {lab=c_irb_oa}
C {devices/lab_pin.sym} 520 50 0 1 {name=l2 sig_type=std_logic lab=c_irb_oa}
N 480 0 460 0 {lab=vpg_oa}
C {devices/lab_pin.sym} 460 0 0 0 {name=l3 sig_type=std_logic lab=vpg_oa}
N 520 0 560 0 {lab=vdd}
C {devices/lab_pin.sym} 560 0 0 1 {name=l4 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 500 170 0 0 {name=PC_irb_oa
L=1u
W=20u
nf=5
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
N 520 140 520 120 {lab=c_irb_oa}
C {devices/lab_pin.sym} 520 120 0 1 {name=l5 sig_type=std_logic lab=c_irb_oa}
N 520 200 520 220 {lab=d_irb}
C {devices/lab_pin.sym} 520 220 0 1 {name=l6 sig_type=std_logic lab=d_irb}
N 480 170 460 170 {lab=vpcl_irb_oa}
C {devices/lab_pin.sym} 460 170 0 0 {name=l7 sig_type=std_logic lab=vpcl_irb_oa}
N 520 170 560 170 {lab=vdd}
C {devices/lab_pin.sym} 560 170 0 1 {name=l8 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 0 0 0 {name=PM_irb_bg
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
N 880 -30 880 -50 {lab=vdd}
C {devices/lab_pin.sym} 880 -50 0 1 {name=l9 sig_type=std_logic lab=vdd}
N 880 30 880 50 {lab=c_irb_bg}
C {devices/lab_pin.sym} 880 50 0 1 {name=l10 sig_type=std_logic lab=c_irb_bg}
N 840 0 820 0 {lab=vpg_bg}
C {devices/lab_pin.sym} 820 0 0 0 {name=l11 sig_type=std_logic lab=vpg_bg}
N 880 0 920 0 {lab=vdd}
C {devices/lab_pin.sym} 920 0 0 1 {name=l12 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 170 0 0 {name=PC_irb_bg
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
N 880 140 880 120 {lab=c_irb_bg}
C {devices/lab_pin.sym} 880 120 0 1 {name=l13 sig_type=std_logic lab=c_irb_bg}
N 880 200 880 220 {lab=d_irb}
C {devices/lab_pin.sym} 880 220 0 1 {name=l14 sig_type=std_logic lab=d_irb}
N 840 170 820 170 {lab=vpcl_irb_bg}
C {devices/lab_pin.sym} 820 170 0 0 {name=l15 sig_type=std_logic lab=vpcl_irb_bg}
N 880 170 920 170 {lab=vdd}
C {devices/lab_pin.sym} 920 170 0 1 {name=l16 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1220 0 0 0 {name=PM_irb_hb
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
N 1240 -30 1240 -50 {lab=vdd}
C {devices/lab_pin.sym} 1240 -50 0 1 {name=l17 sig_type=std_logic lab=vdd}
N 1240 30 1240 50 {lab=c_irb_hb}
C {devices/lab_pin.sym} 1240 50 0 1 {name=l18 sig_type=std_logic lab=c_irb_hb}
N 1200 0 1180 0 {lab=vpg_h1}
C {devices/lab_pin.sym} 1180 0 0 0 {name=l19 sig_type=std_logic lab=vpg_h1}
N 1240 0 1280 0 {lab=vdd}
C {devices/lab_pin.sym} 1280 0 0 1 {name=l20 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1220 170 0 0 {name=PC_irb_hb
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
N 1240 140 1240 120 {lab=c_irb_hb}
C {devices/lab_pin.sym} 1240 120 0 1 {name=l21 sig_type=std_logic lab=c_irb_hb}
N 1240 200 1240 220 {lab=d_irb}
C {devices/lab_pin.sym} 1240 220 0 1 {name=l22 sig_type=std_logic lab=d_irb}
N 1200 170 1180 170 {lab=vpcl_irb_hb}
C {devices/lab_pin.sym} 1180 170 0 0 {name=l23 sig_type=std_logic lab=vpcl_irb_hb}
N 1240 170 1280 170 {lab=vdd}
C {devices/lab_pin.sym} 1280 170 0 1 {name=l24 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1580 0 0 0 {name=PM_irb_ext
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
N 1600 -30 1600 -50 {lab=vdd}
C {devices/lab_pin.sym} 1600 -50 0 1 {name=l25 sig_type=std_logic lab=vdd}
N 1600 30 1600 50 {lab=c_irb_ext}
C {devices/lab_pin.sym} 1600 50 0 1 {name=l26 sig_type=std_logic lab=c_irb_ext}
N 1560 0 1540 0 {lab=vpg_e}
C {devices/lab_pin.sym} 1540 0 0 0 {name=l27 sig_type=std_logic lab=vpg_e}
N 1600 0 1640 0 {lab=vdd}
C {devices/lab_pin.sym} 1640 0 0 1 {name=l28 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1580 170 0 0 {name=PC_irb_ext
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
N 1600 140 1600 120 {lab=c_irb_ext}
C {devices/lab_pin.sym} 1600 120 0 1 {name=l29 sig_type=std_logic lab=c_irb_ext}
N 1600 200 1600 220 {lab=d_irb}
C {devices/lab_pin.sym} 1600 220 0 1 {name=l30 sig_type=std_logic lab=d_irb}
N 1560 170 1540 170 {lab=vpcl_irb_ext}
C {devices/lab_pin.sym} 1540 170 0 0 {name=l31 sig_type=std_logic lab=vpcl_irb_ext}
N 1600 170 1640 170 {lab=vdd}
C {devices/lab_pin.sym} 1640 170 0 1 {name=l32 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1940 170 0 0 {name=PS_irb
L=1u
W=4u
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
N 1960 140 1960 120 {lab=d_irb}
C {devices/lab_pin.sym} 1960 120 0 1 {name=l33 sig_type=std_logic lab=d_irb}
N 1960 200 1960 220 {lab=irb}
C {devices/lab_pin.sym} 1960 220 0 1 {name=l34 sig_type=std_logic lab=irb}
N 1920 170 1900 170 {lab=en_rb_b}
C {devices/lab_pin.sym} 1900 170 0 0 {name=l35 sig_type=std_logic lab=en_rb_b}
N 1960 170 2000 170 {lab=vdd}
C {devices/lab_pin.sym} 2000 170 0 1 {name=l36 sig_type=std_logic lab=vdd}
T {output ivcm (select group irb)} 400 300 0 0 0.35 0.35 {}
C {symbols/pfet_06v0.sym} 500 420 0 0 {name=PM_ivcm_oa
L=4u
W=80u
nf=20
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
N 520 390 520 370 {lab=vdd}
C {devices/lab_pin.sym} 520 370 0 1 {name=l37 sig_type=std_logic lab=vdd}
N 520 450 520 470 {lab=c_ivcm_oa}
C {devices/lab_pin.sym} 520 470 0 1 {name=l38 sig_type=std_logic lab=c_ivcm_oa}
N 480 420 460 420 {lab=vpg_oa}
C {devices/lab_pin.sym} 460 420 0 0 {name=l39 sig_type=std_logic lab=vpg_oa}
N 520 420 560 420 {lab=vdd}
C {devices/lab_pin.sym} 560 420 0 1 {name=l40 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 500 590 0 0 {name=PC_ivcm_oa
L=1u
W=20u
nf=5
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
N 520 560 520 540 {lab=c_ivcm_oa}
C {devices/lab_pin.sym} 520 540 0 1 {name=l41 sig_type=std_logic lab=c_ivcm_oa}
N 520 620 520 640 {lab=ivcm}
C {devices/lab_pin.sym} 520 640 0 1 {name=l42 sig_type=std_logic lab=ivcm}
N 480 590 460 590 {lab=vpcl_irb_oa}
C {devices/lab_pin.sym} 460 590 0 0 {name=l43 sig_type=std_logic lab=vpcl_irb_oa}
N 520 590 560 590 {lab=vdd}
C {devices/lab_pin.sym} 560 590 0 1 {name=l44 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 420 0 0 {name=PM_ivcm_bg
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
N 880 390 880 370 {lab=vdd}
C {devices/lab_pin.sym} 880 370 0 1 {name=l45 sig_type=std_logic lab=vdd}
N 880 450 880 470 {lab=c_ivcm_bg}
C {devices/lab_pin.sym} 880 470 0 1 {name=l46 sig_type=std_logic lab=c_ivcm_bg}
N 840 420 820 420 {lab=vpg_bg}
C {devices/lab_pin.sym} 820 420 0 0 {name=l47 sig_type=std_logic lab=vpg_bg}
N 880 420 920 420 {lab=vdd}
C {devices/lab_pin.sym} 920 420 0 1 {name=l48 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 590 0 0 {name=PC_ivcm_bg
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
N 880 560 880 540 {lab=c_ivcm_bg}
C {devices/lab_pin.sym} 880 540 0 1 {name=l49 sig_type=std_logic lab=c_ivcm_bg}
N 880 620 880 640 {lab=ivcm}
C {devices/lab_pin.sym} 880 640 0 1 {name=l50 sig_type=std_logic lab=ivcm}
N 840 590 820 590 {lab=vpcl_irb_bg}
C {devices/lab_pin.sym} 820 590 0 0 {name=l51 sig_type=std_logic lab=vpcl_irb_bg}
N 880 590 920 590 {lab=vdd}
C {devices/lab_pin.sym} 920 590 0 1 {name=l52 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1220 420 0 0 {name=PM_ivcm_hb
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
N 1240 390 1240 370 {lab=vdd}
C {devices/lab_pin.sym} 1240 370 0 1 {name=l53 sig_type=std_logic lab=vdd}
N 1240 450 1240 470 {lab=c_ivcm_hb}
C {devices/lab_pin.sym} 1240 470 0 1 {name=l54 sig_type=std_logic lab=c_ivcm_hb}
N 1200 420 1180 420 {lab=vpg_h1}
C {devices/lab_pin.sym} 1180 420 0 0 {name=l55 sig_type=std_logic lab=vpg_h1}
N 1240 420 1280 420 {lab=vdd}
C {devices/lab_pin.sym} 1280 420 0 1 {name=l56 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1220 590 0 0 {name=PC_ivcm_hb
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
N 1240 560 1240 540 {lab=c_ivcm_hb}
C {devices/lab_pin.sym} 1240 540 0 1 {name=l57 sig_type=std_logic lab=c_ivcm_hb}
N 1240 620 1240 640 {lab=ivcm}
C {devices/lab_pin.sym} 1240 640 0 1 {name=l58 sig_type=std_logic lab=ivcm}
N 1200 590 1180 590 {lab=vpcl_irb_hb}
C {devices/lab_pin.sym} 1180 590 0 0 {name=l59 sig_type=std_logic lab=vpcl_irb_hb}
N 1240 590 1280 590 {lab=vdd}
C {devices/lab_pin.sym} 1280 590 0 1 {name=l60 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1580 420 0 0 {name=PM_ivcm_ext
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
N 1600 390 1600 370 {lab=vdd}
C {devices/lab_pin.sym} 1600 370 0 1 {name=l61 sig_type=std_logic lab=vdd}
N 1600 450 1600 470 {lab=c_ivcm_ext}
C {devices/lab_pin.sym} 1600 470 0 1 {name=l62 sig_type=std_logic lab=c_ivcm_ext}
N 1560 420 1540 420 {lab=vpg_e}
C {devices/lab_pin.sym} 1540 420 0 0 {name=l63 sig_type=std_logic lab=vpg_e}
N 1600 420 1640 420 {lab=vdd}
C {devices/lab_pin.sym} 1640 420 0 1 {name=l64 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1580 590 0 0 {name=PC_ivcm_ext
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
N 1600 560 1600 540 {lab=c_ivcm_ext}
C {devices/lab_pin.sym} 1600 540 0 1 {name=l65 sig_type=std_logic lab=c_ivcm_ext}
N 1600 620 1600 640 {lab=ivcm}
C {devices/lab_pin.sym} 1600 640 0 1 {name=l66 sig_type=std_logic lab=ivcm}
N 1560 590 1540 590 {lab=vpcl_irb_ext}
C {devices/lab_pin.sym} 1540 590 0 0 {name=l67 sig_type=std_logic lab=vpcl_irb_ext}
N 1600 590 1640 590 {lab=vdd}
C {devices/lab_pin.sym} 1640 590 0 1 {name=l68 sig_type=std_logic lab=vdd}
T {output s2d_iref (select group s2d)  output switch PS_s2d_iref gate bch_s2d_b} 400 720 0 0 0.35 0.35 {}
C {symbols/pfet_06v0.sym} 500 840 0 0 {name=PM_s2d_iref_oa
L=4u
W=80u
nf=20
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
N 520 810 520 790 {lab=vdd}
C {devices/lab_pin.sym} 520 790 0 1 {name=l69 sig_type=std_logic lab=vdd}
N 520 870 520 890 {lab=c_s2d_iref_oa}
C {devices/lab_pin.sym} 520 890 0 1 {name=l70 sig_type=std_logic lab=c_s2d_iref_oa}
N 480 840 460 840 {lab=vpg_oa}
C {devices/lab_pin.sym} 460 840 0 0 {name=l71 sig_type=std_logic lab=vpg_oa}
N 520 840 560 840 {lab=vdd}
C {devices/lab_pin.sym} 560 840 0 1 {name=l72 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 500 1010 0 0 {name=PC_s2d_iref_oa
L=1u
W=20u
nf=5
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
N 520 980 520 960 {lab=c_s2d_iref_oa}
C {devices/lab_pin.sym} 520 960 0 1 {name=l73 sig_type=std_logic lab=c_s2d_iref_oa}
N 520 1040 520 1060 {lab=d_s2d_iref}
C {devices/lab_pin.sym} 520 1060 0 1 {name=l74 sig_type=std_logic lab=d_s2d_iref}
N 480 1010 460 1010 {lab=vpcl_s2d_oa}
C {devices/lab_pin.sym} 460 1010 0 0 {name=l75 sig_type=std_logic lab=vpcl_s2d_oa}
N 520 1010 560 1010 {lab=vdd}
C {devices/lab_pin.sym} 560 1010 0 1 {name=l76 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 840 0 0 {name=PM_s2d_iref_bg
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
N 880 810 880 790 {lab=vdd}
C {devices/lab_pin.sym} 880 790 0 1 {name=l77 sig_type=std_logic lab=vdd}
N 880 870 880 890 {lab=c_s2d_iref_bg}
C {devices/lab_pin.sym} 880 890 0 1 {name=l78 sig_type=std_logic lab=c_s2d_iref_bg}
N 840 840 820 840 {lab=vpg_bg}
C {devices/lab_pin.sym} 820 840 0 0 {name=l79 sig_type=std_logic lab=vpg_bg}
N 880 840 920 840 {lab=vdd}
C {devices/lab_pin.sym} 920 840 0 1 {name=l80 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 1010 0 0 {name=PC_s2d_iref_bg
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
N 880 980 880 960 {lab=c_s2d_iref_bg}
C {devices/lab_pin.sym} 880 960 0 1 {name=l81 sig_type=std_logic lab=c_s2d_iref_bg}
N 880 1040 880 1060 {lab=d_s2d_iref}
C {devices/lab_pin.sym} 880 1060 0 1 {name=l82 sig_type=std_logic lab=d_s2d_iref}
N 840 1010 820 1010 {lab=vpcl_s2d_bg}
C {devices/lab_pin.sym} 820 1010 0 0 {name=l83 sig_type=std_logic lab=vpcl_s2d_bg}
N 880 1010 920 1010 {lab=vdd}
C {devices/lab_pin.sym} 920 1010 0 1 {name=l84 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1220 840 0 0 {name=PM_s2d_iref_hb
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
N 1240 810 1240 790 {lab=vdd}
C {devices/lab_pin.sym} 1240 790 0 1 {name=l85 sig_type=std_logic lab=vdd}
N 1240 870 1240 890 {lab=c_s2d_iref_hb}
C {devices/lab_pin.sym} 1240 890 0 1 {name=l86 sig_type=std_logic lab=c_s2d_iref_hb}
N 1200 840 1180 840 {lab=vpg_h0}
C {devices/lab_pin.sym} 1180 840 0 0 {name=l87 sig_type=std_logic lab=vpg_h0}
N 1240 840 1280 840 {lab=vdd}
C {devices/lab_pin.sym} 1280 840 0 1 {name=l88 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1220 1010 0 0 {name=PC_s2d_iref_hb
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
N 1240 980 1240 960 {lab=c_s2d_iref_hb}
C {devices/lab_pin.sym} 1240 960 0 1 {name=l89 sig_type=std_logic lab=c_s2d_iref_hb}
N 1240 1040 1240 1060 {lab=d_s2d_iref}
C {devices/lab_pin.sym} 1240 1060 0 1 {name=l90 sig_type=std_logic lab=d_s2d_iref}
N 1200 1010 1180 1010 {lab=vpcl_s2d_hb}
C {devices/lab_pin.sym} 1180 1010 0 0 {name=l91 sig_type=std_logic lab=vpcl_s2d_hb}
N 1240 1010 1280 1010 {lab=vdd}
C {devices/lab_pin.sym} 1280 1010 0 1 {name=l92 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1580 840 0 0 {name=PM_s2d_iref_ext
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
N 1600 810 1600 790 {lab=vdd}
C {devices/lab_pin.sym} 1600 790 0 1 {name=l93 sig_type=std_logic lab=vdd}
N 1600 870 1600 890 {lab=c_s2d_iref_ext}
C {devices/lab_pin.sym} 1600 890 0 1 {name=l94 sig_type=std_logic lab=c_s2d_iref_ext}
N 1560 840 1540 840 {lab=vpg_e}
C {devices/lab_pin.sym} 1540 840 0 0 {name=l95 sig_type=std_logic lab=vpg_e}
N 1600 840 1640 840 {lab=vdd}
C {devices/lab_pin.sym} 1640 840 0 1 {name=l96 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1580 1010 0 0 {name=PC_s2d_iref_ext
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
N 1600 980 1600 960 {lab=c_s2d_iref_ext}
C {devices/lab_pin.sym} 1600 960 0 1 {name=l97 sig_type=std_logic lab=c_s2d_iref_ext}
N 1600 1040 1600 1060 {lab=d_s2d_iref}
C {devices/lab_pin.sym} 1600 1060 0 1 {name=l98 sig_type=std_logic lab=d_s2d_iref}
N 1560 1010 1540 1010 {lab=vpcl_s2d_ext}
C {devices/lab_pin.sym} 1540 1010 0 0 {name=l99 sig_type=std_logic lab=vpcl_s2d_ext}
N 1600 1010 1640 1010 {lab=vdd}
C {devices/lab_pin.sym} 1640 1010 0 1 {name=l100 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1940 1010 0 0 {name=PS_s2d_iref
L=1u
W=4u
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
N 1960 980 1960 960 {lab=d_s2d_iref}
C {devices/lab_pin.sym} 1960 960 0 1 {name=l101 sig_type=std_logic lab=d_s2d_iref}
N 1960 1040 1960 1060 {lab=s2d_iref}
C {devices/lab_pin.sym} 1960 1060 0 1 {name=l102 sig_type=std_logic lab=s2d_iref}
N 1920 1010 1900 1010 {lab=bch_s2d_b}
C {devices/lab_pin.sym} 1900 1010 0 0 {name=l103 sig_type=std_logic lab=bch_s2d_b}
N 1960 1010 2000 1010 {lab=vdd}
C {devices/lab_pin.sym} 2000 1010 0 1 {name=l104 sig_type=std_logic lab=vdd}
T {output d2s_iref (select group d2s)  output switch PS_d2s_iref gate bch_d2s_b} 400 1140 0 0 0.35 0.35 {}
C {symbols/pfet_06v0.sym} 500 1260 0 0 {name=PM_d2s_iref_oa
L=4u
W=80u
nf=20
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
N 520 1230 520 1210 {lab=vdd}
C {devices/lab_pin.sym} 520 1210 0 1 {name=l105 sig_type=std_logic lab=vdd}
N 520 1290 520 1310 {lab=c_d2s_iref_oa}
C {devices/lab_pin.sym} 520 1310 0 1 {name=l106 sig_type=std_logic lab=c_d2s_iref_oa}
N 480 1260 460 1260 {lab=vpg_oa}
C {devices/lab_pin.sym} 460 1260 0 0 {name=l107 sig_type=std_logic lab=vpg_oa}
N 520 1260 560 1260 {lab=vdd}
C {devices/lab_pin.sym} 560 1260 0 1 {name=l108 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 500 1430 0 0 {name=PC_d2s_iref_oa
L=1u
W=20u
nf=5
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
N 520 1400 520 1380 {lab=c_d2s_iref_oa}
C {devices/lab_pin.sym} 520 1380 0 1 {name=l109 sig_type=std_logic lab=c_d2s_iref_oa}
N 520 1460 520 1480 {lab=d_d2s_iref}
C {devices/lab_pin.sym} 520 1480 0 1 {name=l110 sig_type=std_logic lab=d_d2s_iref}
N 480 1430 460 1430 {lab=vpcl_d2s_oa}
C {devices/lab_pin.sym} 460 1430 0 0 {name=l111 sig_type=std_logic lab=vpcl_d2s_oa}
N 520 1430 560 1430 {lab=vdd}
C {devices/lab_pin.sym} 560 1430 0 1 {name=l112 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 1260 0 0 {name=PM_d2s_iref_bg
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
N 880 1230 880 1210 {lab=vdd}
C {devices/lab_pin.sym} 880 1210 0 1 {name=l113 sig_type=std_logic lab=vdd}
N 880 1290 880 1310 {lab=c_d2s_iref_bg}
C {devices/lab_pin.sym} 880 1310 0 1 {name=l114 sig_type=std_logic lab=c_d2s_iref_bg}
N 840 1260 820 1260 {lab=vpg_bg}
C {devices/lab_pin.sym} 820 1260 0 0 {name=l115 sig_type=std_logic lab=vpg_bg}
N 880 1260 920 1260 {lab=vdd}
C {devices/lab_pin.sym} 920 1260 0 1 {name=l116 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 1430 0 0 {name=PC_d2s_iref_bg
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
N 880 1400 880 1380 {lab=c_d2s_iref_bg}
C {devices/lab_pin.sym} 880 1380 0 1 {name=l117 sig_type=std_logic lab=c_d2s_iref_bg}
N 880 1460 880 1480 {lab=d_d2s_iref}
C {devices/lab_pin.sym} 880 1480 0 1 {name=l118 sig_type=std_logic lab=d_d2s_iref}
N 840 1430 820 1430 {lab=vpcl_d2s_bg}
C {devices/lab_pin.sym} 820 1430 0 0 {name=l119 sig_type=std_logic lab=vpcl_d2s_bg}
N 880 1430 920 1430 {lab=vdd}
C {devices/lab_pin.sym} 920 1430 0 1 {name=l120 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1220 1260 0 0 {name=PM_d2s_iref_hb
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
N 1240 1230 1240 1210 {lab=vdd}
C {devices/lab_pin.sym} 1240 1210 0 1 {name=l121 sig_type=std_logic lab=vdd}
N 1240 1290 1240 1310 {lab=c_d2s_iref_hb}
C {devices/lab_pin.sym} 1240 1310 0 1 {name=l122 sig_type=std_logic lab=c_d2s_iref_hb}
N 1200 1260 1180 1260 {lab=vpg_h0}
C {devices/lab_pin.sym} 1180 1260 0 0 {name=l123 sig_type=std_logic lab=vpg_h0}
N 1240 1260 1280 1260 {lab=vdd}
C {devices/lab_pin.sym} 1280 1260 0 1 {name=l124 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1220 1430 0 0 {name=PC_d2s_iref_hb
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
N 1240 1400 1240 1380 {lab=c_d2s_iref_hb}
C {devices/lab_pin.sym} 1240 1380 0 1 {name=l125 sig_type=std_logic lab=c_d2s_iref_hb}
N 1240 1460 1240 1480 {lab=d_d2s_iref}
C {devices/lab_pin.sym} 1240 1480 0 1 {name=l126 sig_type=std_logic lab=d_d2s_iref}
N 1200 1430 1180 1430 {lab=vpcl_d2s_hb}
C {devices/lab_pin.sym} 1180 1430 0 0 {name=l127 sig_type=std_logic lab=vpcl_d2s_hb}
N 1240 1430 1280 1430 {lab=vdd}
C {devices/lab_pin.sym} 1280 1430 0 1 {name=l128 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1580 1260 0 0 {name=PM_d2s_iref_ext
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
N 1600 1230 1600 1210 {lab=vdd}
C {devices/lab_pin.sym} 1600 1210 0 1 {name=l129 sig_type=std_logic lab=vdd}
N 1600 1290 1600 1310 {lab=c_d2s_iref_ext}
C {devices/lab_pin.sym} 1600 1310 0 1 {name=l130 sig_type=std_logic lab=c_d2s_iref_ext}
N 1560 1260 1540 1260 {lab=vpg_e}
C {devices/lab_pin.sym} 1540 1260 0 0 {name=l131 sig_type=std_logic lab=vpg_e}
N 1600 1260 1640 1260 {lab=vdd}
C {devices/lab_pin.sym} 1640 1260 0 1 {name=l132 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1580 1430 0 0 {name=PC_d2s_iref_ext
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
N 1600 1400 1600 1380 {lab=c_d2s_iref_ext}
C {devices/lab_pin.sym} 1600 1380 0 1 {name=l133 sig_type=std_logic lab=c_d2s_iref_ext}
N 1600 1460 1600 1480 {lab=d_d2s_iref}
C {devices/lab_pin.sym} 1600 1480 0 1 {name=l134 sig_type=std_logic lab=d_d2s_iref}
N 1560 1430 1540 1430 {lab=vpcl_d2s_ext}
C {devices/lab_pin.sym} 1540 1430 0 0 {name=l135 sig_type=std_logic lab=vpcl_d2s_ext}
N 1600 1430 1640 1430 {lab=vdd}
C {devices/lab_pin.sym} 1640 1430 0 1 {name=l136 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1940 1430 0 0 {name=PS_d2s_iref
L=1u
W=4u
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
N 1960 1400 1960 1380 {lab=d_d2s_iref}
C {devices/lab_pin.sym} 1960 1380 0 1 {name=l137 sig_type=std_logic lab=d_d2s_iref}
N 1960 1460 1960 1480 {lab=d2s_iref}
C {devices/lab_pin.sym} 1960 1480 0 1 {name=l138 sig_type=std_logic lab=d2s_iref}
N 1920 1430 1900 1430 {lab=bch_d2s_b}
C {devices/lab_pin.sym} 1900 1430 0 0 {name=l139 sig_type=std_logic lab=bch_d2s_b}
N 1960 1430 2000 1430 {lab=vdd}
C {devices/lab_pin.sym} 2000 1430 0 1 {name=l140 sig_type=std_logic lab=vdd}
T {output iref (select group iref)} 400 1560 0 0 0.35 0.35 {}
C {symbols/pfet_06v0.sym} 500 1680 0 0 {name=PM_iref_oa
L=4u
W=80u
nf=20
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
N 520 1650 520 1630 {lab=vdd}
C {devices/lab_pin.sym} 520 1630 0 1 {name=l141 sig_type=std_logic lab=vdd}
N 520 1710 520 1730 {lab=c_iref_oa}
C {devices/lab_pin.sym} 520 1730 0 1 {name=l142 sig_type=std_logic lab=c_iref_oa}
N 480 1680 460 1680 {lab=vpg_oa}
C {devices/lab_pin.sym} 460 1680 0 0 {name=l143 sig_type=std_logic lab=vpg_oa}
N 520 1680 560 1680 {lab=vdd}
C {devices/lab_pin.sym} 560 1680 0 1 {name=l144 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 500 1850 0 0 {name=PC_iref_oa
L=1u
W=20u
nf=5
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
N 520 1820 520 1800 {lab=c_iref_oa}
C {devices/lab_pin.sym} 520 1800 0 1 {name=l145 sig_type=std_logic lab=c_iref_oa}
N 520 1880 520 1900 {lab=iref}
C {devices/lab_pin.sym} 520 1900 0 1 {name=l146 sig_type=std_logic lab=iref}
N 480 1850 460 1850 {lab=vpcl_iref_oa}
C {devices/lab_pin.sym} 460 1850 0 0 {name=l147 sig_type=std_logic lab=vpcl_iref_oa}
N 520 1850 560 1850 {lab=vdd}
C {devices/lab_pin.sym} 560 1850 0 1 {name=l148 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 1680 0 0 {name=PM_iref_bg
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
N 880 1650 880 1630 {lab=vdd}
C {devices/lab_pin.sym} 880 1630 0 1 {name=l149 sig_type=std_logic lab=vdd}
N 880 1710 880 1730 {lab=c_iref_bg}
C {devices/lab_pin.sym} 880 1730 0 1 {name=l150 sig_type=std_logic lab=c_iref_bg}
N 840 1680 820 1680 {lab=vpg_bg}
C {devices/lab_pin.sym} 820 1680 0 0 {name=l151 sig_type=std_logic lab=vpg_bg}
N 880 1680 920 1680 {lab=vdd}
C {devices/lab_pin.sym} 920 1680 0 1 {name=l152 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 1850 0 0 {name=PC_iref_bg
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
N 880 1820 880 1800 {lab=c_iref_bg}
C {devices/lab_pin.sym} 880 1800 0 1 {name=l153 sig_type=std_logic lab=c_iref_bg}
N 880 1880 880 1900 {lab=iref}
C {devices/lab_pin.sym} 880 1900 0 1 {name=l154 sig_type=std_logic lab=iref}
N 840 1850 820 1850 {lab=vpcl_iref_bg}
C {devices/lab_pin.sym} 820 1850 0 0 {name=l155 sig_type=std_logic lab=vpcl_iref_bg}
N 880 1850 920 1850 {lab=vdd}
C {devices/lab_pin.sym} 920 1850 0 1 {name=l156 sig_type=std_logic lab=vdd}
T {cascode-gate selection, one-hot per group: <g>_<src> high passes vpc of the source to vpcl_<g>_<src>; low, PU pulls it to vdd} 400 2180 0 0 0.35 0.35 {}
C {symbols/nfet_06v0.sym} 500 2300 0 0 {name=TN_irb_oa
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
N 520 2270 520 2250 {lab=vpc_oa}
C {devices/lab_pin.sym} 520 2250 0 1 {name=l157 sig_type=std_logic lab=vpc_oa}
N 520 2330 520 2350 {lab=vpcl_irb_oa}
C {devices/lab_pin.sym} 520 2350 0 1 {name=l158 sig_type=std_logic lab=vpcl_irb_oa}
N 480 2300 460 2300 {lab=irb_oa}
C {devices/lab_pin.sym} 460 2300 0 0 {name=l159 sig_type=std_logic lab=irb_oa}
N 520 2300 560 2300 {lab=vss}
C {devices/lab_pin.sym} 560 2300 0 1 {name=l160 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 700 2300 0 0 {name=TP_irb_oa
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
N 720 2270 720 2250 {lab=vpcl_irb_oa}
C {devices/lab_pin.sym} 720 2250 0 1 {name=l161 sig_type=std_logic lab=vpcl_irb_oa}
N 720 2330 720 2350 {lab=vpc_oa}
C {devices/lab_pin.sym} 720 2350 0 1 {name=l162 sig_type=std_logic lab=vpc_oa}
N 680 2300 660 2300 {lab=irb_oa_b}
C {devices/lab_pin.sym} 660 2300 0 0 {name=l163 sig_type=std_logic lab=irb_oa_b}
N 720 2300 760 2300 {lab=vdd}
C {devices/lab_pin.sym} 760 2300 0 1 {name=l164 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 600 2490 0 0 {name=PU_irb_oa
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
N 620 2460 620 2440 {lab=vdd}
C {devices/lab_pin.sym} 620 2440 0 1 {name=l165 sig_type=std_logic lab=vdd}
N 620 2520 620 2540 {lab=vpcl_irb_oa}
C {devices/lab_pin.sym} 620 2540 0 1 {name=l166 sig_type=std_logic lab=vpcl_irb_oa}
N 580 2490 560 2490 {lab=irb_oa}
C {devices/lab_pin.sym} 560 2490 0 0 {name=l167 sig_type=std_logic lab=irb_oa}
N 620 2490 660 2490 {lab=vdd}
C {devices/lab_pin.sym} 660 2490 0 1 {name=l168 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 980 2300 0 0 {name=TN_irb_bg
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
N 1000 2270 1000 2250 {lab=vpc_bg}
C {devices/lab_pin.sym} 1000 2250 0 1 {name=l169 sig_type=std_logic lab=vpc_bg}
N 1000 2330 1000 2350 {lab=vpcl_irb_bg}
C {devices/lab_pin.sym} 1000 2350 0 1 {name=l170 sig_type=std_logic lab=vpcl_irb_bg}
N 960 2300 940 2300 {lab=irb_bg}
C {devices/lab_pin.sym} 940 2300 0 0 {name=l171 sig_type=std_logic lab=irb_bg}
N 1000 2300 1040 2300 {lab=vss}
C {devices/lab_pin.sym} 1040 2300 0 1 {name=l172 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1180 2300 0 0 {name=TP_irb_bg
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
N 1200 2270 1200 2250 {lab=vpcl_irb_bg}
C {devices/lab_pin.sym} 1200 2250 0 1 {name=l173 sig_type=std_logic lab=vpcl_irb_bg}
N 1200 2330 1200 2350 {lab=vpc_bg}
C {devices/lab_pin.sym} 1200 2350 0 1 {name=l174 sig_type=std_logic lab=vpc_bg}
N 1160 2300 1140 2300 {lab=irb_bg_b}
C {devices/lab_pin.sym} 1140 2300 0 0 {name=l175 sig_type=std_logic lab=irb_bg_b}
N 1200 2300 1240 2300 {lab=vdd}
C {devices/lab_pin.sym} 1240 2300 0 1 {name=l176 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1080 2490 0 0 {name=PU_irb_bg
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
N 1100 2460 1100 2440 {lab=vdd}
C {devices/lab_pin.sym} 1100 2440 0 1 {name=l177 sig_type=std_logic lab=vdd}
N 1100 2520 1100 2540 {lab=vpcl_irb_bg}
C {devices/lab_pin.sym} 1100 2540 0 1 {name=l178 sig_type=std_logic lab=vpcl_irb_bg}
N 1060 2490 1040 2490 {lab=irb_bg}
C {devices/lab_pin.sym} 1040 2490 0 0 {name=l179 sig_type=std_logic lab=irb_bg}
N 1100 2490 1140 2490 {lab=vdd}
C {devices/lab_pin.sym} 1140 2490 0 1 {name=l180 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 1460 2300 0 0 {name=TN_irb_hb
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
N 1480 2270 1480 2250 {lab=vpc_h1}
C {devices/lab_pin.sym} 1480 2250 0 1 {name=l181 sig_type=std_logic lab=vpc_h1}
N 1480 2330 1480 2350 {lab=vpcl_irb_hb}
C {devices/lab_pin.sym} 1480 2350 0 1 {name=l182 sig_type=std_logic lab=vpcl_irb_hb}
N 1440 2300 1420 2300 {lab=irb_hb}
C {devices/lab_pin.sym} 1420 2300 0 0 {name=l183 sig_type=std_logic lab=irb_hb}
N 1480 2300 1520 2300 {lab=vss}
C {devices/lab_pin.sym} 1520 2300 0 1 {name=l184 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1660 2300 0 0 {name=TP_irb_hb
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
N 1680 2270 1680 2250 {lab=vpcl_irb_hb}
C {devices/lab_pin.sym} 1680 2250 0 1 {name=l185 sig_type=std_logic lab=vpcl_irb_hb}
N 1680 2330 1680 2350 {lab=vpc_h1}
C {devices/lab_pin.sym} 1680 2350 0 1 {name=l186 sig_type=std_logic lab=vpc_h1}
N 1640 2300 1620 2300 {lab=irb_hb_b}
C {devices/lab_pin.sym} 1620 2300 0 0 {name=l187 sig_type=std_logic lab=irb_hb_b}
N 1680 2300 1720 2300 {lab=vdd}
C {devices/lab_pin.sym} 1720 2300 0 1 {name=l188 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1560 2490 0 0 {name=PU_irb_hb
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
N 1580 2460 1580 2440 {lab=vdd}
C {devices/lab_pin.sym} 1580 2440 0 1 {name=l189 sig_type=std_logic lab=vdd}
N 1580 2520 1580 2540 {lab=vpcl_irb_hb}
C {devices/lab_pin.sym} 1580 2540 0 1 {name=l190 sig_type=std_logic lab=vpcl_irb_hb}
N 1540 2490 1520 2490 {lab=irb_hb}
C {devices/lab_pin.sym} 1520 2490 0 0 {name=l191 sig_type=std_logic lab=irb_hb}
N 1580 2490 1620 2490 {lab=vdd}
C {devices/lab_pin.sym} 1620 2490 0 1 {name=l192 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 1940 2300 0 0 {name=TN_irb_ext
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
N 1960 2270 1960 2250 {lab=vpc_e}
C {devices/lab_pin.sym} 1960 2250 0 1 {name=l193 sig_type=std_logic lab=vpc_e}
N 1960 2330 1960 2350 {lab=vpcl_irb_ext}
C {devices/lab_pin.sym} 1960 2350 0 1 {name=l194 sig_type=std_logic lab=vpcl_irb_ext}
N 1920 2300 1900 2300 {lab=irb_ext}
C {devices/lab_pin.sym} 1900 2300 0 0 {name=l195 sig_type=std_logic lab=irb_ext}
N 1960 2300 2000 2300 {lab=vss}
C {devices/lab_pin.sym} 2000 2300 0 1 {name=l196 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 2140 2300 0 0 {name=TP_irb_ext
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
N 2160 2270 2160 2250 {lab=vpcl_irb_ext}
C {devices/lab_pin.sym} 2160 2250 0 1 {name=l197 sig_type=std_logic lab=vpcl_irb_ext}
N 2160 2330 2160 2350 {lab=vpc_e}
C {devices/lab_pin.sym} 2160 2350 0 1 {name=l198 sig_type=std_logic lab=vpc_e}
N 2120 2300 2100 2300 {lab=irb_ext_b}
C {devices/lab_pin.sym} 2100 2300 0 0 {name=l199 sig_type=std_logic lab=irb_ext_b}
N 2160 2300 2200 2300 {lab=vdd}
C {devices/lab_pin.sym} 2200 2300 0 1 {name=l200 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2040 2490 0 0 {name=PU_irb_ext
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
N 2060 2460 2060 2440 {lab=vdd}
C {devices/lab_pin.sym} 2060 2440 0 1 {name=l201 sig_type=std_logic lab=vdd}
N 2060 2520 2060 2540 {lab=vpcl_irb_ext}
C {devices/lab_pin.sym} 2060 2540 0 1 {name=l202 sig_type=std_logic lab=vpcl_irb_ext}
N 2020 2490 2000 2490 {lab=irb_ext}
C {devices/lab_pin.sym} 2000 2490 0 0 {name=l203 sig_type=std_logic lab=irb_ext}
N 2060 2490 2100 2490 {lab=vdd}
C {devices/lab_pin.sym} 2100 2490 0 1 {name=l204 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 2420 2300 0 0 {name=TN_s2d_oa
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
N 2440 2270 2440 2250 {lab=vpc_oa}
C {devices/lab_pin.sym} 2440 2250 0 1 {name=l205 sig_type=std_logic lab=vpc_oa}
N 2440 2330 2440 2350 {lab=vpcl_s2d_oa}
C {devices/lab_pin.sym} 2440 2350 0 1 {name=l206 sig_type=std_logic lab=vpcl_s2d_oa}
N 2400 2300 2380 2300 {lab=s2d_oa}
C {devices/lab_pin.sym} 2380 2300 0 0 {name=l207 sig_type=std_logic lab=s2d_oa}
N 2440 2300 2480 2300 {lab=vss}
C {devices/lab_pin.sym} 2480 2300 0 1 {name=l208 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 2620 2300 0 0 {name=TP_s2d_oa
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
N 2640 2270 2640 2250 {lab=vpcl_s2d_oa}
C {devices/lab_pin.sym} 2640 2250 0 1 {name=l209 sig_type=std_logic lab=vpcl_s2d_oa}
N 2640 2330 2640 2350 {lab=vpc_oa}
C {devices/lab_pin.sym} 2640 2350 0 1 {name=l210 sig_type=std_logic lab=vpc_oa}
N 2600 2300 2580 2300 {lab=s2d_oa_b}
C {devices/lab_pin.sym} 2580 2300 0 0 {name=l211 sig_type=std_logic lab=s2d_oa_b}
N 2640 2300 2680 2300 {lab=vdd}
C {devices/lab_pin.sym} 2680 2300 0 1 {name=l212 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2520 2490 0 0 {name=PU_s2d_oa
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
N 2540 2460 2540 2440 {lab=vdd}
C {devices/lab_pin.sym} 2540 2440 0 1 {name=l213 sig_type=std_logic lab=vdd}
N 2540 2520 2540 2540 {lab=vpcl_s2d_oa}
C {devices/lab_pin.sym} 2540 2540 0 1 {name=l214 sig_type=std_logic lab=vpcl_s2d_oa}
N 2500 2490 2480 2490 {lab=s2d_oa}
C {devices/lab_pin.sym} 2480 2490 0 0 {name=l215 sig_type=std_logic lab=s2d_oa}
N 2540 2490 2580 2490 {lab=vdd}
C {devices/lab_pin.sym} 2580 2490 0 1 {name=l216 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 2900 2300 0 0 {name=TN_s2d_bg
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
N 2920 2270 2920 2250 {lab=vpc_bg}
C {devices/lab_pin.sym} 2920 2250 0 1 {name=l217 sig_type=std_logic lab=vpc_bg}
N 2920 2330 2920 2350 {lab=vpcl_s2d_bg}
C {devices/lab_pin.sym} 2920 2350 0 1 {name=l218 sig_type=std_logic lab=vpcl_s2d_bg}
N 2880 2300 2860 2300 {lab=s2d_bg}
C {devices/lab_pin.sym} 2860 2300 0 0 {name=l219 sig_type=std_logic lab=s2d_bg}
N 2920 2300 2960 2300 {lab=vss}
C {devices/lab_pin.sym} 2960 2300 0 1 {name=l220 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 3100 2300 0 0 {name=TP_s2d_bg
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
N 3120 2270 3120 2250 {lab=vpcl_s2d_bg}
C {devices/lab_pin.sym} 3120 2250 0 1 {name=l221 sig_type=std_logic lab=vpcl_s2d_bg}
N 3120 2330 3120 2350 {lab=vpc_bg}
C {devices/lab_pin.sym} 3120 2350 0 1 {name=l222 sig_type=std_logic lab=vpc_bg}
N 3080 2300 3060 2300 {lab=s2d_bg_b}
C {devices/lab_pin.sym} 3060 2300 0 0 {name=l223 sig_type=std_logic lab=s2d_bg_b}
N 3120 2300 3160 2300 {lab=vdd}
C {devices/lab_pin.sym} 3160 2300 0 1 {name=l224 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3000 2490 0 0 {name=PU_s2d_bg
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
N 3020 2460 3020 2440 {lab=vdd}
C {devices/lab_pin.sym} 3020 2440 0 1 {name=l225 sig_type=std_logic lab=vdd}
N 3020 2520 3020 2540 {lab=vpcl_s2d_bg}
C {devices/lab_pin.sym} 3020 2540 0 1 {name=l226 sig_type=std_logic lab=vpcl_s2d_bg}
N 2980 2490 2960 2490 {lab=s2d_bg}
C {devices/lab_pin.sym} 2960 2490 0 0 {name=l227 sig_type=std_logic lab=s2d_bg}
N 3020 2490 3060 2490 {lab=vdd}
C {devices/lab_pin.sym} 3060 2490 0 1 {name=l228 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 3380 2300 0 0 {name=TN_s2d_hb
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
N 3400 2270 3400 2250 {lab=vpc_h0}
C {devices/lab_pin.sym} 3400 2250 0 1 {name=l229 sig_type=std_logic lab=vpc_h0}
N 3400 2330 3400 2350 {lab=vpcl_s2d_hb}
C {devices/lab_pin.sym} 3400 2350 0 1 {name=l230 sig_type=std_logic lab=vpcl_s2d_hb}
N 3360 2300 3340 2300 {lab=s2d_hb}
C {devices/lab_pin.sym} 3340 2300 0 0 {name=l231 sig_type=std_logic lab=s2d_hb}
N 3400 2300 3440 2300 {lab=vss}
C {devices/lab_pin.sym} 3440 2300 0 1 {name=l232 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 3580 2300 0 0 {name=TP_s2d_hb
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
N 3600 2270 3600 2250 {lab=vpcl_s2d_hb}
C {devices/lab_pin.sym} 3600 2250 0 1 {name=l233 sig_type=std_logic lab=vpcl_s2d_hb}
N 3600 2330 3600 2350 {lab=vpc_h0}
C {devices/lab_pin.sym} 3600 2350 0 1 {name=l234 sig_type=std_logic lab=vpc_h0}
N 3560 2300 3540 2300 {lab=s2d_hb_b}
C {devices/lab_pin.sym} 3540 2300 0 0 {name=l235 sig_type=std_logic lab=s2d_hb_b}
N 3600 2300 3640 2300 {lab=vdd}
C {devices/lab_pin.sym} 3640 2300 0 1 {name=l236 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3480 2490 0 0 {name=PU_s2d_hb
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
N 3500 2460 3500 2440 {lab=vdd}
C {devices/lab_pin.sym} 3500 2440 0 1 {name=l237 sig_type=std_logic lab=vdd}
N 3500 2520 3500 2540 {lab=vpcl_s2d_hb}
C {devices/lab_pin.sym} 3500 2540 0 1 {name=l238 sig_type=std_logic lab=vpcl_s2d_hb}
N 3460 2490 3440 2490 {lab=s2d_hb}
C {devices/lab_pin.sym} 3440 2490 0 0 {name=l239 sig_type=std_logic lab=s2d_hb}
N 3500 2490 3540 2490 {lab=vdd}
C {devices/lab_pin.sym} 3540 2490 0 1 {name=l240 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 3860 2300 0 0 {name=TN_s2d_ext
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
N 3880 2270 3880 2250 {lab=vpc_e}
C {devices/lab_pin.sym} 3880 2250 0 1 {name=l241 sig_type=std_logic lab=vpc_e}
N 3880 2330 3880 2350 {lab=vpcl_s2d_ext}
C {devices/lab_pin.sym} 3880 2350 0 1 {name=l242 sig_type=std_logic lab=vpcl_s2d_ext}
N 3840 2300 3820 2300 {lab=s2d_ext}
C {devices/lab_pin.sym} 3820 2300 0 0 {name=l243 sig_type=std_logic lab=s2d_ext}
N 3880 2300 3920 2300 {lab=vss}
C {devices/lab_pin.sym} 3920 2300 0 1 {name=l244 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 4060 2300 0 0 {name=TP_s2d_ext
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
N 4080 2270 4080 2250 {lab=vpcl_s2d_ext}
C {devices/lab_pin.sym} 4080 2250 0 1 {name=l245 sig_type=std_logic lab=vpcl_s2d_ext}
N 4080 2330 4080 2350 {lab=vpc_e}
C {devices/lab_pin.sym} 4080 2350 0 1 {name=l246 sig_type=std_logic lab=vpc_e}
N 4040 2300 4020 2300 {lab=s2d_ext_b}
C {devices/lab_pin.sym} 4020 2300 0 0 {name=l247 sig_type=std_logic lab=s2d_ext_b}
N 4080 2300 4120 2300 {lab=vdd}
C {devices/lab_pin.sym} 4120 2300 0 1 {name=l248 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3960 2490 0 0 {name=PU_s2d_ext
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
N 3980 2460 3980 2440 {lab=vdd}
C {devices/lab_pin.sym} 3980 2440 0 1 {name=l249 sig_type=std_logic lab=vdd}
N 3980 2520 3980 2540 {lab=vpcl_s2d_ext}
C {devices/lab_pin.sym} 3980 2540 0 1 {name=l250 sig_type=std_logic lab=vpcl_s2d_ext}
N 3940 2490 3920 2490 {lab=s2d_ext}
C {devices/lab_pin.sym} 3920 2490 0 0 {name=l251 sig_type=std_logic lab=s2d_ext}
N 3980 2490 4020 2490 {lab=vdd}
C {devices/lab_pin.sym} 4020 2490 0 1 {name=l252 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 500 2720 0 0 {name=TN_d2s_oa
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
N 520 2690 520 2670 {lab=vpc_oa}
C {devices/lab_pin.sym} 520 2670 0 1 {name=l253 sig_type=std_logic lab=vpc_oa}
N 520 2750 520 2770 {lab=vpcl_d2s_oa}
C {devices/lab_pin.sym} 520 2770 0 1 {name=l254 sig_type=std_logic lab=vpcl_d2s_oa}
N 480 2720 460 2720 {lab=d2s_oa}
C {devices/lab_pin.sym} 460 2720 0 0 {name=l255 sig_type=std_logic lab=d2s_oa}
N 520 2720 560 2720 {lab=vss}
C {devices/lab_pin.sym} 560 2720 0 1 {name=l256 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 700 2720 0 0 {name=TP_d2s_oa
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
N 720 2690 720 2670 {lab=vpcl_d2s_oa}
C {devices/lab_pin.sym} 720 2670 0 1 {name=l257 sig_type=std_logic lab=vpcl_d2s_oa}
N 720 2750 720 2770 {lab=vpc_oa}
C {devices/lab_pin.sym} 720 2770 0 1 {name=l258 sig_type=std_logic lab=vpc_oa}
N 680 2720 660 2720 {lab=d2s_oa_b}
C {devices/lab_pin.sym} 660 2720 0 0 {name=l259 sig_type=std_logic lab=d2s_oa_b}
N 720 2720 760 2720 {lab=vdd}
C {devices/lab_pin.sym} 760 2720 0 1 {name=l260 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 600 2910 0 0 {name=PU_d2s_oa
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
N 620 2880 620 2860 {lab=vdd}
C {devices/lab_pin.sym} 620 2860 0 1 {name=l261 sig_type=std_logic lab=vdd}
N 620 2940 620 2960 {lab=vpcl_d2s_oa}
C {devices/lab_pin.sym} 620 2960 0 1 {name=l262 sig_type=std_logic lab=vpcl_d2s_oa}
N 580 2910 560 2910 {lab=d2s_oa}
C {devices/lab_pin.sym} 560 2910 0 0 {name=l263 sig_type=std_logic lab=d2s_oa}
N 620 2910 660 2910 {lab=vdd}
C {devices/lab_pin.sym} 660 2910 0 1 {name=l264 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 980 2720 0 0 {name=TN_d2s_bg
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
N 1000 2690 1000 2670 {lab=vpc_bg}
C {devices/lab_pin.sym} 1000 2670 0 1 {name=l265 sig_type=std_logic lab=vpc_bg}
N 1000 2750 1000 2770 {lab=vpcl_d2s_bg}
C {devices/lab_pin.sym} 1000 2770 0 1 {name=l266 sig_type=std_logic lab=vpcl_d2s_bg}
N 960 2720 940 2720 {lab=d2s_bg}
C {devices/lab_pin.sym} 940 2720 0 0 {name=l267 sig_type=std_logic lab=d2s_bg}
N 1000 2720 1040 2720 {lab=vss}
C {devices/lab_pin.sym} 1040 2720 0 1 {name=l268 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1180 2720 0 0 {name=TP_d2s_bg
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
N 1200 2690 1200 2670 {lab=vpcl_d2s_bg}
C {devices/lab_pin.sym} 1200 2670 0 1 {name=l269 sig_type=std_logic lab=vpcl_d2s_bg}
N 1200 2750 1200 2770 {lab=vpc_bg}
C {devices/lab_pin.sym} 1200 2770 0 1 {name=l270 sig_type=std_logic lab=vpc_bg}
N 1160 2720 1140 2720 {lab=d2s_bg_b}
C {devices/lab_pin.sym} 1140 2720 0 0 {name=l271 sig_type=std_logic lab=d2s_bg_b}
N 1200 2720 1240 2720 {lab=vdd}
C {devices/lab_pin.sym} 1240 2720 0 1 {name=l272 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1080 2910 0 0 {name=PU_d2s_bg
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
N 1100 2880 1100 2860 {lab=vdd}
C {devices/lab_pin.sym} 1100 2860 0 1 {name=l273 sig_type=std_logic lab=vdd}
N 1100 2940 1100 2960 {lab=vpcl_d2s_bg}
C {devices/lab_pin.sym} 1100 2960 0 1 {name=l274 sig_type=std_logic lab=vpcl_d2s_bg}
N 1060 2910 1040 2910 {lab=d2s_bg}
C {devices/lab_pin.sym} 1040 2910 0 0 {name=l275 sig_type=std_logic lab=d2s_bg}
N 1100 2910 1140 2910 {lab=vdd}
C {devices/lab_pin.sym} 1140 2910 0 1 {name=l276 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 1460 2720 0 0 {name=TN_d2s_hb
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
N 1480 2690 1480 2670 {lab=vpc_h0}
C {devices/lab_pin.sym} 1480 2670 0 1 {name=l277 sig_type=std_logic lab=vpc_h0}
N 1480 2750 1480 2770 {lab=vpcl_d2s_hb}
C {devices/lab_pin.sym} 1480 2770 0 1 {name=l278 sig_type=std_logic lab=vpcl_d2s_hb}
N 1440 2720 1420 2720 {lab=d2s_hb}
C {devices/lab_pin.sym} 1420 2720 0 0 {name=l279 sig_type=std_logic lab=d2s_hb}
N 1480 2720 1520 2720 {lab=vss}
C {devices/lab_pin.sym} 1520 2720 0 1 {name=l280 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1660 2720 0 0 {name=TP_d2s_hb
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
N 1680 2690 1680 2670 {lab=vpcl_d2s_hb}
C {devices/lab_pin.sym} 1680 2670 0 1 {name=l281 sig_type=std_logic lab=vpcl_d2s_hb}
N 1680 2750 1680 2770 {lab=vpc_h0}
C {devices/lab_pin.sym} 1680 2770 0 1 {name=l282 sig_type=std_logic lab=vpc_h0}
N 1640 2720 1620 2720 {lab=d2s_hb_b}
C {devices/lab_pin.sym} 1620 2720 0 0 {name=l283 sig_type=std_logic lab=d2s_hb_b}
N 1680 2720 1720 2720 {lab=vdd}
C {devices/lab_pin.sym} 1720 2720 0 1 {name=l284 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1560 2910 0 0 {name=PU_d2s_hb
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
N 1580 2880 1580 2860 {lab=vdd}
C {devices/lab_pin.sym} 1580 2860 0 1 {name=l285 sig_type=std_logic lab=vdd}
N 1580 2940 1580 2960 {lab=vpcl_d2s_hb}
C {devices/lab_pin.sym} 1580 2960 0 1 {name=l286 sig_type=std_logic lab=vpcl_d2s_hb}
N 1540 2910 1520 2910 {lab=d2s_hb}
C {devices/lab_pin.sym} 1520 2910 0 0 {name=l287 sig_type=std_logic lab=d2s_hb}
N 1580 2910 1620 2910 {lab=vdd}
C {devices/lab_pin.sym} 1620 2910 0 1 {name=l288 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 1940 2720 0 0 {name=TN_d2s_ext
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
N 1960 2690 1960 2670 {lab=vpc_e}
C {devices/lab_pin.sym} 1960 2670 0 1 {name=l289 sig_type=std_logic lab=vpc_e}
N 1960 2750 1960 2770 {lab=vpcl_d2s_ext}
C {devices/lab_pin.sym} 1960 2770 0 1 {name=l290 sig_type=std_logic lab=vpcl_d2s_ext}
N 1920 2720 1900 2720 {lab=d2s_ext}
C {devices/lab_pin.sym} 1900 2720 0 0 {name=l291 sig_type=std_logic lab=d2s_ext}
N 1960 2720 2000 2720 {lab=vss}
C {devices/lab_pin.sym} 2000 2720 0 1 {name=l292 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 2140 2720 0 0 {name=TP_d2s_ext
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
N 2160 2690 2160 2670 {lab=vpcl_d2s_ext}
C {devices/lab_pin.sym} 2160 2670 0 1 {name=l293 sig_type=std_logic lab=vpcl_d2s_ext}
N 2160 2750 2160 2770 {lab=vpc_e}
C {devices/lab_pin.sym} 2160 2770 0 1 {name=l294 sig_type=std_logic lab=vpc_e}
N 2120 2720 2100 2720 {lab=d2s_ext_b}
C {devices/lab_pin.sym} 2100 2720 0 0 {name=l295 sig_type=std_logic lab=d2s_ext_b}
N 2160 2720 2200 2720 {lab=vdd}
C {devices/lab_pin.sym} 2200 2720 0 1 {name=l296 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2040 2910 0 0 {name=PU_d2s_ext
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
N 2060 2880 2060 2860 {lab=vdd}
C {devices/lab_pin.sym} 2060 2860 0 1 {name=l297 sig_type=std_logic lab=vdd}
N 2060 2940 2060 2960 {lab=vpcl_d2s_ext}
C {devices/lab_pin.sym} 2060 2960 0 1 {name=l298 sig_type=std_logic lab=vpcl_d2s_ext}
N 2020 2910 2000 2910 {lab=d2s_ext}
C {devices/lab_pin.sym} 2000 2910 0 0 {name=l299 sig_type=std_logic lab=d2s_ext}
N 2060 2910 2100 2910 {lab=vdd}
C {devices/lab_pin.sym} 2100 2910 0 1 {name=l300 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 2420 2720 0 0 {name=TN_iref_oa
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
N 2440 2690 2440 2670 {lab=vpc_oa}
C {devices/lab_pin.sym} 2440 2670 0 1 {name=l301 sig_type=std_logic lab=vpc_oa}
N 2440 2750 2440 2770 {lab=vpcl_iref_oa}
C {devices/lab_pin.sym} 2440 2770 0 1 {name=l302 sig_type=std_logic lab=vpcl_iref_oa}
N 2400 2720 2380 2720 {lab=iref_oa}
C {devices/lab_pin.sym} 2380 2720 0 0 {name=l303 sig_type=std_logic lab=iref_oa}
N 2440 2720 2480 2720 {lab=vss}
C {devices/lab_pin.sym} 2480 2720 0 1 {name=l304 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 2620 2720 0 0 {name=TP_iref_oa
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
N 2640 2690 2640 2670 {lab=vpcl_iref_oa}
C {devices/lab_pin.sym} 2640 2670 0 1 {name=l305 sig_type=std_logic lab=vpcl_iref_oa}
N 2640 2750 2640 2770 {lab=vpc_oa}
C {devices/lab_pin.sym} 2640 2770 0 1 {name=l306 sig_type=std_logic lab=vpc_oa}
N 2600 2720 2580 2720 {lab=iref_oa_b}
C {devices/lab_pin.sym} 2580 2720 0 0 {name=l307 sig_type=std_logic lab=iref_oa_b}
N 2640 2720 2680 2720 {lab=vdd}
C {devices/lab_pin.sym} 2680 2720 0 1 {name=l308 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2520 2910 0 0 {name=PU_iref_oa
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
N 2540 2880 2540 2860 {lab=vdd}
C {devices/lab_pin.sym} 2540 2860 0 1 {name=l309 sig_type=std_logic lab=vdd}
N 2540 2940 2540 2960 {lab=vpcl_iref_oa}
C {devices/lab_pin.sym} 2540 2960 0 1 {name=l310 sig_type=std_logic lab=vpcl_iref_oa}
N 2500 2910 2480 2910 {lab=iref_oa}
C {devices/lab_pin.sym} 2480 2910 0 0 {name=l311 sig_type=std_logic lab=iref_oa}
N 2540 2910 2580 2910 {lab=vdd}
C {devices/lab_pin.sym} 2580 2910 0 1 {name=l312 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 2900 2720 0 0 {name=TN_iref_bg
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
N 2920 2690 2920 2670 {lab=vpc_bg}
C {devices/lab_pin.sym} 2920 2670 0 1 {name=l313 sig_type=std_logic lab=vpc_bg}
N 2920 2750 2920 2770 {lab=vpcl_iref_bg}
C {devices/lab_pin.sym} 2920 2770 0 1 {name=l314 sig_type=std_logic lab=vpcl_iref_bg}
N 2880 2720 2860 2720 {lab=iref_bg}
C {devices/lab_pin.sym} 2860 2720 0 0 {name=l315 sig_type=std_logic lab=iref_bg}
N 2920 2720 2960 2720 {lab=vss}
C {devices/lab_pin.sym} 2960 2720 0 1 {name=l316 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 3100 2720 0 0 {name=TP_iref_bg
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
N 3120 2690 3120 2670 {lab=vpcl_iref_bg}
C {devices/lab_pin.sym} 3120 2670 0 1 {name=l317 sig_type=std_logic lab=vpcl_iref_bg}
N 3120 2750 3120 2770 {lab=vpc_bg}
C {devices/lab_pin.sym} 3120 2770 0 1 {name=l318 sig_type=std_logic lab=vpc_bg}
N 3080 2720 3060 2720 {lab=iref_bg_b}
C {devices/lab_pin.sym} 3060 2720 0 0 {name=l319 sig_type=std_logic lab=iref_bg_b}
N 3120 2720 3160 2720 {lab=vdd}
C {devices/lab_pin.sym} 3160 2720 0 1 {name=l320 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3000 2910 0 0 {name=PU_iref_bg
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
N 3020 2880 3020 2860 {lab=vdd}
C {devices/lab_pin.sym} 3020 2860 0 1 {name=l321 sig_type=std_logic lab=vdd}
N 3020 2940 3020 2960 {lab=vpcl_iref_bg}
C {devices/lab_pin.sym} 3020 2960 0 1 {name=l322 sig_type=std_logic lab=vpcl_iref_bg}
N 2980 2910 2960 2910 {lab=iref_bg}
C {devices/lab_pin.sym} 2960 2910 0 0 {name=l323 sig_type=std_logic lab=iref_bg}
N 3020 2910 3060 2910 {lab=vdd}
C {devices/lab_pin.sym} 3060 2910 0 1 {name=l324 sig_type=std_logic lab=vdd}
C {devices/iopin.sym} 60 -200 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} 60 -160 0 1 {name=p_vss lab=vss}
C {devices/ipin.sym} 60 -120 0 0 {name=p_vpg_oa lab=vpg_oa}
C {devices/ipin.sym} 60 -80 0 0 {name=p_vpc_oa lab=vpc_oa}
C {devices/ipin.sym} 60 -40 0 0 {name=p_vpg_bg lab=vpg_bg}
C {devices/ipin.sym} 60 0 0 0 {name=p_vpc_bg lab=vpc_bg}
C {devices/ipin.sym} 60 40 0 0 {name=p_vpg_h0 lab=vpg_h0}
C {devices/ipin.sym} 60 80 0 0 {name=p_vpc_h0 lab=vpc_h0}
C {devices/ipin.sym} 60 120 0 0 {name=p_vpg_h1 lab=vpg_h1}
C {devices/ipin.sym} 60 160 0 0 {name=p_vpc_h1 lab=vpc_h1}
C {devices/ipin.sym} 60 200 0 0 {name=p_vpg_e lab=vpg_e}
C {devices/ipin.sym} 60 240 0 0 {name=p_vpc_e lab=vpc_e}
C {devices/opin.sym} 140 280 0 0 {name=p_irb lab=irb}
C {devices/opin.sym} 140 320 0 0 {name=p_ivcm lab=ivcm}
C {devices/opin.sym} 140 360 0 0 {name=p_s2d_iref lab=s2d_iref}
C {devices/opin.sym} 140 400 0 0 {name=p_d2s_iref lab=d2s_iref}
C {devices/opin.sym} 140 440 0 0 {name=p_iref lab=iref}
C {devices/ipin.sym} 60 480 0 0 {name=p_en_rb_b lab=en_rb_b}
C {devices/ipin.sym} 60 520 0 0 {name=p_bch_s2d_b lab=bch_s2d_b}
C {devices/ipin.sym} 60 560 0 0 {name=p_bch_d2s_b lab=bch_d2s_b}
C {devices/ipin.sym} 60 600 0 0 {name=p_irb_oa lab=irb_oa}
C {devices/ipin.sym} 60 640 0 0 {name=p_irb_oa_b lab=irb_oa_b}
C {devices/ipin.sym} 60 680 0 0 {name=p_irb_bg lab=irb_bg}
C {devices/ipin.sym} 60 720 0 0 {name=p_irb_bg_b lab=irb_bg_b}
C {devices/ipin.sym} 60 760 0 0 {name=p_irb_hb lab=irb_hb}
C {devices/ipin.sym} 60 800 0 0 {name=p_irb_hb_b lab=irb_hb_b}
C {devices/ipin.sym} 60 840 0 0 {name=p_irb_ext lab=irb_ext}
C {devices/ipin.sym} 60 880 0 0 {name=p_irb_ext_b lab=irb_ext_b}
C {devices/ipin.sym} 60 920 0 0 {name=p_s2d_oa lab=s2d_oa}
C {devices/ipin.sym} 60 960 0 0 {name=p_s2d_oa_b lab=s2d_oa_b}
C {devices/ipin.sym} 60 1000 0 0 {name=p_s2d_bg lab=s2d_bg}
C {devices/ipin.sym} 60 1040 0 0 {name=p_s2d_bg_b lab=s2d_bg_b}
C {devices/ipin.sym} 60 1080 0 0 {name=p_s2d_hb lab=s2d_hb}
C {devices/ipin.sym} 60 1120 0 0 {name=p_s2d_hb_b lab=s2d_hb_b}
C {devices/ipin.sym} 60 1160 0 0 {name=p_s2d_ext lab=s2d_ext}
C {devices/ipin.sym} 60 1200 0 0 {name=p_s2d_ext_b lab=s2d_ext_b}
C {devices/ipin.sym} 60 1240 0 0 {name=p_d2s_oa lab=d2s_oa}
C {devices/ipin.sym} 60 1280 0 0 {name=p_d2s_oa_b lab=d2s_oa_b}
C {devices/ipin.sym} 60 1320 0 0 {name=p_d2s_bg lab=d2s_bg}
C {devices/ipin.sym} 60 1360 0 0 {name=p_d2s_bg_b lab=d2s_bg_b}
C {devices/ipin.sym} 60 1400 0 0 {name=p_d2s_hb lab=d2s_hb}
C {devices/ipin.sym} 60 1440 0 0 {name=p_d2s_hb_b lab=d2s_hb_b}
C {devices/ipin.sym} 60 1480 0 0 {name=p_d2s_ext lab=d2s_ext}
C {devices/ipin.sym} 60 1520 0 0 {name=p_d2s_ext_b lab=d2s_ext_b}
C {devices/ipin.sym} 60 1560 0 0 {name=p_iref_oa lab=iref_oa}
C {devices/ipin.sym} 60 1600 0 0 {name=p_iref_oa_b lab=iref_oa_b}
C {devices/ipin.sym} 60 1640 0 0 {name=p_iref_bg lab=iref_bg}
C {devices/ipin.sym} 60 1680 0 0 {name=p_iref_bg_b lab=iref_bg_b}
T {bias_dist_pd (13 Dec redesign): per-channel cascoded PMOS legs, one per source (OA, bandgap, harness receiver,
external receiver), selected one-hot by cascode gate. Netlist: macros/bias_dist_pd/netlist/source/bias_dist_pd.spice.
Drawn as a connectivity-exact draft (labels on every terminal), generated from the netlist; layout: l2-slot.} 60 -520 0 0 0.4 0.4 {}
