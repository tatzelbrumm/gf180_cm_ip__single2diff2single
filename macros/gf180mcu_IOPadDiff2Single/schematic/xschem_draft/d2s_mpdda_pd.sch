v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 -300 0 0 {name=p0 lab=vdd}
C {devices/iopin.sym} 0 -270 0 0 {name=p1 lab=vss}
C {devices/iopin.sym} 0 -240 0 0 {name=p2 lab=vddo}
C {devices/iopin.sym} 0 -210 0 0 {name=p3 lab=vsso}
C {devices/ipin.sym} 0 -180 0 0 {name=p4 lab=vinp}
C {devices/ipin.sym} 0 -150 0 0 {name=p5 lab=vinn}
C {devices/ipin.sym} 0 -120 0 0 {name=p6 lab=vref}
C {devices/ipin.sym} 0 -90 0 0 {name=p7 lab=vfb}
C {devices/opin.sym} 0 -60 0 0 {name=p8 lab=a}
C {devices/opin.sym} 0 -30 0 0 {name=p9 lab=b}
C {devices/iopin.sym} 0 0 0 0 {name=p10 lab=dabp}
C {devices/iopin.sym} 0 30 0 0 {name=p11 lab=dabn}
C {devices/ipin.sym} 0 60 0 0 {name=p12 lab=vbp}
C {devices/ipin.sym} 0 90 0 0 {name=p13 lab=vbn}
C {devices/ipin.sym} 0 120 0 0 {name=p14 lab=vbpc}
C {devices/ipin.sym} 0 150 0 0 {name=p15 lab=vbnc}
C {devices/ipin.sym} 0 180 0 0 {name=p16 lab=vabp}
C {devices/ipin.sym} 0 210 0 0 {name=p17 lab=vabn}
C {devices/ipin.sym} 0 240 0 0 {name=p18 lab=vcn2}
C {devices/ipin.sym} 0 270 0 0 {name=p19 lab=en_hv}
C {devices/ipin.sym} 0 300 0 0 {name=p20 lab=en_b}
C {devices/ipin.sym} 0 330 0 0 {name=p21 lab=en_hvd}
C {devices/ipin.sym} 0 360 0 0 {name=p22 lab=en_bd}
C {d2s_unit_r2.sym} 300 -190 0 0 {name=XA}
N 400 -210 430 -210 {lab=x}
C {devices/lab_pin.sym} 430 -210 0 1 {name=l31 sig_type=std_logic lab=x}
N 400 -190 430 -190 {lab=y}
C {devices/lab_pin.sym} 430 -190 0 1 {name=l33 sig_type=std_logic lab=y}
N 200 -210 170 -210 {lab=vinp}
C {devices/lab_pin.sym} 170 -210 0 0 {name=l35 sig_type=std_logic lab=vinp}
N 200 -190 170 -190 {lab=vref}
C {devices/lab_pin.sym} 170 -190 0 0 {name=l37 sig_type=std_logic lab=vref}
N 260 -260 260 -290 {lab=vdd}
C {devices/lab_pin.sym} 260 -290 0 1 {name=l39 sig_type=std_logic lab=vdd}
N 260 -120 260 -90 {lab=vss}
C {devices/lab_pin.sym} 260 -90 0 1 {name=l41 sig_type=std_logic lab=vss}
N 200 -170 170 -170 {lab=vbp}
C {devices/lab_pin.sym} 170 -170 0 0 {name=l43 sig_type=std_logic lab=vbp}
C {d2s_unit_r2.sym} 860 -190 0 0 {name=XB}
N 960 -210 990 -210 {lab=x}
C {devices/lab_pin.sym} 990 -210 0 1 {name=l46 sig_type=std_logic lab=x}
N 960 -190 990 -190 {lab=y}
C {devices/lab_pin.sym} 990 -190 0 1 {name=l48 sig_type=std_logic lab=y}
N 760 -210 730 -210 {lab=vref}
C {devices/lab_pin.sym} 730 -210 0 0 {name=l50 sig_type=std_logic lab=vref}
N 760 -190 730 -190 {lab=vinn}
C {devices/lab_pin.sym} 730 -190 0 0 {name=l52 sig_type=std_logic lab=vinn}
N 820 -260 820 -290 {lab=vdd}
C {devices/lab_pin.sym} 820 -290 0 1 {name=l54 sig_type=std_logic lab=vdd}
N 820 -120 820 -90 {lab=vss}
C {devices/lab_pin.sym} 820 -90 0 1 {name=l56 sig_type=std_logic lab=vss}
N 760 -170 730 -170 {lab=vbp}
C {devices/lab_pin.sym} 730 -170 0 0 {name=l58 sig_type=std_logic lab=vbp}
C {d2s_unit_r2.sym} 1420 -190 0 0 {name=XC1}
N 1520 -210 1550 -210 {lab=x}
C {devices/lab_pin.sym} 1550 -210 0 1 {name=l61 sig_type=std_logic lab=x}
N 1520 -190 1550 -190 {lab=y}
C {devices/lab_pin.sym} 1550 -190 0 1 {name=l63 sig_type=std_logic lab=y}
N 1320 -210 1290 -210 {lab=vref}
C {devices/lab_pin.sym} 1290 -210 0 0 {name=l65 sig_type=std_logic lab=vref}
N 1320 -190 1290 -190 {lab=vfb}
C {devices/lab_pin.sym} 1290 -190 0 0 {name=l67 sig_type=std_logic lab=vfb}
N 1380 -260 1380 -290 {lab=vdd}
C {devices/lab_pin.sym} 1380 -290 0 1 {name=l69 sig_type=std_logic lab=vdd}
N 1380 -120 1380 -90 {lab=vss}
C {devices/lab_pin.sym} 1380 -90 0 1 {name=l71 sig_type=std_logic lab=vss}
N 1320 -170 1290 -170 {lab=vbp}
C {devices/lab_pin.sym} 1290 -170 0 0 {name=l73 sig_type=std_logic lab=vbp}
C {d2s_unit_r2.sym} 1980 -190 0 0 {name=XC2}
N 2080 -210 2110 -210 {lab=x}
C {devices/lab_pin.sym} 2110 -210 0 1 {name=l76 sig_type=std_logic lab=x}
N 2080 -190 2110 -190 {lab=y}
C {devices/lab_pin.sym} 2110 -190 0 1 {name=l78 sig_type=std_logic lab=y}
N 1880 -210 1850 -210 {lab=vref}
C {devices/lab_pin.sym} 1850 -210 0 0 {name=l80 sig_type=std_logic lab=vref}
N 1880 -190 1850 -190 {lab=vfb}
C {devices/lab_pin.sym} 1850 -190 0 0 {name=l82 sig_type=std_logic lab=vfb}
N 1940 -260 1940 -290 {lab=vdd}
C {devices/lab_pin.sym} 1940 -290 0 1 {name=l84 sig_type=std_logic lab=vdd}
N 1940 -120 1940 -90 {lab=vss}
C {devices/lab_pin.sym} 1940 -90 0 1 {name=l86 sig_type=std_logic lab=vss}
N 1880 -170 1850 -170 {lab=vbp}
C {devices/lab_pin.sym} 1850 -170 0 0 {name=l88 sig_type=std_logic lab=vbp}
C {symbols/nfet_06v0.sym} 2540 -190 0 0 {name=SX L=6u W=36u nf=8 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2560 -220 2600 -220 {lab=x}
C {devices/lab_pin.sym} 2600 -220 0 1 {name=l91 sig_type=std_logic lab=x}
N 2520 -190 2480 -190 {lab=vbn}
C {devices/lab_pin.sym} 2480 -190 0 0 {name=l93 sig_type=std_logic lab=vbn}
N 2560 -160 2600 -160 {lab=vss}
C {devices/lab_pin.sym} 2600 -160 0 1 {name=l95 sig_type=std_logic lab=vss}
N 2560 -190 2600 -190 {lab=vss}
C {devices/lab_pin.sym} 2600 -190 0 1 {name=l97 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 300 60 0 0 {name=SY L=6u W=36u nf=8 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 30 360 30 {lab=y}
C {devices/lab_pin.sym} 360 30 0 1 {name=l100 sig_type=std_logic lab=y}
N 280 60 240 60 {lab=vbn}
C {devices/lab_pin.sym} 240 60 0 0 {name=l102 sig_type=std_logic lab=vbn}
N 320 90 360 90 {lab=vss}
C {devices/lab_pin.sym} 360 90 0 1 {name=l104 sig_type=std_logic lab=vss}
N 320 60 360 60 {lab=vss}
C {devices/lab_pin.sym} 360 60 0 1 {name=l106 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 860 60 0 0 {name=CX L=3u W=30u nf=4 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 880 30 920 30 {lab=l1}
C {devices/lab_pin.sym} 920 30 0 1 {name=l109 sig_type=std_logic lab=l1}
N 840 60 800 60 {lab=vbnc}
C {devices/lab_pin.sym} 800 60 0 0 {name=l111 sig_type=std_logic lab=vbnc}
N 880 90 920 90 {lab=x}
C {devices/lab_pin.sym} 920 90 0 1 {name=l113 sig_type=std_logic lab=x}
N 880 60 920 60 {lab=vss}
C {devices/lab_pin.sym} 920 60 0 1 {name=l115 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 1420 60 0 0 {name=CY L=3u W=30u nf=4 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1440 30 1480 30 {lab=b}
C {devices/lab_pin.sym} 1480 30 0 1 {name=l118 sig_type=std_logic lab=b}
N 1400 60 1360 60 {lab=vbnc}
C {devices/lab_pin.sym} 1360 60 0 0 {name=l120 sig_type=std_logic lab=vbnc}
N 1440 90 1480 90 {lab=y}
C {devices/lab_pin.sym} 1480 90 0 1 {name=l122 sig_type=std_logic lab=y}
N 1440 60 1480 60 {lab=vss}
C {devices/lab_pin.sym} 1480 60 0 1 {name=l124 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1980 60 0 0 {name=PL L=4u W=24u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2000 90 2040 90 {lab=pl}
C {devices/lab_pin.sym} 2040 90 0 1 {name=l127 sig_type=std_logic lab=pl}
N 1960 60 1920 60 {lab=l2}
C {devices/lab_pin.sym} 1920 60 0 0 {name=l129 sig_type=std_logic lab=l2}
N 2000 30 2040 30 {lab=vdd}
C {devices/lab_pin.sym} 2040 30 0 1 {name=l131 sig_type=std_logic lab=vdd}
N 2000 60 2040 60 {lab=vdd}
C {devices/lab_pin.sym} 2040 60 0 1 {name=l133 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 2540 60 0 0 {name=PR L=4u W=24u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2560 90 2600 90 {lab=pr}
C {devices/lab_pin.sym} 2600 90 0 1 {name=l136 sig_type=std_logic lab=pr}
N 2520 60 2480 60 {lab=l2}
C {devices/lab_pin.sym} 2480 60 0 0 {name=l138 sig_type=std_logic lab=l2}
N 2560 30 2600 30 {lab=vdd}
C {devices/lab_pin.sym} 2600 30 0 1 {name=l140 sig_type=std_logic lab=vdd}
N 2560 60 2600 60 {lab=vdd}
C {devices/lab_pin.sym} 2600 60 0 1 {name=l142 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 300 260 0 0 {name=PCL L=3u W=30u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 290 360 290 {lab=l2}
C {devices/lab_pin.sym} 360 290 0 1 {name=l145 sig_type=std_logic lab=l2}
N 280 260 240 260 {lab=vbpc}
C {devices/lab_pin.sym} 240 260 0 0 {name=l147 sig_type=std_logic lab=vbpc}
N 320 230 360 230 {lab=pl}
C {devices/lab_pin.sym} 360 230 0 1 {name=l149 sig_type=std_logic lab=pl}
N 320 260 360 260 {lab=vdd}
C {devices/lab_pin.sym} 360 260 0 1 {name=l151 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 860 260 0 0 {name=PCR L=3u W=30u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 880 290 920 290 {lab=a}
C {devices/lab_pin.sym} 920 290 0 1 {name=l154 sig_type=std_logic lab=a}
N 840 260 800 260 {lab=vbpc}
C {devices/lab_pin.sym} 800 260 0 0 {name=l156 sig_type=std_logic lab=vbpc}
N 880 230 920 230 {lab=pr}
C {devices/lab_pin.sym} 920 230 0 1 {name=l158 sig_type=std_logic lab=pr}
N 880 260 920 260 {lab=vdd}
C {devices/lab_pin.sym} 920 260 0 1 {name=l160 sig_type=std_logic lab=vdd}
C {symbols/pfet_06v0.sym} 1420 260 0 0 {name=FPL L=1u W=8u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1440 290 1480 290 {lab=l1}
C {devices/lab_pin.sym} 1480 290 0 1 {name=l163 sig_type=std_logic lab=l1}
N 1400 260 1360 260 {lab=vabp}
C {devices/lab_pin.sym} 1360 260 0 0 {name=l165 sig_type=std_logic lab=vabp}
N 1440 230 1480 230 {lab=l2}
C {devices/lab_pin.sym} 1480 230 0 1 {name=l167 sig_type=std_logic lab=l2}
N 1440 260 1480 260 {lab=l2}
C {devices/lab_pin.sym} 1480 260 0 1 {name=l169 sig_type=std_logic lab=l2}
C {symbols/nfet_06v0.sym} 1980 260 0 0 {name=NCL L=1u W=8u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2000 230 2040 230 {lab=l2}
C {devices/lab_pin.sym} 2040 230 0 1 {name=l172 sig_type=std_logic lab=l2}
N 1960 260 1920 260 {lab=vcn2}
C {devices/lab_pin.sym} 1920 260 0 0 {name=l174 sig_type=std_logic lab=vcn2}
N 2000 290 2040 290 {lab=ndl}
C {devices/lab_pin.sym} 2040 290 0 1 {name=l176 sig_type=std_logic lab=ndl}
N 2000 260 2040 260 {lab=vss}
C {devices/lab_pin.sym} 2040 260 0 1 {name=l178 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 2540 260 0 0 {name=FNL L=1u W=12u nf=3 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2560 230 2600 230 {lab=ndl}
C {devices/lab_pin.sym} 2600 230 0 1 {name=l181 sig_type=std_logic lab=ndl}
N 2520 260 2480 260 {lab=vabn}
C {devices/lab_pin.sym} 2480 260 0 0 {name=l183 sig_type=std_logic lab=vabn}
N 2560 290 2600 290 {lab=l1}
C {devices/lab_pin.sym} 2600 290 0 1 {name=l185 sig_type=std_logic lab=l1}
N 2560 260 2600 260 {lab=vss}
C {devices/lab_pin.sym} 2600 260 0 1 {name=l187 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 300 460 0 0 {name=ABP L=1u W=8u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 490 360 490 {lab=b}
C {devices/lab_pin.sym} 360 490 0 1 {name=l190 sig_type=std_logic lab=b}
N 280 460 240 460 {lab=vabp}
C {devices/lab_pin.sym} 240 460 0 0 {name=l192 sig_type=std_logic lab=vabp}
N 320 430 360 430 {lab=a}
C {devices/lab_pin.sym} 360 430 0 1 {name=l194 sig_type=std_logic lab=a}
N 320 460 360 460 {lab=a}
C {devices/lab_pin.sym} 360 460 0 1 {name=l196 sig_type=std_logic lab=a}
C {symbols/nfet_06v0.sym} 860 460 0 0 {name=NCA L=1u W=8u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 880 430 920 430 {lab=a}
C {devices/lab_pin.sym} 920 430 0 1 {name=l199 sig_type=std_logic lab=a}
N 840 460 800 460 {lab=vcn2}
C {devices/lab_pin.sym} 800 460 0 0 {name=l201 sig_type=std_logic lab=vcn2}
N 880 490 920 490 {lab=nda}
C {devices/lab_pin.sym} 920 490 0 1 {name=l203 sig_type=std_logic lab=nda}
N 880 460 920 460 {lab=vss}
C {devices/lab_pin.sym} 920 460 0 1 {name=l205 sig_type=std_logic lab=vss}
C {symbols/nfet_06v0.sym} 1420 460 0 0 {name=ABN L=1u W=4u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1440 430 1480 430 {lab=nda}
C {devices/lab_pin.sym} 1480 430 0 1 {name=l208 sig_type=std_logic lab=nda}
N 1400 460 1360 460 {lab=vabn}
C {devices/lab_pin.sym} 1360 460 0 0 {name=l210 sig_type=std_logic lab=vabn}
N 1440 490 1480 490 {lab=b}
C {devices/lab_pin.sym} 1480 490 0 1 {name=l212 sig_type=std_logic lab=b}
N 1440 460 1480 460 {lab=vss}
C {devices/lab_pin.sym} 1480 460 0 1 {name=l214 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 1980 460 0 0 {name=RP2 L=1u W=6.5u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2000 490 2040 490 {lab=vabp}
C {devices/lab_pin.sym} 2040 490 0 1 {name=l217 sig_type=std_logic lab=vabp}
N 1960 460 1920 460 {lab=vabp}
C {devices/lab_pin.sym} 1920 460 0 0 {name=l219 sig_type=std_logic lab=vabp}
N 2000 430 2040 430 {lab=dabp}
C {devices/lab_pin.sym} 2040 430 0 1 {name=l221 sig_type=std_logic lab=dabp}
N 2000 460 2040 460 {lab=dabp}
C {devices/lab_pin.sym} 2040 460 0 1 {name=l223 sig_type=std_logic lab=dabp}
C {symbols/nfet_06v0.sym} 2540 460 0 0 {name=RN2 L=1u W=3.25u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2560 430 2600 430 {lab=vabn}
C {devices/lab_pin.sym} 2600 430 0 1 {name=l226 sig_type=std_logic lab=vabn}
N 2520 460 2480 460 {lab=vabn}
C {devices/lab_pin.sym} 2480 460 0 0 {name=l228 sig_type=std_logic lab=vabn}
N 2560 490 2600 490 {lab=dabn}
C {devices/lab_pin.sym} 2600 490 0 1 {name=l230 sig_type=std_logic lab=dabn}
N 2560 460 2600 460 {lab=vss}
C {devices/lab_pin.sym} 2600 460 0 1 {name=l232 sig_type=std_logic lab=vss}
C {symbols/pfet_06v0.sym} 300 660 0 0 {name=SA L=0.7u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 320 690 360 690 {lab=a}
C {devices/lab_pin.sym} 360 690 0 1 {name=l235 sig_type=std_logic lab=a}
N 280 660 240 660 {lab=en_hvd}
C {devices/lab_pin.sym} 240 660 0 0 {name=l237 sig_type=std_logic lab=en_hvd}
N 320 630 360 630 {lab=vddo}
C {devices/lab_pin.sym} 360 630 0 1 {name=l239 sig_type=std_logic lab=vddo}
N 320 660 360 660 {lab=vddo}
C {devices/lab_pin.sym} 360 660 0 1 {name=l241 sig_type=std_logic lab=vddo}
C {symbols/nfet_06v0.sym} 860 660 0 0 {name=SB L=0.7u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 880 630 920 630 {lab=b}
C {devices/lab_pin.sym} 920 630 0 1 {name=l244 sig_type=std_logic lab=b}
N 840 660 800 660 {lab=en_bd}
C {devices/lab_pin.sym} 800 660 0 0 {name=l246 sig_type=std_logic lab=en_bd}
N 880 690 920 690 {lab=vsso}
C {devices/lab_pin.sym} 920 690 0 1 {name=l248 sig_type=std_logic lab=vsso}
N 880 660 920 660 {lab=vsso}
C {devices/lab_pin.sym} 920 660 0 1 {name=l250 sig_type=std_logic lab=vsso}
C {symbols/pfet_06v0.sym} 1420 660 0 0 {name=SABP L=0.7u W=1u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1440 690 1480 690 {lab=vabp}
C {devices/lab_pin.sym} 1480 690 0 1 {name=l253 sig_type=std_logic lab=vabp}
N 1400 660 1360 660 {lab=en_hvd}
C {devices/lab_pin.sym} 1360 660 0 0 {name=l255 sig_type=std_logic lab=en_hvd}
N 1440 630 1480 630 {lab=vdd}
C {devices/lab_pin.sym} 1480 630 0 1 {name=l257 sig_type=std_logic lab=vdd}
N 1440 660 1480 660 {lab=vdd}
C {devices/lab_pin.sym} 1480 660 0 1 {name=l259 sig_type=std_logic lab=vdd}
C {symbols/nfet_06v0.sym} 1980 660 0 0 {name=SABN L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2000 630 2040 630 {lab=vabn}
C {devices/lab_pin.sym} 2040 630 0 1 {name=l262 sig_type=std_logic lab=vabn}
N 1960 660 1920 660 {lab=en_bd}
C {devices/lab_pin.sym} 1920 660 0 0 {name=l264 sig_type=std_logic lab=en_bd}
N 2000 690 2040 690 {lab=vss}
C {devices/lab_pin.sym} 2040 690 0 1 {name=l266 sig_type=std_logic lab=vss}
N 2000 660 2040 660 {lab=vss}
C {devices/lab_pin.sym} 2040 660 0 1 {name=l268 sig_type=std_logic lab=vss}
T {d2s_mpdda_pd (gf180mcuD, 6 V devices): drawn from netlist/source/d2s_mpdda_pd.spice by scripts/gen_sheets.py, DRAFT style (labels on every terminal); connectivity checked by scripts/check_sheets.py} 0 -420 0 0 0.35 0.35 {}
