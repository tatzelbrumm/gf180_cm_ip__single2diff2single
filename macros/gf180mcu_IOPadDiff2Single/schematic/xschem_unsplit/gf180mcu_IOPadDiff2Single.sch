v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {gf180mcu_IOPadDiff2Single: differential in, single-ended out (pad - vref = (vinp - vinn) / 2), class-AB, gf180mcuD 6 V} 0 -1345 0 0 0.45 0.45 {}
T {Bias tree Xt (from iref) under the amplifier Xd (MP-DDA, fold, class-AB control); Xd drives the gates a / b of the output fingers in the pad cell Xpad} 0 -1300 0 0 0.25 0.25 {}
T {(gf180_cm_io__asig_out: 10 PMOS fingers on a, 6 NMOS fingers on b, replica legs prep -> dabp / nrep -> dabn, the pad resistors and diodes; vfb = ana).} 0 -1275 0 0 0.25 0.25 {}
T {CMA a -> pa and CMB pb -> b (cap_nmos_06v0_b 20u x 20u): Miller capacitors, each behind a 2 kOhm stage XSPA / XSPB from the pad.} 0 -1250 0 0 0.25 0.25 {}
T {Enable (top left): XPDE1 / XPDE2 pull en_3v3 down (disabled when low or floating; en_3v3_b is not used inside). XI1 / XI2 (glue std_inv_2 on VDD, ground DVSS)} 0 -1225 0 0 0.25 0.25 {}
T {feed level_shift_5v (XM1 .. XM10, 6 V devices) with its inputs SWAPPED (XM8 gate ls_inn, XM1 gate ls_inp): its output is en_b, so the state it powers up in} 0 -1200 0 0 0.25 0.25 {}
T {with VDD off (ls_s1n high) means disabled. XIEP / XIEN (8 / 4 um) make en_hv. XED (en_delay) makes the delayed en_hvd / en_bd for the clamps.} 0 -1175 0 0 0.25 0.25 {}
T {DECIDED (owner, 2026-12-03): no keepers. Operating rule instead: enable 0 while the supplies change; vdd_3v3 (VDD) on before vdd_5v0 (DVDD), DVDD off before VDD} 0 -1150 0 0 0.25 0.25 {}
T {(verification/sim/results/POWERUP_LS.md: without a keeper ls_s1n can be left undriven when VDD is lost first).} 0 -1125 0 0 0.25 0.25 {}
T {Netlist reference: ../../netlist/source/unsplit/gf180mcu_IOPadDiff2Single.spice (.subckt gf180mcu_IOPadDiff2Single); placement after the IHP sheet of the same cell.} 0 -1100 0 0 0.25 0.25 {}
C {devices/iopin.sym} 60 -1000 0 1 {name=p1 lab=DVDD}
C {devices/iopin.sym} 60 -960 0 1 {name=p2 lab=VDD}
C {devices/ipin.sym} 60 -800 0 0 {name=p3 lab=en_3v3}
C {devices/ipin.sym} 60 -760 0 0 {name=p4 lab=en_3v3_b}
C {devices/ipin.sym} 60 -340 0 0 {name=p5 lab=vinp}
C {devices/ipin.sym} 60 -320 0 0 {name=p6 lab=vinn}
C {devices/ipin.sym} 60 -300 0 0 {name=p7 lab=vref}
C {devices/iopin.sym} 60 -170 0 1 {name=p8 lab=iref}
C {devices/iopin.sym} 60 60 0 1 {name=p9 lab=DVSS}
N 60 -1000 2320 -1000 {lab=DVDD}
N 60 -960 520 -960 {lab=VDD}
N 60 60 2320 60 {lab=DVSS}
C {devices/iopin.sym} 60 20 0 1 {name=p10 lab=VSS}
C {devices/iopin.sym} 2700 -420 0 0 {name=p11 lab=pad}
N 60 20 120 20 {lab=VSS}
C {devices/lab_pin.sym} 120 20 0 1 {name=l12 sig_type=std_logic lab=VSS}
N 60 -800 200 -800 {lab=en_3v3}
C {symbols/nfet_06v0.sym} 160 -760 0 0 {name=PDE1 L=50u W=0.5u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 160 -620 0 0 {name=PDE2 L=50u W=0.5u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 180 -800 180 -780 {lab=en_3v3}
N 140 -760 140 -780 {lab=en_3v3}
N 140 -780 180 -780 {lab=en_3v3}
N 140 -760 140 -620 {lab=en_3v3}
N 180 -730 180 -650 {lab=pde}
C {devices/lab_wire.sym} 180 -690 0 0 {name=l13 sig_type=std_logic lab=pde}
N 180 -760 210 -760 {lab=DVSS}
N 210 -760 210 -560 {lab=DVSS}
N 180 -620 210 -620 {lab=DVSS}
N 180 -590 180 -560 {lab=DVSS}
N 180 -560 210 -560 {lab=DVSS}
C {devices/lab_pin.sym} 210 -560 0 1 {name=l14 sig_type=std_logic lab=DVSS}
N 240 -680 1470 -680 {lab=DVSS}
C {devices/lab_pin.sym} 240 -680 0 0 {name=l15 sig_type=std_logic lab=DVSS}
C {std_inv_2.sym} 300 -800 0 0 {name=XI1}
C {std_inv_2.sym} 560 -800 0 0 {name=XI2}
N 260 -850 260 -960 {lab=VDD}
N 520 -850 520 -960 {lab=VDD}
N 260 -750 260 -680 {lab=DVSS}
N 520 -750 520 -680 {lab=DVSS}
N 400 -800 460 -800 {lab=ls_inn}
C {devices/lab_wire.sym} 430 -800 0 1 {name=l16 sig_type=std_logic lab=ls_inn}
N 430 -800 430 -700 {lab=ls_inn}
N 430 -700 740 -700 {lab=ls_inn}
N 740 -700 740 -740 {lab=ls_inn}
N 740 -740 760 -740 {lab=ls_inn}
N 660 -800 700 -800 {lab=ls_inp}
N 700 -800 700 -660 {lab=ls_inp}
N 700 -660 1060 -660 {lab=ls_inp}
N 1060 -660 1060 -740 {lab=ls_inp}
N 1060 -740 1020 -740 {lab=ls_inp}
C {devices/lab_wire.sym} 880 -660 0 1 {name=l17 sig_type=std_logic lab=ls_inp}
C {symbols/pfet_06v0.sym} 820 -880 0 1 {name=M10 L=0.55u W=2u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/pfet_06v0.sym} 960 -880 0 0 {name=M9 L=0.55u W=2u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 780 -740 0 0 {name=M8 L=0.7u W=8u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1000 -740 0 1 {name=M1 L=0.7u W=8u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 800 -910 800 -1000 {lab=DVDD}
N 800 -880 770 -880 {lab=DVDD}
N 770 -880 770 -1000 {lab=DVDD}
N 980 -910 980 -1000 {lab=DVDD}
N 980 -880 1010 -880 {lab=DVDD}
N 1010 -880 1010 -1000 {lab=DVDD}
N 800 -850 800 -770 {lab=ls_net1}
N 980 -850 980 -770 {lab=ls_s1n}
C {devices/lab_wire.sym} 800 -800 0 0 {name=l18 sig_type=std_logic lab=ls_net1}
C {devices/lab_wire.sym} 980 -830 0 1 {name=l19 sig_type=std_logic lab=ls_s1n}
N 840 -880 860 -880 {lab=ls_s1n}
N 860 -880 860 -820 {lab=ls_s1n}
N 860 -820 980 -820 {lab=ls_s1n}
N 940 -880 920 -880 {lab=ls_net1}
N 920 -880 920 -800 {lab=ls_net1}
N 920 -800 800 -800 {lab=ls_net1}
N 800 -710 800 -680 {lab=DVSS}
N 800 -740 830 -740 {lab=DVSS}
N 830 -740 830 -680 {lab=DVSS}
N 980 -710 980 -680 {lab=DVSS}
N 980 -740 950 -740 {lab=DVSS}
N 950 -740 950 -680 {lab=DVSS}
C {symbols/pfet_06v0.sym} 1140 -880 0 0 {name=M4 L=0.55u W=4u nf=2 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1140 -740 0 0 {name=M3 L=0.7u W=2u nf=2 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1160 -910 1160 -1000 {lab=DVDD}
N 1160 -880 1190 -880 {lab=DVDD}
N 1190 -880 1190 -1000 {lab=DVDD}
N 1160 -710 1160 -680 {lab=DVSS}
N 1160 -740 1190 -740 {lab=DVSS}
N 1190 -740 1190 -680 {lab=DVSS}
N 1160 -850 1160 -770 {lab=ls_s2n}
N 1120 -880 1100 -880 {lab=ls_s1n}
N 1100 -880 1100 -740 {lab=ls_s1n}
N 1100 -740 1120 -740 {lab=ls_s1n}
C {symbols/pfet_06v0.sym} 1280 -880 0 0 {name=M2 L=0.55u W=8u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1280 -740 0 0 {name=M5 L=0.7u W=4u nf=4 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1300 -910 1300 -1000 {lab=DVDD}
N 1300 -880 1330 -880 {lab=DVDD}
N 1330 -880 1330 -1000 {lab=DVDD}
N 1300 -710 1300 -680 {lab=DVSS}
N 1300 -740 1330 -740 {lab=DVSS}
N 1330 -740 1330 -680 {lab=DVSS}
N 1300 -850 1300 -770 {lab=en_b}
N 1260 -880 1240 -880 {lab=ls_s2n}
N 1240 -880 1240 -740 {lab=ls_s2n}
N 1240 -740 1260 -740 {lab=ls_s2n}
C {symbols/pfet_06v0.sym} 1420 -880 0 0 {name=IEP L=0.55u W=8u nf=4 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1420 -740 0 0 {name=IEN L=0.7u W=4u nf=4 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1440 -910 1440 -1000 {lab=DVDD}
N 1440 -880 1470 -880 {lab=DVDD}
N 1470 -880 1470 -1000 {lab=DVDD}
N 1440 -710 1440 -680 {lab=DVSS}
N 1440 -740 1470 -740 {lab=DVSS}
N 1470 -740 1470 -680 {lab=DVSS}
N 1440 -850 1440 -770 {lab=en_hv}
N 1400 -880 1380 -880 {lab=en_b}
N 1380 -880 1380 -740 {lab=en_b}
N 1380 -740 1400 -740 {lab=en_b}
N 980 -790 1100 -790 {lab=ls_s1n}
N 1160 -810 1240 -810 {lab=ls_s2n}
C {devices/lab_wire.sym} 1200 -810 0 1 {name=l20 sig_type=std_logic lab=ls_s2n}
N 1300 -810 1380 -810 {lab=en_b}
C {devices/lab_wire.sym} 1340 -810 0 1 {name=l21 sig_type=std_logic lab=en_b}
N 1440 -810 1500 -810 {lab=en_hv}
C {devices/lab_pin.sym} 1500 -810 0 1 {name=l22 sig_type=std_logic lab=en_hv}
C {en_delay.sym} 1320 -560 0 0 {name=XED}
C {devices/lab_pin.sym} 1220 -570 0 0 {name=l23 sig_type=std_logic lab=en_b}
C {devices/lab_pin.sym} 1220 -550 0 0 {name=l24 sig_type=std_logic lab=vbp}
N 1280 -620 1280 -640 {lab=DVDD}
C {devices/lab_pin.sym} 1280 -640 0 1 {name=l25 sig_type=std_logic lab=DVDD}
N 1280 -500 1280 -480 {lab=DVSS}
C {devices/lab_pin.sym} 1280 -480 0 1 {name=l26 sig_type=std_logic lab=DVSS}
N 1420 -570 1470 -570 {lab=en_hvd}
N 1470 -570 1470 -460 {lab=en_hvd}
N 1470 -460 1520 -460 {lab=en_hvd}
N 1420 -550 1450 -550 {lab=en_bd}
N 1450 -550 1450 -440 {lab=en_bd}
N 1450 -440 1520 -440 {lab=en_bd}
C {devices/lab_wire.sym} 1490 -460 0 1 {name=l27 sig_type=std_logic lab=en_hvd}
C {devices/lab_wire.sym} 1490 -440 0 1 {name=l28 sig_type=std_logic lab=en_bd}
C {d2s_mpdda_pd.sym} 1700 -400 0 0 {name=Xd}
N 60 -340 1480 -340 {lab=vinp}
N 1480 -340 1480 -420 {lab=vinp}
N 1480 -420 1520 -420 {lab=vinp}
N 60 -320 1490 -320 {lab=vinn}
N 1490 -320 1490 -400 {lab=vinn}
N 1490 -400 1520 -400 {lab=vinn}
N 60 -300 1500 -300 {lab=vref}
N 1500 -300 1500 -360 {lab=vref}
N 1500 -360 1520 -360 {lab=vref}
N 1600 -500 1600 -1000 {lab=DVDD}
N 1580 -300 1580 -280 {lab=DVSS}
C {devices/lab_pin.sym} 1580 -280 0 1 {name=l29 sig_type=std_logic lab=DVSS}
C {devices/lab_pin.sym} 1520 -380 0 0 {name=l30 sig_type=std_logic lab=en_hv}
C {devices/lab_pin.sym} 1520 -340 0 0 {name=l31 sig_type=std_logic lab=en_b}
N 1820 -500 1820 -1000 {lab=DVDD}
N 1800 -300 1800 -280 {lab=DVSS}
C {devices/lab_pin.sym} 1800 -280 0 1 {name=l32 sig_type=std_logic lab=DVSS}
C {bias_tree_pd.sym} 1400 -120 0 0 {name=Xt}
N 60 -170 1300 -170 {lab=iref}
C {devices/lab_pin.sym} 1300 -150 0 0 {name=l33 sig_type=std_logic lab=en_hv}
C {devices/lab_pin.sym} 1300 -130 0 0 {name=l34 sig_type=std_logic lab=en_b}
N 1360 -210 1360 -230 {lab=DVDD}
C {devices/lab_pin.sym} 1360 -230 0 1 {name=l35 sig_type=std_logic lab=DVDD}
N 1340 -10 1340 60 {lab=DVSS}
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
C {devices/lab_wire.sym} 1560 -170 0 1 {name=l36 sig_type=std_logic lab=vbp}
C {devices/lab_wire.sym} 1560 -150 0 1 {name=l37 sig_type=std_logic lab=vbpc}
C {devices/lab_wire.sym} 1560 -130 0 1 {name=l38 sig_type=std_logic lab=vabp}
C {devices/lab_wire.sym} 1560 -110 0 1 {name=l39 sig_type=std_logic lab=vabn}
C {devices/lab_wire.sym} 1560 -90 0 1 {name=l40 sig_type=std_logic lab=vbnc}
C {devices/lab_wire.sym} 1560 -70 0 1 {name=l41 sig_type=std_logic lab=vbn}
C {devices/lab_wire.sym} 1560 -50 0 1 {name=l42 sig_type=std_logic lab=vcn2}
C {gf180_cm_io__asig_out.sym} 2300 -400 0 0 {name=Xpad}
N 2160 -540 2120 -540 {lab=b}
N 2160 -520 2120 -520 {lab=b}
N 2160 -480 2120 -480 {lab=b}
N 2160 -460 2120 -460 {lab=b}
N 2160 -440 2120 -440 {lab=b}
N 2160 -420 2120 -420 {lab=b}
N 2160 -400 2120 -400 {lab=a}
N 2160 -380 2120 -380 {lab=a}
N 2160 -360 2120 -360 {lab=a}
N 2160 -320 2120 -320 {lab=a}
N 2160 -300 2120 -300 {lab=a}
N 2160 -280 2120 -280 {lab=a}
N 2160 -260 2120 -260 {lab=a}
N 2120 -760 2120 -420 {lab=b}
N 2120 -400 2120 -40 {lab=a}
N 1880 -440 2040 -440 {lab=a}
N 2040 -440 2040 -330 {lab=a}
N 2040 -330 2120 -330 {lab=a}
C {devices/lab_wire.sym} 1960 -440 0 1 {name=l43 sig_type=std_logic lab=a}
N 1880 -360 2000 -360 {lab=b}
N 2000 -360 2000 -470 {lab=b}
N 2000 -470 2120 -470 {lab=b}
C {devices/lab_wire.sym} 1940 -360 0 1 {name=l44 sig_type=std_logic lab=b}
N 1880 -460 1920 -460 {lab=dabp}
C {devices/lab_pin.sym} 1920 -460 0 1 {name=l45 sig_type=std_logic lab=dabp}
N 1880 -340 1920 -340 {lab=dabn}
C {devices/lab_pin.sym} 1920 -340 0 1 {name=l46 sig_type=std_logic lab=dabn}
N 2160 -500 2080 -500 {lab=dabn}
C {devices/lab_pin.sym} 2080 -500 0 0 {name=l47 sig_type=std_logic lab=dabn}
N 2160 -340 2080 -340 {lab=dabp}
C {devices/lab_pin.sym} 2080 -340 0 0 {name=l48 sig_type=std_logic lab=dabp}
N 1880 -400 1920 -400 {lab=ana}
C {devices/lab_pin.sym} 1920 -400 0 1 {name=l49 sig_type=std_logic lab=ana}
N 2440 -380 2480 -380 {lab=ana}
C {devices/lab_pin.sym} 2480 -380 0 1 {name=l50 sig_type=std_logic lab=ana}
N 2260 -580 2260 -600 {lab=DVDD}
C {devices/lab_pin.sym} 2260 -600 0 0 {name=l51 sig_type=std_logic lab=DVDD}
N 2340 -580 2340 -600 {lab=VDD}
C {devices/lab_pin.sym} 2340 -600 0 1 {name=l52 sig_type=std_logic lab=VDD}
N 2260 -220 2260 -200 {lab=DVSS}
C {devices/lab_pin.sym} 2260 -200 0 0 {name=l53 sig_type=std_logic lab=DVSS}
N 2340 -220 2340 -200 {lab=VSS}
C {devices/lab_pin.sym} 2340 -200 0 1 {name=l54 sig_type=std_logic lab=VSS}
N 2440 -420 2500 -420 {lab=pad}
N 2500 -420 2700 -420 {lab=pad}
N 2500 -760 2500 -40 {lab=pad}
C {symbols/cap_nmos_06v0_b.sym} 2200 -760 1 0 {name=CMB W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 2120 -760 2170 -760 {lab=b}
C {d2s_sp2k.sym} 2320 -760 0 1 {name=XSPB}
N 2230 -760 2240 -760 {lab=pb}
C {devices/lab_wire.sym} 2240 -760 0 0 {name=l55 sig_type=std_logic lab=pb}
N 2400 -760 2500 -760 {lab=pad}
N 2320 -840 2320 -1000 {lab=DVDD}
N 2320 -680 2320 -660 {lab=DVSS}
C {devices/lab_pin.sym} 2320 -660 0 1 {name=l56 sig_type=std_logic lab=DVSS}
C {symbols/cap_nmos_06v0_b.sym} 2200 -40 3 0 {name=CMA W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 2120 -40 2170 -40 {lab=a}
C {d2s_sp2k.sym} 2320 -40 0 1 {name=XSPA}
N 2230 -40 2240 -40 {lab=pa}
C {devices/lab_wire.sym} 2240 -40 0 0 {name=l57 sig_type=std_logic lab=pa}
N 2400 -40 2500 -40 {lab=pad}
N 2320 -120 2320 -140 {lab=DVDD}
C {devices/lab_pin.sym} 2320 -140 0 1 {name=l58 sig_type=std_logic lab=DVDD}
N 2320 40 2320 60 {lab=DVSS}
