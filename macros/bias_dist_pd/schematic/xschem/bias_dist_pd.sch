v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
C {symbols/pfet_06v0.sym} 400 0 0 0 {name=PM_irb_oa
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
N 420 -30 420 -50 {lab=vdd}
C {devices/lab_pin.sym} 420 -50 0 1 {name=l1 sig_type=std_logic lab=vdd}
N 420 30 420 50 {lab=c_irb_oa}
C {devices/lab_pin.sym} 420 50 0 1 {name=l2 sig_type=std_logic lab=c_irb_oa}
N 380 0 360 0 {lab=vpg_oa}
C {devices/lab_pin.sym} 360 0 0 0 {name=l3 sig_type=std_logic lab=vpg_oa}
N 420 0 460 0 {lab=vdd}
C {devices/lab_pin.sym} 460 0 0 1 {name=l4 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 760 0 0 0 {name=PC_irb_oa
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
N 780 -30 780 -50 {lab=c_irb_oa}
C {devices/lab_pin.sym} 780 -50 0 1 {name=l5 sig_type=std_logic lab=c_irb_oa}
N 780 30 780 50 {lab=d_irb}
C {devices/lab_pin.sym} 780 50 0 1 {name=l6 sig_type=std_logic lab=d_irb}
N 740 0 720 0 {lab=vpcl_irb_oa}
C {devices/lab_pin.sym} 720 0 0 0 {name=l7 sig_type=std_logic lab=vpcl_irb_oa}
N 780 0 820 0 {lab=vdd}
C {devices/lab_pin.sym} 820 0 0 1 {name=l8 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1120 0 0 0 {name=PM_irb_bg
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
N 1140 -30 1140 -50 {lab=vdd}
C {devices/lab_pin.sym} 1140 -50 0 1 {name=l9 sig_type=std_logic lab=vdd}
N 1140 30 1140 50 {lab=c_irb_bg}
C {devices/lab_pin.sym} 1140 50 0 1 {name=l10 sig_type=std_logic lab=c_irb_bg}
N 1100 0 1080 0 {lab=vpg_bg}
C {devices/lab_pin.sym} 1080 0 0 0 {name=l11 sig_type=std_logic lab=vpg_bg}
N 1140 0 1180 0 {lab=vdd}
C {devices/lab_pin.sym} 1180 0 0 1 {name=l12 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1480 0 0 0 {name=PC_irb_bg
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
N 1500 -30 1500 -50 {lab=c_irb_bg}
C {devices/lab_pin.sym} 1500 -50 0 1 {name=l13 sig_type=std_logic lab=c_irb_bg}
N 1500 30 1500 50 {lab=d_irb}
C {devices/lab_pin.sym} 1500 50 0 1 {name=l14 sig_type=std_logic lab=d_irb}
N 1460 0 1440 0 {lab=vpcl_irb_bg}
C {devices/lab_pin.sym} 1440 0 0 0 {name=l15 sig_type=std_logic lab=vpcl_irb_bg}
N 1500 0 1540 0 {lab=vdd}
C {devices/lab_pin.sym} 1540 0 0 1 {name=l16 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1840 0 0 0 {name=PM_irb_hb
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
N 1860 -30 1860 -50 {lab=vdd}
C {devices/lab_pin.sym} 1860 -50 0 1 {name=l17 sig_type=std_logic lab=vdd}
N 1860 30 1860 50 {lab=c_irb_hb}
C {devices/lab_pin.sym} 1860 50 0 1 {name=l18 sig_type=std_logic lab=c_irb_hb}
N 1820 0 1800 0 {lab=vpg_h1}
C {devices/lab_pin.sym} 1800 0 0 0 {name=l19 sig_type=std_logic lab=vpg_h1}
N 1860 0 1900 0 {lab=vdd}
C {devices/lab_pin.sym} 1900 0 0 1 {name=l20 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2200 0 0 0 {name=PC_irb_hb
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
N 2220 -30 2220 -50 {lab=c_irb_hb}
C {devices/lab_pin.sym} 2220 -50 0 1 {name=l21 sig_type=std_logic lab=c_irb_hb}
N 2220 30 2220 50 {lab=d_irb}
C {devices/lab_pin.sym} 2220 50 0 1 {name=l22 sig_type=std_logic lab=d_irb}
N 2180 0 2160 0 {lab=vpcl_irb_hb}
C {devices/lab_pin.sym} 2160 0 0 0 {name=l23 sig_type=std_logic lab=vpcl_irb_hb}
N 2220 0 2260 0 {lab=vdd}
C {devices/lab_pin.sym} 2260 0 0 1 {name=l24 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2560 0 0 0 {name=PM_irb_ext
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
N 2580 -30 2580 -50 {lab=vdd}
C {devices/lab_pin.sym} 2580 -50 0 1 {name=l25 sig_type=std_logic lab=vdd}
N 2580 30 2580 50 {lab=c_irb_ext}
C {devices/lab_pin.sym} 2580 50 0 1 {name=l26 sig_type=std_logic lab=c_irb_ext}
N 2540 0 2520 0 {lab=vpg_e}
C {devices/lab_pin.sym} 2520 0 0 0 {name=l27 sig_type=std_logic lab=vpg_e}
N 2580 0 2620 0 {lab=vdd}
C {devices/lab_pin.sym} 2620 0 0 1 {name=l28 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2920 0 0 0 {name=PC_irb_ext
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
N 2940 -30 2940 -50 {lab=c_irb_ext}
C {devices/lab_pin.sym} 2940 -50 0 1 {name=l29 sig_type=std_logic lab=c_irb_ext}
N 2940 30 2940 50 {lab=d_irb}
C {devices/lab_pin.sym} 2940 50 0 1 {name=l30 sig_type=std_logic lab=d_irb}
N 2900 0 2880 0 {lab=vpcl_irb_ext}
C {devices/lab_pin.sym} 2880 0 0 0 {name=l31 sig_type=std_logic lab=vpcl_irb_ext}
N 2940 0 2980 0 {lab=vdd}
C {devices/lab_pin.sym} 2980 0 0 1 {name=l32 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3280 0 0 0 {name=PS_irb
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
N 3300 -30 3300 -50 {lab=d_irb}
C {devices/lab_pin.sym} 3300 -50 0 1 {name=l33 sig_type=std_logic lab=d_irb}
N 3300 30 3300 50 {lab=irb}
C {devices/lab_pin.sym} 3300 50 0 1 {name=l34 sig_type=std_logic lab=irb}
N 3260 0 3240 0 {lab=en_rb_b}
C {devices/lab_pin.sym} 3240 0 0 0 {name=l35 sig_type=std_logic lab=en_rb_b}
N 3300 0 3340 0 {lab=vdd}
C {devices/lab_pin.sym} 3340 0 0 1 {name=l36 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3640 0 0 0 {name=PM_ivcm_oa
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
N 3660 -30 3660 -50 {lab=vdd}
C {devices/lab_pin.sym} 3660 -50 0 1 {name=l37 sig_type=std_logic lab=vdd}
N 3660 30 3660 50 {lab=c_ivcm_oa}
C {devices/lab_pin.sym} 3660 50 0 1 {name=l38 sig_type=std_logic lab=c_ivcm_oa}
N 3620 0 3600 0 {lab=vpg_oa}
C {devices/lab_pin.sym} 3600 0 0 0 {name=l39 sig_type=std_logic lab=vpg_oa}
N 3660 0 3700 0 {lab=vdd}
C {devices/lab_pin.sym} 3700 0 0 1 {name=l40 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 400 260 0 0 {name=PC_ivcm_oa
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
N 420 230 420 210 {lab=c_ivcm_oa}
C {devices/lab_pin.sym} 420 210 0 1 {name=l41 sig_type=std_logic lab=c_ivcm_oa}
N 420 290 420 310 {lab=ivcm}
C {devices/lab_pin.sym} 420 310 0 1 {name=l42 sig_type=std_logic lab=ivcm}
N 380 260 360 260 {lab=vpcl_irb_oa}
C {devices/lab_pin.sym} 360 260 0 0 {name=l43 sig_type=std_logic lab=vpcl_irb_oa}
N 420 260 460 260 {lab=vdd}
C {devices/lab_pin.sym} 460 260 0 1 {name=l44 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 760 260 0 0 {name=PM_ivcm_bg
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
N 780 230 780 210 {lab=vdd}
C {devices/lab_pin.sym} 780 210 0 1 {name=l45 sig_type=std_logic lab=vdd}
N 780 290 780 310 {lab=c_ivcm_bg}
C {devices/lab_pin.sym} 780 310 0 1 {name=l46 sig_type=std_logic lab=c_ivcm_bg}
N 740 260 720 260 {lab=vpg_bg}
C {devices/lab_pin.sym} 720 260 0 0 {name=l47 sig_type=std_logic lab=vpg_bg}
N 780 260 820 260 {lab=vdd}
C {devices/lab_pin.sym} 820 260 0 1 {name=l48 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1120 260 0 0 {name=PC_ivcm_bg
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
N 1140 230 1140 210 {lab=c_ivcm_bg}
C {devices/lab_pin.sym} 1140 210 0 1 {name=l49 sig_type=std_logic lab=c_ivcm_bg}
N 1140 290 1140 310 {lab=ivcm}
C {devices/lab_pin.sym} 1140 310 0 1 {name=l50 sig_type=std_logic lab=ivcm}
N 1100 260 1080 260 {lab=vpcl_irb_bg}
C {devices/lab_pin.sym} 1080 260 0 0 {name=l51 sig_type=std_logic lab=vpcl_irb_bg}
N 1140 260 1180 260 {lab=vdd}
C {devices/lab_pin.sym} 1180 260 0 1 {name=l52 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1480 260 0 0 {name=PM_ivcm_hb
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
N 1500 230 1500 210 {lab=vdd}
C {devices/lab_pin.sym} 1500 210 0 1 {name=l53 sig_type=std_logic lab=vdd}
N 1500 290 1500 310 {lab=c_ivcm_hb}
C {devices/lab_pin.sym} 1500 310 0 1 {name=l54 sig_type=std_logic lab=c_ivcm_hb}
N 1460 260 1440 260 {lab=vpg_h1}
C {devices/lab_pin.sym} 1440 260 0 0 {name=l55 sig_type=std_logic lab=vpg_h1}
N 1500 260 1540 260 {lab=vdd}
C {devices/lab_pin.sym} 1540 260 0 1 {name=l56 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1840 260 0 0 {name=PC_ivcm_hb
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
N 1860 230 1860 210 {lab=c_ivcm_hb}
C {devices/lab_pin.sym} 1860 210 0 1 {name=l57 sig_type=std_logic lab=c_ivcm_hb}
N 1860 290 1860 310 {lab=ivcm}
C {devices/lab_pin.sym} 1860 310 0 1 {name=l58 sig_type=std_logic lab=ivcm}
N 1820 260 1800 260 {lab=vpcl_irb_hb}
C {devices/lab_pin.sym} 1800 260 0 0 {name=l59 sig_type=std_logic lab=vpcl_irb_hb}
N 1860 260 1900 260 {lab=vdd}
C {devices/lab_pin.sym} 1900 260 0 1 {name=l60 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2200 260 0 0 {name=PM_ivcm_ext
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
N 2220 230 2220 210 {lab=vdd}
C {devices/lab_pin.sym} 2220 210 0 1 {name=l61 sig_type=std_logic lab=vdd}
N 2220 290 2220 310 {lab=c_ivcm_ext}
C {devices/lab_pin.sym} 2220 310 0 1 {name=l62 sig_type=std_logic lab=c_ivcm_ext}
N 2180 260 2160 260 {lab=vpg_e}
C {devices/lab_pin.sym} 2160 260 0 0 {name=l63 sig_type=std_logic lab=vpg_e}
N 2220 260 2260 260 {lab=vdd}
C {devices/lab_pin.sym} 2260 260 0 1 {name=l64 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2560 260 0 0 {name=PC_ivcm_ext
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
N 2580 230 2580 210 {lab=c_ivcm_ext}
C {devices/lab_pin.sym} 2580 210 0 1 {name=l65 sig_type=std_logic lab=c_ivcm_ext}
N 2580 290 2580 310 {lab=ivcm}
C {devices/lab_pin.sym} 2580 310 0 1 {name=l66 sig_type=std_logic lab=ivcm}
N 2540 260 2520 260 {lab=vpcl_irb_ext}
C {devices/lab_pin.sym} 2520 260 0 0 {name=l67 sig_type=std_logic lab=vpcl_irb_ext}
N 2580 260 2620 260 {lab=vdd}
C {devices/lab_pin.sym} 2620 260 0 1 {name=l68 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2920 260 0 0 {name=PM_s2d_iref_oa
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
N 2940 230 2940 210 {lab=vdd}
C {devices/lab_pin.sym} 2940 210 0 1 {name=l69 sig_type=std_logic lab=vdd}
N 2940 290 2940 310 {lab=c_s2d_iref_oa}
C {devices/lab_pin.sym} 2940 310 0 1 {name=l70 sig_type=std_logic lab=c_s2d_iref_oa}
N 2900 260 2880 260 {lab=vpg_oa}
C {devices/lab_pin.sym} 2880 260 0 0 {name=l71 sig_type=std_logic lab=vpg_oa}
N 2940 260 2980 260 {lab=vdd}
C {devices/lab_pin.sym} 2980 260 0 1 {name=l72 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3280 260 0 0 {name=PC_s2d_iref_oa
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
N 3300 230 3300 210 {lab=c_s2d_iref_oa}
C {devices/lab_pin.sym} 3300 210 0 1 {name=l73 sig_type=std_logic lab=c_s2d_iref_oa}
N 3300 290 3300 310 {lab=d_s2d_iref}
C {devices/lab_pin.sym} 3300 310 0 1 {name=l74 sig_type=std_logic lab=d_s2d_iref}
N 3260 260 3240 260 {lab=vpcl_s2d_oa}
C {devices/lab_pin.sym} 3240 260 0 0 {name=l75 sig_type=std_logic lab=vpcl_s2d_oa}
N 3300 260 3340 260 {lab=vdd}
C {devices/lab_pin.sym} 3340 260 0 1 {name=l76 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3640 260 0 0 {name=PM_s2d_iref_bg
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
N 3660 230 3660 210 {lab=vdd}
C {devices/lab_pin.sym} 3660 210 0 1 {name=l77 sig_type=std_logic lab=vdd}
N 3660 290 3660 310 {lab=c_s2d_iref_bg}
C {devices/lab_pin.sym} 3660 310 0 1 {name=l78 sig_type=std_logic lab=c_s2d_iref_bg}
N 3620 260 3600 260 {lab=vpg_bg}
C {devices/lab_pin.sym} 3600 260 0 0 {name=l79 sig_type=std_logic lab=vpg_bg}
N 3660 260 3700 260 {lab=vdd}
C {devices/lab_pin.sym} 3700 260 0 1 {name=l80 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 400 520 0 0 {name=PC_s2d_iref_bg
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
N 420 490 420 470 {lab=c_s2d_iref_bg}
C {devices/lab_pin.sym} 420 470 0 1 {name=l81 sig_type=std_logic lab=c_s2d_iref_bg}
N 420 550 420 570 {lab=d_s2d_iref}
C {devices/lab_pin.sym} 420 570 0 1 {name=l82 sig_type=std_logic lab=d_s2d_iref}
N 380 520 360 520 {lab=vpcl_s2d_bg}
C {devices/lab_pin.sym} 360 520 0 0 {name=l83 sig_type=std_logic lab=vpcl_s2d_bg}
N 420 520 460 520 {lab=vdd}
C {devices/lab_pin.sym} 460 520 0 1 {name=l84 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 760 520 0 0 {name=PM_s2d_iref_hb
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
N 780 490 780 470 {lab=vdd}
C {devices/lab_pin.sym} 780 470 0 1 {name=l85 sig_type=std_logic lab=vdd}
N 780 550 780 570 {lab=c_s2d_iref_hb}
C {devices/lab_pin.sym} 780 570 0 1 {name=l86 sig_type=std_logic lab=c_s2d_iref_hb}
N 740 520 720 520 {lab=vpg_h0}
C {devices/lab_pin.sym} 720 520 0 0 {name=l87 sig_type=std_logic lab=vpg_h0}
N 780 520 820 520 {lab=vdd}
C {devices/lab_pin.sym} 820 520 0 1 {name=l88 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1120 520 0 0 {name=PC_s2d_iref_hb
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
N 1140 490 1140 470 {lab=c_s2d_iref_hb}
C {devices/lab_pin.sym} 1140 470 0 1 {name=l89 sig_type=std_logic lab=c_s2d_iref_hb}
N 1140 550 1140 570 {lab=d_s2d_iref}
C {devices/lab_pin.sym} 1140 570 0 1 {name=l90 sig_type=std_logic lab=d_s2d_iref}
N 1100 520 1080 520 {lab=vpcl_s2d_hb}
C {devices/lab_pin.sym} 1080 520 0 0 {name=l91 sig_type=std_logic lab=vpcl_s2d_hb}
N 1140 520 1180 520 {lab=vdd}
C {devices/lab_pin.sym} 1180 520 0 1 {name=l92 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1480 520 0 0 {name=PM_s2d_iref_ext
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
N 1500 490 1500 470 {lab=vdd}
C {devices/lab_pin.sym} 1500 470 0 1 {name=l93 sig_type=std_logic lab=vdd}
N 1500 550 1500 570 {lab=c_s2d_iref_ext}
C {devices/lab_pin.sym} 1500 570 0 1 {name=l94 sig_type=std_logic lab=c_s2d_iref_ext}
N 1460 520 1440 520 {lab=vpg_e}
C {devices/lab_pin.sym} 1440 520 0 0 {name=l95 sig_type=std_logic lab=vpg_e}
N 1500 520 1540 520 {lab=vdd}
C {devices/lab_pin.sym} 1540 520 0 1 {name=l96 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1840 520 0 0 {name=PC_s2d_iref_ext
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
N 1860 490 1860 470 {lab=c_s2d_iref_ext}
C {devices/lab_pin.sym} 1860 470 0 1 {name=l97 sig_type=std_logic lab=c_s2d_iref_ext}
N 1860 550 1860 570 {lab=d_s2d_iref}
C {devices/lab_pin.sym} 1860 570 0 1 {name=l98 sig_type=std_logic lab=d_s2d_iref}
N 1820 520 1800 520 {lab=vpcl_s2d_ext}
C {devices/lab_pin.sym} 1800 520 0 0 {name=l99 sig_type=std_logic lab=vpcl_s2d_ext}
N 1860 520 1900 520 {lab=vdd}
C {devices/lab_pin.sym} 1900 520 0 1 {name=l100 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2200 520 0 0 {name=PS_s2d_iref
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
N 2220 490 2220 470 {lab=d_s2d_iref}
C {devices/lab_pin.sym} 2220 470 0 1 {name=l101 sig_type=std_logic lab=d_s2d_iref}
N 2220 550 2220 570 {lab=s2d_iref}
C {devices/lab_pin.sym} 2220 570 0 1 {name=l102 sig_type=std_logic lab=s2d_iref}
N 2180 520 2160 520 {lab=bch_s2d_b}
C {devices/lab_pin.sym} 2160 520 0 0 {name=l103 sig_type=std_logic lab=bch_s2d_b}
N 2220 520 2260 520 {lab=vdd}
C {devices/lab_pin.sym} 2260 520 0 1 {name=l104 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2560 520 0 0 {name=PM_d2s_iref_oa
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
N 2580 490 2580 470 {lab=vdd}
C {devices/lab_pin.sym} 2580 470 0 1 {name=l105 sig_type=std_logic lab=vdd}
N 2580 550 2580 570 {lab=c_d2s_iref_oa}
C {devices/lab_pin.sym} 2580 570 0 1 {name=l106 sig_type=std_logic lab=c_d2s_iref_oa}
N 2540 520 2520 520 {lab=vpg_oa}
C {devices/lab_pin.sym} 2520 520 0 0 {name=l107 sig_type=std_logic lab=vpg_oa}
N 2580 520 2620 520 {lab=vdd}
C {devices/lab_pin.sym} 2620 520 0 1 {name=l108 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2920 520 0 0 {name=PC_d2s_iref_oa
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
N 2940 490 2940 470 {lab=c_d2s_iref_oa}
C {devices/lab_pin.sym} 2940 470 0 1 {name=l109 sig_type=std_logic lab=c_d2s_iref_oa}
N 2940 550 2940 570 {lab=d_d2s_iref}
C {devices/lab_pin.sym} 2940 570 0 1 {name=l110 sig_type=std_logic lab=d_d2s_iref}
N 2900 520 2880 520 {lab=vpcl_d2s_oa}
C {devices/lab_pin.sym} 2880 520 0 0 {name=l111 sig_type=std_logic lab=vpcl_d2s_oa}
N 2940 520 2980 520 {lab=vdd}
C {devices/lab_pin.sym} 2980 520 0 1 {name=l112 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3280 520 0 0 {name=PM_d2s_iref_bg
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
N 3300 490 3300 470 {lab=vdd}
C {devices/lab_pin.sym} 3300 470 0 1 {name=l113 sig_type=std_logic lab=vdd}
N 3300 550 3300 570 {lab=c_d2s_iref_bg}
C {devices/lab_pin.sym} 3300 570 0 1 {name=l114 sig_type=std_logic lab=c_d2s_iref_bg}
N 3260 520 3240 520 {lab=vpg_bg}
C {devices/lab_pin.sym} 3240 520 0 0 {name=l115 sig_type=std_logic lab=vpg_bg}
N 3300 520 3340 520 {lab=vdd}
C {devices/lab_pin.sym} 3340 520 0 1 {name=l116 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3640 520 0 0 {name=PC_d2s_iref_bg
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
N 3660 490 3660 470 {lab=c_d2s_iref_bg}
C {devices/lab_pin.sym} 3660 470 0 1 {name=l117 sig_type=std_logic lab=c_d2s_iref_bg}
N 3660 550 3660 570 {lab=d_d2s_iref}
C {devices/lab_pin.sym} 3660 570 0 1 {name=l118 sig_type=std_logic lab=d_d2s_iref}
N 3620 520 3600 520 {lab=vpcl_d2s_bg}
C {devices/lab_pin.sym} 3600 520 0 0 {name=l119 sig_type=std_logic lab=vpcl_d2s_bg}
N 3660 520 3700 520 {lab=vdd}
C {devices/lab_pin.sym} 3700 520 0 1 {name=l120 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 400 780 0 0 {name=PM_d2s_iref_hb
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
N 420 750 420 730 {lab=vdd}
C {devices/lab_pin.sym} 420 730 0 1 {name=l121 sig_type=std_logic lab=vdd}
N 420 810 420 830 {lab=c_d2s_iref_hb}
C {devices/lab_pin.sym} 420 830 0 1 {name=l122 sig_type=std_logic lab=c_d2s_iref_hb}
N 380 780 360 780 {lab=vpg_h0}
C {devices/lab_pin.sym} 360 780 0 0 {name=l123 sig_type=std_logic lab=vpg_h0}
N 420 780 460 780 {lab=vdd}
C {devices/lab_pin.sym} 460 780 0 1 {name=l124 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 760 780 0 0 {name=PC_d2s_iref_hb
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
N 780 750 780 730 {lab=c_d2s_iref_hb}
C {devices/lab_pin.sym} 780 730 0 1 {name=l125 sig_type=std_logic lab=c_d2s_iref_hb}
N 780 810 780 830 {lab=d_d2s_iref}
C {devices/lab_pin.sym} 780 830 0 1 {name=l126 sig_type=std_logic lab=d_d2s_iref}
N 740 780 720 780 {lab=vpcl_d2s_hb}
C {devices/lab_pin.sym} 720 780 0 0 {name=l127 sig_type=std_logic lab=vpcl_d2s_hb}
N 780 780 820 780 {lab=vdd}
C {devices/lab_pin.sym} 820 780 0 1 {name=l128 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1120 780 0 0 {name=PM_d2s_iref_ext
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
N 1140 750 1140 730 {lab=vdd}
C {devices/lab_pin.sym} 1140 730 0 1 {name=l129 sig_type=std_logic lab=vdd}
N 1140 810 1140 830 {lab=c_d2s_iref_ext}
C {devices/lab_pin.sym} 1140 830 0 1 {name=l130 sig_type=std_logic lab=c_d2s_iref_ext}
N 1100 780 1080 780 {lab=vpg_e}
C {devices/lab_pin.sym} 1080 780 0 0 {name=l131 sig_type=std_logic lab=vpg_e}
N 1140 780 1180 780 {lab=vdd}
C {devices/lab_pin.sym} 1180 780 0 1 {name=l132 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1480 780 0 0 {name=PC_d2s_iref_ext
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
N 1500 750 1500 730 {lab=c_d2s_iref_ext}
C {devices/lab_pin.sym} 1500 730 0 1 {name=l133 sig_type=std_logic lab=c_d2s_iref_ext}
N 1500 810 1500 830 {lab=d_d2s_iref}
C {devices/lab_pin.sym} 1500 830 0 1 {name=l134 sig_type=std_logic lab=d_d2s_iref}
N 1460 780 1440 780 {lab=vpcl_d2s_ext}
C {devices/lab_pin.sym} 1440 780 0 0 {name=l135 sig_type=std_logic lab=vpcl_d2s_ext}
N 1500 780 1540 780 {lab=vdd}
C {devices/lab_pin.sym} 1540 780 0 1 {name=l136 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1840 780 0 0 {name=PS_d2s_iref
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
N 1860 750 1860 730 {lab=d_d2s_iref}
C {devices/lab_pin.sym} 1860 730 0 1 {name=l137 sig_type=std_logic lab=d_d2s_iref}
N 1860 810 1860 830 {lab=d2s_iref}
C {devices/lab_pin.sym} 1860 830 0 1 {name=l138 sig_type=std_logic lab=d2s_iref}
N 1820 780 1800 780 {lab=bch_d2s_b}
C {devices/lab_pin.sym} 1800 780 0 0 {name=l139 sig_type=std_logic lab=bch_d2s_b}
N 1860 780 1900 780 {lab=vdd}
C {devices/lab_pin.sym} 1900 780 0 1 {name=l140 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2200 780 0 0 {name=PM_iref_oa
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
N 2220 750 2220 730 {lab=vdd}
C {devices/lab_pin.sym} 2220 730 0 1 {name=l141 sig_type=std_logic lab=vdd}
N 2220 810 2220 830 {lab=c_iref_oa}
C {devices/lab_pin.sym} 2220 830 0 1 {name=l142 sig_type=std_logic lab=c_iref_oa}
N 2180 780 2160 780 {lab=vpg_oa}
C {devices/lab_pin.sym} 2160 780 0 0 {name=l143 sig_type=std_logic lab=vpg_oa}
N 2220 780 2260 780 {lab=vdd}
C {devices/lab_pin.sym} 2260 780 0 1 {name=l144 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2560 780 0 0 {name=PC_iref_oa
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
N 2580 750 2580 730 {lab=c_iref_oa}
C {devices/lab_pin.sym} 2580 730 0 1 {name=l145 sig_type=std_logic lab=c_iref_oa}
N 2580 810 2580 830 {lab=iref}
C {devices/lab_pin.sym} 2580 830 0 1 {name=l146 sig_type=std_logic lab=iref}
N 2540 780 2520 780 {lab=vpcl_iref_oa}
C {devices/lab_pin.sym} 2520 780 0 0 {name=l147 sig_type=std_logic lab=vpcl_iref_oa}
N 2580 780 2620 780 {lab=vdd}
C {devices/lab_pin.sym} 2620 780 0 1 {name=l148 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2920 780 0 0 {name=PM_iref_bg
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
N 2940 750 2940 730 {lab=vdd}
C {devices/lab_pin.sym} 2940 730 0 1 {name=l149 sig_type=std_logic lab=vdd}
N 2940 810 2940 830 {lab=c_iref_bg}
C {devices/lab_pin.sym} 2940 830 0 1 {name=l150 sig_type=std_logic lab=c_iref_bg}
N 2900 780 2880 780 {lab=vpg_bg}
C {devices/lab_pin.sym} 2880 780 0 0 {name=l151 sig_type=std_logic lab=vpg_bg}
N 2940 780 2980 780 {lab=vdd}
C {devices/lab_pin.sym} 2980 780 0 1 {name=l152 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3280 780 0 0 {name=PC_iref_bg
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
N 3300 750 3300 730 {lab=c_iref_bg}
C {devices/lab_pin.sym} 3300 730 0 1 {name=l153 sig_type=std_logic lab=c_iref_bg}
N 3300 810 3300 830 {lab=iref}
C {devices/lab_pin.sym} 3300 830 0 1 {name=l154 sig_type=std_logic lab=iref}
N 3260 780 3240 780 {lab=vpcl_iref_bg}
C {devices/lab_pin.sym} 3240 780 0 0 {name=l155 sig_type=std_logic lab=vpcl_iref_bg}
N 3300 780 3340 780 {lab=vdd}
C {devices/lab_pin.sym} 3340 780 0 1 {name=l156 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 3640 780 0 0 {name=TN_irb_oa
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
N 3660 750 3660 730 {lab=vpc_oa}
C {devices/lab_pin.sym} 3660 730 0 1 {name=l157 sig_type=std_logic lab=vpc_oa}
N 3660 810 3660 830 {lab=vpcl_irb_oa}
C {devices/lab_pin.sym} 3660 830 0 1 {name=l158 sig_type=std_logic lab=vpcl_irb_oa}
N 3620 780 3600 780 {lab=irb_oa}
C {devices/lab_pin.sym} 3600 780 0 0 {name=l159 sig_type=std_logic lab=irb_oa}
N 3660 780 3700 780 {lab=vss}
C {devices/lab_pin.sym} 3700 780 0 1 {name=l160 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 400 1040 0 0 {name=TP_irb_oa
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
N 420 1010 420 990 {lab=vpcl_irb_oa}
C {devices/lab_pin.sym} 420 990 0 1 {name=l161 sig_type=std_logic lab=vpcl_irb_oa}
N 420 1070 420 1090 {lab=vpc_oa}
C {devices/lab_pin.sym} 420 1090 0 1 {name=l162 sig_type=std_logic lab=vpc_oa}
N 380 1040 360 1040 {lab=irb_oa_b}
C {devices/lab_pin.sym} 360 1040 0 0 {name=l163 sig_type=std_logic lab=irb_oa_b}
N 420 1040 460 1040 {lab=vdd}
C {devices/lab_pin.sym} 460 1040 0 1 {name=l164 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 760 1040 0 0 {name=PU_irb_oa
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
N 780 1010 780 990 {lab=vdd}
C {devices/lab_pin.sym} 780 990 0 1 {name=l165 sig_type=std_logic lab=vdd}
N 780 1070 780 1090 {lab=vpcl_irb_oa}
C {devices/lab_pin.sym} 780 1090 0 1 {name=l166 sig_type=std_logic lab=vpcl_irb_oa}
N 740 1040 720 1040 {lab=irb_oa}
C {devices/lab_pin.sym} 720 1040 0 0 {name=l167 sig_type=std_logic lab=irb_oa}
N 780 1040 820 1040 {lab=vdd}
C {devices/lab_pin.sym} 820 1040 0 1 {name=l168 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 1120 1040 0 0 {name=TN_irb_bg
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
N 1140 1010 1140 990 {lab=vpc_bg}
C {devices/lab_pin.sym} 1140 990 0 1 {name=l169 sig_type=std_logic lab=vpc_bg}
N 1140 1070 1140 1090 {lab=vpcl_irb_bg}
C {devices/lab_pin.sym} 1140 1090 0 1 {name=l170 sig_type=std_logic lab=vpcl_irb_bg}
N 1100 1040 1080 1040 {lab=irb_bg}
C {devices/lab_pin.sym} 1080 1040 0 0 {name=l171 sig_type=std_logic lab=irb_bg}
N 1140 1040 1180 1040 {lab=vss}
C {devices/lab_pin.sym} 1180 1040 0 1 {name=l172 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1480 1040 0 0 {name=TP_irb_bg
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
N 1500 1010 1500 990 {lab=vpcl_irb_bg}
C {devices/lab_pin.sym} 1500 990 0 1 {name=l173 sig_type=std_logic lab=vpcl_irb_bg}
N 1500 1070 1500 1090 {lab=vpc_bg}
C {devices/lab_pin.sym} 1500 1090 0 1 {name=l174 sig_type=std_logic lab=vpc_bg}
N 1460 1040 1440 1040 {lab=irb_bg_b}
C {devices/lab_pin.sym} 1440 1040 0 0 {name=l175 sig_type=std_logic lab=irb_bg_b}
N 1500 1040 1540 1040 {lab=vdd}
C {devices/lab_pin.sym} 1540 1040 0 1 {name=l176 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1840 1040 0 0 {name=PU_irb_bg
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
N 1860 1010 1860 990 {lab=vdd}
C {devices/lab_pin.sym} 1860 990 0 1 {name=l177 sig_type=std_logic lab=vdd}
N 1860 1070 1860 1090 {lab=vpcl_irb_bg}
C {devices/lab_pin.sym} 1860 1090 0 1 {name=l178 sig_type=std_logic lab=vpcl_irb_bg}
N 1820 1040 1800 1040 {lab=irb_bg}
C {devices/lab_pin.sym} 1800 1040 0 0 {name=l179 sig_type=std_logic lab=irb_bg}
N 1860 1040 1900 1040 {lab=vdd}
C {devices/lab_pin.sym} 1900 1040 0 1 {name=l180 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 2200 1040 0 0 {name=TN_irb_hb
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
N 2220 1010 2220 990 {lab=vpc_h1}
C {devices/lab_pin.sym} 2220 990 0 1 {name=l181 sig_type=std_logic lab=vpc_h1}
N 2220 1070 2220 1090 {lab=vpcl_irb_hb}
C {devices/lab_pin.sym} 2220 1090 0 1 {name=l182 sig_type=std_logic lab=vpcl_irb_hb}
N 2180 1040 2160 1040 {lab=irb_hb}
C {devices/lab_pin.sym} 2160 1040 0 0 {name=l183 sig_type=std_logic lab=irb_hb}
N 2220 1040 2260 1040 {lab=vss}
C {devices/lab_pin.sym} 2260 1040 0 1 {name=l184 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 2560 1040 0 0 {name=TP_irb_hb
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
N 2580 1010 2580 990 {lab=vpcl_irb_hb}
C {devices/lab_pin.sym} 2580 990 0 1 {name=l185 sig_type=std_logic lab=vpcl_irb_hb}
N 2580 1070 2580 1090 {lab=vpc_h1}
C {devices/lab_pin.sym} 2580 1090 0 1 {name=l186 sig_type=std_logic lab=vpc_h1}
N 2540 1040 2520 1040 {lab=irb_hb_b}
C {devices/lab_pin.sym} 2520 1040 0 0 {name=l187 sig_type=std_logic lab=irb_hb_b}
N 2580 1040 2620 1040 {lab=vdd}
C {devices/lab_pin.sym} 2620 1040 0 1 {name=l188 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2920 1040 0 0 {name=PU_irb_hb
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
N 2940 1010 2940 990 {lab=vdd}
C {devices/lab_pin.sym} 2940 990 0 1 {name=l189 sig_type=std_logic lab=vdd}
N 2940 1070 2940 1090 {lab=vpcl_irb_hb}
C {devices/lab_pin.sym} 2940 1090 0 1 {name=l190 sig_type=std_logic lab=vpcl_irb_hb}
N 2900 1040 2880 1040 {lab=irb_hb}
C {devices/lab_pin.sym} 2880 1040 0 0 {name=l191 sig_type=std_logic lab=irb_hb}
N 2940 1040 2980 1040 {lab=vdd}
C {devices/lab_pin.sym} 2980 1040 0 1 {name=l192 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 3280 1040 0 0 {name=TN_irb_ext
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
N 3300 1010 3300 990 {lab=vpc_e}
C {devices/lab_pin.sym} 3300 990 0 1 {name=l193 sig_type=std_logic lab=vpc_e}
N 3300 1070 3300 1090 {lab=vpcl_irb_ext}
C {devices/lab_pin.sym} 3300 1090 0 1 {name=l194 sig_type=std_logic lab=vpcl_irb_ext}
N 3260 1040 3240 1040 {lab=irb_ext}
C {devices/lab_pin.sym} 3240 1040 0 0 {name=l195 sig_type=std_logic lab=irb_ext}
N 3300 1040 3340 1040 {lab=vss}
C {devices/lab_pin.sym} 3340 1040 0 1 {name=l196 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 3640 1040 0 0 {name=TP_irb_ext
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
N 3660 1010 3660 990 {lab=vpcl_irb_ext}
C {devices/lab_pin.sym} 3660 990 0 1 {name=l197 sig_type=std_logic lab=vpcl_irb_ext}
N 3660 1070 3660 1090 {lab=vpc_e}
C {devices/lab_pin.sym} 3660 1090 0 1 {name=l198 sig_type=std_logic lab=vpc_e}
N 3620 1040 3600 1040 {lab=irb_ext_b}
C {devices/lab_pin.sym} 3600 1040 0 0 {name=l199 sig_type=std_logic lab=irb_ext_b}
N 3660 1040 3700 1040 {lab=vdd}
C {devices/lab_pin.sym} 3700 1040 0 1 {name=l200 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 400 1300 0 0 {name=PU_irb_ext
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
N 420 1270 420 1250 {lab=vdd}
C {devices/lab_pin.sym} 420 1250 0 1 {name=l201 sig_type=std_logic lab=vdd}
N 420 1330 420 1350 {lab=vpcl_irb_ext}
C {devices/lab_pin.sym} 420 1350 0 1 {name=l202 sig_type=std_logic lab=vpcl_irb_ext}
N 380 1300 360 1300 {lab=irb_ext}
C {devices/lab_pin.sym} 360 1300 0 0 {name=l203 sig_type=std_logic lab=irb_ext}
N 420 1300 460 1300 {lab=vdd}
C {devices/lab_pin.sym} 460 1300 0 1 {name=l204 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 760 1300 0 0 {name=TN_s2d_oa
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
N 780 1270 780 1250 {lab=vpc_oa}
C {devices/lab_pin.sym} 780 1250 0 1 {name=l205 sig_type=std_logic lab=vpc_oa}
N 780 1330 780 1350 {lab=vpcl_s2d_oa}
C {devices/lab_pin.sym} 780 1350 0 1 {name=l206 sig_type=std_logic lab=vpcl_s2d_oa}
N 740 1300 720 1300 {lab=s2d_oa}
C {devices/lab_pin.sym} 720 1300 0 0 {name=l207 sig_type=std_logic lab=s2d_oa}
N 780 1300 820 1300 {lab=vss}
C {devices/lab_pin.sym} 820 1300 0 1 {name=l208 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1120 1300 0 0 {name=TP_s2d_oa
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
N 1140 1270 1140 1250 {lab=vpcl_s2d_oa}
C {devices/lab_pin.sym} 1140 1250 0 1 {name=l209 sig_type=std_logic lab=vpcl_s2d_oa}
N 1140 1330 1140 1350 {lab=vpc_oa}
C {devices/lab_pin.sym} 1140 1350 0 1 {name=l210 sig_type=std_logic lab=vpc_oa}
N 1100 1300 1080 1300 {lab=s2d_oa_b}
C {devices/lab_pin.sym} 1080 1300 0 0 {name=l211 sig_type=std_logic lab=s2d_oa_b}
N 1140 1300 1180 1300 {lab=vdd}
C {devices/lab_pin.sym} 1180 1300 0 1 {name=l212 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1480 1300 0 0 {name=PU_s2d_oa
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
N 1500 1270 1500 1250 {lab=vdd}
C {devices/lab_pin.sym} 1500 1250 0 1 {name=l213 sig_type=std_logic lab=vdd}
N 1500 1330 1500 1350 {lab=vpcl_s2d_oa}
C {devices/lab_pin.sym} 1500 1350 0 1 {name=l214 sig_type=std_logic lab=vpcl_s2d_oa}
N 1460 1300 1440 1300 {lab=s2d_oa}
C {devices/lab_pin.sym} 1440 1300 0 0 {name=l215 sig_type=std_logic lab=s2d_oa}
N 1500 1300 1540 1300 {lab=vdd}
C {devices/lab_pin.sym} 1540 1300 0 1 {name=l216 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 1840 1300 0 0 {name=TN_s2d_bg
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
N 1860 1270 1860 1250 {lab=vpc_bg}
C {devices/lab_pin.sym} 1860 1250 0 1 {name=l217 sig_type=std_logic lab=vpc_bg}
N 1860 1330 1860 1350 {lab=vpcl_s2d_bg}
C {devices/lab_pin.sym} 1860 1350 0 1 {name=l218 sig_type=std_logic lab=vpcl_s2d_bg}
N 1820 1300 1800 1300 {lab=s2d_bg}
C {devices/lab_pin.sym} 1800 1300 0 0 {name=l219 sig_type=std_logic lab=s2d_bg}
N 1860 1300 1900 1300 {lab=vss}
C {devices/lab_pin.sym} 1900 1300 0 1 {name=l220 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 2200 1300 0 0 {name=TP_s2d_bg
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
N 2220 1270 2220 1250 {lab=vpcl_s2d_bg}
C {devices/lab_pin.sym} 2220 1250 0 1 {name=l221 sig_type=std_logic lab=vpcl_s2d_bg}
N 2220 1330 2220 1350 {lab=vpc_bg}
C {devices/lab_pin.sym} 2220 1350 0 1 {name=l222 sig_type=std_logic lab=vpc_bg}
N 2180 1300 2160 1300 {lab=s2d_bg_b}
C {devices/lab_pin.sym} 2160 1300 0 0 {name=l223 sig_type=std_logic lab=s2d_bg_b}
N 2220 1300 2260 1300 {lab=vdd}
C {devices/lab_pin.sym} 2260 1300 0 1 {name=l224 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2560 1300 0 0 {name=PU_s2d_bg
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
N 2580 1270 2580 1250 {lab=vdd}
C {devices/lab_pin.sym} 2580 1250 0 1 {name=l225 sig_type=std_logic lab=vdd}
N 2580 1330 2580 1350 {lab=vpcl_s2d_bg}
C {devices/lab_pin.sym} 2580 1350 0 1 {name=l226 sig_type=std_logic lab=vpcl_s2d_bg}
N 2540 1300 2520 1300 {lab=s2d_bg}
C {devices/lab_pin.sym} 2520 1300 0 0 {name=l227 sig_type=std_logic lab=s2d_bg}
N 2580 1300 2620 1300 {lab=vdd}
C {devices/lab_pin.sym} 2620 1300 0 1 {name=l228 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 2920 1300 0 0 {name=TN_s2d_hb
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
N 2940 1270 2940 1250 {lab=vpc_h0}
C {devices/lab_pin.sym} 2940 1250 0 1 {name=l229 sig_type=std_logic lab=vpc_h0}
N 2940 1330 2940 1350 {lab=vpcl_s2d_hb}
C {devices/lab_pin.sym} 2940 1350 0 1 {name=l230 sig_type=std_logic lab=vpcl_s2d_hb}
N 2900 1300 2880 1300 {lab=s2d_hb}
C {devices/lab_pin.sym} 2880 1300 0 0 {name=l231 sig_type=std_logic lab=s2d_hb}
N 2940 1300 2980 1300 {lab=vss}
C {devices/lab_pin.sym} 2980 1300 0 1 {name=l232 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 3280 1300 0 0 {name=TP_s2d_hb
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
N 3300 1270 3300 1250 {lab=vpcl_s2d_hb}
C {devices/lab_pin.sym} 3300 1250 0 1 {name=l233 sig_type=std_logic lab=vpcl_s2d_hb}
N 3300 1330 3300 1350 {lab=vpc_h0}
C {devices/lab_pin.sym} 3300 1350 0 1 {name=l234 sig_type=std_logic lab=vpc_h0}
N 3260 1300 3240 1300 {lab=s2d_hb_b}
C {devices/lab_pin.sym} 3240 1300 0 0 {name=l235 sig_type=std_logic lab=s2d_hb_b}
N 3300 1300 3340 1300 {lab=vdd}
C {devices/lab_pin.sym} 3340 1300 0 1 {name=l236 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3640 1300 0 0 {name=PU_s2d_hb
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
N 3660 1270 3660 1250 {lab=vdd}
C {devices/lab_pin.sym} 3660 1250 0 1 {name=l237 sig_type=std_logic lab=vdd}
N 3660 1330 3660 1350 {lab=vpcl_s2d_hb}
C {devices/lab_pin.sym} 3660 1350 0 1 {name=l238 sig_type=std_logic lab=vpcl_s2d_hb}
N 3620 1300 3600 1300 {lab=s2d_hb}
C {devices/lab_pin.sym} 3600 1300 0 0 {name=l239 sig_type=std_logic lab=s2d_hb}
N 3660 1300 3700 1300 {lab=vdd}
C {devices/lab_pin.sym} 3700 1300 0 1 {name=l240 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 400 1560 0 0 {name=TN_s2d_ext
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
N 420 1530 420 1510 {lab=vpc_e}
C {devices/lab_pin.sym} 420 1510 0 1 {name=l241 sig_type=std_logic lab=vpc_e}
N 420 1590 420 1610 {lab=vpcl_s2d_ext}
C {devices/lab_pin.sym} 420 1610 0 1 {name=l242 sig_type=std_logic lab=vpcl_s2d_ext}
N 380 1560 360 1560 {lab=s2d_ext}
C {devices/lab_pin.sym} 360 1560 0 0 {name=l243 sig_type=std_logic lab=s2d_ext}
N 420 1560 460 1560 {lab=vss}
C {devices/lab_pin.sym} 460 1560 0 1 {name=l244 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 760 1560 0 0 {name=TP_s2d_ext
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
N 780 1530 780 1510 {lab=vpcl_s2d_ext}
C {devices/lab_pin.sym} 780 1510 0 1 {name=l245 sig_type=std_logic lab=vpcl_s2d_ext}
N 780 1590 780 1610 {lab=vpc_e}
C {devices/lab_pin.sym} 780 1610 0 1 {name=l246 sig_type=std_logic lab=vpc_e}
N 740 1560 720 1560 {lab=s2d_ext_b}
C {devices/lab_pin.sym} 720 1560 0 0 {name=l247 sig_type=std_logic lab=s2d_ext_b}
N 780 1560 820 1560 {lab=vdd}
C {devices/lab_pin.sym} 820 1560 0 1 {name=l248 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1120 1560 0 0 {name=PU_s2d_ext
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
N 1140 1530 1140 1510 {lab=vdd}
C {devices/lab_pin.sym} 1140 1510 0 1 {name=l249 sig_type=std_logic lab=vdd}
N 1140 1590 1140 1610 {lab=vpcl_s2d_ext}
C {devices/lab_pin.sym} 1140 1610 0 1 {name=l250 sig_type=std_logic lab=vpcl_s2d_ext}
N 1100 1560 1080 1560 {lab=s2d_ext}
C {devices/lab_pin.sym} 1080 1560 0 0 {name=l251 sig_type=std_logic lab=s2d_ext}
N 1140 1560 1180 1560 {lab=vdd}
C {devices/lab_pin.sym} 1180 1560 0 1 {name=l252 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 1480 1560 0 0 {name=TN_d2s_oa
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
N 1500 1530 1500 1510 {lab=vpc_oa}
C {devices/lab_pin.sym} 1500 1510 0 1 {name=l253 sig_type=std_logic lab=vpc_oa}
N 1500 1590 1500 1610 {lab=vpcl_d2s_oa}
C {devices/lab_pin.sym} 1500 1610 0 1 {name=l254 sig_type=std_logic lab=vpcl_d2s_oa}
N 1460 1560 1440 1560 {lab=d2s_oa}
C {devices/lab_pin.sym} 1440 1560 0 0 {name=l255 sig_type=std_logic lab=d2s_oa}
N 1500 1560 1540 1560 {lab=vss}
C {devices/lab_pin.sym} 1540 1560 0 1 {name=l256 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1840 1560 0 0 {name=TP_d2s_oa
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
N 1860 1530 1860 1510 {lab=vpcl_d2s_oa}
C {devices/lab_pin.sym} 1860 1510 0 1 {name=l257 sig_type=std_logic lab=vpcl_d2s_oa}
N 1860 1590 1860 1610 {lab=vpc_oa}
C {devices/lab_pin.sym} 1860 1610 0 1 {name=l258 sig_type=std_logic lab=vpc_oa}
N 1820 1560 1800 1560 {lab=d2s_oa_b}
C {devices/lab_pin.sym} 1800 1560 0 0 {name=l259 sig_type=std_logic lab=d2s_oa_b}
N 1860 1560 1900 1560 {lab=vdd}
C {devices/lab_pin.sym} 1900 1560 0 1 {name=l260 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2200 1560 0 0 {name=PU_d2s_oa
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
N 2220 1530 2220 1510 {lab=vdd}
C {devices/lab_pin.sym} 2220 1510 0 1 {name=l261 sig_type=std_logic lab=vdd}
N 2220 1590 2220 1610 {lab=vpcl_d2s_oa}
C {devices/lab_pin.sym} 2220 1610 0 1 {name=l262 sig_type=std_logic lab=vpcl_d2s_oa}
N 2180 1560 2160 1560 {lab=d2s_oa}
C {devices/lab_pin.sym} 2160 1560 0 0 {name=l263 sig_type=std_logic lab=d2s_oa}
N 2220 1560 2260 1560 {lab=vdd}
C {devices/lab_pin.sym} 2260 1560 0 1 {name=l264 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 2560 1560 0 0 {name=TN_d2s_bg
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
N 2580 1530 2580 1510 {lab=vpc_bg}
C {devices/lab_pin.sym} 2580 1510 0 1 {name=l265 sig_type=std_logic lab=vpc_bg}
N 2580 1590 2580 1610 {lab=vpcl_d2s_bg}
C {devices/lab_pin.sym} 2580 1610 0 1 {name=l266 sig_type=std_logic lab=vpcl_d2s_bg}
N 2540 1560 2520 1560 {lab=d2s_bg}
C {devices/lab_pin.sym} 2520 1560 0 0 {name=l267 sig_type=std_logic lab=d2s_bg}
N 2580 1560 2620 1560 {lab=vss}
C {devices/lab_pin.sym} 2620 1560 0 1 {name=l268 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 2920 1560 0 0 {name=TP_d2s_bg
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
N 2940 1530 2940 1510 {lab=vpcl_d2s_bg}
C {devices/lab_pin.sym} 2940 1510 0 1 {name=l269 sig_type=std_logic lab=vpcl_d2s_bg}
N 2940 1590 2940 1610 {lab=vpc_bg}
C {devices/lab_pin.sym} 2940 1610 0 1 {name=l270 sig_type=std_logic lab=vpc_bg}
N 2900 1560 2880 1560 {lab=d2s_bg_b}
C {devices/lab_pin.sym} 2880 1560 0 0 {name=l271 sig_type=std_logic lab=d2s_bg_b}
N 2940 1560 2980 1560 {lab=vdd}
C {devices/lab_pin.sym} 2980 1560 0 1 {name=l272 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3280 1560 0 0 {name=PU_d2s_bg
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
N 3300 1530 3300 1510 {lab=vdd}
C {devices/lab_pin.sym} 3300 1510 0 1 {name=l273 sig_type=std_logic lab=vdd}
N 3300 1590 3300 1610 {lab=vpcl_d2s_bg}
C {devices/lab_pin.sym} 3300 1610 0 1 {name=l274 sig_type=std_logic lab=vpcl_d2s_bg}
N 3260 1560 3240 1560 {lab=d2s_bg}
C {devices/lab_pin.sym} 3240 1560 0 0 {name=l275 sig_type=std_logic lab=d2s_bg}
N 3300 1560 3340 1560 {lab=vdd}
C {devices/lab_pin.sym} 3340 1560 0 1 {name=l276 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 3640 1560 0 0 {name=TN_d2s_hb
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
N 3660 1530 3660 1510 {lab=vpc_h0}
C {devices/lab_pin.sym} 3660 1510 0 1 {name=l277 sig_type=std_logic lab=vpc_h0}
N 3660 1590 3660 1610 {lab=vpcl_d2s_hb}
C {devices/lab_pin.sym} 3660 1610 0 1 {name=l278 sig_type=std_logic lab=vpcl_d2s_hb}
N 3620 1560 3600 1560 {lab=d2s_hb}
C {devices/lab_pin.sym} 3600 1560 0 0 {name=l279 sig_type=std_logic lab=d2s_hb}
N 3660 1560 3700 1560 {lab=vss}
C {devices/lab_pin.sym} 3700 1560 0 1 {name=l280 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 400 1820 0 0 {name=TP_d2s_hb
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
N 420 1790 420 1770 {lab=vpcl_d2s_hb}
C {devices/lab_pin.sym} 420 1770 0 1 {name=l281 sig_type=std_logic lab=vpcl_d2s_hb}
N 420 1850 420 1870 {lab=vpc_h0}
C {devices/lab_pin.sym} 420 1870 0 1 {name=l282 sig_type=std_logic lab=vpc_h0}
N 380 1820 360 1820 {lab=d2s_hb_b}
C {devices/lab_pin.sym} 360 1820 0 0 {name=l283 sig_type=std_logic lab=d2s_hb_b}
N 420 1820 460 1820 {lab=vdd}
C {devices/lab_pin.sym} 460 1820 0 1 {name=l284 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 760 1820 0 0 {name=PU_d2s_hb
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
N 780 1790 780 1770 {lab=vdd}
C {devices/lab_pin.sym} 780 1770 0 1 {name=l285 sig_type=std_logic lab=vdd}
N 780 1850 780 1870 {lab=vpcl_d2s_hb}
C {devices/lab_pin.sym} 780 1870 0 1 {name=l286 sig_type=std_logic lab=vpcl_d2s_hb}
N 740 1820 720 1820 {lab=d2s_hb}
C {devices/lab_pin.sym} 720 1820 0 0 {name=l287 sig_type=std_logic lab=d2s_hb}
N 780 1820 820 1820 {lab=vdd}
C {devices/lab_pin.sym} 820 1820 0 1 {name=l288 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 1120 1820 0 0 {name=TN_d2s_ext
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
N 1140 1790 1140 1770 {lab=vpc_e}
C {devices/lab_pin.sym} 1140 1770 0 1 {name=l289 sig_type=std_logic lab=vpc_e}
N 1140 1850 1140 1870 {lab=vpcl_d2s_ext}
C {devices/lab_pin.sym} 1140 1870 0 1 {name=l290 sig_type=std_logic lab=vpcl_d2s_ext}
N 1100 1820 1080 1820 {lab=d2s_ext}
C {devices/lab_pin.sym} 1080 1820 0 0 {name=l291 sig_type=std_logic lab=d2s_ext}
N 1140 1820 1180 1820 {lab=vss}
C {devices/lab_pin.sym} 1180 1820 0 1 {name=l292 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1480 1820 0 0 {name=TP_d2s_ext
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
N 1500 1790 1500 1770 {lab=vpcl_d2s_ext}
C {devices/lab_pin.sym} 1500 1770 0 1 {name=l293 sig_type=std_logic lab=vpcl_d2s_ext}
N 1500 1850 1500 1870 {lab=vpc_e}
C {devices/lab_pin.sym} 1500 1870 0 1 {name=l294 sig_type=std_logic lab=vpc_e}
N 1460 1820 1440 1820 {lab=d2s_ext_b}
C {devices/lab_pin.sym} 1440 1820 0 0 {name=l295 sig_type=std_logic lab=d2s_ext_b}
N 1500 1820 1540 1820 {lab=vdd}
C {devices/lab_pin.sym} 1540 1820 0 1 {name=l296 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1840 1820 0 0 {name=PU_d2s_ext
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
N 1860 1790 1860 1770 {lab=vdd}
C {devices/lab_pin.sym} 1860 1770 0 1 {name=l297 sig_type=std_logic lab=vdd}
N 1860 1850 1860 1870 {lab=vpcl_d2s_ext}
C {devices/lab_pin.sym} 1860 1870 0 1 {name=l298 sig_type=std_logic lab=vpcl_d2s_ext}
N 1820 1820 1800 1820 {lab=d2s_ext}
C {devices/lab_pin.sym} 1800 1820 0 0 {name=l299 sig_type=std_logic lab=d2s_ext}
N 1860 1820 1900 1820 {lab=vdd}
C {devices/lab_pin.sym} 1900 1820 0 1 {name=l300 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 2200 1820 0 0 {name=TN_iref_oa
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
N 2220 1790 2220 1770 {lab=vpc_oa}
C {devices/lab_pin.sym} 2220 1770 0 1 {name=l301 sig_type=std_logic lab=vpc_oa}
N 2220 1850 2220 1870 {lab=vpcl_iref_oa}
C {devices/lab_pin.sym} 2220 1870 0 1 {name=l302 sig_type=std_logic lab=vpcl_iref_oa}
N 2180 1820 2160 1820 {lab=iref_oa}
C {devices/lab_pin.sym} 2160 1820 0 0 {name=l303 sig_type=std_logic lab=iref_oa}
N 2220 1820 2260 1820 {lab=vss}
C {devices/lab_pin.sym} 2260 1820 0 1 {name=l304 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 2560 1820 0 0 {name=TP_iref_oa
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
N 2580 1790 2580 1770 {lab=vpcl_iref_oa}
C {devices/lab_pin.sym} 2580 1770 0 1 {name=l305 sig_type=std_logic lab=vpcl_iref_oa}
N 2580 1850 2580 1870 {lab=vpc_oa}
C {devices/lab_pin.sym} 2580 1870 0 1 {name=l306 sig_type=std_logic lab=vpc_oa}
N 2540 1820 2520 1820 {lab=iref_oa_b}
C {devices/lab_pin.sym} 2520 1820 0 0 {name=l307 sig_type=std_logic lab=iref_oa_b}
N 2580 1820 2620 1820 {lab=vdd}
C {devices/lab_pin.sym} 2620 1820 0 1 {name=l308 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2920 1820 0 0 {name=PU_iref_oa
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
N 2940 1790 2940 1770 {lab=vdd}
C {devices/lab_pin.sym} 2940 1770 0 1 {name=l309 sig_type=std_logic lab=vdd}
N 2940 1850 2940 1870 {lab=vpcl_iref_oa}
C {devices/lab_pin.sym} 2940 1870 0 1 {name=l310 sig_type=std_logic lab=vpcl_iref_oa}
N 2900 1820 2880 1820 {lab=iref_oa}
C {devices/lab_pin.sym} 2880 1820 0 0 {name=l311 sig_type=std_logic lab=iref_oa}
N 2940 1820 2980 1820 {lab=vdd}
C {devices/lab_pin.sym} 2980 1820 0 1 {name=l312 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 3280 1820 0 0 {name=TN_iref_bg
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
N 3300 1790 3300 1770 {lab=vpc_bg}
C {devices/lab_pin.sym} 3300 1770 0 1 {name=l313 sig_type=std_logic lab=vpc_bg}
N 3300 1850 3300 1870 {lab=vpcl_iref_bg}
C {devices/lab_pin.sym} 3300 1870 0 1 {name=l314 sig_type=std_logic lab=vpcl_iref_bg}
N 3260 1820 3240 1820 {lab=iref_bg}
C {devices/lab_pin.sym} 3240 1820 0 0 {name=l315 sig_type=std_logic lab=iref_bg}
N 3300 1820 3340 1820 {lab=vss}
C {devices/lab_pin.sym} 3340 1820 0 1 {name=l316 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 3640 1820 0 0 {name=TP_iref_bg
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
N 3660 1790 3660 1770 {lab=vpcl_iref_bg}
C {devices/lab_pin.sym} 3660 1770 0 1 {name=l317 sig_type=std_logic lab=vpcl_iref_bg}
N 3660 1850 3660 1870 {lab=vpc_bg}
C {devices/lab_pin.sym} 3660 1870 0 1 {name=l318 sig_type=std_logic lab=vpc_bg}
N 3620 1820 3600 1820 {lab=iref_bg_b}
C {devices/lab_pin.sym} 3600 1820 0 0 {name=l319 sig_type=std_logic lab=iref_bg_b}
N 3660 1820 3700 1820 {lab=vdd}
C {devices/lab_pin.sym} 3700 1820 0 1 {name=l320 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 400 2080 0 0 {name=PU_iref_bg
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
N 420 2050 420 2030 {lab=vdd}
C {devices/lab_pin.sym} 420 2030 0 1 {name=l321 sig_type=std_logic lab=vdd}
N 420 2110 420 2130 {lab=vpcl_iref_bg}
C {devices/lab_pin.sym} 420 2130 0 1 {name=l322 sig_type=std_logic lab=vpcl_iref_bg}
N 380 2080 360 2080 {lab=iref_bg}
C {devices/lab_pin.sym} 360 2080 0 0 {name=l323 sig_type=std_logic lab=iref_bg}
N 420 2080 460 2080 {lab=vdd}
C {devices/lab_pin.sym} 460 2080 0 1 {name=l324 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 760 2080 0 0 {name=MN1_h0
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
N 780 2050 780 2030 {lab=iin_h0}
C {devices/lab_pin.sym} 780 2030 0 1 {name=l325 sig_type=std_logic lab=iin_h0}
N 780 2110 780 2130 {lab=vss}
C {devices/lab_pin.sym} 780 2130 0 1 {name=l326 sig_type=std_logic lab=vss}
N 740 2080 720 2080 {lab=iin_h0}
C {devices/lab_pin.sym} 720 2080 0 0 {name=l327 sig_type=std_logic lab=iin_h0}
N 780 2080 820 2080 {lab=vss}
C {devices/lab_pin.sym} 820 2080 0 1 {name=l328 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 1120 2080 0 0 {name=MN2_h0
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
N 1140 2050 1140 2030 {lab=n2_h0}
C {devices/lab_pin.sym} 1140 2030 0 1 {name=l329 sig_type=std_logic lab=n2_h0}
N 1140 2110 1140 2130 {lab=vss}
C {devices/lab_pin.sym} 1140 2130 0 1 {name=l330 sig_type=std_logic lab=vss}
N 1100 2080 1080 2080 {lab=iin_h0}
C {devices/lab_pin.sym} 1080 2080 0 0 {name=l331 sig_type=std_logic lab=iin_h0}
N 1140 2080 1180 2080 {lab=vss}
C {devices/lab_pin.sym} 1180 2080 0 1 {name=l332 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 1480 2080 0 0 {name=MSN_h0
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
N 1500 2050 1500 2030 {lab=vpc_h0}
C {devices/lab_pin.sym} 1500 2030 0 1 {name=l333 sig_type=std_logic lab=vpc_h0}
N 1500 2110 1500 2130 {lab=n2_h0}
C {devices/lab_pin.sym} 1500 2130 0 1 {name=l334 sig_type=std_logic lab=n2_h0}
N 1460 2080 1440 2080 {lab=en_h0}
C {devices/lab_pin.sym} 1440 2080 0 0 {name=l335 sig_type=std_logic lab=en_h0}
N 1500 2080 1540 2080 {lab=vss}
C {devices/lab_pin.sym} 1540 2080 0 1 {name=l336 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1840 2080 0 0 {name=MPR_h0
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
N 1860 2050 1860 2030 {lab=vdd}
C {devices/lab_pin.sym} 1860 2030 0 1 {name=l337 sig_type=std_logic lab=vdd}
N 1860 2110 1860 2130 {lab=vpg_h0}
C {devices/lab_pin.sym} 1860 2130 0 1 {name=l338 sig_type=std_logic lab=vpg_h0}
N 1820 2080 1800 2080 {lab=vpg_h0}
C {devices/lab_pin.sym} 1800 2080 0 0 {name=l339 sig_type=std_logic lab=vpg_h0}
N 1860 2080 1900 2080 {lab=vdd}
C {devices/lab_pin.sym} 1900 2080 0 1 {name=l340 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2200 2080 0 0 {name=MPRC_h0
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
N 2220 2050 2220 2030 {lab=vpg_h0}
C {devices/lab_pin.sym} 2220 2030 0 1 {name=l341 sig_type=std_logic lab=vpg_h0}
N 2220 2110 2220 2130 {lab=vpc_h0}
C {devices/lab_pin.sym} 2220 2130 0 1 {name=l342 sig_type=std_logic lab=vpc_h0}
N 2180 2080 2160 2080 {lab=vpc_h0}
C {devices/lab_pin.sym} 2160 2080 0 0 {name=l343 sig_type=std_logic lab=vpc_h0}
N 2220 2080 2260 2080 {lab=vdd}
C {devices/lab_pin.sym} 2260 2080 0 1 {name=l344 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2560 2080 0 0 {name=MSP_h0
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
N 2580 2050 2580 2030 {lab=vdd}
C {devices/lab_pin.sym} 2580 2030 0 1 {name=l345 sig_type=std_logic lab=vdd}
N 2580 2110 2580 2130 {lab=vpg_h0}
C {devices/lab_pin.sym} 2580 2130 0 1 {name=l346 sig_type=std_logic lab=vpg_h0}
N 2540 2080 2520 2080 {lab=en_h0}
C {devices/lab_pin.sym} 2520 2080 0 0 {name=l347 sig_type=std_logic lab=en_h0}
N 2580 2080 2620 2080 {lab=vdd}
C {devices/lab_pin.sym} 2620 2080 0 1 {name=l348 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 2920 2080 0 0 {name=MN1_h1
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
N 2940 2050 2940 2030 {lab=iin_h1}
C {devices/lab_pin.sym} 2940 2030 0 1 {name=l349 sig_type=std_logic lab=iin_h1}
N 2940 2110 2940 2130 {lab=vss}
C {devices/lab_pin.sym} 2940 2130 0 1 {name=l350 sig_type=std_logic lab=vss}
N 2900 2080 2880 2080 {lab=iin_h1}
C {devices/lab_pin.sym} 2880 2080 0 0 {name=l351 sig_type=std_logic lab=iin_h1}
N 2940 2080 2980 2080 {lab=vss}
C {devices/lab_pin.sym} 2980 2080 0 1 {name=l352 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 3280 2080 0 0 {name=MN2_h1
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
N 3300 2050 3300 2030 {lab=n2_h1}
C {devices/lab_pin.sym} 3300 2030 0 1 {name=l353 sig_type=std_logic lab=n2_h1}
N 3300 2110 3300 2130 {lab=vss}
C {devices/lab_pin.sym} 3300 2130 0 1 {name=l354 sig_type=std_logic lab=vss}
N 3260 2080 3240 2080 {lab=iin_h1}
C {devices/lab_pin.sym} 3240 2080 0 0 {name=l355 sig_type=std_logic lab=iin_h1}
N 3300 2080 3340 2080 {lab=vss}
C {devices/lab_pin.sym} 3340 2080 0 1 {name=l356 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 3640 2080 0 0 {name=MSN_h1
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
N 3660 2050 3660 2030 {lab=vpc_h1}
C {devices/lab_pin.sym} 3660 2030 0 1 {name=l357 sig_type=std_logic lab=vpc_h1}
N 3660 2110 3660 2130 {lab=n2_h1}
C {devices/lab_pin.sym} 3660 2130 0 1 {name=l358 sig_type=std_logic lab=n2_h1}
N 3620 2080 3600 2080 {lab=en_h1}
C {devices/lab_pin.sym} 3600 2080 0 0 {name=l359 sig_type=std_logic lab=en_h1}
N 3660 2080 3700 2080 {lab=vss}
C {devices/lab_pin.sym} 3700 2080 0 1 {name=l360 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 400 2340 0 0 {name=MPR_h1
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
N 420 2310 420 2290 {lab=vdd}
C {devices/lab_pin.sym} 420 2290 0 1 {name=l361 sig_type=std_logic lab=vdd}
N 420 2370 420 2390 {lab=vpg_h1}
C {devices/lab_pin.sym} 420 2390 0 1 {name=l362 sig_type=std_logic lab=vpg_h1}
N 380 2340 360 2340 {lab=vpg_h1}
C {devices/lab_pin.sym} 360 2340 0 0 {name=l363 sig_type=std_logic lab=vpg_h1}
N 420 2340 460 2340 {lab=vdd}
C {devices/lab_pin.sym} 460 2340 0 1 {name=l364 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 760 2340 0 0 {name=MPRC_h1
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
N 780 2310 780 2290 {lab=vpg_h1}
C {devices/lab_pin.sym} 780 2290 0 1 {name=l365 sig_type=std_logic lab=vpg_h1}
N 780 2370 780 2390 {lab=vpc_h1}
C {devices/lab_pin.sym} 780 2390 0 1 {name=l366 sig_type=std_logic lab=vpc_h1}
N 740 2340 720 2340 {lab=vpc_h1}
C {devices/lab_pin.sym} 720 2340 0 0 {name=l367 sig_type=std_logic lab=vpc_h1}
N 780 2340 820 2340 {lab=vdd}
C {devices/lab_pin.sym} 820 2340 0 1 {name=l368 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1120 2340 0 0 {name=MSP_h1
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
N 1140 2310 1140 2290 {lab=vdd}
C {devices/lab_pin.sym} 1140 2290 0 1 {name=l369 sig_type=std_logic lab=vdd}
N 1140 2370 1140 2390 {lab=vpg_h1}
C {devices/lab_pin.sym} 1140 2390 0 1 {name=l370 sig_type=std_logic lab=vpg_h1}
N 1100 2340 1080 2340 {lab=en_h1}
C {devices/lab_pin.sym} 1080 2340 0 0 {name=l371 sig_type=std_logic lab=en_h1}
N 1140 2340 1180 2340 {lab=vdd}
C {devices/lab_pin.sym} 1180 2340 0 1 {name=l372 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 1480 2340 0 0 {name=MN1_e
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
N 1500 2310 1500 2290 {lab=iin_e}
C {devices/lab_pin.sym} 1500 2290 0 1 {name=l373 sig_type=std_logic lab=iin_e}
N 1500 2370 1500 2390 {lab=vss}
C {devices/lab_pin.sym} 1500 2390 0 1 {name=l374 sig_type=std_logic lab=vss}
N 1460 2340 1440 2340 {lab=iin_e}
C {devices/lab_pin.sym} 1440 2340 0 0 {name=l375 sig_type=std_logic lab=iin_e}
N 1500 2340 1540 2340 {lab=vss}
C {devices/lab_pin.sym} 1540 2340 0 1 {name=l376 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 1840 2340 0 0 {name=MN2_e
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
N 1860 2310 1860 2290 {lab=n2_e}
C {devices/lab_pin.sym} 1860 2290 0 1 {name=l377 sig_type=std_logic lab=n2_e}
N 1860 2370 1860 2390 {lab=vss}
C {devices/lab_pin.sym} 1860 2390 0 1 {name=l378 sig_type=std_logic lab=vss}
N 1820 2340 1800 2340 {lab=iin_e}
C {devices/lab_pin.sym} 1800 2340 0 0 {name=l379 sig_type=std_logic lab=iin_e}
N 1860 2340 1900 2340 {lab=vss}
C {devices/lab_pin.sym} 1900 2340 0 1 {name=l380 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 2200 2340 0 0 {name=MSN_e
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
N 2220 2310 2220 2290 {lab=vpc_e}
C {devices/lab_pin.sym} 2220 2290 0 1 {name=l381 sig_type=std_logic lab=vpc_e}
N 2220 2370 2220 2390 {lab=n2_e}
C {devices/lab_pin.sym} 2220 2390 0 1 {name=l382 sig_type=std_logic lab=n2_e}
N 2180 2340 2160 2340 {lab=en_e}
C {devices/lab_pin.sym} 2160 2340 0 0 {name=l383 sig_type=std_logic lab=en_e}
N 2220 2340 2260 2340 {lab=vss}
C {devices/lab_pin.sym} 2260 2340 0 1 {name=l384 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 2560 2340 0 0 {name=MPR_e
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
N 2580 2310 2580 2290 {lab=vdd}
C {devices/lab_pin.sym} 2580 2290 0 1 {name=l385 sig_type=std_logic lab=vdd}
N 2580 2370 2580 2390 {lab=vpg_e}
C {devices/lab_pin.sym} 2580 2390 0 1 {name=l386 sig_type=std_logic lab=vpg_e}
N 2540 2340 2520 2340 {lab=vpg_e}
C {devices/lab_pin.sym} 2520 2340 0 0 {name=l387 sig_type=std_logic lab=vpg_e}
N 2580 2340 2620 2340 {lab=vdd}
C {devices/lab_pin.sym} 2620 2340 0 1 {name=l388 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2920 2340 0 0 {name=MPRC_e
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
N 2940 2310 2940 2290 {lab=vpg_e}
C {devices/lab_pin.sym} 2940 2290 0 1 {name=l389 sig_type=std_logic lab=vpg_e}
N 2940 2370 2940 2390 {lab=vpc_e}
C {devices/lab_pin.sym} 2940 2390 0 1 {name=l390 sig_type=std_logic lab=vpc_e}
N 2900 2340 2880 2340 {lab=vpc_e}
C {devices/lab_pin.sym} 2880 2340 0 0 {name=l391 sig_type=std_logic lab=vpc_e}
N 2940 2340 2980 2340 {lab=vdd}
C {devices/lab_pin.sym} 2980 2340 0 1 {name=l392 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 3280 2340 0 0 {name=MSP_e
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
N 3300 2310 3300 2290 {lab=vdd}
C {devices/lab_pin.sym} 3300 2290 0 1 {name=l393 sig_type=std_logic lab=vdd}
N 3300 2370 3300 2390 {lab=vpg_e}
C {devices/lab_pin.sym} 3300 2390 0 1 {name=l394 sig_type=std_logic lab=vpg_e}
N 3260 2340 3240 2340 {lab=en_e}
C {devices/lab_pin.sym} 3240 2340 0 0 {name=l395 sig_type=std_logic lab=en_e}
N 3300 2340 3340 2340 {lab=vdd}
C {devices/lab_pin.sym} 3340 2340 0 1 {name=l396 sig_type=std_logic lab=vdd}
C {devices/iopin.sym} 60 -200 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} 60 -160 0 1 {name=p_vss lab=vss}
C {devices/ipin.sym} 60 -120 0 0 {name=p_vpg_oa lab=vpg_oa}
C {devices/ipin.sym} 60 -80 0 0 {name=p_vpc_oa lab=vpc_oa}
C {devices/ipin.sym} 60 -40 0 0 {name=p_vpg_bg lab=vpg_bg}
C {devices/ipin.sym} 60 0 0 0 {name=p_vpc_bg lab=vpc_bg}
C {devices/iopin.sym} 60 40 0 1 {name=p_iin_h0 lab=iin_h0}
C {devices/ipin.sym} 60 80 0 0 {name=p_en_h0 lab=en_h0}
C {devices/iopin.sym} 60 120 0 1 {name=p_iin_h1 lab=iin_h1}
C {devices/ipin.sym} 60 160 0 0 {name=p_en_h1 lab=en_h1}
C {devices/iopin.sym} 60 200 0 1 {name=p_iin_e lab=iin_e}
C {devices/ipin.sym} 60 240 0 0 {name=p_en_e lab=en_e}
C {devices/opin.sym} 60 280 0 0 {name=p_irb lab=irb}
C {devices/opin.sym} 60 320 0 0 {name=p_ivcm lab=ivcm}
C {devices/opin.sym} 60 360 0 0 {name=p_s2d_iref lab=s2d_iref}
C {devices/opin.sym} 60 400 0 0 {name=p_d2s_iref lab=d2s_iref}
C {devices/opin.sym} 60 440 0 0 {name=p_iref lab=iref}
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
