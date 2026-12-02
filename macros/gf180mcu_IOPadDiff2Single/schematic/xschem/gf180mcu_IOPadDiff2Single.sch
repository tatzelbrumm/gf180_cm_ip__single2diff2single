v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 -300 0 0 {name=p0 lab=DVDD}
C {devices/iopin.sym} 0 -270 0 0 {name=p1 lab=DVSS}
C {devices/iopin.sym} 0 -240 0 0 {name=p2 lab=VDD}
C {devices/iopin.sym} 0 -210 0 0 {name=p3 lab=VSS}
C {devices/iopin.sym} 0 -180 0 0 {name=p4 lab=pad}
C {devices/ipin.sym} 0 -150 0 0 {name=p5 lab=vinp}
C {devices/ipin.sym} 0 -120 0 0 {name=p6 lab=vinn}
C {devices/ipin.sym} 0 -90 0 0 {name=p7 lab=vref}
C {devices/ipin.sym} 0 -60 0 0 {name=p8 lab=iref}
C {devices/ipin.sym} 0 -30 0 0 {name=p9 lab=en_3v3}
C {devices/ipin.sym} 0 0 0 0 {name=p10 lab=en_3v3_b}
C {ls_ideal.sym} 300 -210 0 0 {name=XLS}
N 180 -210 150 -210 {lab=en_3v3}
C {devices/lab_pin.sym} 150 -210 0 0 {name=l19 sig_type=std_logic lab=en_3v3}
N 420 -210 450 -210 {lab=en_hv}
C {devices/lab_pin.sym} 450 -210 0 1 {name=l21 sig_type=std_logic lab=en_hv}
N 240 -260 240 -290 {lab=VDD}
C {devices/lab_pin.sym} 240 -290 0 1 {name=l23 sig_type=std_logic lab=VDD}
N 240 -160 240 -130 {lab=VSS}
C {devices/lab_pin.sym} 240 -130 0 1 {name=l25 sig_type=std_logic lab=VSS}
N 320 -260 320 -290 {lab=DVDD}
C {devices/lab_pin.sym} 320 -290 0 1 {name=l27 sig_type=std_logic lab=DVDD}
N 320 -160 320 -130 {lab=DVSS}
C {devices/lab_pin.sym} 320 -130 0 1 {name=l29 sig_type=std_logic lab=DVSS}
C {symbols/pfet_06v0.sym} 860 -210 0 0 {name=IEP L=0.7u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 880 -180 920 -180 {lab=en_b}
C {devices/lab_pin.sym} 920 -180 0 1 {name=l32 sig_type=std_logic lab=en_b}
N 840 -210 800 -210 {lab=en_hv}
C {devices/lab_pin.sym} 800 -210 0 0 {name=l34 sig_type=std_logic lab=en_hv}
N 880 -240 920 -240 {lab=DVDD}
C {devices/lab_pin.sym} 920 -240 0 1 {name=l36 sig_type=std_logic lab=DVDD}
N 880 -210 920 -210 {lab=DVDD}
C {devices/lab_pin.sym} 920 -210 0 1 {name=l38 sig_type=std_logic lab=DVDD}
C {symbols/nfet_06v0.sym} 1420 -210 0 0 {name=IEN L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1440 -240 1480 -240 {lab=en_b}
C {devices/lab_pin.sym} 1480 -240 0 1 {name=l41 sig_type=std_logic lab=en_b}
N 1400 -210 1360 -210 {lab=en_hv}
C {devices/lab_pin.sym} 1360 -210 0 0 {name=l43 sig_type=std_logic lab=en_hv}
N 1440 -180 1480 -180 {lab=DVSS}
C {devices/lab_pin.sym} 1480 -180 0 1 {name=l45 sig_type=std_logic lab=DVSS}
N 1440 -210 1480 -210 {lab=DVSS}
C {devices/lab_pin.sym} 1480 -210 0 1 {name=l47 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0.sym} 1980 -210 0 0 {name=PDE1 L=50u W=0.5u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2000 -240 2040 -240 {lab=en_3v3}
C {devices/lab_pin.sym} 2040 -240 0 1 {name=l50 sig_type=std_logic lab=en_3v3}
N 1960 -210 1920 -210 {lab=en_3v3}
C {devices/lab_pin.sym} 1920 -210 0 0 {name=l52 sig_type=std_logic lab=en_3v3}
N 2000 -180 2040 -180 {lab=pde}
C {devices/lab_pin.sym} 2040 -180 0 1 {name=l54 sig_type=std_logic lab=pde}
N 2000 -210 2040 -210 {lab=DVSS}
C {devices/lab_pin.sym} 2040 -210 0 1 {name=l56 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0.sym} 2540 -210 0 0 {name=PDE2 L=50u W=0.5u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2560 -240 2600 -240 {lab=pde}
C {devices/lab_pin.sym} 2600 -240 0 1 {name=l59 sig_type=std_logic lab=pde}
N 2520 -210 2480 -210 {lab=en_3v3}
C {devices/lab_pin.sym} 2480 -210 0 0 {name=l61 sig_type=std_logic lab=en_3v3}
N 2560 -180 2600 -180 {lab=DVSS}
C {devices/lab_pin.sym} 2600 -180 0 1 {name=l63 sig_type=std_logic lab=DVSS}
N 2560 -210 2600 -210 {lab=DVSS}
C {devices/lab_pin.sym} 2600 -210 0 1 {name=l65 sig_type=std_logic lab=DVSS}
C {bias_tree_pd.sym} 300 190 0 0 {name=Xt}
N 260 80 260 50 {lab=DVDD}
C {devices/lab_pin.sym} 260 50 0 1 {name=l68 sig_type=std_logic lab=DVDD}
N 260 300 260 330 {lab=DVSS}
C {devices/lab_pin.sym} 260 330 0 1 {name=l70 sig_type=std_logic lab=DVSS}
N 200 130 170 130 {lab=iref}
C {devices/lab_pin.sym} 170 130 0 0 {name=l72 sig_type=std_logic lab=iref}
N 400 130 430 130 {lab=vbp}
C {devices/lab_pin.sym} 430 130 0 1 {name=l74 sig_type=std_logic lab=vbp}
N 400 150 430 150 {lab=vbn}
C {devices/lab_pin.sym} 430 150 0 1 {name=l76 sig_type=std_logic lab=vbn}
N 400 170 430 170 {lab=vbpc}
C {devices/lab_pin.sym} 430 170 0 1 {name=l78 sig_type=std_logic lab=vbpc}
N 400 190 430 190 {lab=vbnc}
C {devices/lab_pin.sym} 430 190 0 1 {name=l80 sig_type=std_logic lab=vbnc}
N 400 210 430 210 {lab=vabp}
C {devices/lab_pin.sym} 430 210 0 1 {name=l82 sig_type=std_logic lab=vabp}
N 400 230 430 230 {lab=vabn}
C {devices/lab_pin.sym} 430 230 0 1 {name=l84 sig_type=std_logic lab=vabn}
N 400 250 430 250 {lab=vcn2}
C {devices/lab_pin.sym} 430 250 0 1 {name=l86 sig_type=std_logic lab=vcn2}
N 200 150 170 150 {lab=en_hv}
C {devices/lab_pin.sym} 170 150 0 0 {name=l88 sig_type=std_logic lab=en_hv}
N 200 170 170 170 {lab=en_b}
C {devices/lab_pin.sym} 170 170 0 0 {name=l90 sig_type=std_logic lab=en_b}
C {en_delay.sym} 860 190 0 0 {name=XED}
N 760 180 730 180 {lab=en_b}
C {devices/lab_pin.sym} 730 180 0 0 {name=l93 sig_type=std_logic lab=en_b}
N 760 200 730 200 {lab=vbp}
C {devices/lab_pin.sym} 730 200 0 0 {name=l95 sig_type=std_logic lab=vbp}
N 960 180 990 180 {lab=en_hvd}
C {devices/lab_pin.sym} 990 180 0 1 {name=l97 sig_type=std_logic lab=en_hvd}
N 960 200 990 200 {lab=en_bd}
C {devices/lab_pin.sym} 990 200 0 1 {name=l99 sig_type=std_logic lab=en_bd}
N 820 130 820 100 {lab=DVDD}
C {devices/lab_pin.sym} 820 100 0 1 {name=l101 sig_type=std_logic lab=DVDD}
N 820 250 820 280 {lab=DVSS}
C {devices/lab_pin.sym} 820 280 0 1 {name=l103 sig_type=std_logic lab=DVSS}
C {d2s_mpdda_pd.sym} 1420 190 0 0 {name=Xd}
N 1360 0 1360 -30 {lab=DVDD}
C {devices/lab_pin.sym} 1360 -30 0 1 {name=l106 sig_type=std_logic lab=DVDD}
N 1360 380 1360 410 {lab=DVSS}
C {devices/lab_pin.sym} 1360 410 0 1 {name=l108 sig_type=std_logic lab=DVSS}
N 1440 0 1440 -30 {lab=DVDD}
C {devices/lab_pin.sym} 1440 -30 0 1 {name=l110 sig_type=std_logic lab=DVDD}
N 1440 380 1440 410 {lab=DVSS}
C {devices/lab_pin.sym} 1440 410 0 1 {name=l112 sig_type=std_logic lab=DVSS}
N 1300 50 1270 50 {lab=vinp}
C {devices/lab_pin.sym} 1270 50 0 0 {name=l114 sig_type=std_logic lab=vinp}
N 1300 70 1270 70 {lab=vinn}
C {devices/lab_pin.sym} 1270 70 0 0 {name=l116 sig_type=std_logic lab=vinn}
N 1300 90 1270 90 {lab=vref}
C {devices/lab_pin.sym} 1270 90 0 0 {name=l118 sig_type=std_logic lab=vref}
N 1300 110 1270 110 {lab=ana}
C {devices/lab_pin.sym} 1270 110 0 0 {name=l120 sig_type=std_logic lab=ana}
N 1540 50 1570 50 {lab=a}
C {devices/lab_pin.sym} 1570 50 0 1 {name=l122 sig_type=std_logic lab=a}
N 1540 70 1570 70 {lab=b}
C {devices/lab_pin.sym} 1570 70 0 1 {name=l124 sig_type=std_logic lab=b}
N 1540 90 1570 90 {lab=dabp}
C {devices/lab_pin.sym} 1570 90 0 1 {name=l126 sig_type=std_logic lab=dabp}
N 1540 110 1570 110 {lab=dabn}
C {devices/lab_pin.sym} 1570 110 0 1 {name=l128 sig_type=std_logic lab=dabn}
N 1300 130 1270 130 {lab=vbp}
C {devices/lab_pin.sym} 1270 130 0 0 {name=l130 sig_type=std_logic lab=vbp}
N 1300 150 1270 150 {lab=vbn}
C {devices/lab_pin.sym} 1270 150 0 0 {name=l132 sig_type=std_logic lab=vbn}
N 1300 170 1270 170 {lab=vbpc}
C {devices/lab_pin.sym} 1270 170 0 0 {name=l134 sig_type=std_logic lab=vbpc}
N 1300 190 1270 190 {lab=vbnc}
C {devices/lab_pin.sym} 1270 190 0 0 {name=l136 sig_type=std_logic lab=vbnc}
N 1300 210 1270 210 {lab=vabp}
C {devices/lab_pin.sym} 1270 210 0 0 {name=l138 sig_type=std_logic lab=vabp}
N 1300 230 1270 230 {lab=vabn}
C {devices/lab_pin.sym} 1270 230 0 0 {name=l140 sig_type=std_logic lab=vabn}
N 1300 250 1270 250 {lab=vcn2}
C {devices/lab_pin.sym} 1270 250 0 0 {name=l142 sig_type=std_logic lab=vcn2}
N 1300 270 1270 270 {lab=en_hv}
C {devices/lab_pin.sym} 1270 270 0 0 {name=l144 sig_type=std_logic lab=en_hv}
N 1300 290 1270 290 {lab=en_b}
C {devices/lab_pin.sym} 1270 290 0 0 {name=l146 sig_type=std_logic lab=en_b}
N 1300 310 1270 310 {lab=en_hvd}
C {devices/lab_pin.sym} 1270 310 0 0 {name=l148 sig_type=std_logic lab=en_hvd}
N 1300 330 1270 330 {lab=en_bd}
C {devices/lab_pin.sym} 1270 330 0 0 {name=l150 sig_type=std_logic lab=en_bd}
C {gf180_cm_io__asig_out.sym} 1980 190 0 0 {name=Xpad}
N 2100 70 2130 70 {lab=pad}
C {devices/lab_pin.sym} 2130 70 0 1 {name=l153 sig_type=std_logic lab=pad}
N 2100 90 2130 90 {lab=ana}
C {devices/lab_pin.sym} 2130 90 0 1 {name=l155 sig_type=std_logic lab=ana}
N 1860 70 1830 70 {lab=b}
C {devices/lab_pin.sym} 1830 70 0 0 {name=l157 sig_type=std_logic lab=b}
N 1860 90 1830 90 {lab=b}
C {devices/lab_pin.sym} 1830 90 0 0 {name=l159 sig_type=std_logic lab=b}
N 2100 110 2130 110 {lab=dabn}
C {devices/lab_pin.sym} 2130 110 0 1 {name=l161 sig_type=std_logic lab=dabn}
N 1860 110 1830 110 {lab=b}
C {devices/lab_pin.sym} 1830 110 0 0 {name=l163 sig_type=std_logic lab=b}
N 1860 130 1830 130 {lab=b}
C {devices/lab_pin.sym} 1830 130 0 0 {name=l165 sig_type=std_logic lab=b}
N 1860 150 1830 150 {lab=b}
C {devices/lab_pin.sym} 1830 150 0 0 {name=l167 sig_type=std_logic lab=b}
N 1860 170 1830 170 {lab=b}
C {devices/lab_pin.sym} 1830 170 0 0 {name=l169 sig_type=std_logic lab=b}
N 1860 190 1830 190 {lab=a}
C {devices/lab_pin.sym} 1830 190 0 0 {name=l171 sig_type=std_logic lab=a}
N 1860 210 1830 210 {lab=a}
C {devices/lab_pin.sym} 1830 210 0 0 {name=l173 sig_type=std_logic lab=a}
N 1860 230 1830 230 {lab=a}
C {devices/lab_pin.sym} 1830 230 0 0 {name=l175 sig_type=std_logic lab=a}
N 2100 130 2130 130 {lab=dabp}
C {devices/lab_pin.sym} 2130 130 0 1 {name=l177 sig_type=std_logic lab=dabp}
N 1860 250 1830 250 {lab=a}
C {devices/lab_pin.sym} 1830 250 0 0 {name=l179 sig_type=std_logic lab=a}
N 1860 270 1830 270 {lab=a}
C {devices/lab_pin.sym} 1830 270 0 0 {name=l181 sig_type=std_logic lab=a}
N 1860 290 1830 290 {lab=a}
C {devices/lab_pin.sym} 1830 290 0 0 {name=l183 sig_type=std_logic lab=a}
N 1860 310 1830 310 {lab=a}
C {devices/lab_pin.sym} 1830 310 0 0 {name=l185 sig_type=std_logic lab=a}
N 1920 20 1920 -10 {lab=DVDD}
C {devices/lab_pin.sym} 1920 -10 0 1 {name=l187 sig_type=std_logic lab=DVDD}
N 1920 360 1920 390 {lab=DVSS}
C {devices/lab_pin.sym} 1920 390 0 1 {name=l189 sig_type=std_logic lab=DVSS}
N 2000 20 2000 -10 {lab=VDD}
C {devices/lab_pin.sym} 2000 -10 0 1 {name=l191 sig_type=std_logic lab=VDD}
N 2000 360 2000 390 {lab=VSS}
C {devices/lab_pin.sym} 2000 390 0 1 {name=l193 sig_type=std_logic lab=VSS}
C {d2s_sp2k.sym} 2540 190 0 0 {name=XSPA}
N 2640 180 2670 180 {lab=pa}
C {devices/lab_pin.sym} 2670 180 0 1 {name=l196 sig_type=std_logic lab=pa}
N 2500 130 2500 100 {lab=DVDD}
C {devices/lab_pin.sym} 2500 100 0 1 {name=l198 sig_type=std_logic lab=DVDD}
N 2500 250 2500 280 {lab=DVSS}
C {devices/lab_pin.sym} 2500 280 0 1 {name=l200 sig_type=std_logic lab=DVSS}
N 2640 200 2670 200 {lab=pad}
C {devices/lab_pin.sym} 2670 200 0 1 {name=l202 sig_type=std_logic lab=pad}
C {d2s_sp2k.sym} 300 600 0 0 {name=XSPB}
N 400 590 430 590 {lab=pb}
C {devices/lab_pin.sym} 430 590 0 1 {name=l205 sig_type=std_logic lab=pb}
N 260 540 260 510 {lab=DVDD}
C {devices/lab_pin.sym} 260 510 0 1 {name=l207 sig_type=std_logic lab=DVDD}
N 260 660 260 690 {lab=DVSS}
C {devices/lab_pin.sym} 260 690 0 1 {name=l209 sig_type=std_logic lab=DVSS}
N 400 610 430 610 {lab=pad}
C {devices/lab_pin.sym} 430 610 0 1 {name=l211 sig_type=std_logic lab=pad}
C {symbols/cap_nmos_06v0_b.sym} 860 600 0 0 {name=CMA W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 860 570 900 570 {lab=a}
C {devices/lab_pin.sym} 900 570 0 1 {name=l214 sig_type=std_logic lab=a}
N 860 630 900 630 {lab=pa}
C {devices/lab_pin.sym} 900 630 0 1 {name=l216 sig_type=std_logic lab=pa}
C {symbols/cap_nmos_06v0_b.sym} 1420 600 0 0 {name=CMB W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 1420 570 1460 570 {lab=pb}
C {devices/lab_pin.sym} 1460 570 0 1 {name=l219 sig_type=std_logic lab=pb}
N 1420 630 1460 630 {lab=b}
C {devices/lab_pin.sym} 1460 630 0 1 {name=l221 sig_type=std_logic lab=b}
T {gf180mcu_IOPadDiff2Single (gf180mcuD, 6 V devices): drawn from netlist/source/gf180mcu_IOPadDiff2Single.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
