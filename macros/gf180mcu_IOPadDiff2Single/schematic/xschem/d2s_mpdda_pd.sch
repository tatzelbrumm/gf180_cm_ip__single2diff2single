v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {d2s_mpdda_pd: MP-DDA (4 x d2s_unit_r2), folded cascode, class-AB drive of the output gates a / b, power down} 0 -1715 0 0 0.45 0.45 {}
T {[1] units A: vinp - vref, B: vref - vinn, C1 = C2: vref - vfb -> with vfb on the pad: pad - vref = (vinp - vinn) / 2.} 0 -1670 0 0 0.25 0.25 {}
T {[2] fold: sinks SX / SY (vbn), cascodes CX / CY (vbnc). [3] mirror PL / PCL -> PR / PCR into a (cascode gates vbpc).} 0 -1645 0 0 0.25 0.25 {}
T {[4] class-AB control ABP (vabp) / ABN (vabn) between a and b, NCA (vcn2) on the drain of ABN; [5] FPL / NCL / FNL: its copy in the mirror input branch.} 0 -1620 0 0 0.25 0.25 {}
T {[8] RP2 / RN2: upper halves of the class-AB diode stacks (sources dabp / dabn on the replica legs RP1 / RN1 in the pad cell).} 0 -1595 0 0 0.25 0.25 {}
T {[E] clamps on the DELAYED enables (en_delay in the top cell): SA a -> vddo, SABP vabp -> vdd (en_hvd); SB b -> vsso, SABN vabn -> vss (en_bd).} 0 -1570 0 0 0.25 0.25 {}
T {    en_hv / en_b are ports of the cell (the parent ties them) and drive nothing here. Dummies are layout only (not on this sheet).} 0 -1545 0 0 0.25 0.25 {}
T {Netlist reference: ../../netlist/source/d2s_mpdda_pd.spice (.subckt d2s_mpdda_pd); placement after the IHP sheet of the same cell.} 0 -1520 0 0 0.25 0.25 {}
N 300 -1280 300 -860 {lab=vdd}
N 380 -1040 380 -860 {lab=vbp}
N 300 -700 300 -460 {lab=x}
N 340 -700 340 -420 {lab=y}
N 380 -700 380 -140 {lab=vss}
N 200 -800 200 -680 {lab=vinp}
N 200 -800 240 -800 {lab=vinp}
N 220 -760 220 -640 {lab=vref}
N 220 -760 240 -760 {lab=vref}
N 540 -1280 540 -860 {lab=vdd}
N 620 -1040 620 -860 {lab=vbp}
N 540 -700 540 -460 {lab=x}
N 580 -700 580 -420 {lab=y}
N 620 -700 620 -140 {lab=vss}
N 440 -800 440 -640 {lab=vref}
N 440 -800 480 -800 {lab=vref}
N 460 -760 460 -660 {lab=vinn}
N 460 -760 480 -760 {lab=vinn}
N 780 -1280 780 -860 {lab=vdd}
N 860 -1040 860 -860 {lab=vbp}
N 780 -700 780 -460 {lab=x}
N 820 -700 820 -420 {lab=y}
N 860 -700 860 -140 {lab=vss}
N 680 -800 680 -640 {lab=vref}
N 680 -800 720 -800 {lab=vref}
N 700 -760 700 -620 {lab=vfb}
N 700 -760 720 -760 {lab=vfb}
N 1020 -1280 1020 -860 {lab=vdd}
N 1100 -1040 1100 -860 {lab=vbp}
N 1020 -700 1020 -460 {lab=x}
N 1060 -700 1060 -420 {lab=y}
N 1100 -700 1100 -140 {lab=vss}
N 920 -800 920 -640 {lab=vref}
N 920 -800 960 -800 {lab=vref}
N 940 -760 940 -620 {lab=vfb}
N 940 -760 960 -760 {lab=vfb}
N 100 -680 200 -680 {lab=vinp}
N 100 -640 220 -640 {lab=vref}
N 100 -660 460 -660 {lab=vinn}
N 100 -620 700 -620 {lab=vfb}
N 100 -1040 380 -1040 {lab=vbp}
N 300 -460 540 -460 {lab=x}
N 340 -420 580 -420 {lab=y}
N 1300 -780 1320 -780 {lab=vss}
N 1300 -520 1320 -520 {lab=vss}
N 1300 -340 1320 -340 {lab=vss}
N 1300 -310 1300 -140 {lab=vss}
N 1560 -750 1560 -720 {lab=l1}
N 1540 -1100 1560 -1100 {lab=vdd}
N 1540 -940 1560 -940 {lab=vdd}
N 1540 -1280 1540 -1100 {lab=vdd}
N 1560 -1280 1560 -1130 {lab=vdd}
N 1560 -1070 1560 -970 {lab=pl}
N 1560 -910 1560 -840 {lab=l2}
N 1560 -840 1560 -810 {lab=l2}
N 1300 -840 1300 -810 {lab=l2}
N 1300 -840 1560 -840 {lab=l2}
N 1740 -1100 1740 -840 {lab=l2}
N 1600 -1100 1740 -1100 {lab=l2}
N 1920 -1100 1940 -1100 {lab=vdd}
N 1920 -940 1940 -940 {lab=vdd}
N 1940 -1280 1940 -1100 {lab=vdd}
N 1920 -1280 1920 -1130 {lab=vdd}
N 1920 -1070 1920 -970 {lab=pr}
N 2160 -780 2180 -780 {lab=vss}
N 2160 -520 2180 -520 {lab=vss}
N 2160 -340 2180 -340 {lab=vss}
N 2160 -310 2160 -140 {lab=vss}
N 1920 -910 1920 -860 {lab=a}
N 1920 -860 2160 -860 {lab=a}
N 2160 -860 2160 -810 {lab=a}
N 2260 -720 2260 -640 {lab=b}
N 100 -900 1620 -900 {lab=vbpc}
N 1860 -940 1860 -900 {lab=vbpc}
N 1860 -940 1880 -940 {lab=vbpc}
N 1620 -940 1620 -900 {lab=vbpc}
N 1600 -940 1620 -940 {lab=vbpc}
N 1740 -780 1740 -600 {lab=vabp}
N 1600 -780 1740 -780 {lab=vabp}
N 100 -560 1240 -560 {lab=vbnc}
N 2100 -520 2120 -520 {lab=vbnc}
N 1240 -560 1240 -520 {lab=vbnc}
N 1240 -520 1260 -520 {lab=vbnc}
N 100 -380 1240 -380 {lab=vbn}
N 2100 -380 2100 -340 {lab=vbn}
N 2100 -340 2120 -340 {lab=vbn}
N 1240 -380 1240 -340 {lab=vbn}
N 1240 -340 1260 -340 {lab=vbn}
N 680 -640 920 -640 {lab=vref}
N 220 -640 440 -640 {lab=vref}
N 700 -620 940 -620 {lab=vfb}
N 860 -1040 1100 -1040 {lab=vbp}
N 380 -1040 620 -1040 {lab=vbp}
N 540 -460 780 -460 {lab=x}
N 820 -420 1060 -420 {lab=y}
N 580 -420 820 -420 {lab=y}
N 1300 -460 1300 -370 {lab=x}
N 1540 -1100 1540 -940 {lab=vdd}
N 1740 -1100 1880 -1100 {lab=l2}
N 1940 -1100 1940 -940 {lab=vdd}
N 2180 -340 2180 -140 {lab=vss}
N 2160 -420 2160 -370 {lab=y}
N 1920 -860 1920 -810 {lab=a}
N 2260 -640 2260 -340 {lab=b}
N 1620 -900 1860 -900 {lab=vbpc}
N 1240 -560 2100 -560 {lab=vbnc}
N 1240 -380 2100 -380 {lab=vbn}
N 440 -640 680 -640 {lab=vref}
N 620 -1040 860 -1040 {lab=vbp}
N 1020 -460 1300 -460 {lab=x}
N 780 -460 1020 -460 {lab=x}
N 1060 -420 2160 -420 {lab=y}
N 1560 -840 1740 -840 {lab=l2}
N 2160 -860 2260 -860 {lab=a}
N 100 -1280 300 -1280 {lab=vdd}
N 300 -1280 540 -1280 {lab=vdd}
N 540 -1280 780 -1280 {lab=vdd}
N 780 -1280 1020 -1280 {lab=vdd}
N 1020 -1280 1200 -1280 {lab=vdd}
N 1200 -1280 1220 -1280 {lab=vdd}
N 1220 -1280 1540 -1280 {lab=vdd}
N 1540 -1280 1560 -1280 {lab=vdd}
N 1560 -1280 1920 -1280 {lab=vdd}
N 1920 -1280 1940 -1280 {lab=vdd}
N 100 -1300 2260 -1300 {lab=vddo}
N 100 -140 180 -140 {lab=vss}
N 180 -140 200 -140 {lab=vss}
N 200 -140 380 -140 {lab=vss}
N 380 -140 620 -140 {lab=vss}
N 620 -140 860 -140 {lab=vss}
N 860 -140 1100 -140 {lab=vss}
N 1100 -140 1300 -140 {lab=vss}
N 1300 -140 1320 -140 {lab=vss}
N 1320 -140 2160 -140 {lab=vss}
N 2160 -140 2180 -140 {lab=vss}
N 100 -120 2260 -120 {lab=vsso}
N 2260 -1100 2260 -860 {lab=a}
N 1320 -340 1320 -140 {lab=vss}
N 1240 -580 2100 -580 {lab=vabn}
N 1740 -780 1880 -780 {lab=vabp}
N 100 -580 180 -580 {lab=vabn}
N 180 -580 1240 -580 {lab=vabn}
N 100 -600 1200 -600 {lab=vabp}
N 1200 -600 1740 -600 {lab=vabp}
N 100 -1160 1160 -1160 {lab=en_hvd}
N 1160 -1160 2220 -1160 {lab=en_hvd}
N 100 -260 140 -260 {lab=en_bd}
N 140 -260 2220 -260 {lab=en_bd}
N 1200 -1280 1200 -1240 {lab=vdd}
N 1200 -1210 1220 -1210 {lab=vdd}
N 1220 -1280 1220 -1210 {lab=vdd}
N 1160 -1210 1160 -1160 {lab=en_hvd}
N 1200 -1180 1200 -600 {lab=vabp}
N 2260 -1300 2260 -1240 {lab=vddo}
N 1940 -1280 2280 -1280 {lab=vdd}
N 2220 -1210 2220 -1160 {lab=en_hvd}
N 2260 -1180 2260 -1100 {lab=a}
N 180 -180 180 -140 {lab=vss}
N 180 -210 200 -210 {lab=vss}
N 200 -210 200 -140 {lab=vss}
N 140 -260 140 -210 {lab=en_bd}
N 180 -580 180 -240 {lab=vabn}
N 2260 -180 2260 -120 {lab=vsso}
N 2180 -140 2280 -140 {lab=vss}
N 2220 -260 2220 -210 {lab=en_bd}
N 2260 -340 2260 -240 {lab=b}
N 2180 -780 2180 -520 {lab=vss}
N 2100 -560 2100 -520 {lab=vbnc}
N 2180 -520 2180 -340 {lab=vss}
N 1320 -780 1320 -520 {lab=vss}
N 1320 -520 1320 -340 {lab=vss}
N 2160 -490 2160 -420 {lab=y}
N 1300 -490 1300 -460 {lab=x}
C {devices/iopin.sym} 100 -1280 0 1 {name=p1 lab=vdd}
C {devices/iopin.sym} 100 -140 0 1 {name=p2 lab=vss}
C {devices/iopin.sym} 100 -1300 0 1 {name=p14 lab=vddo}
C {devices/iopin.sym} 100 -120 0 1 {name=p15 lab=vsso}
C {devices/ipin.sym} 100 -680 0 0 {name=p3 lab=vinp}
C {devices/ipin.sym} 100 -660 0 0 {name=p4 lab=vinn}
C {devices/ipin.sym} 100 -640 0 0 {name=p5 lab=vref}
C {devices/ipin.sym} 100 -620 0 0 {name=p7 lab=vfb}
C {devices/ipin.sym} 100 -1040 0 0 {name=p8 lab=vbp}
C {devices/ipin.sym} 100 -380 0 0 {name=p9 lab=vbn}
C {devices/ipin.sym} 100 -900 0 0 {name=p10 lab=vbpc}
C {devices/ipin.sym} 100 -560 0 0 {name=p11 lab=vbnc}
C {devices/ipin.sym} 100 -600 0 0 {name=p12 lab=vabp}
C {devices/ipin.sym} 100 -580 0 0 {name=p13 lab=vabn}
C {d2s_unit_r2.sym} 340 -780 0 0 {name=XA}
C {d2s_unit_r2.sym} 580 -780 0 0 {name=XB}
C {d2s_unit_r2.sym} 820 -780 0 0 {name=XC1}
C {d2s_unit_r2.sym} 1060 -780 0 0 {name=XC2}
C {symbols/nfet_06v0.sym} 1280 -680 0 0 {name=FNL L=1u W=12u nf=3 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1280 -520 0 0 {name=CX L=3u W=30u nf=4 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1280 -340 0 0 {name=SX L=6u W=36u nf=8 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 1580 -1100 0 1 {name=PL L=4u W=24u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 1580 -940 0 1 {name=PCL L=3u W=30u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 1580 -780 0 1 {name=FPL L=1u W=8u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 1900 -1100 0 0 {name=PR L=4u W=24u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 1900 -940 0 0 {name=PCR L=3u W=30u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 1900 -780 0 0 {name=ABP L=1u W=8u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 2140 -680 0 0 {name=ABN L=1u W=4u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 2140 -520 0 0 {name=CY L=3u W=30u nf=4 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 2140 -340 0 0 {name=SY L=6u W=36u nf=8 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {devices/lab_wire.sym} 1200 -460 0 0 {name=l1 sig_type=std_logic lab=x}
C {devices/lab_wire.sym} 1200 -420 0 0 {name=l2 sig_type=std_logic lab=y}
C {devices/lab_wire.sym} 1440 -840 0 0 {name=l4 sig_type=std_logic lab=l2}
C {devices/lab_wire.sym} 1560 -1020 0 0 {name=l5 sig_type=std_logic lab=pl}
C {devices/lab_wire.sym} 1920 -1020 0 1 {name=l6 sig_type=std_logic lab=pr}
C {devices/lab_wire.sym} 2040 -860 0 0 {name=l7 sig_type=std_logic lab=a}
C {devices/ipin.sym} 100 -1160 0 0 {name=p16 lab=en_hvd}
C {symbols/pfet_06v0.sym} 1180 -1210 0 0 {name=SABP L=0.7u W=1u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 2240 -1210 0 0 {name=SA L=0.7u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 160 -210 0 0 {name=SABN L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 2240 -210 0 0 {name=SB L=0.7u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {devices/ipin.sym} 100 -260 0 0 {name=p17 lab=en_bd}
N 2260 -860 2600 -860 {lab=a}
N 2260 -720 2600 -720 {lab=b}
C {devices/opin.sym} 2600 -860 0 0 {name=p6 lab=a}
C {devices/opin.sym} 2600 -720 0 0 {name=p18 lab=b}
C {symbols/pfet_06v0.sym} 2400 -980 0 0 {name=RP2 L=1u W=6.5u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2380 -980 2380 -950 {lab=vabp}
N 2380 -950 2420 -950 {lab=vabp}
N 2420 -950 2420 -920 {lab=vabp}
C {devices/lab_pin.sym} 2420 -920 1 1 {name=l80 sig_type=std_logic lab=vabp}
N 2420 -980 2460 -980 {lab=vdd}
C {devices/lab_pin.sym} 2460 -980 2 0 {name=l81 sig_type=std_logic lab=dabp}
N 2420 -1010 2600 -1010 {lab=dabp}
C {devices/iopin.sym} 2600 -1010 0 0 {name=p19 lab=dabp}
C {symbols/nfet_06v0.sym} 2400 -600 0 0 {name=RN2 L=1u W=3.25u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2380 -600 2380 -630 {lab=vabn}
N 2380 -630 2420 -630 {lab=vabn}
N 2420 -630 2420 -660 {lab=vabn}
C {devices/lab_pin.sym} 2420 -660 3 1 {name=l82 sig_type=std_logic lab=vabn}
N 2420 -600 2460 -600 {lab=vss}
C {devices/lab_pin.sym} 2460 -600 2 0 {name=l83 sig_type=std_logic lab=vss}
N 2420 -570 2600 -570 {lab=dabn}
C {devices/iopin.sym} 2600 -570 0 0 {name=p20 lab=dabn}
N 1560 -780 1540 -780 {lab=l2}
N 1540 -780 1540 -820 {lab=l2}
N 1540 -820 1560 -820 {lab=l2}
N 1920 -780 1940 -780 {lab=a}
N 1940 -780 1940 -820 {lab=a}
N 1940 -820 1920 -820 {lab=a}
N 2260 -1210 2300 -1210 {lab=vddo}
N 2300 -1210 2300 -1300 {lab=vddo}
N 2260 -1300 2300 -1300 {lab=vddo}
N 2260 -210 2300 -210 {lab=vsso}
N 2300 -210 2300 -120 {lab=vsso}
N 2260 -120 2300 -120 {lab=vsso}
C {symbols/nfet_06v0.sym} 1280 -780 0 0 {name=NCL L=1u W=8u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1300 -750 1300 -710 {lab=ndl}
C {devices/lab_wire.sym} 1300 -730 0 0 {name=l1 sig_type=std_logic lab=ndl}
N 1300 -680 1320 -680 {lab=vss}
N 1300 -650 1300 -550 {lab=l1}
N 1300 -620 1560 -620 {lab=l1}
N 1560 -620 1560 -720 {lab=l1}
C {devices/lab_wire.sym} 1440 -620 0 0 {name=l2 sig_type=std_logic lab=l1}
N 1560 -750 1560 -720 {lab=l1}
N 1240 -680 1240 -580 {lab=vabn}
N 1240 -680 1260 -680 {lab=vabn}
C {symbols/nfet_06v0.sym} 2140 -780 0 0 {name=NCA L=1u W=8u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 2160 -750 2160 -710 {lab=nda}
C {devices/lab_wire.sym} 2160 -730 0 0 {name=l3 sig_type=std_logic lab=nda}
N 2160 -680 2180 -680 {lab=vss}
N 2160 -650 2160 -550 {lab=b}
N 1920 -750 1920 -620 {lab=b}
N 1920 -620 2160 -620 {lab=b}
N 2160 -620 2260 -620 {lab=b}
C {devices/lab_wire.sym} 2040 -620 0 0 {name=l4 sig_type=std_logic lab=b}
N 2100 -680 2100 -580 {lab=vabn}
N 2100 -680 2120 -680 {lab=vabn}
C {devices/ipin.sym} 100 -540 0 0 {name=p5 lab=vcn2}
N 100 -540 1220 -540 {lab=vcn2}
N 1220 -540 1220 -880 {lab=vcn2}
N 1220 -880 2100 -880 {lab=vcn2}
N 2100 -880 2100 -780 {lab=vcn2}
N 2100 -780 2120 -780 {lab=vcn2}
N 1220 -780 1260 -780 {lab=vcn2}
C {devices/lab_wire.sym} 1700 -880 0 0 {name=l6 sig_type=std_logic lab=vcn2}
C {devices/ipin.sym} 100 -1180 0 0 {name=p7 lab=en_hv}
C {devices/ipin.sym} 100 -240 0 0 {name=p8 lab=en_b}
