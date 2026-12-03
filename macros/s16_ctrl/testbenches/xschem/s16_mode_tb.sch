v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {s16_mode_tb: Mode decoder alone: all 256 input combinations, output levels, static current.} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = s16_mode on vdd3. The eight inputs count through 0..255 (enable = bit 0, d0..d6 = bits 1..7), 100 ns per state; outputs are sampled 80 ns into each state and compared with the decoder equations of s16_ctrl.spice.} -80 -1840 0 0 0.33 0.33 {}
T {Static current: a second case replaces the inputs by behavioural sources decoding a DC sweep 0..255 (true operating points).} -80 -1804 0 0 0.33 0.33 {}
T {No stand-in (ideal logic sources).} -80 -1768 0 0 0.33 0.33 {}
C {s16_mode.sym} 1860 -900 0 0 {name=x1}
N -80 -220 3280 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=Vvdd3
value="dc \{v3\}"}
N 0 -330 0 -1500 {lab=vdd3}
N 0 -270 0 -220 {lab=GND}
N 0 -1500 1860 -1500 {lab=vdd3}
C {devices/lab_pin.sym} 0 -1500 0 0 {name=l2
sig_type=std_logic lab=vdd3}
N 1860 -1020 1860 -1500 {lab=vdd3}
N 1860 -780 1860 -220 {lab=GND}
C {devices/vsource.sym} 240 -300 0 0 {name=Venable
value="pulse(0 \{v3\} 100n 1n 1n 98n 200n)"}
N 240 -270 240 -220 {lab=GND}
N 240 -330 240 -980 {lab=enable}
N 240 -980 1760 -980 {lab=enable}
C {devices/lab_pin.sym} 240 -980 0 0 {name=l3
sig_type=std_logic lab=enable}
C {devices/vsource.sym} 400 -300 0 0 {name=Vd0
value="pulse(0 \{v3\} 200n 1n 1n 198n 400n)"}
N 400 -270 400 -220 {lab=GND}
N 400 -330 400 -960 {lab=d0}
N 400 -960 1760 -960 {lab=d0}
C {devices/lab_pin.sym} 400 -960 0 0 {name=l4
sig_type=std_logic lab=d0}
C {devices/vsource.sym} 560 -300 0 0 {name=Vd1
value="pulse(0 \{v3\} 400n 1n 1n 398n 800n)"}
N 560 -270 560 -220 {lab=GND}
N 560 -330 560 -940 {lab=d1}
N 560 -940 1760 -940 {lab=d1}
C {devices/lab_pin.sym} 560 -940 0 0 {name=l5
sig_type=std_logic lab=d1}
C {devices/vsource.sym} 720 -300 0 0 {name=Vd2
value="pulse(0 \{v3\} 800n 1n 1n 798n 1600n)"}
N 720 -270 720 -220 {lab=GND}
N 720 -330 720 -920 {lab=d2}
N 720 -920 1760 -920 {lab=d2}
C {devices/lab_pin.sym} 720 -920 0 0 {name=l6
sig_type=std_logic lab=d2}
C {devices/vsource.sym} 880 -300 0 0 {name=Vd3
value="pulse(0 \{v3\} 1600n 1n 1n 1598n 3200n)"}
N 880 -270 880 -220 {lab=GND}
N 880 -330 880 -900 {lab=d3}
N 880 -900 1760 -900 {lab=d3}
C {devices/lab_pin.sym} 880 -900 0 0 {name=l7
sig_type=std_logic lab=d3}
C {devices/vsource.sym} 1040 -300 0 0 {name=Vd4
value="pulse(0 \{v3\} 3200n 1n 1n 3198n 6400n)"}
N 1040 -270 1040 -220 {lab=GND}
N 1040 -330 1040 -880 {lab=d4}
N 1040 -880 1760 -880 {lab=d4}
C {devices/lab_pin.sym} 1040 -880 0 0 {name=l8
sig_type=std_logic lab=d4}
C {devices/vsource.sym} 1200 -300 0 0 {name=Vd5
value="pulse(0 \{v3\} 6400n 1n 1n 6398n 12800n)"}
N 1200 -270 1200 -220 {lab=GND}
N 1200 -330 1200 -860 {lab=d5}
N 1200 -860 1760 -860 {lab=d5}
C {devices/lab_pin.sym} 1200 -860 0 0 {name=l9
sig_type=std_logic lab=d5}
C {devices/vsource.sym} 1360 -300 0 0 {name=Vd6
value="pulse(0 \{v3\} 12800n 1n 1n 12798n 25600n)"}
N 1360 -270 1360 -220 {lab=GND}
N 1360 -330 1360 -840 {lab=d6}
N 1360 -840 1760 -840 {lab=d6}
C {devices/lab_pin.sym} 1360 -840 0 0 {name=l10
sig_type=std_logic lab=d6}
N 1960 -840 2020 -840 {lab=bs}
C {devices/lab_pin.sym} 2020 -840 0 1 {name=l11
sig_type=std_logic lab=bs}
N 1960 -860 2020 -860 {lab=oa}
C {devices/lab_pin.sym} 2020 -860 0 1 {name=l12
sig_type=std_logic lab=oa}
N 1960 -880 2020 -880 {lab=rc}
C {devices/lab_pin.sym} 2020 -880 0 1 {name=l13
sig_type=std_logic lab=rc}
N 1960 -900 2020 -900 {lab=bd}
C {devices/lab_pin.sym} 2020 -900 0 1 {name=l14
sig_type=std_logic lab=bd}
N 1960 -920 2020 -920 {lab=sb}
C {devices/lab_pin.sym} 2020 -920 0 1 {name=l15
sig_type=std_logic lab=sb}
N 1960 -940 2020 -940 {lab=lx}
C {devices/lab_pin.sym} 2020 -940 0 1 {name=l16
sig_type=std_logic lab=lx}
N 1960 -960 2020 -960 {lab=ld}
C {devices/lab_pin.sym} 2020 -960 0 1 {name=l17
sig_type=std_logic lab=ld}
N 1960 -980 2020 -980 {lab=en}
C {devices/lab_pin.sym} 2020 -980 0 1 {name=l18
sig_type=std_logic lab=en}
C {devices/code_shown.sym} -80 -60 0 0 {name=MODEL
only_toplevel=true
format="tcleval( @value )"
value="
* corner, resistor corner, MOS-cap corner and temperature are replaced by the run script (block_tb.py run)
.include $::180MCU_MODELS/design.ngspice
.lib $::180MCU_MODELS/sm141064.ngspice typical
.lib $::180MCU_MODELS/sm141064.ngspice res_typical
.lib $::180MCU_MODELS/sm141064.ngspice moscap_typical
.lib $::180MCU_MODELS/sm141064.ngspice bjt_typical
.lib $::180MCU_MODELS/sm141064.ngspice diode_typical
.include $::env(PDK_ROOT)/$::env(PDK)/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice
.temp 27
"}
C {devices/code_shown.sym} 1100 -60 0 0 {name=NGSPICE
only_toplevel=true
value=".param v3=3.3
.option klu
.control
tran 1n 25.6u 0 5n
set wr_singlescale
wrdata tt.txt v(en) v(ld) v(lx) v(sb) v(bd) v(rc) v(oa) v(bs) i(Vvdd3)
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
