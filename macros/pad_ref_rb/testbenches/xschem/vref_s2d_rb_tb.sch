v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {vref_s2d_rb_tb: vref generator alone: vref windows of the deck, the input pad's 0.45 V, disable.} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = vref_s2d_rb, vref loaded by 1 pF.} -80 -1840 0 0 0.33 0.33 {}
T {Stand-ins (STANDIN): [N-ni] a diode-connected copy of NI (6 / 6 um nf 5) fed by iref = 5 uA; [N-vbnc] a diode-connected copy of BNC (1 / 15 um) fed by 2 uA (PBNC = BP's current).} -80 -1804 0 0 0.33 0.33 {}
T {Cases: on, off (en_b = 1, tree off).} -80 -1768 0 0 0.33 0.33 {}
C {vref_s2d_rb.sym} 1060 -900 0 0 {name=x1}
N -80 -220 1360 -220 {lab=GND}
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
N 900 -930 960 -930 {lab=ni}
C {devices/lab_pin.sym} 900 -930 0 0 {name=l3
sig_type=std_logic lab=ni}
N 900 -910 960 -910 {lab=vbnc}
C {devices/lab_pin.sym} 900 -910 0 0 {name=l4
sig_type=std_logic lab=vbnc}
C {devices/vsource.sym} 560 -300 0 0 {name=Venb
value="dc \{enb_v\}"}
N 560 -270 560 -220 {lab=GND}
N 560 -330 560 -890 {lab=en_b}
N 560 -890 960 -890 {lab=en_b}
C {devices/lab_pin.sym} 560 -890 0 0 {name=l5
sig_type=std_logic lab=en_b}
N 1160 -900 1360 -900 {lab=vref}
C {devices/lab_pin.sym} 1360 -900 0 1 {name=l6
sig_type=std_logic lab=vref}
C {devices/capa.sym} 1360 -300 0 0 {name=Cvref
value=1p
m=1}
N 1360 -330 1360 -900 {lab=vref}
N 1360 -270 1360 -220 {lab=GND}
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
C {devices/code_shown.sym} 1100 -60 0 0 {name=STANDIN
only_toplevel=true
value="* [N-ni] the tree's ni: a diode-connected copy of NI (6 / 6 nf 5) fed by iref
XSNI ni ni 0 0 nfet_06v0 W=6u L=6u nf=5
INI vdd5 ni \{iref\}
* [N-vbnc] the tree's vbnc: a diode-connected copy of BNC (1 / 15) fed by PBNC's 2 uA
XSBNC vbnc vbnc 0 0 nfet_06v0 W=1u L=15u nf=1
IBNC vdd5 vbnc \{ibnc\}"}
C {devices/code_shown.sym} 2400 -60 0 0 {name=NGSPICE
only_toplevel=true
value=".param vdd=3.3 vdd0=\{vdd\} tr=1u iref=5u ibnc=2u enb_v=0
.option klu
.control
op
let r_vref = v(vref)
let r_idut = -i(Vvdd5)
echo RESULT vref=$&r_vref idut=$&r_idut
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
