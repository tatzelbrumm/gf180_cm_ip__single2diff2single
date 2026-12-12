v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {s16_ls5 (gf180mcuD): one 3.3 V -> vdd_5v0 enable bit with true and complementary outputs.} 60 -1100 0 0 0.3 0.3 {}
T {level_shift_5v (harness cell, R. T. Edwards) wired inverted: in_p = NOT bit, in_n = bit, so the latch's power-up state means 'bit off'.} 60 -1094 0 0 0.3 0.3 {}
T {OPEN OWNER DECISION: with vdd_3v3 off the latch node floats (held 'on' after 3.3 V loss; mid-supply or 'on' after some power-ups;} 60 -1068 0 0 0.3 0.3 {}
T {up to 4 mA at -40 C; SUMMARY section 8). Proposed: a weak keeper (4 x pfet_06v0 0.5/50 um in series from vdd5 to the latch's} 60 -1042 0 0 0.3 0.3 {}
T {S1_N node, 50 .. 578 nA per on-bit; not drawn) or ls_up_fs. Decision pending.} 60 -996 0 0 0.3 0.3 {}
N 100 -760 120 -760 {lab=in}
N 530 -940 530 -920 {lab=vdd5}
N 60 -880 180 -880 {lab=vdd3}
N 180 -720 180 -700 {lab=vss}
N 60 -700 180 -700 {lab=vss}
N 240 -760 260 -760 {lab=in_b}
N 260 -800 260 -760 {lab=in_b}
N 260 -800 280 -800 {lab=in_b}
N 100 -820 100 -760 {lab=in}
N 100 -820 280 -820 {lab=in}
N 60 -820 100 -820 {lab=in}
N 460 -880 460 -820 {lab=out_b}
N 460 -880 480 -880 {lab=out_b}
N 430 -820 460 -820 {lab=out_b}
N 180 -700 530 -700 {lab=vss}
N 460 -820 640 -820 {lab=out_b}
N 600 -880 640 -880 {lab=out}
N 60 -940 530 -940 {lab=vdd5}
N 180 -880 180 -800 {lab=vdd3}
N 530 -840 530 -700 {lab=vss}
C {devices/iopin.sym} 60 -880 0 1 {name=p_vdd3
lab=vdd3}
C {devices/iopin.sym} 60 -940 0 1 {name=p_vdd5
lab=vdd5}
C {devices/iopin.sym} 60 -700 0 1 {name=p_vss
lab=vss}
C {devices/ipin.sym} 60 -820 0 0 {name=p_in
lab=in}
C {devices/opin.sym} 640 -880 0 0 {name=p_out
lab=out}
C {devices/opin.sym} 640 -820 0 0 {name=p_out_b
lab=out_b}
C {glue/std_inv_2/schematic/xschem/std_inv_2.sym} 180 -750 0 0 {name=XI}
C {glue/level_shift_5v/schematic/xschem/level_shift_5v.sym} 430 -780 0 0 {name=XL
vdd=vdd5
vss=vss}
C {glue/hv_inv_1/schematic/xschem/hv_inv_1.sym} 540 -880 0 0 {name=XO}
C {devices/lab_pin.sym} 530 -700 0 1 {name=ls3
sig_type=std_logic
lab=vss}
C {devices/lab_wire.sym} 260 -760 0 1 {name=lw3
sig_type=std_logic
lab=in_b}
C {devices/lab_pin.sym} 460 -820 0 0 {name=l5
sig_type=std_logic
lab=out_b}
C {devices/lab_pin.sym} 530 -940 0 1 {name=ls9
sig_type=std_logic
lab=vdd5}
C {devices/title.sym} 160 -650 0 0 {name=l0
author="g2-slot (style of the IHP sheets)"}
