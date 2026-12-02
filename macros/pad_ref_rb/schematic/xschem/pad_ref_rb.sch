v {xschem version=3.4.5 file_version=1.2}
C {devices/iopin.sym} 100 -580 0 1 {name=p0
lab=vdd}
C {devices/iopin.sym} 100 -100 0 1 {name=p1
lab=vss}
C {devices/ipin.sym} 100 -450 0 0 {name=p2
lab=iref}
C {devices/ipin.sym} 100 -470 0 0 {name=p_ivcm
lab=ivcm}
C {devices/opin.sym} 1760 -300 0 0 {name=p3
lab=vcm}
C {devices/opin.sym} 1760 -400 0 0 {name=p4
lab=vref}
C {devices/ipin.sym} 100 -430 0 0 {name=p5
lab=en}
C {devices/ipin.sym} 100 -410 0 0 {name=p6
lab=en_b}
G {}
K {}
V {}
S {}
F {}
E {}
N 500 -580 500 -490 {lab=vdd}
N 500 -350 500 -100 {lab=vss}
N 1000 -580 1000 -480 {lab=vdd}
N 1000 -320 1000 -100 {lab=vss}
N 1500 -580 1500 -470 {lab=vdd}
N 1500 -330 1500 -100 {lab=vss}
N 1000 -580 1500 -580 {lab=vdd}
N 1000 -100 1500 -100 {lab=vss}
N 100 -450 400 -450 {lab=iref}
N 100 -430 400 -430 {lab=en}
N 200 -410 400 -410 {lab=en_b}
N 600 -420 900 -420 {lab=vbp}
N 720 -400 900 -400 {lab=vbnc}
N 680 -540 680 -440 {lab=ni}
N 680 -540 1360 -540 {lab=ni}
N 1360 -540 1360 -430 {lab=ni}
N 1360 -430 1400 -430 {lab=ni}
N 720 -520 720 -400 {lab=vbnc}
N 720 -520 1340 -520 {lab=vbnc}
N 1340 -520 1340 -410 {lab=vbnc}
N 1340 -410 1400 -410 {lab=vbnc}
N 200 -410 200 -280 {lab=en_b}
N 860 -280 1380 -280 {lab=en_b}
N 1380 -390 1380 -280 {lab=en_b}
N 1380 -390 1400 -390 {lab=en_b}
N 860 -380 860 -280 {lab=en_b}
N 860 -380 900 -380 {lab=en_b}
N 1100 -400 1140 -400 {lab=vcm}
N 1140 -400 1140 -300 {lab=vcm}
N 100 -580 500 -580 {lab=vdd}
N 100 -100 500 -100 {lab=vss}
N 500 -580 1000 -580 {lab=vdd}
N 500 -100 1000 -100 {lab=vss}
N 600 -440 680 -440 {lab=ni}
N 600 -400 720 -400 {lab=vbnc}
N 100 -410 200 -410 {lab=en_b}
N 200 -280 860 -280 {lab=en_b}
N 1500 -100 1700 -100 {lab=vss}
N 1680 -300 1760 -300 {lab=vcm}
N 1720 -400 1760 -400 {lab=vref}
N 1700 -140 1700 -100 {lab=vss}
N 1720 -400 1720 -240 {lab=vref}
N 1600 -400 1720 -400 {lab=vref}
N 1680 -300 1680 -240 {lab=vcm}
N 1140 -300 1680 -300 {lab=vcm}
C {bias_tree_rb.sym} 500 -420 0 0 {name=Xt}
C {vcm_rb.sym} 1000 -400 0 0 {name=Xc}
C {vref_s2d_rb.sym} 1500 -400 0 0 {name=Xr}
C {bypass_rb.sym} 1700 -190 0 0 {name=Xb}
C {devices/lab_wire.sym} 800 -540 0 0 {name=l1
sig_type=std_logic
lab=ni}
C {devices/lab_wire.sym} 800 -520 0 0 {name=l2
sig_type=std_logic
lab=vbnc}
C {devices/lab_wire.sym} 800 -420 0 0 {name=l3
sig_type=std_logic
lab=vbp}
C {devices/title.sym} 160 -40 0 0 {name=l0
author="C. Maier (IHP) / g2-slot"}
N 870 -440 900 -440 {lab=ivcm}
C {devices/lab_pin.sym} 870 -440 0 0 {name=la_ivcm_870_440
sig_type=std_logic
lab=ivcm}
T {pad_ref_rb (gf180mcuD): replica bias of the pads, all on vdd_5v0: bias_tree_rb takes iref (5 uA) and makes ni / vbp / vbnc;} 60 -700 0 0 0.3 0.3 {}
T {vcm_rb makes vcm from ivcm (a second 5 uA leg) through RVCM; vref_s2d_rb makes vref; bypass_rb holds both.} 60 -674 0 0 0.3 0.3 {}
T {Ported from the hand-drawn IHP sheet (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, claude/c4-replica-bias)} 60 -648 0 0 0.3 0.3 {}
T {by scripts/g2slot/port_sheets.py: same placement and wiring, gf180 devices and sizes from macros/pad_ref_rb/netlist/source/pad_ref_rb.spice.} 60 -622 0 0 0.3 0.3 {}
