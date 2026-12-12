v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {bias_tree_rb_tb: Replica bias tree alone: ni / vbp / vbnc from iref, disable.} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = bias_tree_rb. iref = 5 uA from an ideal source (the distribution leg); outputs ni, vbp, vbnc are gate lines, loaded by 1 pF. No neighbour stand-in.} -80 -1840 0 0 0.33 0.33 {}
T {Cases: on (op), off (op: en = 0, iref = 0, as the slot does).} -80 -1804 0 0 0.33 0.33 {}
C {bias_tree_rb.sym} 1060 -900 0 0 {name=x1}
N -80 -220 1680 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=Vvdd5
value="dc \{vdd\} pwl(0 \{vdd0\} \{tr\} \{vdd\})"}
N 0 -330 0 -1500 {lab=vdd5}
N 0 -270 0 -220 {lab=GND}
N 0 -1500 1060 -1500 {lab=vdd5}
C {devices/lab_pin.sym} 0 -1500 0 0 {name=l2
sig_type=std_logic lab=vdd5}
N 1060 -970 1060 -1500 {lab=vdd5}
N 1060 -830 1060 -220 {lab=GND}
C {devices/isource.sym} 240 -300 2 0 {name=Iref
value="dc \{iref\}"}
N 240 -270 240 -220 {lab=GND}
N 240 -330 240 -930 {lab=iref}
N 240 -930 960 -930 {lab=iref}
C {devices/lab_pin.sym} 240 -930 0 0 {name=l3
sig_type=std_logic lab=iref}
C {devices/vsource.sym} 400 -300 0 0 {name=Ven
value="dc \{en_v\}"}
N 400 -270 400 -220 {lab=GND}
N 400 -330 400 -910 {lab=en}
N 400 -910 960 -910 {lab=en}
C {devices/lab_pin.sym} 400 -910 0 0 {name=l4
sig_type=std_logic lab=en}
C {devices/vsource.sym} 560 -300 0 0 {name=Venb
value="dc \{enb_v\}"}
N 560 -270 560 -220 {lab=GND}
N 560 -330 560 -890 {lab=en_b}
N 560 -890 960 -890 {lab=en_b}
C {devices/lab_pin.sym} 560 -890 0 0 {name=l5
sig_type=std_logic lab=en_b}
N 1160 -880 1360 -880 {lab=vbnc}
C {devices/lab_pin.sym} 1360 -880 0 1 {name=l6
sig_type=std_logic lab=vbnc}
C {devices/capa.sym} 1360 -300 0 0 {name=Cvbnc
value=1p
m=1}
N 1360 -330 1360 -880 {lab=vbnc}
N 1360 -270 1360 -220 {lab=GND}
N 1160 -900 1520 -900 {lab=vbp}
C {devices/lab_pin.sym} 1520 -900 0 1 {name=l7
sig_type=std_logic lab=vbp}
C {devices/capa.sym} 1520 -300 0 0 {name=Cvbp
value=1p
m=1}
N 1520 -330 1520 -900 {lab=vbp}
N 1520 -270 1520 -220 {lab=GND}
N 1160 -920 1680 -920 {lab=ni}
C {devices/lab_pin.sym} 1680 -920 0 1 {name=l8
sig_type=std_logic lab=ni}
C {devices/capa.sym} 1680 -300 0 0 {name=Cni
value=1p
m=1}
N 1680 -330 1680 -920 {lab=ni}
N 1680 -270 1680 -220 {lab=GND}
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
value=".param vdd=3.3 vdd0=\{vdd\} tr=1u iref=5u en_v=\{vdd\} enb_v=0
.option klu
.control
op
let r_ni = v(ni)
let r_vsg = v(vdd5) - v(vbp)
let r_vbnc = v(vbnc)
let r_idut = -i(Vvdd5)
echo RESULT ni=$&r_ni vsg=$&r_vsg vbnc=$&r_vbnc idut=$&r_idut
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
