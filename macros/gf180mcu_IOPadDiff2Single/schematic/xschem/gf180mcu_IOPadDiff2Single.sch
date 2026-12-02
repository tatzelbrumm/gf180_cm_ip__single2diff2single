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
C {std_inv_2.sym} 300 -210 0 0 {name=XI1}
N 260 -260 260 -290 {lab=VDD}
C {devices/lab_pin.sym} 260 -290 0 1 {name=l19 sig_type=std_logic lab=VDD}
N 260 -160 260 -130 {lab=DVSS}
C {devices/lab_pin.sym} 260 -130 0 1 {name=l21 sig_type=std_logic lab=DVSS}
N 200 -210 170 -210 {lab=en_3v3}
C {devices/lab_pin.sym} 170 -210 0 0 {name=l23 sig_type=std_logic lab=en_3v3}
N 400 -210 430 -210 {lab=ls_inn}
C {devices/lab_pin.sym} 430 -210 0 1 {name=l25 sig_type=std_logic lab=ls_inn}
C {std_inv_2.sym} 860 -210 0 0 {name=XI2}
N 820 -260 820 -290 {lab=VDD}
C {devices/lab_pin.sym} 820 -290 0 1 {name=l28 sig_type=std_logic lab=VDD}
N 820 -160 820 -130 {lab=DVSS}
C {devices/lab_pin.sym} 820 -130 0 1 {name=l30 sig_type=std_logic lab=DVSS}
N 760 -210 730 -210 {lab=ls_inn}
C {devices/lab_pin.sym} 730 -210 0 0 {name=l32 sig_type=std_logic lab=ls_inn}
N 960 -210 990 -210 {lab=ls_inp}
C {devices/lab_pin.sym} 990 -210 0 1 {name=l34 sig_type=std_logic lab=ls_inp}
C {symbols/nfet_06v0.sym} 1420 -210 0 0 {name=M8 L=0.7u W=8u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1440 -240 1480 -240 {lab=ls_net1}
C {devices/lab_pin.sym} 1480 -240 0 1 {name=l37 sig_type=std_logic lab=ls_net1}
N 1400 -210 1360 -210 {lab=ls_inp}
C {devices/lab_pin.sym} 1360 -210 0 0 {name=l39 sig_type=std_logic lab=ls_inp}
N 1440 -180 1480 -180 {lab=DVSS}
C {devices/lab_pin.sym} 1480 -180 0 1 {name=l41 sig_type=std_logic lab=DVSS}
N 1440 -210 1480 -210 {lab=DVSS}
C {devices/lab_pin.sym} 1480 -210 0 1 {name=l43 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0.sym} 1980 -210 0 0 {name=M1 L=0.7u W=8u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2000 -240 2040 -240 {lab=ls_s1n}
C {devices/lab_pin.sym} 2040 -240 0 1 {name=l46 sig_type=std_logic lab=ls_s1n}
N 1960 -210 1920 -210 {lab=ls_inn}
C {devices/lab_pin.sym} 1920 -210 0 0 {name=l48 sig_type=std_logic lab=ls_inn}
N 2000 -180 2040 -180 {lab=DVSS}
C {devices/lab_pin.sym} 2040 -180 0 1 {name=l50 sig_type=std_logic lab=DVSS}
N 2000 -210 2040 -210 {lab=DVSS}
C {devices/lab_pin.sym} 2040 -210 0 1 {name=l52 sig_type=std_logic lab=DVSS}
C {symbols/pfet_06v0.sym} 2540 -210 0 0 {name=M10 L=0.55u W=2u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2560 -180 2600 -180 {lab=ls_net1}
C {devices/lab_pin.sym} 2600 -180 0 1 {name=l55 sig_type=std_logic lab=ls_net1}
N 2520 -210 2480 -210 {lab=ls_s1n}
C {devices/lab_pin.sym} 2480 -210 0 0 {name=l57 sig_type=std_logic lab=ls_s1n}
N 2560 -240 2600 -240 {lab=DVDD}
C {devices/lab_pin.sym} 2600 -240 0 1 {name=l59 sig_type=std_logic lab=DVDD}
N 2560 -210 2600 -210 {lab=DVDD}
C {devices/lab_pin.sym} 2600 -210 0 1 {name=l61 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0.sym} 300 20 0 0 {name=M9 L=0.55u W=2u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 50 360 50 {lab=ls_s1n}
C {devices/lab_pin.sym} 360 50 0 1 {name=l64 sig_type=std_logic lab=ls_s1n}
N 280 20 240 20 {lab=ls_net1}
C {devices/lab_pin.sym} 240 20 0 0 {name=l66 sig_type=std_logic lab=ls_net1}
N 320 -10 360 -10 {lab=DVDD}
C {devices/lab_pin.sym} 360 -10 0 1 {name=l68 sig_type=std_logic lab=DVDD}
N 320 20 360 20 {lab=DVDD}
C {devices/lab_pin.sym} 360 20 0 1 {name=l70 sig_type=std_logic lab=DVDD}
C {symbols/pfet_06v0.sym} 860 20 0 0 {name=M4 L=0.55u W=4u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 880 50 920 50 {lab=ls_s2n}
C {devices/lab_pin.sym} 920 50 0 1 {name=l73 sig_type=std_logic lab=ls_s2n}
N 840 20 800 20 {lab=ls_s1n}
C {devices/lab_pin.sym} 800 20 0 0 {name=l75 sig_type=std_logic lab=ls_s1n}
N 880 -10 920 -10 {lab=DVDD}
C {devices/lab_pin.sym} 920 -10 0 1 {name=l77 sig_type=std_logic lab=DVDD}
N 880 20 920 20 {lab=DVDD}
C {devices/lab_pin.sym} 920 20 0 1 {name=l79 sig_type=std_logic lab=DVDD}
C {symbols/nfet_06v0.sym} 1420 20 0 0 {name=M3 L=0.7u W=2u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1440 -10 1480 -10 {lab=ls_s2n}
C {devices/lab_pin.sym} 1480 -10 0 1 {name=l82 sig_type=std_logic lab=ls_s2n}
N 1400 20 1360 20 {lab=ls_s1n}
C {devices/lab_pin.sym} 1360 20 0 0 {name=l84 sig_type=std_logic lab=ls_s1n}
N 1440 50 1480 50 {lab=DVSS}
C {devices/lab_pin.sym} 1480 50 0 1 {name=l86 sig_type=std_logic lab=DVSS}
N 1440 20 1480 20 {lab=DVSS}
C {devices/lab_pin.sym} 1480 20 0 1 {name=l88 sig_type=std_logic lab=DVSS}
C {symbols/pfet_06v0.sym} 1980 20 0 0 {name=M2 L=0.55u W=8u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2000 50 2040 50 {lab=en_hv}
C {devices/lab_pin.sym} 2040 50 0 1 {name=l91 sig_type=std_logic lab=en_hv}
N 1960 20 1920 20 {lab=ls_s2n}
C {devices/lab_pin.sym} 1920 20 0 0 {name=l93 sig_type=std_logic lab=ls_s2n}
N 2000 -10 2040 -10 {lab=DVDD}
C {devices/lab_pin.sym} 2040 -10 0 1 {name=l95 sig_type=std_logic lab=DVDD}
N 2000 20 2040 20 {lab=DVDD}
C {devices/lab_pin.sym} 2040 20 0 1 {name=l97 sig_type=std_logic lab=DVDD}
C {symbols/nfet_06v0.sym} 2540 20 0 0 {name=M5 L=0.7u W=4u nf=4 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2560 -10 2600 -10 {lab=en_hv}
C {devices/lab_pin.sym} 2600 -10 0 1 {name=l100 sig_type=std_logic lab=en_hv}
N 2520 20 2480 20 {lab=ls_s2n}
C {devices/lab_pin.sym} 2480 20 0 0 {name=l102 sig_type=std_logic lab=ls_s2n}
N 2560 50 2600 50 {lab=DVSS}
C {devices/lab_pin.sym} 2600 50 0 1 {name=l104 sig_type=std_logic lab=DVSS}
N 2560 20 2600 20 {lab=DVSS}
C {devices/lab_pin.sym} 2600 20 0 1 {name=l106 sig_type=std_logic lab=DVSS}
C {symbols/pfet_06v0.sym} 300 310 0 0 {name=IEP L=0.7u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 340 360 340 {lab=en_b}
C {devices/lab_pin.sym} 360 340 0 1 {name=l109 sig_type=std_logic lab=en_b}
N 280 310 240 310 {lab=en_hv}
C {devices/lab_pin.sym} 240 310 0 0 {name=l111 sig_type=std_logic lab=en_hv}
N 320 280 360 280 {lab=DVDD}
C {devices/lab_pin.sym} 360 280 0 1 {name=l113 sig_type=std_logic lab=DVDD}
N 320 310 360 310 {lab=DVDD}
C {devices/lab_pin.sym} 360 310 0 1 {name=l115 sig_type=std_logic lab=DVDD}
C {symbols/nfet_06v0.sym} 860 310 0 0 {name=IEN L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 880 280 920 280 {lab=en_b}
C {devices/lab_pin.sym} 920 280 0 1 {name=l118 sig_type=std_logic lab=en_b}
N 840 310 800 310 {lab=en_hv}
C {devices/lab_pin.sym} 800 310 0 0 {name=l120 sig_type=std_logic lab=en_hv}
N 880 340 920 340 {lab=DVSS}
C {devices/lab_pin.sym} 920 340 0 1 {name=l122 sig_type=std_logic lab=DVSS}
N 880 310 920 310 {lab=DVSS}
C {devices/lab_pin.sym} 920 310 0 1 {name=l124 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0.sym} 1420 310 0 0 {name=PDE1 L=50u W=0.5u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1440 280 1480 280 {lab=en_3v3}
C {devices/lab_pin.sym} 1480 280 0 1 {name=l127 sig_type=std_logic lab=en_3v3}
N 1400 310 1360 310 {lab=en_3v3}
C {devices/lab_pin.sym} 1360 310 0 0 {name=l129 sig_type=std_logic lab=en_3v3}
N 1440 340 1480 340 {lab=pde}
C {devices/lab_pin.sym} 1480 340 0 1 {name=l131 sig_type=std_logic lab=pde}
N 1440 310 1480 310 {lab=DVSS}
C {devices/lab_pin.sym} 1480 310 0 1 {name=l133 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0.sym} 1980 310 0 0 {name=PDE2 L=50u W=0.5u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2000 280 2040 280 {lab=pde}
C {devices/lab_pin.sym} 2040 280 0 1 {name=l136 sig_type=std_logic lab=pde}
N 1960 310 1920 310 {lab=en_3v3}
C {devices/lab_pin.sym} 1920 310 0 0 {name=l138 sig_type=std_logic lab=en_3v3}
N 2000 340 2040 340 {lab=DVSS}
C {devices/lab_pin.sym} 2040 340 0 1 {name=l140 sig_type=std_logic lab=DVSS}
N 2000 310 2040 310 {lab=DVSS}
C {devices/lab_pin.sym} 2040 310 0 1 {name=l142 sig_type=std_logic lab=DVSS}
C {bias_tree_pd.sym} 2540 310 0 0 {name=Xt}
N 2500 200 2500 170 {lab=DVDD}
C {devices/lab_pin.sym} 2500 170 0 1 {name=l145 sig_type=std_logic lab=DVDD}
N 2500 420 2500 450 {lab=DVSS}
C {devices/lab_pin.sym} 2500 450 0 1 {name=l147 sig_type=std_logic lab=DVSS}
N 2440 250 2410 250 {lab=iref}
C {devices/lab_pin.sym} 2410 250 0 0 {name=l149 sig_type=std_logic lab=iref}
N 2640 250 2670 250 {lab=vbp}
C {devices/lab_pin.sym} 2670 250 0 1 {name=l151 sig_type=std_logic lab=vbp}
N 2640 270 2670 270 {lab=vbn}
C {devices/lab_pin.sym} 2670 270 0 1 {name=l153 sig_type=std_logic lab=vbn}
N 2640 290 2670 290 {lab=vbpc}
C {devices/lab_pin.sym} 2670 290 0 1 {name=l155 sig_type=std_logic lab=vbpc}
N 2640 310 2670 310 {lab=vbnc}
C {devices/lab_pin.sym} 2670 310 0 1 {name=l157 sig_type=std_logic lab=vbnc}
N 2640 330 2670 330 {lab=vabp}
C {devices/lab_pin.sym} 2670 330 0 1 {name=l159 sig_type=std_logic lab=vabp}
N 2640 350 2670 350 {lab=vabn}
C {devices/lab_pin.sym} 2670 350 0 1 {name=l161 sig_type=std_logic lab=vabn}
N 2640 370 2670 370 {lab=vcn2}
C {devices/lab_pin.sym} 2670 370 0 1 {name=l163 sig_type=std_logic lab=vcn2}
N 2440 270 2410 270 {lab=en_hv}
C {devices/lab_pin.sym} 2410 270 0 0 {name=l165 sig_type=std_logic lab=en_hv}
N 2440 290 2410 290 {lab=en_b}
C {devices/lab_pin.sym} 2410 290 0 0 {name=l167 sig_type=std_logic lab=en_b}
C {en_delay.sym} 300 770 0 0 {name=XED}
N 200 760 170 760 {lab=en_b}
C {devices/lab_pin.sym} 170 760 0 0 {name=l170 sig_type=std_logic lab=en_b}
N 200 780 170 780 {lab=vbp}
C {devices/lab_pin.sym} 170 780 0 0 {name=l172 sig_type=std_logic lab=vbp}
N 400 760 430 760 {lab=en_hvd}
C {devices/lab_pin.sym} 430 760 0 1 {name=l174 sig_type=std_logic lab=en_hvd}
N 400 780 430 780 {lab=en_bd}
C {devices/lab_pin.sym} 430 780 0 1 {name=l176 sig_type=std_logic lab=en_bd}
N 260 710 260 680 {lab=DVDD}
C {devices/lab_pin.sym} 260 680 0 1 {name=l178 sig_type=std_logic lab=DVDD}
N 260 830 260 860 {lab=DVSS}
C {devices/lab_pin.sym} 260 860 0 1 {name=l180 sig_type=std_logic lab=DVSS}
C {d2s_mpdda_pd.sym} 860 770 0 0 {name=Xd}
N 800 580 800 550 {lab=DVDD}
C {devices/lab_pin.sym} 800 550 0 1 {name=l183 sig_type=std_logic lab=DVDD}
N 800 960 800 990 {lab=DVSS}
C {devices/lab_pin.sym} 800 990 0 1 {name=l185 sig_type=std_logic lab=DVSS}
N 880 580 880 550 {lab=DVDD}
C {devices/lab_pin.sym} 880 550 0 1 {name=l187 sig_type=std_logic lab=DVDD}
N 880 960 880 990 {lab=DVSS}
C {devices/lab_pin.sym} 880 990 0 1 {name=l189 sig_type=std_logic lab=DVSS}
N 740 630 710 630 {lab=vinp}
C {devices/lab_pin.sym} 710 630 0 0 {name=l191 sig_type=std_logic lab=vinp}
N 740 650 710 650 {lab=vinn}
C {devices/lab_pin.sym} 710 650 0 0 {name=l193 sig_type=std_logic lab=vinn}
N 740 670 710 670 {lab=vref}
C {devices/lab_pin.sym} 710 670 0 0 {name=l195 sig_type=std_logic lab=vref}
N 740 690 710 690 {lab=ana}
C {devices/lab_pin.sym} 710 690 0 0 {name=l197 sig_type=std_logic lab=ana}
N 980 630 1010 630 {lab=a}
C {devices/lab_pin.sym} 1010 630 0 1 {name=l199 sig_type=std_logic lab=a}
N 980 650 1010 650 {lab=b}
C {devices/lab_pin.sym} 1010 650 0 1 {name=l201 sig_type=std_logic lab=b}
N 980 670 1010 670 {lab=dabp}
C {devices/lab_pin.sym} 1010 670 0 1 {name=l203 sig_type=std_logic lab=dabp}
N 980 690 1010 690 {lab=dabn}
C {devices/lab_pin.sym} 1010 690 0 1 {name=l205 sig_type=std_logic lab=dabn}
N 740 710 710 710 {lab=vbp}
C {devices/lab_pin.sym} 710 710 0 0 {name=l207 sig_type=std_logic lab=vbp}
N 740 730 710 730 {lab=vbn}
C {devices/lab_pin.sym} 710 730 0 0 {name=l209 sig_type=std_logic lab=vbn}
N 740 750 710 750 {lab=vbpc}
C {devices/lab_pin.sym} 710 750 0 0 {name=l211 sig_type=std_logic lab=vbpc}
N 740 770 710 770 {lab=vbnc}
C {devices/lab_pin.sym} 710 770 0 0 {name=l213 sig_type=std_logic lab=vbnc}
N 740 790 710 790 {lab=vabp}
C {devices/lab_pin.sym} 710 790 0 0 {name=l215 sig_type=std_logic lab=vabp}
N 740 810 710 810 {lab=vabn}
C {devices/lab_pin.sym} 710 810 0 0 {name=l217 sig_type=std_logic lab=vabn}
N 740 830 710 830 {lab=vcn2}
C {devices/lab_pin.sym} 710 830 0 0 {name=l219 sig_type=std_logic lab=vcn2}
N 740 850 710 850 {lab=en_hv}
C {devices/lab_pin.sym} 710 850 0 0 {name=l221 sig_type=std_logic lab=en_hv}
N 740 870 710 870 {lab=en_b}
C {devices/lab_pin.sym} 710 870 0 0 {name=l223 sig_type=std_logic lab=en_b}
N 740 890 710 890 {lab=en_hvd}
C {devices/lab_pin.sym} 710 890 0 0 {name=l225 sig_type=std_logic lab=en_hvd}
N 740 910 710 910 {lab=en_bd}
C {devices/lab_pin.sym} 710 910 0 0 {name=l227 sig_type=std_logic lab=en_bd}
C {gf180_cm_io__asig_out.sym} 1420 770 0 0 {name=Xpad}
N 1540 650 1570 650 {lab=pad}
C {devices/lab_pin.sym} 1570 650 0 1 {name=l230 sig_type=std_logic lab=pad}
N 1540 670 1570 670 {lab=ana}
C {devices/lab_pin.sym} 1570 670 0 1 {name=l232 sig_type=std_logic lab=ana}
N 1300 650 1270 650 {lab=b}
C {devices/lab_pin.sym} 1270 650 0 0 {name=l234 sig_type=std_logic lab=b}
N 1300 670 1270 670 {lab=b}
C {devices/lab_pin.sym} 1270 670 0 0 {name=l236 sig_type=std_logic lab=b}
N 1540 690 1570 690 {lab=dabn}
C {devices/lab_pin.sym} 1570 690 0 1 {name=l238 sig_type=std_logic lab=dabn}
N 1300 690 1270 690 {lab=b}
C {devices/lab_pin.sym} 1270 690 0 0 {name=l240 sig_type=std_logic lab=b}
N 1300 710 1270 710 {lab=b}
C {devices/lab_pin.sym} 1270 710 0 0 {name=l242 sig_type=std_logic lab=b}
N 1300 730 1270 730 {lab=b}
C {devices/lab_pin.sym} 1270 730 0 0 {name=l244 sig_type=std_logic lab=b}
N 1300 750 1270 750 {lab=b}
C {devices/lab_pin.sym} 1270 750 0 0 {name=l246 sig_type=std_logic lab=b}
N 1300 770 1270 770 {lab=a}
C {devices/lab_pin.sym} 1270 770 0 0 {name=l248 sig_type=std_logic lab=a}
N 1300 790 1270 790 {lab=a}
C {devices/lab_pin.sym} 1270 790 0 0 {name=l250 sig_type=std_logic lab=a}
N 1300 810 1270 810 {lab=a}
C {devices/lab_pin.sym} 1270 810 0 0 {name=l252 sig_type=std_logic lab=a}
N 1540 710 1570 710 {lab=dabp}
C {devices/lab_pin.sym} 1570 710 0 1 {name=l254 sig_type=std_logic lab=dabp}
N 1300 830 1270 830 {lab=a}
C {devices/lab_pin.sym} 1270 830 0 0 {name=l256 sig_type=std_logic lab=a}
N 1300 850 1270 850 {lab=a}
C {devices/lab_pin.sym} 1270 850 0 0 {name=l258 sig_type=std_logic lab=a}
N 1300 870 1270 870 {lab=a}
C {devices/lab_pin.sym} 1270 870 0 0 {name=l260 sig_type=std_logic lab=a}
N 1300 890 1270 890 {lab=a}
C {devices/lab_pin.sym} 1270 890 0 0 {name=l262 sig_type=std_logic lab=a}
N 1360 600 1360 570 {lab=DVDD}
C {devices/lab_pin.sym} 1360 570 0 1 {name=l264 sig_type=std_logic lab=DVDD}
N 1360 940 1360 970 {lab=DVSS}
C {devices/lab_pin.sym} 1360 970 0 1 {name=l266 sig_type=std_logic lab=DVSS}
N 1440 600 1440 570 {lab=VDD}
C {devices/lab_pin.sym} 1440 570 0 1 {name=l268 sig_type=std_logic lab=VDD}
N 1440 940 1440 970 {lab=VSS}
C {devices/lab_pin.sym} 1440 970 0 1 {name=l270 sig_type=std_logic lab=VSS}
C {d2s_sp2k.sym} 1980 770 0 0 {name=XSPA}
N 2080 760 2110 760 {lab=pa}
C {devices/lab_pin.sym} 2110 760 0 1 {name=l273 sig_type=std_logic lab=pa}
N 1940 710 1940 680 {lab=DVDD}
C {devices/lab_pin.sym} 1940 680 0 1 {name=l275 sig_type=std_logic lab=DVDD}
N 1940 830 1940 860 {lab=DVSS}
C {devices/lab_pin.sym} 1940 860 0 1 {name=l277 sig_type=std_logic lab=DVSS}
N 2080 780 2110 780 {lab=pad}
C {devices/lab_pin.sym} 2110 780 0 1 {name=l279 sig_type=std_logic lab=pad}
C {d2s_sp2k.sym} 2540 770 0 0 {name=XSPB}
N 2640 760 2670 760 {lab=pb}
C {devices/lab_pin.sym} 2670 760 0 1 {name=l282 sig_type=std_logic lab=pb}
N 2500 710 2500 680 {lab=DVDD}
C {devices/lab_pin.sym} 2500 680 0 1 {name=l284 sig_type=std_logic lab=DVDD}
N 2500 830 2500 860 {lab=DVSS}
C {devices/lab_pin.sym} 2500 860 0 1 {name=l286 sig_type=std_logic lab=DVSS}
N 2640 780 2670 780 {lab=pad}
C {devices/lab_pin.sym} 2670 780 0 1 {name=l288 sig_type=std_logic lab=pad}
C {symbols/cap_nmos_06v0_b.sym} 300 1140 0 0 {name=CMA W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 300 1110 340 1110 {lab=a}
C {devices/lab_pin.sym} 340 1110 0 1 {name=l291 sig_type=std_logic lab=a}
N 300 1170 340 1170 {lab=pa}
C {devices/lab_pin.sym} 340 1170 0 1 {name=l293 sig_type=std_logic lab=pa}
C {symbols/cap_nmos_06v0_b.sym} 860 1140 0 0 {name=CMB W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 860 1110 900 1110 {lab=pb}
C {devices/lab_pin.sym} 900 1110 0 1 {name=l296 sig_type=std_logic lab=pb}
N 860 1170 900 1170 {lab=b}
C {devices/lab_pin.sym} 900 1170 0 1 {name=l298 sig_type=std_logic lab=b}
T {gf180mcu_IOPadDiff2Single (gf180mcuD, 6 V devices): drawn from netlist/source/gf180mcu_IOPadDiff2Single.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
