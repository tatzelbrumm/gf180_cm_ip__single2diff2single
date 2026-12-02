v {xschem version=3.4.5 file_version=1.2}
C {devices/iopin.sym} 60 -900 0 1 {name=p_vdd3
lab=vdd3}
C {devices/iopin.sym} 60 -880 0 1 {name=p_vdd5
lab=vdd5}
C {devices/iopin.sym} 60 -860 0 1 {name=p_vss
lab=vss}
C {devices/ipin.sym} 60 -840 0 0 {name=p_in
lab=in}
C {devices/opin.sym} 1660 -900 0 0 {name=p_out
lab=out}
C {devices/opin.sym} 1660 -880 0 0 {name=p_out_b
lab=out_b}
C {std_inv_2.sym} 360 -900 0 0 {name=XI}
C {level_shift_5v.sym} 780 -870 0 0 {name=XL
vdd=vdd5
vss=vss}
C {hv_inv_1.sym} 1200 -840 0 0 {name=XO}
N 360 -950 360 -970 {lab=vdd3}
N 360 -850 360 -830 {lab=vss}
N 1190 -800 1190 -780 {lab=vss}
N 300 -910 280 -910 {lab=in}
N 630 -910 610 -910 {lab=in}
N 420 -910 460 -910 {lab=in_b}
N 460 -910 460 -890 {lab=in_b}
N 460 -890 630 -890 {lab=in_b}
N 780 -910 800 -910 {lab=out_b}
N 1140 -840 1120 -840 {lab=out_b}
N 1190 -880 1190 -900 {lab=vdd5}
N 1260 -840 1300 -840 {lab=out}
N 1300 -900 1300 -840 {lab=out}
N 1300 -900 1660 -900 {lab=out}
C {devices/lab_pin.sym} 360 -970 0 1 {name=ls1
sig_type=std_logic
lab=vdd3}
C {devices/lab_pin.sym} 360 -830 0 1 {name=ls2
sig_type=std_logic
lab=vss}
C {devices/lab_pin.sym} 1190 -780 0 1 {name=ls3
sig_type=std_logic
lab=vss}
C {devices/lab_pin.sym} 280 -910 0 0 {name=l1
sig_type=std_logic
lab=in}
C {devices/lab_pin.sym} 610 -910 0 0 {name=l2
sig_type=std_logic
lab=in}
C {devices/lab_pin.sym} 800 -910 0 1 {name=l3
sig_type=std_logic
lab=out_b}
C {devices/lab_pin.sym} 1120 -840 0 0 {name=l4
sig_type=std_logic
lab=out_b}
C {devices/lab_pin.sym} 1190 -900 0 1 {name=ls8
sig_type=std_logic
lab=vdd5}
T {s16_ls5 (gf180mcuD): one 3.3 V -> vdd_5v0 enable bit with true and complementary outputs.} 60 -1210 0 0 0.3 0.3 {}
T {level_shift_5v (harness cell, R. T. Edwards) wired inverted: in_p = NOT bit, in_n = bit, so the latch's power-up state means 'bit off'.} 60 -1184 0 0 0.3 0.3 {}
T {OPEN OWNER DECISION: with vdd_3v3 off the latch node floats (held 'on' after 3.3 V loss; mid-supply or 'on' after some power-ups;} 60 -1158 0 0 0.3 0.3 {}
T {up to 4 mA at -40 C; SUMMARY section 8). Proposed: a weak keeper (4 x pfet_06v0 0.5/50 um in series from vdd5 to the latch's} 60 -1132 0 0 0.3 0.3 {}
T {S1_N node, 50 .. 578 nA per on-bit; not drawn) or ls_up_fs. Decision pending.} 60 -1106 0 0 0.3 0.3 {}
C {devices/title.sym} 160 -650 0 0 {name=l0
author="g2-slot (style of the IHP sheets)"}
