v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {gf180mcu_IOPadSingle2Diff: single-ended pad in, differential out, outp - outn = 2 (pad - vref), CM = vcm} 60 -1380 0 0 0.4 0.4 {}
T {Pad-frame cell on the ring rails DVDD / DVSS (5 V class); VDD only feeds the pad cell; VSS joins DVSS through the p-substrate (Rsub, 1 Ohm, LVS: open)} 60 -1335 0 0 0.25 0.25 {}
T {Xp = s2d_pad_in (gutted analog pad, clamp tie-offs), Xa = s2d_mpdda_pd (matched-pair DDA, gain 2), Xt = s2d_bias_tree (from iref), Xe = s2d_en (fail-safe enable on the ring)} 60 -1310 0 0 0.25 0.25 {}
T {drawn after the IHP sheet sg13cmos5l_IOPadSingle2Diff.sch (same arrangement: pad top left, buffer right, bias below); netlist: ../../netlist/source/gf180mcu_IOPadSingle2Diff.spice} 60 -1285 0 0 0.25 0.25 {}
T {en_3v3_b: not connected (the fail-safe enable makes en_b on the ring, s2d_en)} 200 -610 0 0 0.2 0.2 {}
N 100 -1180 520 -1180 {lab=VDD}
N 520 -1180 520 -1100 {lab=VDD}
N 600 -1220 600 -1100 {lab=DVDD}
N 100 -1000 460 -1000 {lab=pad}
N 520 -900 520 -220 {lab=VSS}
N 600 -900 600 -120 {lab=DVSS}
N 660 -1000 1400 -1000 {lab=ana}
N 1400 -1000 1400 -720 {lab=ana}
N 1400 -720 1460 -720 {lab=ana}
N 100 -760 1460 -760 {lab=vcm}
N 100 -680 1460 -680 {lab=vref}
N 700 -640 1460 -640 {lab=en_3v3}
N 1540 -1220 1540 -820 {lab=DVDD}
N 1520 -580 1520 -120 {lab=DVSS}
N 1740 -740 1780 -740 {lab=outp}
N 1780 -740 1780 -720 {lab=outp}
N 1780 -720 1900 -720 {lab=outp}
N 1740 -660 1780 -660 {lab=outn}
N 1780 -680 1780 -660 {lab=outn}
N 1780 -680 1900 -680 {lab=outn}
N 100 -600 180 -600 {lab=en_3v3_b}
N 700 -440 700 -320 {lab=en_3v3}
N 700 -320 800 -320 {lab=en_3v3}
N 700 -440 1140 -440 {lab=en_3v3}
N 1140 -360 1180 -360 {lab=en_3v3}
N 1000 -320 1100 -320 {lab=en_b}
N 1100 -320 1180 -320 {lab=en_b}
N 100 -520 1160 -520 {lab=iref}
N 1160 -480 1180 -480 {lab=iref}
N 900 -240 900 -120 {lab=DVSS}
N 1420 -460 1580 -460 {lab=vbp}
N 1420 -420 1600 -420 {lab=vbpc}
N 1420 -380 1640 -380 {lab=vbnc}
N 1420 -340 1660 -340 {lab=vbn}
N 100 -220 520 -220 {lab=VSS}
N 520 -140 520 -120 {lab=DVSS}
N 900 -1220 900 -400 {lab=DVDD}
N 1100 -620 1100 -320 {lab=en_b}
N 1100 -620 1460 -620 {lab=en_b}
N 1300 -120 1520 -120 {lab=DVSS}
N 100 -1220 600 -1220 {lab=DVDD}
N 1740 -720 1780 -720 {lab=outp}
N 1740 -680 1780 -680 {lab=outn}
N 100 -640 700 -640 {lab=en_3v3}
N 700 -640 700 -440 {lab=en_3v3}
N 1300 -1220 1540 -1220 {lab=DVDD}
N 600 -1220 900 -1220 {lab=DVDD}
N 900 -120 1300 -120 {lab=DVSS}
N 600 -120 900 -120 {lab=DVSS}
N 1580 -580 1580 -460 {lab=vbp}
N 1600 -580 1600 -420 {lab=vbpc}
N 1640 -580 1640 -380 {lab=vbnc}
N 1660 -580 1660 -340 {lab=vbn}
N 1160 -520 1160 -480 {lab=iref}
N 1140 -440 1140 -360 {lab=en_3v3}
N 1300 -260 1300 -120 {lab=DVSS}
N 900 -1220 1300 -1220 {lab=DVDD}
N 1300 -1220 1300 -540 {lab=DVDD}
N 100 -120 520 -120 {lab=DVSS}
N 520 -120 600 -120 {lab=DVSS}
N 520 -220 520 -200 {lab=VSS}
C {devices/iopin.sym} 100 -1220 0 1 {name=p_DVDD lab=DVDD}
C {devices/iopin.sym} 100 -120 0 1 {name=p_DVSS lab=DVSS}
C {devices/iopin.sym} 100 -1180 0 1 {name=p_VDD lab=VDD}
C {devices/iopin.sym} 100 -220 0 1 {name=p_VSS lab=VSS}
C {devices/iopin.sym} 100 -1000 0 1 {name=p_pad lab=pad}
C {devices/opin.sym} 1900 -720 0 0 {name=p_outp lab=outp}
C {devices/opin.sym} 1900 -680 0 0 {name=p_outn lab=outn}
C {devices/ipin.sym} 100 -760 0 0 {name=p_vcm lab=vcm}
C {devices/ipin.sym} 100 -680 0 0 {name=p_vref lab=vref}
C {devices/iopin.sym} 100 -520 0 1 {name=p_iref lab=iref}
C {devices/ipin.sym} 100 -640 0 0 {name=p_en_3v3 lab=en_3v3}
C {devices/ipin.sym} 100 -600 0 0 {name=p_en_3v3_b lab=en_3v3_b}
C {s2d_pad_in.sym} 560 -1000 0 0 {name=Xp}
C {devices/lab_pin.sym} 520 -880 0 1 {name=l1 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 600 -880 0 1 {name=l2 sig_type=std_logic lab=DVSS}
C {s2d_mpdda_pd.sym} 1600 -700 0 0 {name=Xa}
C {devices/lab_wire.sym} 1400 -1000 0 0 {name=l3 sig_type=std_logic lab=ana}
C {devices/lab_pin.sym} 1520 -560 0 1 {name=l4 sig_type=std_logic lab=DVSS}
C {devices/lab_pin.sym} 1100 -620 0 0 {name=l5 sig_type=std_logic lab=en_b}
C {s2d_en.sym} 900 -320 0 0 {name=Xe}
C {s2d_bias_tree.sym} 1300 -400 0 0 {name=Xt}
C {devices/lab_wire.sym} 1040 -320 0 0 {name=l6 sig_type=std_logic lab=en_b}
C {devices/lab_pin.sym} 900 -420 0 1 {name=l7 sig_type=std_logic lab=DVDD}
C {devices/lab_pin.sym} 1300 -560 0 1 {name=l8 sig_type=std_logic lab=DVDD}
C {devices/lab_wire.sym} 1480 -460 0 0 {name=l9 sig_type=std_logic lab=vbp}
C {devices/lab_wire.sym} 1480 -420 0 0 {name=l10 sig_type=std_logic lab=vbpc}
C {devices/lab_wire.sym} 1480 -380 0 0 {name=l11 sig_type=std_logic lab=vbnc}
C {devices/lab_wire.sym} 1480 -340 0 0 {name=l12 sig_type=std_logic lab=vbn}
C {devices/res.sym} 520 -170 2 0 {name=Rsub value=1 footprint=1206 device=resistor m=1 lvs_ignore=open}
C {title.sym} 160 -40 0 0 {name=l13 author="Christoph Maier"}
