v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {gf180_cm_ip__single2diff2single_tb_mode: Slot mode / enable: slot 16 stepped through its modes in one run, input DC at vref + 0.1 V.} -80 -1900 0 0 0.5 0.5 {}
T {Sequence (switch-matrix code word, key d20 = 1 / d21 = 0 throughout): 3-30 us default (SIG 000, OA); 30-50 us mon (SIG 100, d2: outp / outn also on analog_bus0 / 1); 50-70 us swap (SIG 001, d0: round trip inverted);} -80 -1840 0 0 0.35 0.35 {}
T {70-90 us bg_select (BIN = BOUT = BRB = 01: d3, d5, d7); 90-110 us disabled (enable = 0). feed / ext need bus drivers and stay in the slot deck.} -80 -1800 0 0 0.35 0.35 {}
T {Pass: s16_an_1 - vcm = +0.1 V (default, mon, bg_select), -0.1 V (swap); buses ~ vcm +- 0.1 V in mon; everything off and I(vdd_5v0) ~ 0 when disabled.} -80 -1760 0 0 0.35 0.35 {}
C {devices/launcher.sym} 3600 -1860 0 0 {name=h1
descr="Simulate"
tclcommand="xschem save; xschem netlist; xschem simulate"}
C {devices/launcher.sym} 3600 -1800 0 0 {name=h2
descr="Load waves"
tclcommand="xschem raw_read $netlist_dir/[file rootname [file tail [xschem get current_name]]].raw tran"}
C {gf180_cm_ip__single2diff2single.sym} 5200 -1000 0 0 {name=x1}
N -80 -220 5260 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=V5
value="\{v5\}"}
N 0 -330 0 -1400 {lab=vdd_5v0}
N 0 -1400 5260 -1400 {lab=vdd_5v0}
N 5260 -1400 5260 -1300 {lab=vdd_5v0}
N 0 -270 0 -220 {lab=GND}
C {devices/lab_pin.sym} 0 -1400 0 0 {name=l2
sig_type=std_logic lab=vdd_5v0}
C {devices/vsource.sym} 200 -300 0 0 {name=V3
value="\{v3\}"}
N 200 -330 200 -1360 {lab=vdd_3v3}
N 200 -1360 5220 -1360 {lab=vdd_3v3}
N 5220 -1360 5220 -1300 {lab=vdd_3v3}
N 200 -270 200 -220 {lab=GND}
C {devices/lab_pin.sym} 200 -1360 0 0 {name=l3
sig_type=std_logic lab=vdd_3v3}
C {devices/vsource.sym} 400 -300 0 0 {name=Vddd
value="\{vddd\}"}
N 400 -330 400 -1320 {lab=vddd}
N 400 -1320 5180 -1320 {lab=vddd}
N 5180 -1320 5180 -1300 {lab=vddd}
N 400 -270 400 -220 {lab=GND}
C {devices/lab_pin.sym} 400 -1320 0 0 {name=l4
sig_type=std_logic lab=vddd}
C {devices/vsource.sym} 600 -300 0 0 {name=Vring
value="\{vring\}"}
N 600 -330 600 -1280 {lab=vdd5v0}
N 600 -1280 5140 -1280 {lab=vdd5v0}
N 5140 -1280 5140 -1300 {lab=vdd5v0}
N 600 -270 600 -220 {lab=GND}
C {devices/lab_pin.sym} 600 -1280 0 0 {name=l5
sig_type=std_logic lab=vdd5v0}
N 5140 -700 5140 -220 {lab=GND}
N 5180 -700 5180 -220 {lab=GND}
N 5220 -700 5220 -220 {lab=GND}
N 5260 -700 5260 -220 {lab=GND}
C {devices/vsource.sym} 720 -300 0 0 {name=Ven
value="pulse(0 \{v3\} 2u 1u 1u 87u)"}
N 720 -330 720 -1260 {lab=enable}
N 720 -1260 5040 -1260 {lab=enable}
N 720 -270 720 -220 {lab=GND}
C {devices/lab_pin.sym} 720 -1260 0 0 {name=l6
sig_type=std_logic lab=enable}
C {devices/vsource.sym} 840 -300 0 0 {name=Vd0
value="pulse(0 \{v3\} 50u 1u 1u 20u)"}
N 840 -330 840 -1220 {lab=dig_in0}
N 840 -1220 5040 -1220 {lab=dig_in0}
N 840 -270 840 -220 {lab=GND}
C {devices/lab_pin.sym} 840 -1220 0 0 {name=l7
sig_type=std_logic lab=dig_in0}
C {devices/vsource.sym} 960 -300 0 0 {name=Vd1
value="0"}
N 960 -330 960 -1180 {lab=dig_in1}
N 960 -1180 5040 -1180 {lab=dig_in1}
N 960 -270 960 -220 {lab=GND}
C {devices/lab_pin.sym} 960 -1180 0 0 {name=l8
sig_type=std_logic lab=dig_in1}
C {devices/vsource.sym} 1080 -300 0 0 {name=Vd2
value="pulse(0 \{v3\} 30u 1u 1u 20u)"}
N 1080 -330 1080 -1140 {lab=dig_in2}
N 1080 -1140 5040 -1140 {lab=dig_in2}
N 1080 -270 1080 -220 {lab=GND}
C {devices/lab_pin.sym} 1080 -1140 0 0 {name=l9
sig_type=std_logic lab=dig_in2}
C {devices/vsource.sym} 1200 -300 0 0 {name=Vd3
value="pulse(0 \{v3\} 70u 1u 1u 20u)"}
N 1200 -330 1200 -1100 {lab=dig_in3}
N 1200 -1100 5040 -1100 {lab=dig_in3}
N 1200 -270 1200 -220 {lab=GND}
C {devices/lab_pin.sym} 1200 -1100 0 0 {name=l10
sig_type=std_logic lab=dig_in3}
C {devices/vsource.sym} 1320 -300 0 0 {name=Vd4
value="0"}
N 1320 -330 1320 -1060 {lab=dig_in4}
N 1320 -1060 5040 -1060 {lab=dig_in4}
N 1320 -270 1320 -220 {lab=GND}
C {devices/lab_pin.sym} 1320 -1060 0 0 {name=l11
sig_type=std_logic lab=dig_in4}
C {devices/vsource.sym} 1440 -300 0 0 {name=Vd5
value="pulse(0 \{v3\} 70u 1u 1u 20u)"}
N 1440 -330 1440 -1020 {lab=dig_in5}
N 1440 -1020 5040 -1020 {lab=dig_in5}
N 1440 -270 1440 -220 {lab=GND}
C {devices/lab_pin.sym} 1440 -1020 0 0 {name=l12
sig_type=std_logic lab=dig_in5}
C {devices/vsource.sym} 1560 -300 0 0 {name=Vd6
value="0"}
N 1560 -330 1560 -980 {lab=dig_in6}
N 1560 -980 5040 -980 {lab=dig_in6}
N 1560 -270 1560 -220 {lab=GND}
C {devices/lab_pin.sym} 1560 -980 0 0 {name=l13
sig_type=std_logic lab=dig_in6}
C {devices/res.sym} 1680 -300 0 0 {name=Rb0
value=100Meg
m=1}
N 1680 -330 1680 -940 {lab=analog_bus0}
N 1680 -940 5040 -940 {lab=analog_bus0}
N 1680 -270 1680 -220 {lab=GND}
C {devices/lab_pin.sym} 1680 -940 0 0 {name=l14
sig_type=std_logic lab=analog_bus0}
C {devices/res.sym} 1800 -300 0 0 {name=Rb1
value=100Meg
m=1}
N 1800 -330 1800 -900 {lab=analog_bus1}
N 1800 -900 5040 -900 {lab=analog_bus1}
N 1800 -270 1800 -220 {lab=GND}
C {devices/lab_pin.sym} 1800 -900 0 0 {name=l15
sig_type=std_logic lab=analog_bus1}
C {devices/res.sym} 1920 -300 0 0 {name=Rb2
value=100Meg
m=1}
N 1920 -330 1920 -860 {lab=analog_bus2}
N 1920 -860 5040 -860 {lab=analog_bus2}
N 1920 -270 1920 -220 {lab=GND}
C {devices/lab_pin.sym} 1920 -860 0 0 {name=l16
sig_type=std_logic lab=analog_bus2}
C {devices/res.sym} 2040 -300 0 0 {name=Rb3
value=100Meg
m=1}
N 2040 -330 2040 -820 {lab=analog_bus3}
N 2040 -820 5040 -820 {lab=analog_bus3}
N 2040 -270 2040 -220 {lab=GND}
C {devices/lab_pin.sym} 2040 -820 0 0 {name=l17
sig_type=std_logic lab=analog_bus3}
C {devices/vsource.sym} 2160 -300 0 0 {name=Vin
value="\{vin\}"}
N 2160 -330 2160 -780 {lab=s16_an_0}
N 2160 -780 5040 -780 {lab=s16_an_0}
N 2160 -270 2160 -220 {lab=GND}
C {devices/lab_pin.sym} 2160 -780 0 0 {name=l18
sig_type=std_logic lab=s16_an_0}
C {devices/vsource.sym} 2280 -300 0 0 {name=Vd7
value="pulse(0 \{v3\} 70u 1u 1u 20u)"}
N 2280 -330 2280 -760 {lab=dig_in7}
N 2280 -760 5040 -760 {lab=dig_in7}
N 2280 -270 2280 -220 {lab=GND}
C {devices/lab_pin.sym} 2280 -760 0 0 {name=l19
sig_type=std_logic lab=dig_in7}
C {devices/vsource.sym} 2400 -300 0 0 {name=Vd8
value="0"}
N 2400 -330 2400 -740 {lab=dig_in8}
N 2400 -740 5040 -740 {lab=dig_in8}
N 2400 -270 2400 -220 {lab=GND}
C {devices/lab_pin.sym} 2400 -740 0 0 {name=l20
sig_type=std_logic lab=dig_in8}
C {devices/vsource.sym} 2520 -300 0 0 {name=Vd9
value="0"}
N 2520 -330 2520 -720 {lab=dig_in9}
N 2520 -720 5040 -720 {lab=dig_in9}
N 2520 -270 2520 -220 {lab=GND}
C {devices/lab_pin.sym} 2520 -720 0 0 {name=l21
sig_type=std_logic lab=dig_in9}
C {devices/vsource.sym} 2640 -300 0 0 {name=Vd10
value="0"}
N 2640 -330 2640 -700 {lab=dig_in10}
N 2640 -700 5040 -700 {lab=dig_in10}
N 2640 -270 2640 -220 {lab=GND}
C {devices/lab_pin.sym} 2640 -700 0 0 {name=l22
sig_type=std_logic lab=dig_in10}
C {devices/vsource.sym} 2760 -300 0 0 {name=Vd11
value="0"}
N 2760 -330 2760 -680 {lab=dig_in11}
N 2760 -680 5040 -680 {lab=dig_in11}
N 2760 -270 2760 -220 {lab=GND}
C {devices/lab_pin.sym} 2760 -680 0 0 {name=l23
sig_type=std_logic lab=dig_in11}
C {devices/vsource.sym} 2880 -300 0 0 {name=Vd12
value="0"}
N 2880 -330 2880 -660 {lab=dig_in12}
N 2880 -660 5040 -660 {lab=dig_in12}
N 2880 -270 2880 -220 {lab=GND}
C {devices/lab_pin.sym} 2880 -660 0 0 {name=l24
sig_type=std_logic lab=dig_in12}
C {devices/vsource.sym} 3000 -300 0 0 {name=Vd13
value="0"}
N 3000 -330 3000 -640 {lab=dig_in13}
N 3000 -640 5040 -640 {lab=dig_in13}
N 3000 -270 3000 -220 {lab=GND}
C {devices/lab_pin.sym} 3000 -640 0 0 {name=l25
sig_type=std_logic lab=dig_in13}
C {devices/vsource.sym} 3120 -300 0 0 {name=Vd14
value="0"}
N 3120 -330 3120 -620 {lab=dig_in14}
N 3120 -620 5040 -620 {lab=dig_in14}
N 3120 -270 3120 -220 {lab=GND}
C {devices/lab_pin.sym} 3120 -620 0 0 {name=l26
sig_type=std_logic lab=dig_in14}
C {devices/vsource.sym} 3240 -300 0 0 {name=Vd15
value="0"}
N 3240 -330 3240 -600 {lab=dig_in15}
N 3240 -600 5040 -600 {lab=dig_in15}
N 3240 -270 3240 -220 {lab=GND}
C {devices/lab_pin.sym} 3240 -600 0 0 {name=l27
sig_type=std_logic lab=dig_in15}
C {devices/vsource.sym} 3360 -300 0 0 {name=Vd16
value="0"}
N 3360 -330 3360 -580 {lab=dig_in16}
N 3360 -580 5040 -580 {lab=dig_in16}
N 3360 -270 3360 -220 {lab=GND}
C {devices/lab_pin.sym} 3360 -580 0 0 {name=l28
sig_type=std_logic lab=dig_in16}
C {devices/vsource.sym} 3480 -300 0 0 {name=Vd17
value="0"}
N 3480 -330 3480 -560 {lab=dig_in17}
N 3480 -560 5040 -560 {lab=dig_in17}
N 3480 -270 3480 -220 {lab=GND}
C {devices/lab_pin.sym} 3480 -560 0 0 {name=l29
sig_type=std_logic lab=dig_in17}
C {devices/vsource.sym} 3600 -300 0 0 {name=Vd18
value="0"}
N 3600 -330 3600 -540 {lab=dig_in18}
N 3600 -540 5040 -540 {lab=dig_in18}
N 3600 -270 3600 -220 {lab=GND}
C {devices/lab_pin.sym} 3600 -540 0 0 {name=l30
sig_type=std_logic lab=dig_in18}
C {devices/vsource.sym} 3720 -300 0 0 {name=Vd19
value="0"}
N 3720 -330 3720 -520 {lab=dig_in19}
N 3720 -520 5040 -520 {lab=dig_in19}
N 3720 -270 3720 -220 {lab=GND}
C {devices/lab_pin.sym} 3720 -520 0 0 {name=l31
sig_type=std_logic lab=dig_in19}
C {devices/vsource.sym} 3840 -300 0 0 {name=Vd20
value="\{v3\}"}
N 3840 -330 3840 -500 {lab=dig_in20}
N 3840 -500 5040 -500 {lab=dig_in20}
N 3840 -270 3840 -220 {lab=GND}
C {devices/lab_pin.sym} 3840 -500 0 0 {name=l32
sig_type=std_logic lab=dig_in20}
C {devices/vsource.sym} 3960 -300 0 0 {name=Vd21
value="0"}
N 3960 -330 3960 -480 {lab=dig_in21}
N 3960 -480 5040 -480 {lab=dig_in21}
N 3960 -270 3960 -220 {lab=GND}
C {devices/lab_pin.sym} 3960 -480 0 0 {name=l33
sig_type=std_logic lab=dig_in21}
C {devices/vsource.sym} 4080 -300 0 0 {name=Vd22
value="0"}
N 4080 -330 4080 -460 {lab=dig_in22}
N 4080 -460 5040 -460 {lab=dig_in22}
N 4080 -270 4080 -220 {lab=GND}
C {devices/lab_pin.sym} 4080 -460 0 0 {name=l34
sig_type=std_logic lab=dig_in22}
C {devices/vsource.sym} 4200 -300 0 0 {name=Vd23
value="0"}
N 4200 -330 4200 -440 {lab=dig_in23}
N 4200 -440 5040 -440 {lab=dig_in23}
N 4200 -270 4200 -220 {lab=GND}
C {devices/lab_pin.sym} 4200 -440 0 0 {name=l35
sig_type=std_logic lab=dig_in23}
C {devices/res.sym} 4320 -300 0 0 {name=Rbi0
value=100Meg
m=1}
N 4320 -330 4320 -420 {lab=ibias0}
N 4320 -420 5040 -420 {lab=ibias0}
N 4320 -270 4320 -220 {lab=GND}
C {devices/lab_pin.sym} 4320 -420 0 0 {name=l36
sig_type=std_logic lab=ibias0}
C {devices/res.sym} 4440 -300 0 0 {name=Rbi1
value=100Meg
m=1}
N 4440 -330 4440 -400 {lab=ibias1}
N 4440 -400 5040 -400 {lab=ibias1}
N 4440 -270 4440 -220 {lab=GND}
C {devices/lab_pin.sym} 4440 -400 0 0 {name=l37
sig_type=std_logic lab=ibias1}
C {devices/vsource.sym} 4560 -300 0 0 {name=Vvb
value="1.0"}
N 4560 -330 4560 -380 {lab=vbias}
N 4560 -380 5040 -380 {lab=vbias}
N 4560 -270 4560 -220 {lab=GND}
C {devices/lab_pin.sym} 4560 -380 0 0 {name=l38
sig_type=std_logic lab=vbias}
C {devices/noconn.sym} 5360 -1220 2 0 {name=l39}
C {devices/noconn.sym} 5360 -1180 2 0 {name=l40}
C {devices/noconn.sym} 5360 -1140 2 0 {name=l41}
C {devices/noconn.sym} 5360 -1100 2 0 {name=l42}
C {devices/noconn.sym} 5360 -1060 2 0 {name=l43}
C {devices/noconn.sym} 5360 -1020 2 0 {name=l44}
C {devices/noconn.sym} 5360 -980 2 0 {name=l45}
C {devices/noconn.sym} 5360 -940 2 0 {name=l46}
C {devices/noconn.sym} 5360 -900 2 0 {name=l47}
C {devices/noconn.sym} 5360 -860 2 0 {name=l48}
C {devices/noconn.sym} 5360 -820 2 0 {name=l49}
C {devices/noconn.sym} 5360 -780 2 0 {name=l50}
N 5360 -1260 5840 -1260 {lab=s16_an_1}
C {devices/lab_pin.sym} 5840 -1260 0 1 {name=l51
sig_type=std_logic lab=s16_an_1}
C {devices/res.sym} 5560 -1230 0 0 {name=RL
value=1k
m=1}
N 5560 -1200 5560 -1150 {lab=vterm}
C {devices/vsource.sym} 5560 -1120 0 0 {name=Vterm
value="\{vterm\}"}
N 5560 -1090 5560 -1060 {lab=GND}
C {devices/gnd.sym} 5560 -1060 0 0 {name=l52
lab=GND}
C {devices/lab_pin.sym} 5560 -1170 0 1 {name=l53
sig_type=std_logic lab=vterm}
C {devices/capa.sym} 5720 -1230 0 0 {name=CL
value=100p
m=1}
N 5720 -1200 5720 -1060 {lab=GND}
C {devices/gnd.sym} 5720 -1060 0 0 {name=l54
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
let d2s_in = v(x1.xs.d2s_vinp)-v(x1.xs.d2s_vinn)
let vbus0 = v(analog_bus0)
let vbus1 = v(analog_bus1)
let en3 = v(x1.xs.en_s2d)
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
