v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {gf180mcu_IOPadSingle2Diff: single-ended pad in, differential out, outp - outn = 2 (pad - vref), CM = vcm} 60 -1100 0 0 0.4 0.4 {}
T {Pad-frame cell on the ring rails DVDD / DVSS (5 V class); VDD only feeds the pad cell; VSS joins DVSS through the p-substrate (Rsub, 1 Ohm, LVS: open)} 60 -1055 0 0 0.25 0.25 {}
T {Xp = s2d_pad_in (gutted analog pad, clamp tie-offs), Xa = s2d_mpdda_pd (matched-pair DDA, gain 2), Xt = s2d_bias_tree (from iref), Xe = s2d_en (fail-safe enable on the ring)} 60 -1030 0 0 0.25 0.25 {}
T {drawn after the IHP sheet sg13cmos5l_IOPadSingle2Diff.sch (same arrangement: pad top left, buffer right, bias below); netlist: ../../netlist/source/gf180mcu_IOPadSingle2Diff.spice} 60 -1005 0 0 0.25 0.25 {}
C {devices/iopin.sym} 100 -940 0 1 {name=p_DVDD lab=DVDD}
C {devices/iopin.sym} 100 160 0 1 {name=p_DVSS lab=DVSS}
C {devices/iopin.sym} 100 -900 0 1 {name=p_VDD lab=VDD}
C {devices/iopin.sym} 100 80 0 1 {name=p_VSS lab=VSS}
C {devices/iopin.sym} 100 -720 0 1 {name=p_pad lab=pad}
C {devices/opin.sym} 1900 -440 0 0 {name=p_outp lab=outp}
C {devices/opin.sym} 1900 -400 0 0 {name=p_outn lab=outn}
C {devices/ipin.sym} 100 -480 0 0 {name=p_vcm lab=vcm}
C {devices/ipin.sym} 100 -400 0 0 {name=p_vref lab=vref}
C {devices/iopin.sym} 100 -240 0 1 {name=p_iref lab=iref}
C {devices/ipin.sym} 100 -360 0 0 {name=p_en_3v3 lab=en_3v3}
C {devices/ipin.sym} 100 -320 0 0 {name=p_en_3v3_b lab=en_3v3_b}
N 100 -940 1540 -940 {lab=DVDD}
N 100 -900 520 -900 {lab=VDD}
N 100 160 1300 160 {lab=DVSS}
C {s2d_pad_in.sym} 560 -720 0 0 {name=Xp}
N 520.0 -820.0 520 -900 {lab=VDD}
N 600.0 -820.0 600 -940 {lab=DVDD}
N 100 -720 460.0 -720.0 {lab=pad}
N 520.0 -620.0 520 -600 {lab=VSS}
C {devices/lab_pin.sym} 520 -600 0 1 {name=l1 sig_type=std_logic lab=VSS}
N 600.0 -620.0 600 -600 {lab=DVSS}
C {devices/lab_pin.sym} 600 -600 0 1 {name=l2 sig_type=std_logic lab=DVSS}
C {s2d_mpdda_pd.sym} 1600 -420 0 0 {name=Xa}
N 660.0 -720.0 1400 -720 {lab=ana}
N 1400 -720 1400 -440 {lab=ana}
N 1400 -440 1460.0 -440.0 {lab=ana}
C {devices/lab_wire.sym} 900 -720 0 0 {name=l3 sig_type=std_logic lab=ana}
N 100 -480 1460.0 -480.0 {lab=vcm}
N 100 -400 1460.0 -400.0 {lab=vref}
N 100 -360 1460.0 -360.0 {lab=en_3v3}
N 1540.0 -540.0 1540 -940 {lab=DVDD}
N 1520.0 -300.0 1520 -280 {lab=DVSS}
C {devices/lab_pin.sym} 1520 -280 0 1 {name=l4 sig_type=std_logic lab=DVSS}
N 1460.0 -340.0 1420 -340 {lab=en_b}
C {devices/lab_pin.sym} 1420 -340 0 0 {name=l5 sig_type=std_logic lab=en_b}
N 1740.0 -460.0 1780 -460 {lab=outp}
N 1780 -460 1780 -440 {lab=outp}
N 1740.0 -440.0 1900 -440 {lab=outp}
N 1740.0 -380.0 1780 -380 {lab=outn}
N 1780 -380 1780 -400 {lab=outn}
N 1740.0 -400.0 1900 -400 {lab=outn}
N 100 -320 180 -320 {lab=en_3v3_b}
T {en_3v3_b: not connected (the fail-safe enable makes en_b on the ring, s2d_en)} 200 -330 0 0 0.2 0.2 {}
C {s2d_en.sym} 900 -40 0 0 {name=Xe}
C {s2d_bias_tree.sym} 1300 -40 0 0 {name=Xt}
N 700 -360 700 -40 {lab=en_3v3}
N 700 -40 800.0 -40.0 {lab=en_3v3}
N 700 -160 1140 -160 {lab=en_3v3}
N 1140 -160 1140 0 {lab=en_3v3}
N 1140 0 1180.0 0.0 {lab=en_3v3}
N 1000.0 -40.0 1100 -40 {lab=en_b}
N 1100 -40 1100 40 {lab=en_b}
N 1100 40 1180.0 40.0 {lab=en_b}
C {devices/lab_wire.sym} 1040 -40 0 0 {name=l6 sig_type=std_logic lab=en_b}
N 100 -240 1160 -240 {lab=iref}
N 1160 -240 1160 -120 {lab=iref}
N 1160 -120 1180.0 -120.0 {lab=iref}
N 900.0 -120.0 900 -140 {lab=DVDD}
C {devices/lab_pin.sym} 900 -140 0 1 {name=l7 sig_type=std_logic lab=DVDD}
N 1300.0 -180.0 1300 -200 {lab=DVDD}
C {devices/lab_pin.sym} 1300 -200 0 1 {name=l8 sig_type=std_logic lab=DVDD}
N 900.0 40.0 900 160 {lab=DVSS}
N 1300.0 100.0 1300 160 {lab=DVSS}
N 1420.0 -100.0 1580 -100.0 {lab=vbp}
N 1580 -100.0 1580.0 -300.0 {lab=vbp}
C {devices/lab_wire.sym} 1480.0 -100.0 0 0 {name=l9 sig_type=std_logic lab=vbp}
N 1420.0 -60.0 1600 -60.0 {lab=vbpc}
N 1600 -60.0 1600.0 -300.0 {lab=vbpc}
C {devices/lab_wire.sym} 1480.0 -60.0 0 0 {name=l10 sig_type=std_logic lab=vbpc}
N 1420.0 -20.0 1640 -20.0 {lab=vbnc}
N 1640 -20.0 1640.0 -300.0 {lab=vbnc}
C {devices/lab_wire.sym} 1480.0 -20.0 0 0 {name=l11 sig_type=std_logic lab=vbnc}
N 1420.0 20.0 1660 20.0 {lab=vbn}
N 1660 20.0 1660.0 -300.0 {lab=vbn}
C {devices/lab_wire.sym} 1480.0 20.0 0 0 {name=l12 sig_type=std_logic lab=vbn}
C {devices/res.sym} 300 110 2 0 {name=Rsub value=1 footprint=1206 device=resistor m=1 lvs_ignore=open}
N 100 80 300 80 {lab=VSS}
N 300 140 300 160 {lab=DVSS}
