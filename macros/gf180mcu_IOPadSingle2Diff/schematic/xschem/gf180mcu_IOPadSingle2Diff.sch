v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {gf180mcu_IOPadSingle2Diff: PAD PART of the split input pad (input pair in the 75 um pad, owner 2026-12-03)} 60 -1400 0 0 0.4 0.4 {}
T {the gutted pad Xp (clamp tie-offs) and the four signal units A1 A2 F1 F2 of the DDA; the rest is s2d_slot, s2d_sys joins both (l2-input-pad SPLIT_PROPOSAL.md)} 60 -1355 0 0 0.25 0.25 {}
T {core-edge pins on the right: outn outp vref vbp vcm x y; Rsub: VSS to DVSS through the p-substrate (1 Ohm, LVS: open). Unsplit sheet: ../xschem_unsplit/} 60 -1330 0 0 0.25 0.25 {}
T {netlist: ../../netlist/source/gf180mcu_IOPadSingle2Diff.spice} 60 -1305 0 0 0.25 0.25 {}
C {devices/iopin.sym} 60 -1240 0 1 {name=p_DVDD lab=DVDD}
C {devices/iopin.sym} 60 -200 0 1 {name=p_DVSS lab=DVSS}
C {devices/iopin.sym} 60 -1220 0 1 {name=p_VDD lab=VDD}
C {devices/iopin.sym} 60 -280 0 1 {name=p_VSS lab=VSS}
C {devices/iopin.sym} 60 -620 0 1 {name=p_pad lab=pad}
C {devices/iopin.sym} 1800 -820 0 0 {name=p_outn lab=outn}
C {devices/iopin.sym} 1800 -840 0 0 {name=p_outp lab=outp}
C {devices/iopin.sym} 1800 -880 0 0 {name=p_vref lab=vref}
C {devices/iopin.sym} 1800 -1160 0 0 {name=p_vbp lab=vbp}
C {devices/iopin.sym} 1800 -860 0 0 {name=p_vcm lab=vcm}
C {devices/iopin.sym} 1800 -460 0 0 {name=p_x lab=x}
C {devices/iopin.sym} 1800 -440 0 0 {name=p_y lab=y}
C {s2d_pad_in.sym} 260 -620 0 0 {name=Xp}
N 60 -1220 220 -1220 {lab=VDD}
N 220 -1220 220.0 -720.0 {lab=VDD}
N 300.0 -720.0 300 -1240 {lab=DVDD}
N 60 -620 160.0 -620.0 {lab=pad}
N 60 -280 220 -280 {lab=VSS}
N 220 -280 220.0 -520.0 {lab=VSS}
N 300.0 -520.0 300 -200 {lab=DVSS}
C {devices/res.sym} 180 -250 2 0 {name=Rsub value=1 footprint=1206 device=resistor m=1 lvs_ignore=open}
N 180 -220 180 -200 {lab=DVSS}
N 60 -1240 1460 -1240 {lab=DVDD}
N 60 -200 1540 -200 {lab=DVSS}
N 640 -1160 1800 -1160 {lab=vbp}
C {unit_r2.sym} 600 -1060 0 0 {name=XA1}
N 560.0 -1140.0 560 -1240 {lab=DVDD}
N 640.0 -1140.0 640 -1160 {lab=vbp}
N 500.0 -1080.0 460 -1080 {lab=ana}
N 460 -1080 460 -900 {lab=ana}
N 500.0 -1040.0 480 -1040 {lab=vref}
N 480 -1040 480 -880 {lab=vref}
N 560.0 -980.0 560 -460 {lab=x}
N 600.0 -980.0 600 -440 {lab=y}
N 640.0 -980.0 640 -200 {lab=DVSS}
C {unit_r2.sym} 900 -1060 0 0 {name=XA2}
N 860.0 -1140.0 860 -1240 {lab=DVDD}
N 940.0 -1140.0 940 -1160 {lab=vbp}
N 800.0 -1080.0 760 -1080 {lab=ana}
N 760 -1080 760 -900 {lab=ana}
N 800.0 -1040.0 780 -1040 {lab=vref}
N 780 -1040 780 -880 {lab=vref}
N 860.0 -980.0 860 -460 {lab=x}
N 900.0 -980.0 900 -440 {lab=y}
N 940.0 -980.0 940 -200 {lab=DVSS}
C {unit_r2.sym} 1200 -1060 0 0 {name=XF1}
N 1160.0 -1140.0 1160 -1240 {lab=DVDD}
N 1240.0 -1140.0 1240 -1160 {lab=vbp}
N 1100.0 -1080.0 1060 -1080 {lab=vcm}
N 1060 -1080 1060 -860 {lab=vcm}
N 1100.0 -1040.0 1080 -1040 {lab=outp}
N 1080 -1040 1080 -840 {lab=outp}
N 1160.0 -980.0 1160 -460 {lab=x}
N 1200.0 -980.0 1200 -440 {lab=y}
N 1240.0 -980.0 1240 -200 {lab=DVSS}
C {unit_r2.sym} 1500 -1060 0 0 {name=XF2}
N 1460.0 -1140.0 1460 -1240 {lab=DVDD}
N 1540.0 -1140.0 1540 -1160 {lab=vbp}
N 1400.0 -1080.0 1360 -1080 {lab=outn}
N 1360 -1080 1360 -820 {lab=outn}
N 1400.0 -1040.0 1380 -1040 {lab=vcm}
N 1380 -1040 1380 -860 {lab=vcm}
N 1460.0 -980.0 1460 -460 {lab=x}
N 1500.0 -980.0 1500 -440 {lab=y}
N 1540.0 -980.0 1540 -200 {lab=DVSS}
N 360.0 -620.0 400 -620 {lab=ana}
N 400 -620 400 -900 {lab=ana}
N 400 -900 760 -900 {lab=ana}
C {devices/lab_wire.sym} 420 -900 0 0 {name=l1 sig_type=std_logic lab=ana}
N 480 -880 1800 -880 {lab=vref}
N 1060 -860 1800 -860 {lab=vcm}
N 1080 -840 1800 -840 {lab=outp}
N 1360 -820 1800 -820 {lab=outn}
N 560 -460 1800 -460 {lab=x}
N 600 -440 1800 -440 {lab=y}
C {unit_r2.sym} 2100 -1060 0 0 {name=XM1}
C {devices/lab_pin.sym} 2060 -980 0 1 {name=lm900 sig_type=std_logic lab=xc}
C {devices/lab_pin.sym} 2100 -980 0 1 {name=lm901 sig_type=std_logic lab=yc}
C {devices/lab_pin.sym} 2000 -1080 0 0 {name=lm902 sig_type=std_logic lab=outp}
C {devices/lab_pin.sym} 2000 -1040 0 0 {name=lm903 sig_type=std_logic lab=vcm}
C {devices/lab_pin.sym} 2060 -1140 0 1 {name=lm904 sig_type=std_logic lab=DVDD}
C {devices/lab_pin.sym} 2140 -980 0 1 {name=lm905 sig_type=std_logic lab=DVSS}
C {devices/lab_pin.sym} 2140 -1140 0 1 {name=lm906 sig_type=std_logic lab=vbp}
C {unit_r2.sym} 2400 -1060 0 0 {name=XM2}
C {devices/lab_pin.sym} 2360 -980 0 1 {name=lm907 sig_type=std_logic lab=xc}
C {devices/lab_pin.sym} 2400 -980 0 1 {name=lm908 sig_type=std_logic lab=yc}
C {devices/lab_pin.sym} 2300 -1080 0 0 {name=lm909 sig_type=std_logic lab=outn}
C {devices/lab_pin.sym} 2300 -1040 0 0 {name=lm910 sig_type=std_logic lab=vcm}
C {devices/lab_pin.sym} 2360 -1140 0 1 {name=lm911 sig_type=std_logic lab=DVDD}
C {devices/lab_pin.sym} 2440 -980 0 1 {name=lm912 sig_type=std_logic lab=DVSS}
C {devices/lab_pin.sym} 2440 -1140 0 1 {name=lm913 sig_type=std_logic lab=vbp}
C {devices/iopin.sym} 1800 -420 0 0 {name=p_xc lab=xc}
C {devices/iopin.sym} 1800 -400 0 0 {name=p_yc lab=yc}
T {XM1 XM2: the CMFB units, in the pad part since 13 Dec (owner: all six DDA units in one block in the pad's free left column); drains xc / yc go to s2d_slot} 1950 -1200 0 0 0.25 0.25 {}
