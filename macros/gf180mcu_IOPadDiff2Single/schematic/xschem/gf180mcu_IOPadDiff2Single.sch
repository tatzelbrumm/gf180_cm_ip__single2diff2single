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
C {ls_ideal.sym} 300 -90 0 0 {name=XLS}
N 180 -90 150 -90 {lab=en_3v3}
C {devices/lab_pin.sym} 150 -90 0 0 {name=l19 sig_type=std_logic lab=en_3v3}
N 420 -90 450 -90 {lab=en_hv}
C {devices/lab_pin.sym} 450 -90 0 1 {name=l21 sig_type=std_logic lab=en_hv}
N 240 -140 240 -170 {lab=VDD}
C {devices/lab_pin.sym} 240 -170 0 1 {name=l23 sig_type=std_logic lab=VDD}
N 240 -40 240 -10 {lab=VSS}
C {devices/lab_pin.sym} 240 -10 0 1 {name=l25 sig_type=std_logic lab=VSS}
N 320 -140 320 -170 {lab=DVDD}
C {devices/lab_pin.sym} 320 -170 0 1 {name=l27 sig_type=std_logic lab=DVDD}
N 320 -40 320 -10 {lab=DVSS}
C {devices/lab_pin.sym} 320 -10 0 1 {name=l29 sig_type=std_logic lab=DVSS}
C {bias_tree_pd.sym} 860 -90 0 0 {name=Xt}
N 820 -200 820 -230 {lab=DVDD}
C {devices/lab_pin.sym} 820 -230 0 1 {name=l32 sig_type=std_logic lab=DVDD}
N 820 20 820 50 {lab=DVSS}
C {devices/lab_pin.sym} 820 50 0 1 {name=l34 sig_type=std_logic lab=DVSS}
N 760 -150 730 -150 {lab=iref}
C {devices/lab_pin.sym} 730 -150 0 0 {name=l36 sig_type=std_logic lab=iref}
N 960 -150 990 -150 {lab=vbp}
C {devices/lab_pin.sym} 990 -150 0 1 {name=l38 sig_type=std_logic lab=vbp}
N 960 -130 990 -130 {lab=vbn}
C {devices/lab_pin.sym} 990 -130 0 1 {name=l40 sig_type=std_logic lab=vbn}
N 960 -110 990 -110 {lab=vbpc}
C {devices/lab_pin.sym} 990 -110 0 1 {name=l42 sig_type=std_logic lab=vbpc}
N 960 -90 990 -90 {lab=vbnc}
C {devices/lab_pin.sym} 990 -90 0 1 {name=l44 sig_type=std_logic lab=vbnc}
N 960 -70 990 -70 {lab=vabp}
C {devices/lab_pin.sym} 990 -70 0 1 {name=l46 sig_type=std_logic lab=vabp}
N 960 -50 990 -50 {lab=vabn}
C {devices/lab_pin.sym} 990 -50 0 1 {name=l48 sig_type=std_logic lab=vabn}
N 960 -30 990 -30 {lab=vcn2}
C {devices/lab_pin.sym} 990 -30 0 1 {name=l50 sig_type=std_logic lab=vcn2}
N 760 -130 730 -130 {lab=en_3v3}
C {devices/lab_pin.sym} 730 -130 0 0 {name=l52 sig_type=std_logic lab=en_3v3}
N 760 -110 730 -110 {lab=en_3v3_b}
C {devices/lab_pin.sym} 730 -110 0 0 {name=l54 sig_type=std_logic lab=en_3v3_b}
C {d2s_mpdda_pd.sym} 1420 -90 0 0 {name=Xd}
N 1360 -260 1360 -290 {lab=DVDD}
C {devices/lab_pin.sym} 1360 -290 0 1 {name=l57 sig_type=std_logic lab=DVDD}
N 1360 80 1360 110 {lab=DVSS}
C {devices/lab_pin.sym} 1360 110 0 1 {name=l59 sig_type=std_logic lab=DVSS}
N 1440 -260 1440 -290 {lab=DVDD}
C {devices/lab_pin.sym} 1440 -290 0 1 {name=l61 sig_type=std_logic lab=DVDD}
N 1440 80 1440 110 {lab=DVSS}
C {devices/lab_pin.sym} 1440 110 0 1 {name=l63 sig_type=std_logic lab=DVSS}
N 1300 -210 1270 -210 {lab=vinp}
C {devices/lab_pin.sym} 1270 -210 0 0 {name=l65 sig_type=std_logic lab=vinp}
N 1300 -190 1270 -190 {lab=vinn}
C {devices/lab_pin.sym} 1270 -190 0 0 {name=l67 sig_type=std_logic lab=vinn}
N 1300 -170 1270 -170 {lab=vref}
C {devices/lab_pin.sym} 1270 -170 0 0 {name=l69 sig_type=std_logic lab=vref}
N 1300 -150 1270 -150 {lab=ana}
C {devices/lab_pin.sym} 1270 -150 0 0 {name=l71 sig_type=std_logic lab=ana}
N 1540 -210 1570 -210 {lab=a}
C {devices/lab_pin.sym} 1570 -210 0 1 {name=l73 sig_type=std_logic lab=a}
N 1540 -190 1570 -190 {lab=b}
C {devices/lab_pin.sym} 1570 -190 0 1 {name=l75 sig_type=std_logic lab=b}
N 1540 -170 1570 -170 {lab=dabp}
C {devices/lab_pin.sym} 1570 -170 0 1 {name=l77 sig_type=std_logic lab=dabp}
N 1540 -150 1570 -150 {lab=dabn}
C {devices/lab_pin.sym} 1570 -150 0 1 {name=l79 sig_type=std_logic lab=dabn}
N 1300 -130 1270 -130 {lab=vbp}
C {devices/lab_pin.sym} 1270 -130 0 0 {name=l81 sig_type=std_logic lab=vbp}
N 1300 -110 1270 -110 {lab=vbn}
C {devices/lab_pin.sym} 1270 -110 0 0 {name=l83 sig_type=std_logic lab=vbn}
N 1300 -90 1270 -90 {lab=vbpc}
C {devices/lab_pin.sym} 1270 -90 0 0 {name=l85 sig_type=std_logic lab=vbpc}
N 1300 -70 1270 -70 {lab=vbnc}
C {devices/lab_pin.sym} 1270 -70 0 0 {name=l87 sig_type=std_logic lab=vbnc}
N 1300 -50 1270 -50 {lab=vabp}
C {devices/lab_pin.sym} 1270 -50 0 0 {name=l89 sig_type=std_logic lab=vabp}
N 1300 -30 1270 -30 {lab=vabn}
C {devices/lab_pin.sym} 1270 -30 0 0 {name=l91 sig_type=std_logic lab=vabn}
N 1300 -10 1270 -10 {lab=vcn2}
C {devices/lab_pin.sym} 1270 -10 0 0 {name=l93 sig_type=std_logic lab=vcn2}
N 1300 10 1270 10 {lab=en_hv}
C {devices/lab_pin.sym} 1270 10 0 0 {name=l95 sig_type=std_logic lab=en_hv}
N 1300 30 1270 30 {lab=en_3v3_b}
C {devices/lab_pin.sym} 1270 30 0 0 {name=l97 sig_type=std_logic lab=en_3v3_b}
C {d2s_out_p.sym} 1980 -90 0 0 {name=Xfp}
N 1940 -150 1940 -180 {lab=DVDD}
C {devices/lab_pin.sym} 1940 -180 0 1 {name=l100 sig_type=std_logic lab=DVDD}
N 1880 -100 1850 -100 {lab=a}
C {devices/lab_pin.sym} 1850 -100 0 0 {name=l102 sig_type=std_logic lab=a}
N 2080 -100 2110 -100 {lab=pad}
C {devices/lab_pin.sym} 2110 -100 0 1 {name=l104 sig_type=std_logic lab=pad}
N 2080 -80 2110 -80 {lab=dabp}
C {devices/lab_pin.sym} 2110 -80 0 1 {name=l106 sig_type=std_logic lab=dabp}
C {d2s_out_n.sym} 2540 -90 0 0 {name=Xfn}
N 2500 -30 2500 0 {lab=DVSS}
C {devices/lab_pin.sym} 2500 0 0 1 {name=l109 sig_type=std_logic lab=DVSS}
N 2440 -100 2410 -100 {lab=b}
C {devices/lab_pin.sym} 2410 -100 0 0 {name=l111 sig_type=std_logic lab=b}
N 2640 -100 2670 -100 {lab=pad}
C {devices/lab_pin.sym} 2670 -100 0 1 {name=l113 sig_type=std_logic lab=pad}
N 2640 -80 2670 -80 {lab=dabn}
C {devices/lab_pin.sym} 2670 -80 0 1 {name=l115 sig_type=std_logic lab=dabn}
C {d2s_sp2k.sym} 300 300 0 0 {name=XSPA}
N 400 290 430 290 {lab=pa}
C {devices/lab_pin.sym} 430 290 0 1 {name=l118 sig_type=std_logic lab=pa}
N 260 240 260 210 {lab=DVDD}
C {devices/lab_pin.sym} 260 210 0 1 {name=l120 sig_type=std_logic lab=DVDD}
N 260 360 260 390 {lab=DVSS}
C {devices/lab_pin.sym} 260 390 0 1 {name=l122 sig_type=std_logic lab=DVSS}
N 400 310 430 310 {lab=pad}
C {devices/lab_pin.sym} 430 310 0 1 {name=l124 sig_type=std_logic lab=pad}
C {d2s_sp2k.sym} 860 300 0 0 {name=XSPB}
N 960 290 990 290 {lab=pb}
C {devices/lab_pin.sym} 990 290 0 1 {name=l127 sig_type=std_logic lab=pb}
N 820 240 820 210 {lab=DVDD}
C {devices/lab_pin.sym} 820 210 0 1 {name=l129 sig_type=std_logic lab=DVDD}
N 820 360 820 390 {lab=DVSS}
C {devices/lab_pin.sym} 820 390 0 1 {name=l131 sig_type=std_logic lab=DVSS}
N 960 310 990 310 {lab=pad}
C {devices/lab_pin.sym} 990 310 0 1 {name=l133 sig_type=std_logic lab=pad}
C {symbols/cap_nmos_06v0_b.sym} 1420 300 0 0 {name=CMA W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 1420 270 1460 270 {lab=a}
C {devices/lab_pin.sym} 1460 270 0 1 {name=l136 sig_type=std_logic lab=a}
N 1420 330 1460 330 {lab=pa}
C {devices/lab_pin.sym} 1460 330 0 1 {name=l138 sig_type=std_logic lab=pa}
C {symbols/cap_nmos_06v0_b.sym} 1980 300 0 0 {name=CMB W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 1980 270 2020 270 {lab=pb}
C {devices/lab_pin.sym} 2020 270 0 1 {name=l141 sig_type=std_logic lab=pb}
N 1980 330 2020 330 {lab=b}
C {devices/lab_pin.sym} 2020 330 0 1 {name=l143 sig_type=std_logic lab=b}
C {pad_cdm_block.sym} 2540 300 0 0 {name=Xcdm}
N 2640 290 2670 290 {lab=pad}
C {devices/lab_pin.sym} 2670 290 0 1 {name=l146 sig_type=std_logic lab=pad}
N 2640 310 2670 310 {lab=ana}
C {devices/lab_pin.sym} 2670 310 0 1 {name=l148 sig_type=std_logic lab=ana}
N 2500 240 2500 210 {lab=DVDD}
C {devices/lab_pin.sym} 2500 210 0 1 {name=l150 sig_type=std_logic lab=DVDD}
N 2500 360 2500 390 {lab=DVSS}
C {devices/lab_pin.sym} 2500 390 0 1 {name=l152 sig_type=std_logic lab=DVSS}
T {gf180mcu_IOPadDiff2Single (gf180mcuD, 6 V devices): drawn from netlist/source/gf180mcu_IOPadDiff2Single.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
