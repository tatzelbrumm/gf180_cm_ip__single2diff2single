v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {s16_ls5_tb: 3.3 -> 5 V shifter alone (std_inv_2 + level_shift_5v wired inverted + hv_inv_1): levels, threshold, power-up, static current.} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = s16_ls5. Vin drives in at vdd3 levels; out / out_b are on vdd5.} -80 -1840 0 0 0.33 0.33 {}
T {Cases: lo / hi (op), sweep (dc, in 0 -> 3.0 V), powerup (vdd3 = 0, vdd5 ramped in 10 us, in = 0).} -80 -1804 0 0 0.33 0.33 {}
T {Caveat (SUMMARY section 8): the drawn level_shift_5v's power-up state is set by its layout parasitics; this checks the schematic.} -80 -1768 0 0 0.33 0.33 {}
C {s16_ls5.sym} 900 -900 0 0 {name=x1}
N -80 -220 1360 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=Vvdd3
value="dc \{v3\} pwl(0 \{v30\} \{tr\} \{v3\})"}
N 0 -330 0 -1500 {lab=vdd3}
N 0 -270 0 -220 {lab=GND}
N 0 -1500 880 -1500 {lab=vdd3}
C {devices/lab_pin.sym} 0 -1500 0 0 {name=l2
sig_type=std_logic lab=vdd3}
C {devices/vsource.sym} 160 -300 0 0 {name=Vvdd5
value="dc \{vdd\} pwl(0 \{vdd0\} \{tr5\} \{vdd\})"}
N 160 -330 160 -1460 {lab=vdd5}
N 160 -270 160 -220 {lab=GND}
N 160 -1460 920 -1460 {lab=vdd5}
C {devices/lab_pin.sym} 160 -1460 0 0 {name=l3
sig_type=std_logic lab=vdd5}
N 880 -960 880 -1500 {lab=vdd3}
N 920 -960 920 -1460 {lab=vdd5}
N 900 -840 900 -220 {lab=GND}
C {devices/vsource.sym} 400 -300 0 0 {name=Vin
value="dc \{vin\}"}
N 400 -270 400 -220 {lab=GND}
N 400 -330 400 -920 {lab=in}
N 400 -920 800 -920 {lab=in}
C {devices/lab_pin.sym} 400 -920 0 0 {name=l4
sig_type=std_logic lab=in}
N 1000 -900 1060 -900 {lab=out_b}
C {devices/lab_pin.sym} 1060 -900 0 1 {name=l5
sig_type=std_logic lab=out_b}
N 1000 -920 1060 -920 {lab=out}
C {devices/lab_pin.sym} 1060 -920 0 1 {name=l6
sig_type=std_logic lab=out}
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
value=".param v3=3.3 v30=\{v3\} tr=1u vdd=5.0 vdd0=\{vdd\} tr5=1u vin=0
.option klu
.control
op
let r_out = v(out)
let r_outb = v(out_b)
let r_i5 = -i(Vvdd5)
let r_i3 = -i(Vvdd3)
echo RESULT out=$&r_out outb=$&r_outb i5=$&r_i5 i3=$&r_i3
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
