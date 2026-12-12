v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {gf180mcu_IOPadDiff2Single (split, option (c)): the PAD PART, in the 75 x 350 um pad frame (gf180_cm_io__asig_out)} 0 -1320 0 0 0.45 0.45 {}
T {Pad cell Xpad (10 PMOS fingers on ag, 6 NMOS fingers on b, replica legs prep -> dabp / nrep -> dabn, pad resistors and diodes; ana = vfb, back to the slot).} 0 -1275 0 0 0.25 0.25 {}
T {CMA ag -> pa and CMB pb -> b (cap_nmos_06v0_b 20u x 20u) behind the 2 kOhm stages XSPA / XSPB. Class-AB control ABP (vabp) / NCA (vcn2) + ABN (vabn) between ag and b;} 0 -1250 0 0 0.25 0.25 {}
T {RP2 / RN2: upper halves of the class-AB diode stacks (on the replica legs). Clamps: SA ag -> DVDD and SABP vabp -> DVDD on en_hvd; SB b -> DVSS and SABN vabn -> DVSS on en_bdp.} 0 -1225 0 0 0.25 0.25 {}
T {ADDED by the split (5 devices; remove them to undo it, G7 alternative): XPIP / XPIN (2 / 1 um) make en_bdp = not en_hvd locally (was en_bd of en_delay);} 0 -1200 0 0 0.25 0.25 {}
T {XPDH1 / XPDH2 (0.5 / 30 um, in series; L 30 so that it fits the pad) pull en_hvd low while the slot is unpowered (enabled: 1.7 / 6.1 uA at 3.0 / 5.5 V, tt 27 C); XPS (40 / 0.7 um as 5 x 8 um, gate en_bdp, body DVDD) passes a (slot) -> ag (OP gates), open when disabled.} 0 -1175 0 0 0.25 0.25 {}
T {Without them: ag = a, SB / SABN gates on en_bd (a port again). scripts/check_split.py: d2s_sys = the unsplit pad + exactly these five.} 0 -1150 0 0 0.25 0.25 {}
T {No keepers (owner, 2026-12-03): enable 0 while the supplies change; vdd_3v3 on before vdd_5v0, vdd_5v0 off before vdd_3v3. Core-edge pins at pad x 26 .. 56 um: en_hvd vfb vabp a vcn2 b vabn.} 0 -1125 0 0 0.25 0.25 {}
T {Netlist reference: ../../netlist/source/gf180mcu_IOPadDiff2Single.spice (.subckt gf180mcu_IOPadDiff2Single); output stage as in the unsplit sheet (../xschem_unsplit).} 0 -1100 0 0 0.25 0.25 {}
C {devices/iopin.sym} 60 -1000 0 1 {name=p1 lab=DVDD}
C {devices/iopin.sym} 60 -960 0 1 {name=p2 lab=VDD}
C {devices/ipin.sym} 60 -880 0 0 {name=p3 lab=en_hvd}
C {devices/iopin.sym} 60 -840 0 1 {name=p4 lab=vfb}
C {devices/ipin.sym} 60 -800 0 0 {name=p5 lab=vabp}
C {devices/ipin.sym} 60 -760 0 0 {name=p6 lab=a}
C {devices/ipin.sym} 60 -720 0 0 {name=p7 lab=vcn2}
C {devices/ipin.sym} 60 -680 0 0 {name=p8 lab=b}
C {devices/ipin.sym} 60 -640 0 0 {name=p9 lab=vabn}
C {devices/iopin.sym} 60 20 0 1 {name=p10 lab=VSS}
C {devices/iopin.sym} 60 60 0 1 {name=p11 lab=DVSS}
C {devices/iopin.sym} 2700 -420 0 0 {name=p12 lab=pad}
N 60 -1000 2320 -1000 {lab=DVDD}
N 60 60 2320 60 {lab=DVSS}
N 60 -960 120 -960 {lab=VDD}
C {devices/lab_pin.sym} 120 -960 0 1 {name=l13 sig_type=std_logic lab=VDD}
N 60 20 120 20 {lab=VSS}
C {devices/lab_pin.sym} 120 20 0 1 {name=l14 sig_type=std_logic lab=VSS}
N 60 -840 120 -840 {lab=vfb}
C {devices/lab_pin.sym} 120 -840 0 1 {name=l15 sig_type=std_logic lab=vfb}
N 60 -880 1620 -880 {lab=en_hvd}
N 1620 -880 1620 -830 {lab=en_hvd}
N 60 -800 300 -800 {lab=vabp}
N 300 -800 300 -380 {lab=vabp}
N 300 -380 1280 -380 {lab=vabp}
N 60 -760 840 -760 {lab=a}
N 840 -760 840 -560 {lab=a}
N 840 -560 910 -560 {lab=a}
N 60 -720 1460 -720 {lab=vcn2}
N 1460 -720 1460 -460 {lab=vcn2}
N 1460 -460 1480 -460 {lab=vcn2}
N 60 -680 1000 -680 {lab=b}
N 1000 -680 1000 -200 {lab=b}
N 1000 -200 2040 -200 {lab=b}
N 2040 -200 2040 -470 {lab=b}
N 2040 -470 2120 -470 {lab=b}
N 60 -640 260 -640 {lab=vabn}
N 260 -640 260 -320 {lab=vabn}
N 260 -320 1480 -320 {lab=vabn}
C {devices/lab_wire.sym} 1100 -380 0 1 {name=l16 sig_type=std_logic lab=vabp}
C {devices/lab_wire.sym} 1100 -320 0 1 {name=l17 sig_type=std_logic lab=vabn}
C {devices/lab_wire.sym} 1240 -720 0 1 {name=l18 sig_type=std_logic lab=vcn2}
C {devices/lab_wire.sym} 1200 -200 0 1 {name=l19 sig_type=std_logic lab=b}
C {symbols/pfet_06v0.sym} 400 -460 0 0 {name=RP2 L=1u W=6.5u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 420 -430 420 -380 {lab=vabp}
N 380 -460 360 -460 {lab=vabp}
N 360 -460 360 -410 {lab=vabp}
N 360 -410 420 -410 {lab=vabp}
N 420 -490 420 -520 {lab=dabp}
C {devices/lab_pin.sym} 420 -520 0 1 {name=l20 sig_type=std_logic lab=dabp}
N 420 -460 450 -460 {lab=dabp}
N 450 -460 450 -505 {lab=dabp}
N 450 -505 420 -505 {lab=dabp}
C {symbols/pfet_06v0.sym} 560 -460 0 0 {name=SABP L=0.7u W=1u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 580 -430 580 -380 {lab=vabp}
N 580 -490 580 -520 {lab=DVDD}
C {devices/lab_pin.sym} 580 -520 0 1 {name=l21 sig_type=std_logic lab=DVDD}
N 580 -460 610 -460 {lab=DVDD}
N 610 -460 610 -505 {lab=DVDD}
N 610 -505 580 -505 {lab=DVDD}
N 540 -460 480 -460 {lab=en_hvd}
N 480 -460 480 -880 {lab=en_hvd}
C {symbols/nfet_06v0.sym} 400 -260 0 0 {name=RN2 L=1u W=3.25u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 420 -290 420 -320 {lab=vabn}
N 380 -260 360 -260 {lab=vabn}
N 360 -260 360 -305 {lab=vabn}
N 360 -305 420 -305 {lab=vabn}
N 420 -230 420 -200 {lab=dabn}
C {devices/lab_pin.sym} 420 -200 0 1 {name=l22 sig_type=std_logic lab=dabn}
N 420 -260 450 -260 {lab=DVSS}
C {devices/lab_pin.sym} 450 -260 0 1 {name=l23 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0.sym} 560 -260 0 0 {name=SABN L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 580 -290 580 -320 {lab=vabn}
N 580 -230 580 -200 {lab=DVSS}
N 580 -200 610 -200 {lab=DVSS}
N 580 -260 610 -260 {lab=DVSS}
N 610 -260 610 -200 {lab=DVSS}
C {devices/lab_pin.sym} 610 -200 0 1 {name=l24 sig_type=std_logic lab=DVSS}
N 540 -260 480 -260 {lab=en_bdp}
N 480 -260 480 -140 {lab=en_bdp}
B 4 690 -670 990 -470 {dash=5 fill=false}
T {ADDED} 880 -662 0 0 0.3 0.3 {}
C {symbols/pfet_06v0.sym} 760 -600 0 0 {name=PIP L=0.7u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 760 -480 0 0 {name=PIN L=0.7u W=1u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 780 -630 780 -660 {lab=DVDD}
C {devices/lab_pin.sym} 780 -660 0 1 {name=l25 sig_type=std_logic lab=DVDD}
N 780 -600 810 -600 {lab=DVDD}
N 810 -600 810 -650 {lab=DVDD}
N 810 -650 780 -650 {lab=DVDD}
N 780 -450 780 -420 {lab=DVSS}
C {devices/lab_pin.sym} 780 -420 0 1 {name=l26 sig_type=std_logic lab=DVSS}
N 780 -480 810 -480 {lab=DVSS}
N 810 -480 810 -430 {lab=DVSS}
N 810 -430 780 -430 {lab=DVSS}
N 740 -600 720 -600 {lab=en_hvd}
N 720 -600 720 -480 {lab=en_hvd}
N 720 -480 740 -480 {lab=en_hvd}
N 720 -880 720 -600 {lab=en_hvd}
N 780 -570 780 -510 {lab=en_bdp}
N 780 -540 860 -540 {lab=en_bdp}
N 860 -540 860 -140 {lab=en_bdp}
C {devices/lab_wire.sym} 860 -260 0 1 {name=l27 sig_type=std_logic lab=en_bdp}
N 860 -500 940 -500 {lab=en_bdp}
N 940 -500 940 -520 {lab=en_bdp}
N 480 -140 1680 -140 {lab=en_bdp}
C {symbols/pfet_06v0.sym} 940 -540 1 1 {name=PS L=0.7u W=40u nf=5 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 940 -560 940 -580 {lab=DVDD}
N 940 -580 970 -580 {lab=DVDD}
N 970 -580 970 -620 {lab=DVDD}
C {devices/lab_pin.sym} 970 -620 0 1 {name=l28 sig_type=std_logic lab=DVDD}
B 4 1530 -860 1700 -600 {dash=5 fill=false}
T {ADDED} 1540 -910 0 0 0.3 0.3 {}
C {symbols/nfet_06v0.sym} 1600 -800 0 0 {name=PDH1 L=30u W=0.5u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
C {symbols/nfet_06v0.sym} 1600 -680 0 0 {name=PDH2 L=30u W=0.5u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1580 -800 1560 -800 {lab=en_hvd}
N 1560 -800 1560 -850 {lab=en_hvd}
N 1560 -850 1620 -850 {lab=en_hvd}
N 1580 -680 1560 -680 {lab=en_hvd}
N 1560 -680 1560 -800 {lab=en_hvd}
N 1620 -770 1620 -710 {lab=pdh}
C {devices/lab_wire.sym} 1620 -740 0 1 {name=l29 sig_type=std_logic lab=pdh}
N 1620 -650 1620 -620 {lab=DVSS}
N 1620 -620 1650 -620 {lab=DVSS}
N 1620 -800 1650 -800 {lab=DVSS}
N 1650 -800 1650 -620 {lab=DVSS}
N 1620 -680 1650 -680 {lab=DVSS}
C {devices/lab_pin.sym} 1650 -620 0 1 {name=l30 sig_type=std_logic lab=DVSS}
N 970 -560 2060 -560 {lab=ag}
N 2060 -560 2060 -310 {lab=ag}
N 2060 -310 2120 -310 {lab=ag}
C {devices/lab_wire.sym} 1200 -560 0 1 {name=l31 sig_type=std_logic lab=ag}
C {symbols/pfet_06v0.sym} 1100 -640 0 0 {name=SA L=0.7u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1120 -610 1120 -560 {lab=ag}
N 1120 -670 1120 -700 {lab=DVDD}
C {devices/lab_pin.sym} 1120 -700 0 1 {name=l32 sig_type=std_logic lab=DVDD}
N 1120 -640 1150 -640 {lab=DVDD}
N 1150 -640 1150 -690 {lab=DVDD}
N 1150 -690 1120 -690 {lab=DVDD}
N 1080 -640 1060 -640 {lab=en_hvd}
N 1060 -640 1060 -880 {lab=en_hvd}
C {symbols/pfet_06v0.sym} 1300 -380 0 0 {name=ABP L=1u W=8u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1320 -410 1320 -560 {lab=ag}
N 1320 -380 1350 -380 {lab=ag}
N 1350 -380 1350 -470 {lab=ag}
N 1350 -470 1320 -470 {lab=ag}
N 1320 -350 1320 -200 {lab=b}
C {symbols/nfet_06v0.sym} 1500 -460 0 0 {name=NCA L=1u W=8u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1520 -490 1520 -560 {lab=ag}
N 1520 -430 1520 -350 {lab=nda}
C {devices/lab_wire.sym} 1520 -390 0 1 {name=l33 sig_type=std_logic lab=nda}
N 1520 -460 1550 -460 {lab=DVSS}
C {devices/lab_pin.sym} 1550 -460 0 1 {name=l34 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0.sym} 1500 -320 0 0 {name=ABN L=1u W=4u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1520 -290 1520 -200 {lab=b}
N 1520 -320 1550 -320 {lab=DVSS}
C {devices/lab_pin.sym} 1550 -320 0 1 {name=l35 sig_type=std_logic lab=DVSS}
C {symbols/nfet_06v0.sym} 1700 -140 0 0 {name=SB L=0.7u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1720 -170 1720 -200 {lab=b}
N 1720 -110 1720 60 {lab=DVSS}
N 1720 -140 1750 -140 {lab=DVSS}
N 1750 -140 1750 -90 {lab=DVSS}
N 1750 -90 1720 -90 {lab=DVSS}
C {gf180_cm_io__asig_out.sym} 2300 -400 0 0 {name=Xpad}
N 2160 -540 2120 -540 {lab=b}
N 2160 -520 2120 -520 {lab=b}
N 2160 -480 2120 -480 {lab=b}
N 2160 -460 2120 -460 {lab=b}
N 2160 -440 2120 -440 {lab=b}
N 2160 -420 2120 -420 {lab=b}
N 2160 -400 2120 -400 {lab=ag}
N 2160 -380 2120 -380 {lab=ag}
N 2160 -360 2120 -360 {lab=ag}
N 2160 -320 2120 -320 {lab=ag}
N 2160 -300 2120 -300 {lab=ag}
N 2160 -280 2120 -280 {lab=ag}
N 2160 -260 2120 -260 {lab=ag}
N 2120 -760 2120 -420 {lab=b}
N 2120 -400 2120 -40 {lab=ag}
N 2160 -500 2080 -500 {lab=dabn}
C {devices/lab_pin.sym} 2080 -500 0 0 {name=l36 sig_type=std_logic lab=dabn}
N 2160 -340 2080 -340 {lab=dabp}
C {devices/lab_pin.sym} 2080 -340 0 0 {name=l37 sig_type=std_logic lab=dabp}
N 2440 -380 2480 -380 {lab=vfb}
C {devices/lab_pin.sym} 2480 -380 0 1 {name=l38 sig_type=std_logic lab=vfb}
N 2260 -580 2260 -600 {lab=DVDD}
C {devices/lab_pin.sym} 2260 -600 0 0 {name=l39 sig_type=std_logic lab=DVDD}
N 2340 -580 2340 -600 {lab=VDD}
C {devices/lab_pin.sym} 2340 -600 0 1 {name=l40 sig_type=std_logic lab=VDD}
N 2260 -220 2260 -200 {lab=DVSS}
C {devices/lab_pin.sym} 2260 -200 0 0 {name=l41 sig_type=std_logic lab=DVSS}
N 2340 -220 2340 -200 {lab=VSS}
C {devices/lab_pin.sym} 2340 -200 0 1 {name=l42 sig_type=std_logic lab=VSS}
N 2440 -420 2500 -420 {lab=pad}
N 2500 -420 2700 -420 {lab=pad}
N 2500 -760 2500 -40 {lab=pad}
C {symbols/cap_nmos_06v0_b.sym} 2200 -760 1 0 {name=CMB W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 2120 -760 2170 -760 {lab=b}
C {d2s_sp2k.sym} 2320 -760 0 1 {name=XSPB}
N 2230 -760 2240 -760 {lab=pb}
C {devices/lab_wire.sym} 2240 -760 0 0 {name=l43 sig_type=std_logic lab=pb}
N 2400 -760 2500 -760 {lab=pad}
N 2320 -840 2320 -1000 {lab=DVDD}
N 2320 -680 2320 -660 {lab=DVSS}
C {devices/lab_pin.sym} 2320 -660 0 1 {name=l44 sig_type=std_logic lab=DVSS}
C {symbols/cap_nmos_06v0_b.sym} 2200 -40 3 0 {name=CMA W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 2120 -40 2170 -40 {lab=ag}
C {d2s_sp2k.sym} 2320 -40 0 1 {name=XSPA}
N 2230 -40 2240 -40 {lab=pa}
C {devices/lab_wire.sym} 2240 -40 0 0 {name=l45 sig_type=std_logic lab=pa}
N 2400 -40 2500 -40 {lab=pad}
N 2320 -120 2320 -140 {lab=DVDD}
C {devices/lab_pin.sym} 2320 -140 0 1 {name=l46 sig_type=std_logic lab=DVDD}
N 2320 40 2320 60 {lab=DVSS}
