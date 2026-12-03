v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {d2s_slot: SLOT PART of the split output pad (cut G7): enable, level shifter, bias tree, en_delay, amplifier d2s_amp_slot} 0 -1295 0 0 0.45 0.45 {}
T {Everything of the unsplit pad (schematic/xschem_unsplit) except the pad part: the pad cell, CMA / CMB with XSPA / XSPB, and the output-gate clamps SA / SB.} 0 -1250 0 0 0.25 0.25 {}
T {Supplies: vdd / vss = the slot's vdd_5v0 / vss_5v0 (DVDD / DVSS in d2s_sys), vdd3 = vdd_3v3 (only XI1 / XI2, on the pad's VDD before the split).} 0 -1225 0 0 0.25 0.25 {}
T {Enable (top left): XPDE1 / XPDE2 pull en_3v3 down (disabled when low or floating; en_3v3_b is a port, not used inside). XI1 / XI2 (std_inv_2) feed the level shifter} 0 -1200 0 0 0.25 0.25 {}
T {(XM1 .. XM10, inputs SWAPPED: its output is en_b, its power-up state with vdd3 off means disabled). XIEP / XIEN make en_hv; XED (en_delay) makes en_hvd / en_bd} 0 -1175 0 0 0.25 0.25 {}
T {(the clamps SABP / SABN in Xd here, SA / SB in the pad part). Owner's rule (G7 is fail-safe only under it): the slot's vdd_5v0 is on whenever DVDD is up;} 0 -1150 0 0 0.25 0.25 {}
T {no keepers: enable 0 while the supplies change, vdd_3v3 on before vdd_5v0, vdd_5v0 off before vdd_3v3. Core-edge ports (right): en_hvd en_bd vfb dabp a dabn b.} 0 -1125 0 0 0.25 0.25 {}
T {Netlist reference: ../../netlist/source/d2s_slot.spice (.subckt d2s_slot); placement after the IHP sheet of the same cell.} 0 -1100 0 0 0.25 0.25 {}
C {devices/iopin.sym} 60 -1000 0 1 {name=p1 lab=vdd}
C {devices/iopin.sym} 60 -960 0 1 {name=p2 lab=vdd3}
C {devices/ipin.sym} 60 -800 0 0 {name=p3 lab=en_3v3}
C {devices/ipin.sym} 60 -760 0 0 {name=p4 lab=en_3v3_b}
C {devices/ipin.sym} 60 -340 0 0 {name=p5 lab=vinp}
C {devices/ipin.sym} 60 -320 0 0 {name=p6 lab=vinn}
C {devices/ipin.sym} 60 -300 0 0 {name=p7 lab=vref}
C {devices/iopin.sym} 60 -170 0 1 {name=p8 lab=iref}
C {devices/iopin.sym} 60 60 0 1 {name=p9 lab=vss}
N 60 -1000 1600 -1000 {lab=vdd}
N 60 -960 520 -960 {lab=vdd3}
N 60 60 1340 60 {lab=vss}
N 60 -800 200 -800 {lab=en_3v3}
C {symbols/nfet_06v0.sym} 160 -760 0 0 {name=PDE1 L=50u W=0.5u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 160 -620 0 0 {name=PDE2 L=50u W=0.5u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 180 -800 180 -780 {lab=en_3v3}
N 140 -760 140 -780 {lab=en_3v3}
N 140 -780 180 -780 {lab=en_3v3}
N 140 -760 140 -620 {lab=en_3v3}
N 180 -730 180 -650 {lab=pde}
C {devices/lab_wire.sym} 180 -690 0 0 {name=l10 sig_type=std_logic lab=pde}
N 180 -760 210 -760 {lab=vss}
N 210 -760 210 -560 {lab=vss}
N 180 -620 210 -620 {lab=vss}
N 180 -590 180 -560 {lab=vss}
N 180 -560 210 -560 {lab=vss}
C {devices/lab_pin.sym} 210 -560 0 1 {name=l11 sig_type=std_logic lab=vss}
N 240 -680 1470 -680 {lab=vss}
C {devices/lab_pin.sym} 240 -680 0 0 {name=l12 sig_type=std_logic lab=vss}
C {std_inv_2.sym} 300 -800 0 0 {name=XI1}
C {std_inv_2.sym} 560 -800 0 0 {name=XI2}
N 260 -850 260 -960 {lab=vdd3}
N 520 -850 520 -960 {lab=vdd3}
N 260 -750 260 -680 {lab=vss}
N 520 -750 520 -680 {lab=vss}
N 400 -800 460 -800 {lab=ls_inn}
C {devices/lab_wire.sym} 430 -800 0 1 {name=l13 sig_type=std_logic lab=ls_inn}
N 430 -800 430 -700 {lab=ls_inn}
N 430 -700 740 -700 {lab=ls_inn}
N 740 -700 740 -740 {lab=ls_inn}
N 740 -740 760 -740 {lab=ls_inn}
N 660 -800 700 -800 {lab=ls_inp}
N 700 -800 700 -660 {lab=ls_inp}
N 700 -660 1060 -660 {lab=ls_inp}
N 1060 -660 1060 -740 {lab=ls_inp}
N 1060 -740 1020 -740 {lab=ls_inp}
C {devices/lab_wire.sym} 880 -660 0 1 {name=l14 sig_type=std_logic lab=ls_inp}
C {symbols/pfet_06v0.sym} 820 -880 0 1 {name=M10 L=0.55u W=2u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 960 -880 0 0 {name=M9 L=0.55u W=2u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 780 -740 0 0 {name=M8 L=0.7u W=8u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1000 -740 0 1 {name=M1 L=0.7u W=8u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 800 -910 800 -1000 {lab=vdd}
N 800 -880 770 -880 {lab=vdd}
N 770 -880 770 -1000 {lab=vdd}
N 980 -910 980 -1000 {lab=vdd}
N 980 -880 1010 -880 {lab=vdd}
N 1010 -880 1010 -1000 {lab=vdd}
N 800 -850 800 -770 {lab=ls_net1}
N 980 -850 980 -770 {lab=ls_s1n}
C {devices/lab_wire.sym} 800 -800 0 0 {name=l15 sig_type=std_logic lab=ls_net1}
C {devices/lab_wire.sym} 980 -830 0 1 {name=l16 sig_type=std_logic lab=ls_s1n}
N 840 -880 860 -880 {lab=ls_s1n}
N 860 -880 860 -820 {lab=ls_s1n}
N 860 -820 980 -820 {lab=ls_s1n}
N 940 -880 920 -880 {lab=ls_net1}
N 920 -880 920 -800 {lab=ls_net1}
N 920 -800 800 -800 {lab=ls_net1}
N 800 -710 800 -680 {lab=vss}
N 800 -740 830 -740 {lab=vss}
N 830 -740 830 -680 {lab=vss}
N 980 -710 980 -680 {lab=vss}
N 980 -740 950 -740 {lab=vss}
N 950 -740 950 -680 {lab=vss}
C {symbols/pfet_06v0.sym} 1140 -880 0 0 {name=M4 L=0.55u W=4u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1140 -740 0 0 {name=M3 L=0.7u W=2u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1160 -910 1160 -1000 {lab=vdd}
N 1160 -880 1190 -880 {lab=vdd}
N 1190 -880 1190 -1000 {lab=vdd}
N 1160 -710 1160 -680 {lab=vss}
N 1160 -740 1190 -740 {lab=vss}
N 1190 -740 1190 -680 {lab=vss}
N 1160 -850 1160 -770 {lab=ls_s2n}
N 1120 -880 1100 -880 {lab=ls_s1n}
N 1100 -880 1100 -740 {lab=ls_s1n}
N 1100 -740 1120 -740 {lab=ls_s1n}
C {symbols/pfet_06v0.sym} 1280 -880 0 0 {name=M2 L=0.55u W=8u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1280 -740 0 0 {name=M5 L=0.7u W=4u nf=4 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1300 -910 1300 -1000 {lab=vdd}
N 1300 -880 1330 -880 {lab=vdd}
N 1330 -880 1330 -1000 {lab=vdd}
N 1300 -710 1300 -680 {lab=vss}
N 1300 -740 1330 -740 {lab=vss}
N 1330 -740 1330 -680 {lab=vss}
N 1300 -850 1300 -770 {lab=en_b}
N 1260 -880 1240 -880 {lab=ls_s2n}
N 1240 -880 1240 -740 {lab=ls_s2n}
N 1240 -740 1260 -740 {lab=ls_s2n}
C {symbols/pfet_06v0.sym} 1420 -880 0 0 {name=IEP L=0.55u W=8u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1420 -740 0 0 {name=IEN L=0.7u W=4u nf=4 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1440 -910 1440 -1000 {lab=vdd}
N 1440 -880 1470 -880 {lab=vdd}
N 1470 -880 1470 -1000 {lab=vdd}
N 1440 -710 1440 -680 {lab=vss}
N 1440 -740 1470 -740 {lab=vss}
N 1470 -740 1470 -680 {lab=vss}
N 1440 -850 1440 -770 {lab=en_hv}
N 1400 -880 1380 -880 {lab=en_b}
N 1380 -880 1380 -740 {lab=en_b}
N 1380 -740 1400 -740 {lab=en_b}
N 980 -790 1100 -790 {lab=ls_s1n}
N 1160 -810 1240 -810 {lab=ls_s2n}
C {devices/lab_wire.sym} 1200 -810 0 1 {name=l17 sig_type=std_logic lab=ls_s2n}
N 1300 -810 1380 -810 {lab=en_b}
C {devices/lab_wire.sym} 1340 -810 0 1 {name=l18 sig_type=std_logic lab=en_b}
N 1440 -810 1500 -810 {lab=en_hv}
C {devices/lab_pin.sym} 1500 -810 0 1 {name=l19 sig_type=std_logic lab=en_hv}
C {en_delay.sym} 1320 -560 0 0 {name=XED}
C {devices/lab_pin.sym} 1220 -570 0 0 {name=l20 sig_type=std_logic lab=en_b}
C {devices/lab_pin.sym} 1220 -550 0 0 {name=l21 sig_type=std_logic lab=vbp}
N 1280 -620 1280 -640 {lab=vdd}
C {devices/lab_pin.sym} 1280 -640 0 1 {name=l22 sig_type=std_logic lab=vdd}
N 1280 -500 1280 -480 {lab=vss}
C {devices/lab_pin.sym} 1280 -480 0 1 {name=l23 sig_type=std_logic lab=vss}
N 1420 -570 1470 -570 {lab=en_hvd}
N 1470 -570 1470 -460 {lab=en_hvd}
N 1470 -460 1520 -460 {lab=en_hvd}
N 1420 -550 1450 -550 {lab=en_bd}
N 1450 -550 1450 -440 {lab=en_bd}
N 1450 -440 1520 -440 {lab=en_bd}
C {devices/lab_wire.sym} 1490 -460 0 1 {name=l24 sig_type=std_logic lab=en_hvd}
C {devices/lab_wire.sym} 1490 -440 0 1 {name=l25 sig_type=std_logic lab=en_bd}
N 1470 -570 2100 -570 {lab=en_hvd}
C {devices/opin.sym} 2100 -570 0 0 {name=p26 lab=en_hvd}
N 1450 -550 2100 -550 {lab=en_bd}
C {devices/opin.sym} 2100 -550 0 0 {name=p27 lab=en_bd}
C {d2s_amp_slot.sym} 1700 -400 0 0 {name=Xd}
N 60 -340 1480 -340 {lab=vinp}
N 1480 -340 1480 -420 {lab=vinp}
N 1480 -420 1520 -420 {lab=vinp}
N 60 -320 1490 -320 {lab=vinn}
N 1490 -320 1490 -400 {lab=vinn}
N 1490 -400 1520 -400 {lab=vinn}
N 60 -300 1500 -300 {lab=vref}
N 1500 -300 1500 -360 {lab=vref}
N 1500 -360 1520 -360 {lab=vref}
N 1600 -500 1600 -1000 {lab=vdd}
N 1580 -300 1580 -280 {lab=vss}
C {devices/lab_pin.sym} 1580 -280 0 1 {name=l28 sig_type=std_logic lab=vss}
C {bias_tree_pd.sym} 1400 -120 0 0 {name=Xt}
N 60 -170 1300 -170 {lab=iref}
C {devices/lab_pin.sym} 1300 -150 0 0 {name=l29 sig_type=std_logic lab=en_hv}
C {devices/lab_pin.sym} 1300 -130 0 0 {name=l30 sig_type=std_logic lab=en_b}
N 1360 -210 1360 -230 {lab=vdd}
C {devices/lab_pin.sym} 1360 -230 0 1 {name=l31 sig_type=std_logic lab=vdd}
N 1340 -10 1340 60 {lab=vss}
N 1500 -170 1640 -170 {lab=vbp}
N 1640 -170 1640 -300 {lab=vbp}
N 1500 -150 1660 -150 {lab=vbpc}
N 1660 -150 1660 -300 {lab=vbpc}
N 1500 -130 1680 -130 {lab=vabp}
N 1680 -130 1680 -300 {lab=vabp}
N 1500 -110 1720 -110 {lab=vabn}
N 1720 -110 1720 -300 {lab=vabn}
N 1500 -90 1740 -90 {lab=vbnc}
N 1740 -90 1740 -300 {lab=vbnc}
N 1500 -70 1760 -70 {lab=vbn}
N 1760 -70 1760 -300 {lab=vbn}
N 1500 -50 1700 -50 {lab=vcn2}
N 1700 -50 1700 -300 {lab=vcn2}
C {devices/lab_wire.sym} 1560 -170 0 1 {name=l32 sig_type=std_logic lab=vbp}
C {devices/lab_wire.sym} 1560 -150 0 1 {name=l33 sig_type=std_logic lab=vbpc}
C {devices/lab_wire.sym} 1560 -130 0 1 {name=l34 sig_type=std_logic lab=vabp}
C {devices/lab_wire.sym} 1560 -110 0 1 {name=l35 sig_type=std_logic lab=vabn}
C {devices/lab_wire.sym} 1560 -90 0 1 {name=l36 sig_type=std_logic lab=vbnc}
C {devices/lab_wire.sym} 1560 -70 0 1 {name=l37 sig_type=std_logic lab=vbn}
C {devices/lab_wire.sym} 1560 -50 0 1 {name=l38 sig_type=std_logic lab=vcn2}
N 1880 -460 2100 -460 {lab=dabp}
C {devices/iopin.sym} 2100 -460 0 0 {name=p39 lab=dabp}
N 1880 -440 2100 -440 {lab=a}
C {devices/opin.sym} 2100 -440 0 0 {name=p40 lab=a}
N 1880 -400 2100 -400 {lab=vfb}
C {devices/ipin.sym} 2100 -400 0 1 {name=p41 lab=vfb}
N 1880 -360 2100 -360 {lab=b}
C {devices/opin.sym} 2100 -360 0 0 {name=p42 lab=b}
N 1880 -340 2100 -340 {lab=dabn}
C {devices/iopin.sym} 2100 -340 0 0 {name=p43 lab=dabn}
