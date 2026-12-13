v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {s2d_sys: the split input pad for simulation (pad part + slot part), the 12 pins of the unsplit pad} 60 -1160 0 0 0.4 0.4 {}
T {Xpad = gf180mcu_IOPadSingle2Diff (pad part, in the pad frame), Xslot = s2d_slot (slot part); vdd = DVDD, vss = DVSS. No layout cell (sheet only).} 60 -1115 0 0 0.25 0.25 {}
T {the seven core-edge signals run straight across; flattened, this equals the unsplit amplifier device by device (scripts/check_split.py --sheet)} 60 -1090 0 0 0.25 0.25 {}
C {devices/iopin.sym} 60 -1000 0 1 {name=p_DVDD lab=DVDD}
C {devices/iopin.sym} 60 -40 0 1 {name=p_DVSS lab=DVSS}
C {devices/iopin.sym} 60 -960 0 1 {name=p_VDD lab=VDD}
C {devices/iopin.sym} 60 -80 0 1 {name=p_VSS lab=VSS}
C {devices/iopin.sym} 60 -500 0 1 {name=p_pad lab=pad}
C {devices/opin.sym} 1600 -840 0 0 {name=p_outp lab=outp}
C {devices/opin.sym} 1600 -820 0 0 {name=p_outn lab=outn}
C {devices/ipin.sym} 60 -280 0 0 {name=p_vcm lab=vcm}
C {devices/ipin.sym} 60 -860 0 0 {name=p_vref lab=vref}
C {devices/iopin.sym} 60 -240 0 1 {name=p_iref lab=iref}
C {devices/ipin.sym} 60 -200 0 0 {name=p_en_3v3 lab=en_3v3}
C {devices/ipin.sym} 60 -160 0 0 {name=p_en_3v3_b lab=en_3v3_b}
C {gf180mcu_IOPadSingle2Diff.sym} 500 -500 0 0 {name=Xpad}
C {s2d_slot.sym} 1100 -500 0 0 {name=Xslot}
N 60 -1000 1100 -1000 {lab=DVDD}
N 60 -960 460 -960 {lab=VDD}
N 460.0 -680.0 460 -960 {lab=VDD}
N 540.0 -680.0 540 -1000 {lab=DVDD}
N 1100.0 -680.0 1100 -1000 {lab=DVDD}
N 60 -80 460 -80 {lab=VSS}
N 460 -80 460.0 -320.0 {lab=VSS}
N 60 -40 1160 -40 {lab=DVSS}
N 540.0 -320.0 540 -40 {lab=DVSS}
N 1160.0 -320.0 1160 -40 {lab=DVSS}
N 60 -500 320.0 -500.0 {lab=pad}
N 680.0 -620.0 920.0 -620.0 {lab=outn}
N 680.0 -580.0 920.0 -580.0 {lab=outp}
N 680.0 -500.0 920.0 -500.0 {lab=vbp}
N 680.0 -460.0 920.0 -460.0 {lab=vcm}
N 680.0 -420.0 920.0 -420.0 {lab=x}
N 680.0 -380.0 920.0 -380.0 {lab=y}
N 740 -580 740 -840 {lab=outp}
N 740 -840 1600 -840 {lab=outp}
N 760 -620 760 -820 {lab=outn}
N 760 -820 1600 -820 {lab=outn}
N 60 -860 700 -860 {lab=vref}
N 700 -860 700 -540 {lab=vref}
N 700 -540 680.0 -540.0 {lab=vref}
N 700 -540 920 -540 {lab=vref}
N 60 -280 780 -280 {lab=vcm}
N 780 -280 780 -460 {lab=vcm}
N 60 -240 1000 -240 {lab=iref}
N 1000 -240 1000.0 -320.0 {lab=iref}
N 60 -200 1040 -200 {lab=en_3v3}
N 1040 -200 1040.0 -320.0 {lab=en_3v3}
N 60 -160 1080 -160 {lab=en_3v3_b}
N 1080 -160 1080.0 -320.0 {lab=en_3v3_b}
C {devices/lab_wire.sym} 820 -500.0 0 0 {name=l1 sig_type=std_logic lab=vbp}
C {devices/lab_wire.sym} 820 -420.0 0 0 {name=l2 sig_type=std_logic lab=x}
C {devices/lab_wire.sym} 820 -380.0 0 0 {name=l3 sig_type=std_logic lab=y}
C {devices/lab_pin.sym} 620 -320 0 1 {name=lxc1 sig_type=std_logic lab=xc}
C {devices/lab_pin.sym} 580 -320 0 1 {name=lyc1 sig_type=std_logic lab=yc}
C {devices/lab_pin.sym} 1200 -320 0 1 {name=lxc2 sig_type=std_logic lab=xc}
C {devices/lab_pin.sym} 1240 -320 0 1 {name=lyc2 sig_type=std_logic lab=yc}
