v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {bypass_rb_tb: Bypass capacitors alone: small-signal C at vcm (1.1 V) and vref (0.6 V).} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = bypass_rb. Vvcm / Vvref hold the bias (1.1 / 0.6 V) and carry the 1 V AC stimulus in turn; C = |Im I| / (2 pi f) at 1 MHz. Design (PDK model, typical): 1.220 pF at vcm, 2.658 pF at vref.} -80 -1840 0 0 0.33 0.33 {}
T {No stand-in.} -80 -1804 0 0 0.33 0.33 {}
C {bypass_rb.sym} 660 -900 0 0 {name=x1}
N -80 -220 860 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=Vvcm
value="dc \{vcmv\} ac \{acm\}"}
N 0 -330 0 -1500 {lab=vcm}
N 0 -270 0 -220 {lab=GND}
N 0 -1500 640 -1500 {lab=vcm}
C {devices/lab_pin.sym} 0 -1500 0 0 {name=l2
sig_type=std_logic lab=vcm}
C {devices/vsource.sym} 160 -300 0 0 {name=Vvref
value="dc \{vrefv\} ac \{acr\}"}
N 160 -330 160 -1460 {lab=vref}
N 160 -270 160 -220 {lab=GND}
N 160 -1460 680 -1460 {lab=vref}
C {devices/lab_pin.sym} 160 -1460 0 0 {name=l3
sig_type=std_logic lab=vref}
N 640 -950 640 -1500 {lab=vcm}
N 680 -950 680 -1460 {lab=vref}
N 660 -850 660 -220 {lab=GND}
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
value=".param vdd=0 vcmv=1.1 vrefv=0.6 acm=1 acr=0
.option klu
.control
ac lin 1 1meg 1meg
let r_c = abs(imag(i(Vvcm))) / (2 * 3.14159265 * 1e6)
echo RESULT c=$&r_c
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
