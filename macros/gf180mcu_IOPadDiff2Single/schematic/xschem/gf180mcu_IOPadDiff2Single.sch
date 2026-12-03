v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {gf180mcu_IOPadDiff2Single (split, cut G7): the PAD PART, in the 75 x 350 um pad frame (gf180_cm_io__asig_out)} 0 -1270 0 0 0.45 0.45 {}
T {Pad cell Xpad (10 PMOS fingers on a, 6 NMOS fingers on b, replica legs prep -> dabp / nrep -> dabn, pad resistors and diodes; ana = vfb, back to the slot).} 0 -1225 0 0 0.25 0.25 {}
T {CMA a -> pa and CMB pb -> b (cap_nmos_06v0_b 20u x 20u) behind the 2 kOhm stages XSPA / XSPB. Clamps: SA a -> DVDD on en_hvd, SB b -> DVSS on en_bd (both from the slot).} 0 -1200 0 0 0.25 0.25 {}
T {No device added: flattened d2s_sys = the unsplit pad 1:1 (scripts/check_split.py). The rest of the amplifier is in d2s_slot.} 0 -1175 0 0 0.25 0.25 {}
T {Owner's rule (G7 is fail-safe only under it): the slot's vdd_5v0 is on whenever DVDD is up. No keepers: enable 0 while the supplies change,} 0 -1150 0 0 0.25 0.25 {}
T {vdd_3v3 on before vdd_5v0, vdd_5v0 off before vdd_3v3. Core-edge pins at pad x 26 .. 56 um: en_hvd en_bd vfb dabp a dabn b.} 0 -1125 0 0 0.25 0.25 {}
T {Netlist reference: ../../netlist/source/gf180mcu_IOPadDiff2Single.spice (.subckt gf180mcu_IOPadDiff2Single); output stage as in the unsplit sheet (../xschem_unsplit).} 0 -1100 0 0 0.25 0.25 {}
C {devices/iopin.sym} 60 -1000 0 1 {name=p1 lab=DVDD}
C {devices/iopin.sym} 60 -960 0 1 {name=p2 lab=VDD}
C {devices/ipin.sym} 60 -880 0 0 {name=p3 lab=en_hvd}
C {devices/ipin.sym} 60 -840 0 0 {name=p4 lab=en_bd}
C {devices/iopin.sym} 60 -800 0 1 {name=p5 lab=vfb}
C {devices/iopin.sym} 60 -760 0 1 {name=p6 lab=dabp}
C {devices/ipin.sym} 60 -720 0 0 {name=p7 lab=a}
C {devices/iopin.sym} 60 -680 0 1 {name=p8 lab=dabn}
C {devices/ipin.sym} 60 -640 0 0 {name=p9 lab=b}
C {devices/iopin.sym} 60 20 0 1 {name=p10 lab=VSS}
C {devices/iopin.sym} 60 60 0 1 {name=p11 lab=DVSS}
C {devices/iopin.sym} 2700 -420 0 0 {name=p12 lab=pad}
N 60 -1000 2320 -1000 {lab=DVDD}
N 60 60 2320 60 {lab=DVSS}
N 60 -960 120 -960 {lab=VDD}
C {devices/lab_pin.sym} 120 -960 0 1 {name=l13 sig_type=std_logic lab=VDD}
N 60 20 120 20 {lab=VSS}
C {devices/lab_pin.sym} 120 20 0 1 {name=l14 sig_type=std_logic lab=VSS}
N 60 -800 120 -800 {lab=vfb}
C {devices/lab_pin.sym} 120 -800 0 1 {name=l15 sig_type=std_logic lab=vfb}
N 60 -760 120 -760 {lab=dabp}
C {devices/lab_pin.sym} 120 -760 0 1 {name=l16 sig_type=std_logic lab=dabp}
N 60 -680 120 -680 {lab=dabn}
C {devices/lab_pin.sym} 120 -680 0 1 {name=l17 sig_type=std_logic lab=dabn}
N 60 -880 1760 -880 {lab=en_hvd}
N 1760 -880 1760 -780 {lab=en_hvd}
N 1760 -780 1780 -780 {lab=en_hvd}
N 60 -840 1660 -840 {lab=en_bd}
N 1660 -840 1660 -580 {lab=en_bd}
N 1660 -580 1680 -580 {lab=en_bd}
N 60 -720 2040 -720 {lab=a}
N 2040 -720 2040 -310 {lab=a}
N 2040 -310 2120 -310 {lab=a}
N 60 -640 2000 -640 {lab=b}
N 2000 -640 2000 -470 {lab=b}
N 2000 -470 2120 -470 {lab=b}
C {devices/lab_wire.sym} 1200 -880 0 1 {name=l18 sig_type=std_logic lab=en_hvd}
C {devices/lab_wire.sym} 1200 -840 0 1 {name=l19 sig_type=std_logic lab=en_bd}
C {devices/lab_wire.sym} 1200 -720 0 1 {name=l20 sig_type=std_logic lab=a}
C {devices/lab_wire.sym} 1200 -640 0 1 {name=l21 sig_type=std_logic lab=b}
C {symbols/pfet_06v0.sym} 1800 -780 0 0 {name=SA L=0.7u W=2u nf=1 m=1 model=pfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1820 -750 1820 -720 {lab=a}
N 1820 -810 1820 -900 {lab=DVDD}
C {devices/lab_pin.sym} 1820 -900 0 1 {name=l22 sig_type=std_logic lab=DVDD}
N 1820 -780 1850 -780 {lab=DVDD}
N 1850 -780 1850 -830 {lab=DVDD}
N 1850 -830 1820 -830 {lab=DVDD}
C {symbols/nfet_06v0.sym} 1700 -580 0 0 {name=SB L=0.7u W=2u nf=1 m=1 model=nfet_06v0 spiceprefix=X ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0}
N 1720 -610 1720 -640 {lab=b}
N 1720 -550 1720 -520 {lab=DVSS}
C {devices/lab_pin.sym} 1720 -520 0 1 {name=l23 sig_type=std_logic lab=DVSS}
N 1720 -580 1750 -580 {lab=DVSS}
N 1750 -580 1750 -530 {lab=DVSS}
N 1750 -530 1720 -530 {lab=DVSS}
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
N 2160 -500 2080 -500 {lab=dabn}
C {devices/lab_pin.sym} 2080 -500 0 0 {name=l24 sig_type=std_logic lab=dabn}
N 2160 -340 2080 -340 {lab=dabp}
C {devices/lab_pin.sym} 2080 -340 0 0 {name=l25 sig_type=std_logic lab=dabp}
N 2440 -380 2480 -380 {lab=vfb}
C {devices/lab_pin.sym} 2480 -380 0 1 {name=l26 sig_type=std_logic lab=vfb}
N 2260 -580 2260 -600 {lab=DVDD}
C {devices/lab_pin.sym} 2260 -600 0 0 {name=l27 sig_type=std_logic lab=DVDD}
N 2340 -580 2340 -600 {lab=VDD}
C {devices/lab_pin.sym} 2340 -600 0 1 {name=l28 sig_type=std_logic lab=VDD}
N 2260 -220 2260 -200 {lab=DVSS}
C {devices/lab_pin.sym} 2260 -200 0 0 {name=l29 sig_type=std_logic lab=DVSS}
N 2340 -220 2340 -200 {lab=VSS}
C {devices/lab_pin.sym} 2340 -200 0 1 {name=l30 sig_type=std_logic lab=VSS}
N 2440 -420 2500 -420 {lab=pad}
N 2500 -420 2700 -420 {lab=pad}
N 2500 -760 2500 -40 {lab=pad}
C {symbols/cap_nmos_06v0_b.sym} 2200 -760 1 0 {name=CMB W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 2120 -760 2170 -760 {lab=b}
C {d2s_sp2k.sym} 2320 -760 0 1 {name=XSPB}
N 2230 -760 2240 -760 {lab=pb}
C {devices/lab_wire.sym} 2240 -760 0 0 {name=l31 sig_type=std_logic lab=pb}
N 2400 -760 2500 -760 {lab=pad}
N 2320 -840 2320 -1000 {lab=DVDD}
N 2320 -680 2320 -660 {lab=DVSS}
C {devices/lab_pin.sym} 2320 -660 0 1 {name=l32 sig_type=std_logic lab=DVSS}
C {symbols/cap_nmos_06v0_b.sym} 2200 -40 3 0 {name=CMA W=20u L=20u model=cap_nmos_06v0_b spiceprefix=X m=1}
N 2120 -40 2170 -40 {lab=a}
C {d2s_sp2k.sym} 2320 -40 0 1 {name=XSPA}
N 2230 -40 2240 -40 {lab=pa}
C {devices/lab_wire.sym} 2240 -40 0 0 {name=l33 sig_type=std_logic lab=pa}
N 2400 -40 2500 -40 {lab=pad}
N 2320 -120 2320 -140 {lab=DVDD}
C {devices/lab_pin.sym} 2320 -140 0 1 {name=l34 sig_type=std_logic lab=DVDD}
N 2320 40 2320 60 {lab=DVSS}
