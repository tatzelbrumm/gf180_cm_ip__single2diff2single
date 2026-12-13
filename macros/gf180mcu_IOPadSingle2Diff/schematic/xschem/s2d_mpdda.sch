v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {s2d_mpdda: pad input -> fully differential, voutp - voutn = 2 (vin - vref), (voutp + voutn)/2 = vcm} 60 -1400 0 0 0.5 0.5 {}
T {signal units A1 = A2 (vin, vref), F1 (vcm, vfbp), F2 (vfbn, vcm); CMFB units M1 (vfbp, vcm), M2 (vfbn, vcm); all unit_r2: x += f(gp - gn)} 60 -1340 0 0 0.3 0.3 {}
T {tie vfbp to voutp and vfbn to voutn; they are pins only so that the loops can be broken in simulation. CLP / CLN: built-in minimum load (cap_nmos_06v0 10 x 10 um).} 60 -1300 0 0 0.3 0.3 {}
T {sinks SX / SY: 5 fingers of 6u / 6u (BN is 6u / 6u), SXC / SYC: 3 fingers; loads LP / LN mirror the CMFB diode D 1:1; MDS1 / MDS2: the 19 dummy fingers of the sink array (layout back-annotation, l2-input-pad)} 60 -160 0 0 0.25 0.25 {}
T {drawn after the IHP sheet macros/sg13cmos5l_IOPadSingle2Diff/schematic/xschem/s2d_mpdda.sch (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single 2c1903e); netlist: ../../netlist/source/s2d_mpdda.spice} 60 -130 0 0 0.2 0.2 {}
T {SPDX-FileCopyrightText: 2026 Christoph Maier   SPDX-License-Identifier: Apache-2.0} 60 -100 0 0 0.2 0.2 {}
N 2820 -800 2860 -800 {lab=voutn}
N 1540 -1160 1840 -1160 {lab=vbp}
N 2300 -600 2480 -600 {lab=vbnc}
N 120 -1040 140 -1040 {lab=vref}
N 420 -1040 440 -1040 {lab=vref}
N 720 -1080 740 -1080 {lab=vcm}
N 1020 -1040 1040 -1040 {lab=vcm}
N 2360 -1200 2360 -1170 {lab=vdd}
N 2360 -1140 2380 -1140 {lab=vdd}
N 2380 -1200 2380 -1140 {lab=vdd}
N 2300 -1000 2320 -1000 {lab=vbpc}
N 2300 -540 2320 -540 {lab=vbnc}
N 2300 -280 2320 -280 {lab=vbn}
N 2360 -280 2380 -280 {lab=vss}
N 2540 -1200 2540 -1170 {lab=vdd}
N 2540 -1140 2560 -1140 {lab=vdd}
N 2560 -1200 2560 -1140 {lab=vdd}
N 2480 -1000 2500 -1000 {lab=vbpc}
N 2480 -540 2500 -540 {lab=vbnc}
N 2480 -280 2500 -280 {lab=vbn}
N 2540 -280 2560 -280 {lab=vss}
N 1380 -1040 1400 -1040 {lab=vcm}
N 1680 -1040 1700 -1040 {lab=vcm}
N 2200 -1200 2200 -1170 {lab=vdd}
N 2180 -1140 2200 -1140 {lab=vdd}
N 2180 -1200 2180 -1140 {lab=vdd}
N 2240 -1000 2260 -1000 {lab=vbpc}
N 2200 -940 2280 -940 {lab=vcmfb}
N 2240 -1140 2280 -1140 {lab=vcmfb}
N 2140 -540 2160 -540 {lab=vbnc}
N 2140 -280 2160 -280 {lab=vbn}
N 2200 -280 2220 -280 {lab=vss}
N 1960 -540 1980 -540 {lab=vbnc}
N 1960 -280 1980 -280 {lab=vbn}
N 2020 -280 2040 -280 {lab=vss}
N 240 -440 540 -440 {lab=y}
N 540 -440 840 -440 {lab=y}
N 840 -440 1140 -440 {lab=y}
N 2360 -1200 2380 -1200 {lab=vdd}
N 2360 -220 2380 -220 {lab=vss}
N 2540 -1200 2560 -1200 {lab=vdd}
N 2540 -220 2560 -220 {lab=vss}
N 2200 -220 2220 -220 {lab=vss}
N 2040 -220 2200 -220 {lab=vss}
N 2020 -220 2040 -220 {lab=vss}
N 2360 -1110 2360 -1030 {lab=lp}
N 2540 -1110 2540 -1030 {lab=ln}
N 2200 -1110 2200 -1030 {lab=dd}
N 2380 -1140 2380 -1000 {lab=vdd}
N 2560 -1140 2560 -1000 {lab=vdd}
N 2180 -1140 2180 -1000 {lab=vdd}
N 2180 -1200 2200 -1200 {lab=vdd}
N 2380 -1200 2540 -1200 {lab=vdd}
N 2180 -1000 2200 -1000 {lab=vdd}
N 2360 -1000 2380 -1000 {lab=vdd}
N 2540 -1000 2560 -1000 {lab=vdd}
N 2020 -1200 2180 -1200 {lab=vdd}
N 2360 -820 2360 -570 {lab=voutp}
N 2540 -800 2540 -570 {lab=voutn}
N 2380 -280 2380 -220 {lab=vss}
N 2360 -250 2360 -220 {lab=vss}
N 2560 -280 2560 -220 {lab=vss}
N 2540 -250 2540 -220 {lab=vss}
N 2220 -280 2220 -220 {lab=vss}
N 2200 -250 2200 -220 {lab=vss}
N 2040 -280 2040 -220 {lab=vss}
N 2020 -250 2020 -220 {lab=vss}
N 2020 -380 2020 -310 {lab=yc}
N 2360 -510 2360 -460 {lab=x}
N 2540 -510 2540 -440 {lab=y}
N 1500 -380 1800 -380 {lab=yc}
N 1700 -220 1740 -220 {lab=vss}
N 1600 -220 1640 -220 {lab=vss}
N 2200 -1200 2360 -1200 {lab=vdd}
N 2200 -970 2200 -940 {lab=vcmfb}
N 2280 -1140 2280 -940 {lab=vcmfb}
N 2260 -1000 2260 -920 {lab=vbpc}
N 2300 -1000 2300 -920 {lab=vbpc}
N 2220 -220 2360 -220 {lab=vss}
N 2260 -920 2300 -920 {lab=vbpc}
N 2480 -1000 2480 -920 {lab=vbpc}
N 2460 -1140 2500 -1140 {lab=vcmfb}
N 2460 -1140 2460 -940 {lab=vcmfb}
N 2280 -940 2460 -940 {lab=vcmfb}
N 2200 -940 2200 -570 {lab=vcmfb}
N 2200 -400 2200 -310 {lab=xc}
N 2200 -510 2200 -400 {lab=xc}
N 2540 -440 2540 -310 {lab=y}
N 2360 -460 2360 -310 {lab=x}
N 2380 -540 2380 -280 {lab=vss}
N 2360 -540 2380 -540 {lab=vss}
N 2540 -540 2560 -540 {lab=vss}
N 2200 -540 2220 -540 {lab=vss}
N 2040 -540 2040 -280 {lab=vss}
N 2020 -540 2040 -540 {lab=vss}
N 2020 -1200 2020 -570 {lab=vdd}
N 2280 -1140 2320 -1140 {lab=vcmfb}
N 2480 -340 2480 -280 {lab=vbn}
N 2300 -340 2480 -340 {lab=vbn}
N 1380 -760 1680 -760 {lab=vcm}
N 1680 -1040 1680 -760 {lab=vcm}
N 1380 -1040 1380 -760 {lab=vcm}
N 1020 -760 1380 -760 {lab=vcm}
N 1660 -1080 1700 -1080 {lab=vfbn}
N 1360 -1080 1400 -1080 {lab=vfbp}
N 1000 -1080 1040 -1080 {lab=vfbn}
N 700 -1040 740 -1040 {lab=vfbp}
N 720 -1080 720 -760 {lab=vcm}
N 60 -760 720 -760 {lab=vcm}
N 1000 -800 1660 -800 {lab=vfbn}
N 1660 -1080 1660 -800 {lab=vfbn}
N 1000 -1080 1000 -800 {lab=vfbn}
N 60 -800 1000 -800 {lab=vfbn}
N 700 -1040 700 -820 {lab=vfbp}
N 100 -1080 140 -1080 {lab=vin}
N 400 -1080 440 -1080 {lab=vin}
N 120 -860 420 -860 {lab=vref}
N 420 -1040 420 -860 {lab=vref}
N 400 -1080 400 -880 {lab=vin}
N 120 -1040 120 -860 {lab=vref}
N 60 -860 120 -860 {lab=vref}
N 100 -1080 100 -880 {lab=vin}
N 60 -880 100 -880 {lab=vin}
N 540 -980 540 -440 {lab=y}
N 840 -980 840 -440 {lab=y}
N 1140 -980 1140 -440 {lab=y}
N 1500 -980 1500 -380 {lab=yc}
N 1800 -980 1800 -380 {lab=yc}
N 100 -880 400 -880 {lab=vin}
N 2300 -920 2480 -920 {lab=vbpc}
N 2300 -340 2300 -280 {lab=vbn}
N 2140 -340 2140 -280 {lab=vbn}
N 1960 -340 2140 -340 {lab=vbn}
N 1960 -340 1960 -280 {lab=vbn}
N 2140 -340 2300 -340 {lab=vbn}
N 2480 -600 2480 -540 {lab=vbnc}
N 2300 -600 2300 -540 {lab=vbnc}
N 2140 -600 2140 -540 {lab=vbnc}
N 1960 -600 2140 -600 {lab=vbnc}
N 1960 -600 1960 -540 {lab=vbnc}
N 2140 -600 2300 -600 {lab=vbnc}
N 2360 -820 2700 -820 {lab=voutp}
N 2360 -970 2360 -820 {lab=voutp}
N 2540 -970 2540 -800 {lab=voutn}
N 2700 -820 2860 -820 {lab=voutp}
N 2540 -800 2820 -800 {lab=voutn}
N 1840 -980 1840 -220 {lab=vss}
N 1780 -220 1840 -220 {lab=vss}
N 1540 -980 1540 -220 {lab=vss}
N 1180 -980 1180 -220 {lab=vss}
N 880 -980 880 -220 {lab=vss}
N 880 -220 1180 -220 {lab=vss}
N 580 -220 880 -220 {lab=vss}
N 580 -980 580 -220 {lab=vss}
N 280 -980 280 -220 {lab=vss}
N 280 -220 580 -220 {lab=vss}
N 60 -220 280 -220 {lab=vss}
N 1460 -980 1460 -400 {lab=xc}
N 1760 -980 1760 -400 {lab=xc}
N 1460 -400 1760 -400 {lab=xc}
N 1100 -980 1100 -460 {lab=x}
N 800 -460 1100 -460 {lab=x}
N 800 -980 800 -460 {lab=x}
N 500 -460 800 -460 {lab=x}
N 500 -980 500 -460 {lab=x}
N 200 -980 200 -460 {lab=x}
N 200 -460 500 -460 {lab=x}
N 1760 -1200 1760 -1140 {lab=vdd}
N 1460 -1200 1760 -1200 {lab=vdd}
N 1460 -1200 1460 -1140 {lab=vdd}
N 1100 -1200 1460 -1200 {lab=vdd}
N 1100 -1200 1100 -1140 {lab=vdd}
N 800 -1200 800 -1140 {lab=vdd}
N 800 -1200 1100 -1200 {lab=vdd}
N 500 -1200 800 -1200 {lab=vdd}
N 500 -1200 500 -1140 {lab=vdd}
N 200 -1200 200 -1140 {lab=vdd}
N 200 -1200 500 -1200 {lab=vdd}
N 60 -1200 200 -1200 {lab=vdd}
N 1840 -1160 1840 -1140 {lab=vbp}
N 1540 -1160 1540 -1140 {lab=vbp}
N 1180 -1160 1540 -1160 {lab=vbp}
N 1180 -1160 1180 -1140 {lab=vbp}
N 880 -1160 880 -1140 {lab=vbp}
N 880 -1160 1180 -1160 {lab=vbp}
N 580 -1160 880 -1160 {lab=vbp}
N 580 -1160 580 -1140 {lab=vbp}
N 280 -1160 280 -1140 {lab=vbp}
N 280 -1160 580 -1160 {lab=vbp}
N 60 -1160 280 -1160 {lab=vbp}
N 2560 -540 2560 -280 {lab=vss}
N 1840 -220 2020 -220 {lab=vss}
N 2220 -540 2220 -280 {lab=vss}
N 1760 -1200 2020 -1200 {lab=vdd}
N 1100 -460 2360 -460 {lab=x}
N 1140 -440 2540 -440 {lab=y}
N 60 -920 2260 -920 {lab=vbpc}
N 1760 -400 2200 -400 {lab=xc}
N 60 -340 1960 -340 {lab=vbn}
N 60 -600 1960 -600 {lab=vbnc}
N 1660 -800 1960 -800 {lab=vfbn}
N 1800 -380 2020 -380 {lab=yc}
N 2020 -510 2020 -380 {lab=yc}
N 60 -820 700 -820 {lab=vfbp}
N 700 -820 1360 -820 {lab=vfbp}
N 1360 -820 1960 -820 {lab=vfbp}
N 1360 -1080 1360 -820 {lab=vfbp}
N 240 -980 240 -440 {lab=y}
N 1020 -1040 1020 -760 {lab=vcm}
N 720 -760 1020 -760 {lab=vcm}
N 1640 -260 1640 -220 {lab=vss}
N 1680 -260 1680 -220 {lab=vss}
N 1640 -320 1640 -300 {lab=vbn}
N 1740 -260 1740 -220 {lab=vss}
N 1780 -260 1780 -220 {lab=vss}
N 1740 -320 1740 -300 {lab=vbn}
N 1640 -220 1680 -220 {lab=vss}
N 1740 -220 1780 -220 {lab=vss}
N 2380 -220 2540 -220 {lab=vss}
N 1700 -260 1710 -260 {lab=vss}
N 1700 -260 1700 -220 {lab=vss}
N 1600 -260 1610 -260 {lab=vss}
N 1600 -260 1600 -220 {lab=vss}
N 1670 -260 1680 -260 {lab=vss}
N 1770 -260 1780 -260 {lab=vss}
N 1180 -220 1540 -220 {lab=vss}
N 1680 -220 1700 -220 {lab=vss}
N 1540 -220 1600 -220 {lab=vss}
N 2820 -800 2820 -310 {lab=voutn}
N 2700 -820 2700 -310 {lab=voutp}
N 2820 -250 2820 -220 {lab=vss}
N 2560 -220 2820 -220 {lab=vss}
N 2700 -250 2700 -220 {lab=vss}
N 1740 -340 1740 -320 {lab=vbn}
N 1640 -340 1640 -320 {lab=vbn}
C {devices/iopin.sym} 60 -1200 0 1 {name=p1 lab=vdd}
C {devices/iopin.sym} 60 -220 0 1 {name=p2 lab=vss}
C {devices/ipin.sym} 60 -880 0 0 {name=p3 lab=vin}
C {devices/lab_pin.sym} 400 -880 0 1 {name=l4 sig_type=std_logic lab=vin}
C {devices/ipin.sym} 60 -860 0 0 {name=p5 lab=vref}
C {devices/lab_pin.sym} 420 -860 0 1 {name=l6 sig_type=std_logic lab=vref}
C {devices/ipin.sym} 60 -760 0 0 {name=p7 lab=vcm}
C {devices/lab_pin.sym} 1680 -760 0 1 {name=l8 sig_type=std_logic lab=vcm}
C {devices/opin.sym} 2860 -820 0 0 {name=p9 lab=voutp}
C {devices/opin.sym} 2860 -800 0 0 {name=p11 lab=voutn}
C {devices/ipin.sym} 60 -820 0 0 {name=p13 lab=vfbp}
C {devices/lab_pin.sym} 1960 -820 0 1 {name=l14 sig_type=std_logic lab=vfbp}
C {devices/ipin.sym} 60 -800 0 0 {name=p15 lab=vfbn}
C {devices/lab_pin.sym} 1960 -800 0 1 {name=l16 sig_type=std_logic lab=vfbn}
C {devices/iopin.sym} 60 -1160 0 1 {name=p17 lab=vbp}
C {devices/iopin.sym} 60 -340 0 1 {name=p19 lab=vbn}
C {devices/lab_pin.sym} 2480 -340 0 1 {name=l20 sig_type=std_logic lab=vbn}
C {devices/iopin.sym} 60 -920 0 1 {name=p21 lab=vbpc}
C {devices/lab_pin.sym} 2480 -920 0 1 {name=l22 sig_type=std_logic lab=vbpc}
C {devices/iopin.sym} 60 -600 0 1 {name=p23 lab=vbnc}
C {devices/lab_pin.sym} 2480 -600 0 1 {name=l24 sig_type=std_logic lab=vbnc}
C {unit_r2.sym} 240 -1060 0 0 {name=XA1}
C {devices/lab_pin.sym} 100 -1080 0 0 {name=l26 sig_type=std_logic lab=vin}
C {devices/lab_pin.sym} 120 -1040 0 0 {name=l27 sig_type=std_logic lab=vref}
C {unit_r2.sym} 540 -1060 0 0 {name=XA2}
C {devices/lab_pin.sym} 400 -1080 0 0 {name=l30 sig_type=std_logic lab=vin}
C {devices/lab_pin.sym} 420 -1040 0 0 {name=l31 sig_type=std_logic lab=vref}
C {unit_r2.sym} 840 -1060 0 0 {name=XF1}
C {devices/lab_pin.sym} 720 -1080 0 0 {name=l34 sig_type=std_logic lab=vcm}
C {devices/lab_pin.sym} 700 -1040 0 0 {name=l35 sig_type=std_logic lab=vfbp}
C {unit_r2.sym} 1140 -1060 0 0 {name=XF2}
C {devices/lab_pin.sym} 1000 -1080 0 0 {name=l38 sig_type=std_logic lab=vfbn}
C {devices/lab_pin.sym} 1020 -1040 0 0 {name=l39 sig_type=std_logic lab=vcm}
C {devices/lab_pin.sym} 200 -460 0 0 {name=l41 sig_type=std_logic lab=x}
C {devices/lab_pin.sym} 240 -440 0 0 {name=l42 sig_type=std_logic lab=y}
C {symbols/pfet_06v0.sym} 2340 -1140 0 0 {name=LP L=4u W=24u nf=4 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/pfet_06v0.sym} 2340 -1000 0 0 {name=LPC L=2u W=10u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 2340 -540 0 0 {name=CX L=3u W=30u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 2340 -280 0 0 {name=SX L=6u W=60u nf=10 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {devices/lab_pin.sym} 2360 -1090 0 1 {name=l43 sig_type=std_logic lab=lp}
C {devices/lab_pin.sym} 2300 -1140 0 0 {name=l44 sig_type=std_logic lab=vcmfb}
C {devices/lab_pin.sym} 2300 -540 0 0 {name=l46 sig_type=std_logic lab=vbnc}
C {devices/lab_pin.sym} 2300 -280 0 0 {name=l47 sig_type=std_logic lab=vbn}
C {symbols/pfet_06v0.sym} 2520 -1140 0 0 {name=LN L=4u W=24u nf=4 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/pfet_06v0.sym} 2520 -1000 0 0 {name=LNC L=2u W=10u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 2520 -540 0 0 {name=CY L=3u W=30u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 2520 -280 0 0 {name=SY L=6u W=60u nf=10 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {devices/lab_pin.sym} 2540 -1090 0 1 {name=l48 sig_type=std_logic lab=ln}
C {devices/lab_pin.sym} 2460 -1140 0 0 {name=l49 sig_type=std_logic lab=vcmfb}
C {devices/lab_pin.sym} 2480 -1000 0 0 {name=l50 sig_type=std_logic lab=vbpc}
C {devices/lab_pin.sym} 2480 -540 0 0 {name=l51 sig_type=std_logic lab=vbnc}
C {devices/lab_pin.sym} 2480 -280 0 0 {name=l52 sig_type=std_logic lab=vbn}
C {devices/lab_pin.sym} 2360 -820 0 0 {name=l53 sig_type=std_logic lab=voutp}
C {devices/lab_pin.sym} 2540 -800 0 0 {name=l54 sig_type=std_logic lab=voutn}
C {unit_r2.sym} 1500 -1060 0 0 {name=XM1}
C {devices/lab_pin.sym} 1360 -1080 0 0 {name=l56 sig_type=std_logic lab=vfbp}
C {devices/lab_pin.sym} 1380 -1040 0 0 {name=l57 sig_type=std_logic lab=vcm}
C {unit_r2.sym} 1800 -1060 0 0 {name=XM2}
C {devices/lab_pin.sym} 1840 -1160 0 1 {name=l59 sig_type=std_logic lab=vbp}
C {devices/lab_pin.sym} 1660 -1080 0 0 {name=l60 sig_type=std_logic lab=vfbn}
C {devices/lab_pin.sym} 1680 -1040 0 0 {name=l61 sig_type=std_logic lab=vcm}
C {devices/lab_pin.sym} 1460 -400 0 0 {name=l63 sig_type=std_logic lab=xc}
C {devices/lab_pin.sym} 1500 -380 0 0 {name=l64 sig_type=std_logic lab=yc}
C {symbols/pfet_06v0.sym} 2220 -1140 0 1 {name=D L=4u W=24u nf=4 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/pfet_06v0.sym} 2220 -1000 0 1 {name=DC L=2u W=10u nf=1 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 2180 -540 0 0 {name=CXC L=3u W=30u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 2180 -280 0 0 {name=SXC L=6u W=36u nf=6 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {devices/lab_pin.sym} 2200 -1110 0 0 {name=l65 sig_type=std_logic lab=dd}
C {devices/lab_pin.sym} 2280 -940 0 1 {name=l67 sig_type=std_logic lab=vcmfb}
C {devices/lab_pin.sym} 2140 -540 0 0 {name=l68 sig_type=std_logic lab=vbnc}
C {devices/lab_pin.sym} 2140 -280 0 0 {name=l69 sig_type=std_logic lab=vbn}
C {symbols/nfet_06v0.sym} 2000 -540 0 0 {name=CYC L=3u W=30u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 2000 -280 0 0 {name=SYC L=6u W=36u nf=6 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {devices/lab_pin.sym} 1960 -540 0 0 {name=l70 sig_type=std_logic lab=vbnc}
C {devices/lab_pin.sym} 1960 -280 0 0 {name=l71 sig_type=std_logic lab=vbn}
C {devices/lab_pin.sym} 2360 -460 0 1 {name=l1 sig_type=std_logic lab=x}
C {devices/lab_pin.sym} 2540 -440 0 1 {name=l2 sig_type=std_logic lab=y}
C {symbols/cap_nmos_06v0.sym} 2700 -280 0 0 {name=CLP W=10u L=10u model=cap_nmos_06v0 spiceprefix=X m=1}
C {symbols/cap_nmos_06v0.sym} 2820 -280 0 0 {name=CLN W=10u L=10u model=cap_nmos_06v0 spiceprefix=X m=1}
C {symbols/nfet_06v0.sym} 1640 -280 1 0 {name=MDS1 L=6u W=60u nf=10 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {symbols/nfet_06v0.sym} 1740 -280 1 0 {name=MDS2 L=6u W=54u nf=9 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=nfet_06v0 spiceprefix=X}
C {title.sym} 160 -40 0 0 {name=l3 author="Christoph Maier"}
