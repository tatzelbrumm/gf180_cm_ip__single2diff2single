v {xschem version=3.4.5 file_version=1.2}
C {devices/iopin.sym} 100 -1240 0 1 {name=p0
lab=vdd}
C {devices/iopin.sym} 100 -80 0 1 {name=p1
lab=vss}
C {devices/ipin.sym} 100 -1040 0 0 {name=p3
lab=vbp}
C {devices/ipin.sym} 100 -920 0 0 {name=p_ivcm
lab=ivcm}
C {devices/opin.sym} 1550 -440 0 0 {name=p5
lab=vcm}
C {devices/ipin.sym} 100 -400 0 0 {name=p6
lab=en_b}
G {}
K {}
V {}
S {}
F {}
E {}
P 10 5 1060 -1190 1405 -1190 1405 -120 1060 -120 1060 -1190 {dash=6}
P 10 5 865 -395 1035 -395 1035 -120 865 -120 865 -395 {dash=6}
T {[4] unity-gain buffer} 1255 -1213.5 0 0 0.35 0.35 {layer=10}
T {[5] disable} 885 -389 0 0 0.35 0.35 {layer=10}
N 320 -320 320 -200 {lab=ni}
N 1150 -780 1150 -690 {lab=bt}
N 1310 -780 1330 -780 {lab=bt}
N 1310 -780 1310 -690 {lab=bt}
N 1230 -1110 1230 -780 {lab=bt}
N 1170 -1140 1170 -1040 {lab=vbp}
N 1250 -1240 1250 -1140 {lab=vdd}
N 1130 -260 1130 -230 {lab=bd}
N 1230 -200 1290 -200 {lab=bd}
N 1230 -260 1230 -200 {lab=bd}
N 1130 -260 1230 -260 {lab=bd}
N 1130 -200 1130 -80 {lab=vss}
N 1350 -200 1350 -80 {lab=vss}
N 1330 -440 1330 -230 {lab=vcm}
N 1390 -690 1390 -440 {lab=vcm}
N 1470 -340 1470 -200 {lab=vcm}
N 960 -200 960 -80 {lab=vss}
N 880 -200 900 -200 {lab=en_b}
N 1230 -1240 1250 -1240 {lab=vdd}
N 580 -1240 600 -1240 {lab=vdd}
N 380 -80 400 -80 {lab=vss}
N 1150 -780 1230 -780 {lab=bt}
N 1130 -660 1130 -260 {lab=bd}
N 1330 -80 1350 -80 {lab=vss}
N 1330 -440 1390 -440 {lab=vcm}
N 1390 -440 1470 -440 {lab=vcm}
N 1330 -660 1330 -440 {lab=vcm}
N 1330 -200 1350 -200 {lab=vss}
N 940 -200 960 -200 {lab=vss}
N 940 -170 940 -80 {lab=vss}
N 1330 -170 1330 -80 {lab=vss}
N 1310 -690 1330 -690 {lab=bt}
N 1230 -780 1310 -780 {lab=bt}
N 1130 -780 1150 -780 {lab=bt}
N 1130 -780 1130 -720 {lab=bt}
N 1330 -780 1330 -720 {lab=bt}
N 1230 -1140 1250 -1140 {lab=vdd}
N 1230 -1240 1230 -1170 {lab=vdd}
N 1440 -80 1470 -80 {lab=vss}
N 1350 -80 1440 -80 {lab=vss}
N 560 -80 580 -80 {lab=vss}
N 1170 -200 1230 -200 {lab=bd}
N 1170 -1140 1190 -1140 {lab=vbp}
N 100 -1040 520 -1040 {lab=vbp}
N 100 -80 380 -80 {lab=vss}
N 400 -80 560 -80 {lab=vss}
N 580 -80 740 -80 {lab=vss}
N 740 -80 760 -80 {lab=vss}
N 380 -1240 580 -1240 {lab=vdd}
N 100 -1240 380 -1240 {lab=vdd}
N 1130 -80 1330 -80 {lab=vss}
N 940 -340 940 -230 {lab=vcm}
N 1470 -440 1470 -340 {lab=vcm}
N 880 -400 880 -200 {lab=en_b}
N 940 -80 960 -80 {lab=vss}
N 760 -80 940 -80 {lab=vss}
N 100 -400 880 -400 {lab=en_b}
N 1470 -440 1550 -440 {lab=vcm}
N 1370 -690 1390 -690 {lab=vcm}
N 520 -1040 1170 -1040 {lab=vbp}
N 960 -80 1130 -80 {lab=vss}
N 940 -340 1470 -340 {lab=vcm}
N 600 -1240 1230 -1240 {lab=vdd}
N 1130 -690 1150 -690 {lab=bt}
C {symbols/pfet_06v0.sym} 1210 -1140 0 0 {name=BT
L=4u
W=20u
nf=2
m=1
ad=\
model=pfet_06v0
spiceprefix=X}
C {symbols/pfet_06v0.sym} 1110 -690 0 0 {name=BA
L=1u
W=20u
nf=2
m=1
ad=\
model=pfet_06v0
spiceprefix=X}
C {symbols/pfet_06v0.sym} 1350 -690 0 1 {name=BB
L=1u
W=20u
nf=2
m=1
ad=\
model=pfet_06v0
spiceprefix=X}
C {symbols/nfet_06v0.sym} 1150 -200 0 1 {name=BD
L=6u
W=6u
nf=4
m=1
ad=\
model=nfet_06v0
spiceprefix=X}
C {symbols/nfet_06v0.sym} 1310 -200 0 0 {name=BM
L=6u
W=6u
nf=4
m=1
ad=\
model=nfet_06v0
spiceprefix=X}
C {symbols/nfet_06v0.sym} 920 -200 0 0 {name=SPD
L=1u
W=1u
nf=1
m=1
ad=\
model=nfet_06v0
spiceprefix=X}
C {devices/lab_wire.sym} 1190 -780 0 0 {name=l8
sig_type=std_logic
lab=bt}
C {devices/lab_wire.sym} 1130 -400 0 1 {name=l9
sig_type=std_logic
lab=bd}
C {devices/title.sym} 160 -40 0 0 {name=l0
author="C. Maier (IHP) / g2-slot"}
P 10 5 1680 -1190 2000 -1190 2000 -380 1680 -380 1680 -1190 {dash=6}
T {[DM] layout dummies} 1685 -1213.5 0 0 0.35 0.35 {layer=10}
C {symbols/pfet_06v0.sym} 1800 -1060 0 0 {name=MDT[1:0]
L=4u
W=10u
nf=1
m=1
ad=\
model=pfet_06v0
spiceprefix=X}
N 1820 -1090 1840 -1090 {lab=vdd}
N 1820 -1060 1840 -1060 {lab=vdd}
N 1820 -1030 1840 -1030 {lab=vdd}
N 1840 -1030 1840 -1120 {lab=vdd}
C {devices/lab_pin.sym} 1840 -1120 0 1 {name=ldm0_r
sig_type=std_logic
lab=vdd}
N 1780 -1060 1740 -1060 {lab=vbp}
C {devices/lab_pin.sym} 1740 -1060 0 0 {name=ldm0_g
sig_type=std_logic
lab=vbp}
C {symbols/nfet_06v0.sym} 1800 -480 0 0 {name=MDM[1:0]
L=6u
W=2u
nf=1
m=1
ad=\
model=nfet_06v0
spiceprefix=X}
N 1820 -510 1840 -510 {lab=vss}
N 1820 -480 1840 -480 {lab=vss}
N 1820 -450 1840 -450 {lab=vss}
N 1840 -510 1840 -420 {lab=vss}
C {devices/lab_pin.sym} 1840 -420 0 1 {name=ldm4_r
sig_type=std_logic
lab=vss}
N 1780 -480 1740 -480 {lab=bd}
C {devices/lab_pin.sym} 1740 -480 0 0 {name=ldm4_g
sig_type=std_logic
lab=bd}
N 1470 -140 1470 -80 {lab=vss}
N 100 -920 300 -920 {lab=ivcm}
N 300 -920 300 -890 {lab=ivcm}
N 300 -920 1060 -920 {lab=ivcm}
N 1060 -920 1060 -690 {lab=ivcm}
N 1060 -690 1090 -690 {lab=ivcm}
N 300 -830 300 -810 {}
N 300 -750 300 -730 {}
N 300 -670 300 -650 {}
N 300 -590 300 -570 {}
N 300 -510 300 -490 {}
N 300 -430 300 -410 {}
N 300 -350 300 -330 {}
N 300 -270 300 -250 {}
N 300 -190 300 -150 {}
N 300 -150 460 -150 {}
N 460 -150 460 -190 {}
N 460 -250 460 -270 {}
N 460 -330 460 -350 {}
N 460 -410 460 -430 {}
N 460 -490 460 -510 {}
N 460 -570 460 -590 {}
N 460 -650 460 -670 {}
N 460 -730 460 -750 {}
N 460 -810 460 -830 {}
N 460 -890 460 -910 {}
N 460 -910 620 -910 {}
N 620 -910 620 -890 {}
N 620 -830 620 -810 {}
N 620 -750 620 -730 {}
N 620 -670 620 -650 {}
N 620 -590 620 -570 {}
N 620 -510 620 -490 {}
N 620 -430 620 -410 {}
N 620 -350 620 -330 {}
N 620 -270 620 -80 {lab=vss}
N 320 -860 320 -80 {lab=vss}
N 440 -860 440 -80 {lab=vss}
N 640 -860 640 -80 {lab=vss}
C {symbols/cap_nmos_06v0_b.sym} 1470 -170 0 0 {name=CB
W=12e-6
L=12e-6
model=cap_nmos_06v0_b
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -860 2 0 {name=RVCM_0
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -780 2 0 {name=RVCM_1
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -700 2 0 {name=RVCM_2
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -620 2 0 {name=RVCM_3
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -540 2 0 {name=RVCM_4
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -460 2 0 {name=RVCM_5
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -380 2 0 {name=RVCM_6
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -300 2 0 {name=RVCM_7
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 300 -220 2 0 {name=RVCM_8
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 460 -220 0 0 {name=RVCM_9
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 460 -300 0 0 {name=RVCM_10
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 460 -380 0 0 {name=RVCM_11
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 460 -460 0 0 {name=RVCM_12
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 460 -540 0 0 {name=RVCM_13
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 460 -620 0 0 {name=RVCM_14
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 460 -700 0 0 {name=RVCM_15
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 460 -780 0 0 {name=RVCM_16
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 460 -860 0 0 {name=RVCM_17
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 620 -860 2 0 {name=RVCM_18
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 620 -780 2 0 {name=RVCM_19
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 620 -700 2 0 {name=RVCM_20
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 620 -620 2 0 {name=RVCM_21
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 620 -540 2 0 {name=RVCM_22
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 620 -460 2 0 {name=RVCM_23
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 620 -380 2 0 {name=RVCM_24
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 620 -300 2 0 {name=RVCM_25
W=1e-6
L=7.9e-6
model=ppolyf_u_1k_6p0
spiceprefix=X
m=1}
C {devices/lab_pin.sym} 380 -150 0 0 {name=la_rvcm_9_380_150
sig_type=std_logic
lab=rvcm_9}
C {devices/lab_pin.sym} 540 -910 0 0 {name=la_rvcm_18_540_910
sig_type=std_logic
lab=rvcm_18}
P 10 5 220 -950 700 -950 700 -110 220 -110 220 -950 {dash=6}
T {[1] RVCM: 26 x ppolyf_u_1k_6p0 1 / 7.9 um in series, ivcm to vss} 225 -973.5 0 0 0.35 0.35 {layer=10}
T {vcm_rb (gf180mcuD): the pads' vcm. ivcm (a 5 uA leg of bias_dist_pd) flows through RVCM (26 x ppolyf_u_1k_6p0} 60 -1420 0 0 0.3 0.3 {}
T {1 x 7.9 um in series, 209 um, bulks on vss), so the target ivcm * R tracks the pads' unit resistors; the OTA BT / BA / BB /} 60 -1394 0 0 0.3 0.3 {}
T {BD / BM (unity-gain follower, CB compensation) copies it onto vcm. SPD pulls vcm to vss when disabled.} 60 -1368 0 0 0.3 0.3 {}
T {The IHP replica stage (TR, MR, SH, CY, SY, SU, SL) is replaced by RVCM [1]; the OTA [4] is the IHP one.} 60 -1342 0 0 0.3 0.3 {}
T {Ported from the hand-drawn IHP sheet (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, claude/c4-replica-bias)} 60 -1316 0 0 0.3 0.3 {}
T {by scripts/g2slot/port_sheets.py: same placement and wiring, gf180 devices and sizes from macros/pad_ref_rb/netlist/source/pad_ref_rb.spice.} 60 -1290 0 0 0.3 0.3 {}
