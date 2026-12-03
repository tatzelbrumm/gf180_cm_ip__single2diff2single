v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {gf180_cm_ip__single2diff2single_tb_mode: Slot mode / enable: slot 16 stepped through its modes in one run, input DC at vref + 0.1 V.} -80 -1900 0 0 0.5 0.5 {}
T {Sequence (dig_in bits, key = dig_in3): 3-30 us default; 30-50 us mon (dig_in3 + dig_in1: outp / outn on analog_bus0 / 1); 50-70 us swap (dig_in3 + dig_in0: round trip inverted);} -80 -1840 0 0 0.35 0.35 {}
T {70-90 us bg_select (dig_in3 + dig_in6: bandgap reference); 90-110 us disabled (enable = 0). feed / ext need bus drivers and stay in slot_modes.py.} -80 -1800 0 0 0.35 0.35 {}
T {Pass: s16_an_1 - vcm = +0.1 V (default, mon, bg_select), -0.1 V (swap); buses ~ vcm +- 0.1 V in mon; everything off and I(vdd_5v0) ~ 0 when disabled.} -80 -1760 0 0 0.35 0.35 {}
C {devices/launcher.sym} 3600 -1860 0 0 {name=h1
descr="Simulate"
tclcommand="xschem save; xschem netlist; xschem simulate"}
C {devices/launcher.sym} 3600 -1800 0 0 {name=h2
descr="Load waves"
tclcommand="xschem raw_read $netlist_dir/[file rootname [file tail [xschem get current_name]]].raw tran"}
C {gf180_cm_ip__single2diff2single.sym} 3280 -900 0 0 {name=x1}
N -80 -220 3340 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=V5
value="\{v5\}"}
N 0 -330 0 -1400 {lab=vdd_5v0}
N 0 -1400 3340 -1400 {lab=vdd_5v0}
N 3340 -1400 3340 -1200 {lab=vdd_5v0}
N 0 -270 0 -220 {lab=GND}
C {devices/lab_pin.sym} 0 -1400 0 0 {name=l2
sig_type=std_logic lab=vdd_5v0}
C {devices/vsource.sym} 200 -300 0 0 {name=V3
value="\{v3\}"}
N 200 -330 200 -1360 {lab=vdd_3v3}
N 200 -1360 3300 -1360 {lab=vdd_3v3}
N 3300 -1360 3300 -1200 {lab=vdd_3v3}
N 200 -270 200 -220 {lab=GND}
C {devices/lab_pin.sym} 200 -1360 0 0 {name=l3
sig_type=std_logic lab=vdd_3v3}
C {devices/vsource.sym} 400 -300 0 0 {name=Vddd
value="\{vddd\}"}
N 400 -330 400 -1320 {lab=vddd}
N 400 -1320 3260 -1320 {lab=vddd}
N 3260 -1320 3260 -1200 {lab=vddd}
N 400 -270 400 -220 {lab=GND}
C {devices/lab_pin.sym} 400 -1320 0 0 {name=l4
sig_type=std_logic lab=vddd}
C {devices/vsource.sym} 600 -300 0 0 {name=Vring
value="\{vring\}"}
N 600 -330 600 -1280 {lab=vdd5v0}
N 600 -1280 3220 -1280 {lab=vdd5v0}
N 3220 -1280 3220 -1200 {lab=vdd5v0}
N 600 -270 600 -220 {lab=GND}
C {devices/lab_pin.sym} 600 -1280 0 0 {name=l5
sig_type=std_logic lab=vdd5v0}
N 3220 -600 3220 -220 {lab=GND}
N 3260 -600 3260 -220 {lab=GND}
N 3300 -600 3300 -220 {lab=GND}
N 3340 -600 3340 -220 {lab=GND}
C {devices/vsource.sym} 720 -300 0 0 {name=Ven
value="pulse(0 \{v3\} 2u 1u 1u 87u)"}
N 720 -330 720 -1160 {lab=enable}
N 720 -1160 3120 -1160 {lab=enable}
N 720 -270 720 -220 {lab=GND}
C {devices/lab_pin.sym} 720 -1160 0 0 {name=l6
sig_type=std_logic lab=enable}
C {devices/vsource.sym} 900 -300 0 0 {name=Vd0
value="pulse(0 \{v3\} 50u 1u 1u 20u)"}
N 900 -330 900 -1120 {lab=dig_in0}
N 900 -1120 3120 -1120 {lab=dig_in0}
N 900 -270 900 -220 {lab=GND}
C {devices/lab_pin.sym} 900 -1120 0 0 {name=l7
sig_type=std_logic lab=dig_in0}
C {devices/vsource.sym} 1080 -300 0 0 {name=Vd1
value="pulse(0 \{v3\} 30u 1u 1u 20u)"}
N 1080 -330 1080 -1080 {lab=dig_in1}
N 1080 -1080 3120 -1080 {lab=dig_in1}
N 1080 -270 1080 -220 {lab=GND}
C {devices/lab_pin.sym} 1080 -1080 0 0 {name=l8
sig_type=std_logic lab=dig_in1}
C {devices/vsource.sym} 1260 -300 0 0 {name=Vd2
value="0"}
N 1260 -330 1260 -1040 {lab=dig_in2}
N 1260 -1040 3120 -1040 {lab=dig_in2}
N 1260 -270 1260 -220 {lab=GND}
C {devices/lab_pin.sym} 1260 -1040 0 0 {name=l9
sig_type=std_logic lab=dig_in2}
C {devices/vsource.sym} 1440 -300 0 0 {name=Vd3
value="pulse(0 \{v3\} 30u 1u 1u 60u)"}
N 1440 -330 1440 -1000 {lab=dig_in3}
N 1440 -1000 3120 -1000 {lab=dig_in3}
N 1440 -270 1440 -220 {lab=GND}
C {devices/lab_pin.sym} 1440 -1000 0 0 {name=l10
sig_type=std_logic lab=dig_in3}
C {devices/vsource.sym} 1620 -300 0 0 {name=Vd4
value="0"}
N 1620 -330 1620 -960 {lab=dig_in4}
N 1620 -960 3120 -960 {lab=dig_in4}
N 1620 -270 1620 -220 {lab=GND}
C {devices/lab_pin.sym} 1620 -960 0 0 {name=l11
sig_type=std_logic lab=dig_in4}
C {devices/vsource.sym} 1800 -300 0 0 {name=Vd5
value="0"}
N 1800 -330 1800 -920 {lab=dig_in5}
N 1800 -920 3120 -920 {lab=dig_in5}
N 1800 -270 1800 -220 {lab=GND}
C {devices/lab_pin.sym} 1800 -920 0 0 {name=l12
sig_type=std_logic lab=dig_in5}
C {devices/vsource.sym} 1980 -300 0 0 {name=Vd6
value="pulse(0 \{v3\} 70u 1u 1u 20u)"}
N 1980 -330 1980 -880 {lab=dig_in6}
N 1980 -880 3120 -880 {lab=dig_in6}
N 1980 -270 1980 -220 {lab=GND}
C {devices/lab_pin.sym} 1980 -880 0 0 {name=l13
sig_type=std_logic lab=dig_in6}
C {devices/res.sym} 2160 -300 0 0 {name=Rb0
value=100Meg
m=1}
N 2160 -330 2160 -840 {lab=analog_bus0}
N 2160 -840 3120 -840 {lab=analog_bus0}
N 2160 -270 2160 -220 {lab=GND}
C {devices/lab_pin.sym} 2160 -840 0 0 {name=l14
sig_type=std_logic lab=analog_bus0}
C {devices/res.sym} 2340 -300 0 0 {name=Rb1
value=100Meg
m=1}
N 2340 -330 2340 -800 {lab=analog_bus1}
N 2340 -800 3120 -800 {lab=analog_bus1}
N 2340 -270 2340 -220 {lab=GND}
C {devices/lab_pin.sym} 2340 -800 0 0 {name=l15
sig_type=std_logic lab=analog_bus1}
C {devices/res.sym} 2520 -300 0 0 {name=Rb2
value=100Meg
m=1}
N 2520 -330 2520 -760 {lab=analog_bus2}
N 2520 -760 3120 -760 {lab=analog_bus2}
N 2520 -270 2520 -220 {lab=GND}
C {devices/lab_pin.sym} 2520 -760 0 0 {name=l16
sig_type=std_logic lab=analog_bus2}
C {devices/res.sym} 2700 -300 0 0 {name=Rb3
value=100Meg
m=1}
N 2700 -330 2700 -720 {lab=analog_bus3}
N 2700 -720 3120 -720 {lab=analog_bus3}
N 2700 -270 2700 -220 {lab=GND}
C {devices/lab_pin.sym} 2700 -720 0 0 {name=l17
sig_type=std_logic lab=analog_bus3}
C {devices/vsource.sym} 2880 -300 0 0 {name=Vin
value="\{vin\}"}
N 2880 -330 2880 -680 {lab=s16_an_0}
N 2880 -680 3120 -680 {lab=s16_an_0}
N 2880 -270 2880 -220 {lab=GND}
C {devices/lab_pin.sym} 2880 -680 0 0 {name=l18
sig_type=std_logic lab=s16_an_0}
C {devices/noconn.sym} 3440 -1120 2 0 {name=l19}
C {devices/noconn.sym} 3440 -1080 2 0 {name=l20}
C {devices/noconn.sym} 3440 -1040 2 0 {name=l21}
C {devices/noconn.sym} 3440 -1000 2 0 {name=l22}
C {devices/noconn.sym} 3440 -960 2 0 {name=l23}
C {devices/noconn.sym} 3440 -920 2 0 {name=l24}
C {devices/noconn.sym} 3440 -880 2 0 {name=l25}
C {devices/noconn.sym} 3440 -840 2 0 {name=l26}
C {devices/noconn.sym} 3440 -800 2 0 {name=l27}
C {devices/noconn.sym} 3440 -760 2 0 {name=l28}
C {devices/noconn.sym} 3440 -720 2 0 {name=l29}
C {devices/noconn.sym} 3440 -680 2 0 {name=l30}
N 3440 -1160 3920 -1160 {lab=s16_an_1}
C {devices/lab_pin.sym} 3920 -1160 0 1 {name=l31
sig_type=std_logic lab=s16_an_1}
C {devices/res.sym} 3640 -1130 0 0 {name=RL
value=1k
m=1}
N 3640 -1100 3640 -1050 {lab=vterm}
C {devices/vsource.sym} 3640 -1020 0 0 {name=Vterm
value="\{vterm\}"}
N 3640 -990 3640 -960 {lab=GND}
C {devices/gnd.sym} 3640 -960 0 0 {name=l32
lab=GND}
C {devices/lab_pin.sym} 3640 -1070 0 1 {name=l33
sig_type=std_logic lab=vterm}
C {devices/capa.sym} 3800 -1130 0 0 {name=CL
value=100p
m=1}
N 3800 -1100 3800 -960 {lab=GND}
C {devices/gnd.sym} 3800 -960 0 0 {name=l34
lab=GND}
C {devices/code_shown.sym} -80 -60 0 0 {name=MODEL
only_toplevel=true
format="tcleval( @value )"
value="
.include $::180MCU_MODELS/design.ngspice
.lib $::180MCU_MODELS/sm141064.ngspice typical
.lib $::180MCU_MODELS/sm141064.ngspice res_typical
.lib $::180MCU_MODELS/sm141064.ngspice bjt_typical
.lib $::180MCU_MODELS/sm141064.ngspice diode_typical
* standard cells of the slot glue (gf180mcu_as_sc_mcu7t3v3); std_inv_2 comes in through its symbol's spice_sym_def
.include $::env(PDK_ROOT)/$::env(PDK)/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice
* MOS capacitors: linear stand-ins of 2.1 fF/um2 (the model's value near 1 V). The sm141064 moscap model is a
* voltage-dependent C expression that stops the transient at t = 0 (timestep too small); the slot decks do the same.
.subckt cap_nmos_06v0_b 1 2 c_length=1u c_width=1u
C1 1 2 \{2.1e-3*c_length*c_width\}
.ends
.subckt cap_nmos_06v0 1 2 c_length=1u c_width=1u
C1 1 2 \{2.1e-3*c_length*c_width\}
.ends
"}
C {devices/code_shown.sym} 1700 -60 0 0 {name=NGSPICE
only_toplevel=true
value="
.param vring=3.3 vddd=3.3 v3=3.3 v5=3.3 vin=0.691 vterm=1.1
.temp 27
.option klu method=gear rshunt=1e12
.control
tran 0.1u 110u 0 0.2u
let out_minus_vcm = v(s16_an_1)-v(x1.s16_an_0_vcm)
let d2s_in = v(x1.s16_an_1_vinp)-v(x1.s16_an_1_vinn)
let vbus0 = v(analog_bus0)
let vbus1 = v(analog_bus1)
let en3 = v(x1.s16_an_1_en_3v3)
let i5_ua = -1e6*i(V5)
meas tran w0q0 avg out_minus_vcm from=20u to=29u
meas tran w0q1 avg d2s_in from=20u to=29u
meas tran w0q2 avg vbus0 from=20u to=29u
meas tran w0q3 avg vbus1 from=20u to=29u
meas tran w0q4 avg en3 from=20u to=29u
meas tran w0q5 avg i5_ua from=20u to=29u
echo RESULT default (20-29 us) out_minus_vcm $&w0q0 d2s_in $&w0q1 vbus0 $&w0q2 vbus1 $&w0q3 en3 $&w0q4 i5_ua $&w0q5
meas tran w1q0 avg out_minus_vcm from=40u to=49u
meas tran w1q1 avg d2s_in from=40u to=49u
meas tran w1q2 avg vbus0 from=40u to=49u
meas tran w1q3 avg vbus1 from=40u to=49u
meas tran w1q4 avg en3 from=40u to=49u
meas tran w1q5 avg i5_ua from=40u to=49u
echo RESULT mon (40-49 us) out_minus_vcm $&w1q0 d2s_in $&w1q1 vbus0 $&w1q2 vbus1 $&w1q3 en3 $&w1q4 i5_ua $&w1q5
meas tran w2q0 avg out_minus_vcm from=60u to=69u
meas tran w2q1 avg d2s_in from=60u to=69u
meas tran w2q2 avg vbus0 from=60u to=69u
meas tran w2q3 avg vbus1 from=60u to=69u
meas tran w2q4 avg en3 from=60u to=69u
meas tran w2q5 avg i5_ua from=60u to=69u
echo RESULT swap (60-69 us) out_minus_vcm $&w2q0 d2s_in $&w2q1 vbus0 $&w2q2 vbus1 $&w2q3 en3 $&w2q4 i5_ua $&w2q5
meas tran w3q0 avg out_minus_vcm from=80u to=89u
meas tran w3q1 avg d2s_in from=80u to=89u
meas tran w3q2 avg vbus0 from=80u to=89u
meas tran w3q3 avg vbus1 from=80u to=89u
meas tran w3q4 avg en3 from=80u to=89u
meas tran w3q5 avg i5_ua from=80u to=89u
echo RESULT bg_select (80-89 us) out_minus_vcm $&w3q0 d2s_in $&w3q1 vbus0 $&w3q2 vbus1 $&w3q3 en3 $&w3q4 i5_ua $&w3q5
meas tran w4q0 avg out_minus_vcm from=100u to=109u
meas tran w4q1 avg d2s_in from=100u to=109u
meas tran w4q2 avg vbus0 from=100u to=109u
meas tran w4q3 avg vbus1 from=100u to=109u
meas tran w4q4 avg en3 from=100u to=109u
meas tran w4q5 avg i5_ua from=100u to=109u
echo RESULT disabled (100-109 us) out_minus_vcm $&w4q0 d2s_in $&w4q1 vbus0 $&w4q2 vbus1 $&w4q3 en3 $&w4q4 i5_ua $&w4q5
write gf180_cm_ip__single2diff2single_tb_mode.raw
.endc
"}
C {devices/title.sym} 160 900 0 0 {name=l0
author="g2-slot (testbench style of the IHP sheets)"}
