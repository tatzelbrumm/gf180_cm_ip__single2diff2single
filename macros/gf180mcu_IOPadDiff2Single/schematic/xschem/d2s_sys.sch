v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {d2s_sys: the split output pad = slot part d2s_slot (Xslot) + pad part gf180mcu_IOPadDiff2Single (Xpad), the 11 pins of the unsplit pad} 0 -560 0 0 0.45 0.45 {}
T {For simulation and the deck only (the project top places the two parts itself: Xpad in the pad frame, Xslot = XD2S in slot_16).} 0 -515 0 0 0.25 0.25 {}
T {Pins as the unsplit gf180mcu_IOPadDiff2Single (same symbol geometry): DVDD / DVSS = vdd_5v0 / vss_5v0 (slot vdd / vss), VDD = vdd_3v3 (slot vdd3), en_3v3 / en_3v3_b as in the deck.} 0 -490 0 0 0.25 0.25 {}
T {scripts/check_split.py --sheet: flattened d2s_sys = the unsplit pad + the five devices the split adds (XPIP XPIN XPDH1 XPDH2 XPS in Xpad).} 0 -465 0 0 0.25 0.25 {}
T {Netlist reference: ../../netlist/source/d2s_sys.spice (.subckt d2s_sys); output stage as in the unsplit sheet (../xschem_unsplit).} 0 -440 0 0 0.25 0.25 {}
C {d2s_slot.sym} 400 0 0 0 {name=Xslot}
C {gf180mcu_IOPadDiff2Single.sym} 840 0 0 0 {name=Xpad}
N 580 -120 660 -120 {lab=en_hvd}
C {devices/lab_wire.sym} 620 -120 0 1 {name=l1 sig_type=std_logic lab=en_hvd}
N 580 -80 660 -80 {lab=vfb}
C {devices/lab_wire.sym} 620 -80 0 1 {name=l2 sig_type=std_logic lab=vfb}
N 580 -40 660 -40 {lab=vabp}
C {devices/lab_wire.sym} 620 -40 0 1 {name=l3 sig_type=std_logic lab=vabp}
N 580 0 660 0 {lab=a}
C {devices/lab_wire.sym} 620 0 0 1 {name=l4 sig_type=std_logic lab=a}
N 580 40 660 40 {lab=vcn2}
C {devices/lab_wire.sym} 620 40 0 1 {name=l5 sig_type=std_logic lab=vcn2}
N 580 80 660 80 {lab=b}
C {devices/lab_wire.sym} 620 80 0 1 {name=l6 sig_type=std_logic lab=b}
N 580 120 660 120 {lab=vabn}
C {devices/lab_wire.sym} 620 120 0 1 {name=l7 sig_type=std_logic lab=vabn}
C {devices/ipin.sym} 60 -100 0 0 {name=p8 lab=vinp}
N 60 -100 220 -100 {lab=vinp}
C {devices/ipin.sym} 60 -60 0 0 {name=p9 lab=vinn}
N 60 -60 220 -60 {lab=vinn}
C {devices/ipin.sym} 60 -20 0 0 {name=p10 lab=vref}
N 60 -20 220 -20 {lab=vref}
C {devices/iopin.sym} 60 20 0 1 {name=p11 lab=iref}
N 60 20 220 20 {lab=iref}
C {devices/ipin.sym} 60 60 0 0 {name=p12 lab=en_3v3}
N 60 60 220 60 {lab=en_3v3}
C {devices/ipin.sym} 60 100 0 0 {name=p13 lab=en_3v3_b}
N 60 100 220 100 {lab=en_3v3_b}
C {devices/iopin.sym} 60 -300 0 1 {name=p14 lab=DVDD}
C {devices/iopin.sym} 60 -260 0 1 {name=p15 lab=VDD}
C {devices/iopin.sym} 60 260 0 1 {name=p16 lab=DVSS}
C {devices/iopin.sym} 60 300 0 1 {name=p17 lab=VSS}
C {devices/iopin.sym} 1160 0 0 0 {name=p18 lab=pad}
N 60 -300 800 -300 {lab=DVDD}
N 800 -300 800 -180 {lab=DVDD}
N 360 -300 360 -180 {lab=DVDD}
N 60 -260 440 -260 {lab=VDD}
N 440 -260 440 -180 {lab=VDD}
N 440 -260 880 -260 {lab=VDD}
N 880 -260 880 -180 {lab=VDD}
N 60 260 800 260 {lab=DVSS}
N 800 260 800 180 {lab=DVSS}
N 360 260 360 180 {lab=DVSS}
N 60 300 880 300 {lab=VSS}
N 880 300 880 180 {lab=VSS}
N 1020 0 1160 0 {lab=pad}
