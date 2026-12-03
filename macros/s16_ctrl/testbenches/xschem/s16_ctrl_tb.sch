v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {s16_ctrl_tb: Control alone: modes and switch matrix, logic outputs, static currents, enable delays, enable rule.} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = s16_ctrl. Each switch net is held by an ideal source a few 10 mV apart around its working voltage; per mode the conductances of the switches the mode table closes are solved from the source currents (black box, so the same check runs on an extracted netlist), and the unexplained current shows any switch closed by mistake.} -80 -1840 0 0 0.33 0.33 {}
T {Cases: 9 modes (op, nets near their working voltage), leak (disabled, >= 1 V across every switch), v3off / v5off (enable rule), delay (tran).} -80 -1804 0 0 0.33 0.33 {}
T {No stand-in (ideal sources).} -80 -1768 0 0 0.33 0.33 {}
C {s16_ctrl.sym} 2040 -900 0 0 {name=x1}
N -80 -220 5400 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=Vvdd3
value="dc \{v3\} pwl(0 \{v30\} \{tr\} \{v3\})"}
N 0 -330 0 -1500 {lab=vdd3}
N 0 -270 0 -220 {lab=GND}
N 0 -1500 2020 -1500 {lab=vdd3}
C {devices/lab_pin.sym} 0 -1500 0 0 {name=l2
sig_type=std_logic lab=vdd3}
C {devices/vsource.sym} 160 -300 0 0 {name=Vvdd5
value="dc \{vdd\} pwl(0 \{vdd0\} \{tr5\} \{vdd\})"}
N 160 -330 160 -1460 {lab=vdd5}
N 160 -270 160 -220 {lab=GND}
N 160 -1460 2060 -1460 {lab=vdd5}
C {devices/lab_pin.sym} 160 -1460 0 0 {name=l3
sig_type=std_logic lab=vdd5}
N 2020 -1140 2020 -1500 {lab=vdd3}
N 2060 -1140 2060 -1460 {lab=vdd5}
N 2040 -660 2040 -220 {lab=GND}
C {devices/vsource.sym} 400 -300 0 0 {name=Venable
value="dc \{en\} pwl(0 \{en0\} \{te1\} \{en0\} \{te2\} \{en\} \{te3\} \{en\} \{te4\} \{en0\})"}
N 400 -270 400 -220 {lab=GND}
N 400 -330 400 -1100 {lab=enable}
N 400 -1100 1920 -1100 {lab=enable}
C {devices/lab_pin.sym} 400 -1100 0 0 {name=l4
sig_type=std_logic lab=enable}
C {devices/vsource.sym} 560 -300 0 0 {name=Vd0
value="dc \{b0\}"}
N 560 -270 560 -220 {lab=GND}
N 560 -330 560 -1080 {lab=d0}
N 560 -1080 1920 -1080 {lab=d0}
C {devices/lab_pin.sym} 560 -1080 0 0 {name=l5
sig_type=std_logic lab=d0}
C {devices/vsource.sym} 720 -300 0 0 {name=Vd1
value="dc \{b1\}"}
N 720 -270 720 -220 {lab=GND}
N 720 -330 720 -1060 {lab=d1}
N 720 -1060 1920 -1060 {lab=d1}
C {devices/lab_pin.sym} 720 -1060 0 0 {name=l6
sig_type=std_logic lab=d1}
C {devices/vsource.sym} 880 -300 0 0 {name=Vd2
value="dc \{b2\}"}
N 880 -270 880 -220 {lab=GND}
N 880 -330 880 -1040 {lab=d2}
N 880 -1040 1920 -1040 {lab=d2}
C {devices/lab_pin.sym} 880 -1040 0 0 {name=l7
sig_type=std_logic lab=d2}
C {devices/vsource.sym} 1040 -300 0 0 {name=Vd3
value="dc \{b3\}"}
N 1040 -270 1040 -220 {lab=GND}
N 1040 -330 1040 -1020 {lab=d3}
N 1040 -1020 1920 -1020 {lab=d3}
C {devices/lab_pin.sym} 1040 -1020 0 0 {name=l8
sig_type=std_logic lab=d3}
C {devices/vsource.sym} 1200 -300 0 0 {name=Vd4
value="dc \{b4\}"}
N 1200 -270 1200 -220 {lab=GND}
N 1200 -330 1200 -1000 {lab=d4}
N 1200 -1000 1920 -1000 {lab=d4}
C {devices/lab_pin.sym} 1200 -1000 0 0 {name=l9
sig_type=std_logic lab=d4}
C {devices/vsource.sym} 1360 -300 0 0 {name=Vd5
value="dc \{b5\}"}
N 1360 -270 1360 -220 {lab=GND}
N 1360 -330 1360 -980 {lab=d5}
N 1360 -980 1920 -980 {lab=d5}
C {devices/lab_pin.sym} 1360 -980 0 0 {name=l10
sig_type=std_logic lab=d5}
C {devices/vsource.sym} 1520 -300 0 0 {name=Vd6
value="dc \{b6\}"}
N 1520 -270 1520 -220 {lab=GND}
N 1520 -330 1520 -960 {lab=d6}
N 1520 -960 1920 -960 {lab=d6}
C {devices/lab_pin.sym} 1520 -960 0 0 {name=l11
sig_type=std_logic lab=d6}
N 2160 -720 2360 -720 {lab=vref_pad}
C {devices/lab_pin.sym} 2360 -720 0 1 {name=l12
sig_type=std_logic lab=vref_pad}
C {devices/vsource.sym} 2360 -300 0 0 {name=Vvref_pad
value="dc \{v_vref_pad\}"}
N 2360 -330 2360 -720 {lab=vref_pad}
N 2360 -270 2360 -220 {lab=GND}
N 2160 -740 2520 -740 {lab=vcm_pad}
C {devices/lab_pin.sym} 2520 -740 0 1 {name=l13
sig_type=std_logic lab=vcm_pad}
C {devices/vsource.sym} 2520 -300 0 0 {name=Vvcm_pad
value="dc \{v_vcm_pad\}"}
N 2520 -330 2520 -740 {lab=vcm_pad}
N 2520 -270 2520 -220 {lab=GND}
N 2160 -760 2680 -760 {lab=vref_rb}
C {devices/lab_pin.sym} 2680 -760 0 1 {name=l14
sig_type=std_logic lab=vref_rb}
C {devices/vsource.sym} 2680 -300 0 0 {name=Vvref_rb
value="dc \{v_vref_rb\}"}
N 2680 -330 2680 -760 {lab=vref_rb}
N 2680 -270 2680 -220 {lab=GND}
N 2160 -780 2840 -780 {lab=vcm_rb}
C {devices/lab_pin.sym} 2840 -780 0 1 {name=l15
sig_type=std_logic lab=vcm_rb}
C {devices/vsource.sym} 2840 -300 0 0 {name=Vvcm_rb
value="dc \{v_vcm_rb\}"}
N 2840 -330 2840 -780 {lab=vcm_rb}
N 2840 -270 2840 -220 {lab=GND}
N 2160 -800 3000 -800 {lab=bus1}
C {devices/lab_pin.sym} 3000 -800 0 1 {name=l16
sig_type=std_logic lab=bus1}
C {devices/vsource.sym} 3000 -300 0 0 {name=Vbus1
value="dc \{v_bus1\}"}
N 3000 -330 3000 -800 {lab=bus1}
N 3000 -270 3000 -220 {lab=GND}
N 2160 -820 3160 -820 {lab=bus0}
C {devices/lab_pin.sym} 3160 -820 0 1 {name=l17
sig_type=std_logic lab=bus0}
C {devices/vsource.sym} 3160 -300 0 0 {name=Vbus0
value="dc \{v_bus0\}"}
N 3160 -330 3160 -820 {lab=bus0}
N 3160 -270 3160 -220 {lab=GND}
N 2160 -840 3320 -840 {lab=vinn}
C {devices/lab_pin.sym} 3320 -840 0 1 {name=l18
sig_type=std_logic lab=vinn}
C {devices/vsource.sym} 3320 -300 0 0 {name=Vvinn
value="dc \{v_vinn\}"}
N 3320 -330 3320 -840 {lab=vinn}
N 3320 -270 3320 -220 {lab=GND}
N 2160 -860 3480 -860 {lab=vinp}
C {devices/lab_pin.sym} 3480 -860 0 1 {name=l19
sig_type=std_logic lab=vinp}
C {devices/vsource.sym} 3480 -300 0 0 {name=Vvinp
value="dc \{v_vinp\}"}
N 3480 -330 3480 -860 {lab=vinp}
N 3480 -270 3480 -220 {lab=GND}
N 2160 -880 3640 -880 {lab=outn}
C {devices/lab_pin.sym} 3640 -880 0 1 {name=l20
sig_type=std_logic lab=outn}
C {devices/vsource.sym} 3640 -300 0 0 {name=Voutn
value="dc \{v_outn\}"}
N 3640 -330 3640 -880 {lab=outn}
N 3640 -270 3640 -220 {lab=GND}
N 2160 -900 3800 -900 {lab=outp}
C {devices/lab_pin.sym} 3800 -900 0 1 {name=l21
sig_type=std_logic lab=outp}
C {devices/vsource.sym} 3800 -300 0 0 {name=Voutp
value="dc \{v_outp\}"}
N 3800 -330 3800 -900 {lab=outp}
N 3800 -270 3800 -220 {lab=GND}
N 2160 -920 2220 -920 {lab=bs5_b}
C {devices/lab_pin.sym} 2220 -920 0 1 {name=l22
sig_type=std_logic lab=bs5_b}
N 2160 -940 2220 -940 {lab=bs5}
C {devices/lab_pin.sym} 2220 -940 0 1 {name=l23
sig_type=std_logic lab=bs5}
N 2160 -960 2220 -960 {lab=bg5_b}
C {devices/lab_pin.sym} 2220 -960 0 1 {name=l24
sig_type=std_logic lab=bg5_b}
N 2160 -980 2220 -980 {lab=bg5}
C {devices/lab_pin.sym} 2220 -980 0 1 {name=l25
sig_type=std_logic lab=bg5}
N 2160 -1000 2220 -1000 {lab=oa5_b}
C {devices/lab_pin.sym} 2220 -1000 0 1 {name=l26
sig_type=std_logic lab=oa5_b}
N 2160 -1020 2220 -1020 {lab=oa5}
C {devices/lab_pin.sym} 2220 -1020 0 1 {name=l27
sig_type=std_logic lab=oa5}
N 2160 -1040 2220 -1040 {lab=en5_b}
C {devices/lab_pin.sym} 2220 -1040 0 1 {name=l28
sig_type=std_logic lab=en5_b}
N 2160 -1060 2220 -1060 {lab=en5}
C {devices/lab_pin.sym} 2220 -1060 0 1 {name=l29
sig_type=std_logic lab=en5}
N 2160 -1080 2220 -1080 {lab=en_3v3_b}
C {devices/lab_pin.sym} 2220 -1080 0 1 {name=l30
sig_type=std_logic lab=en_3v3_b}
N 2160 -1100 2220 -1100 {lab=en_3v3}
C {devices/lab_pin.sym} 2220 -1100 0 1 {name=l31
sig_type=std_logic lab=en_3v3}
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
value=".param v3=3.3 v30=\{v3\} tr=1u vdd=5.0 vdd0=\{vdd\} tr5=1u en=\{v3\} en0=\{en\} te1=1 te2=2 te3=3 te4=4 b0=0 b1=0 b2=0 b3=0 b4=0 b5=0 b6=0 v_outp=1.14 v_outn=1.12 v_vinp=1.1 v_vinn=1.08 v_bus0=1.06 v_bus1=1.13 v_vcm_rb=1.17 v_vref_rb=0.62 v_vcm_pad=1.13 v_vref_pad=0.58
.option klu
.control
op
let r_i_outp = i(Voutp)
let r_i_outn = i(Voutn)
let r_i_vinp = i(Vvinp)
let r_i_vinn = i(Vvinn)
let r_i_bus0 = i(Vbus0)
let r_i_bus1 = i(Vbus1)
let r_i_vcm_rb = i(Vvcm_rb)
let r_i_vref_rb = i(Vvref_rb)
let r_i_vcm_pad = i(Vvcm_pad)
let r_i_vref_pad = i(Vvref_pad)
let r_en_3v3 = v(en_3v3)
let r_en_3v3_b = v(en_3v3_b)
let r_en5 = v(en5)
let r_en5_b = v(en5_b)
let r_oa5 = v(oa5)
let r_oa5_b = v(oa5_b)
let r_bg5 = v(bg5)
let r_bg5_b = v(bg5_b)
let r_bs5 = v(bs5)
let r_bs5_b = v(bs5_b)
let r_i3 = -i(Vvdd3)
let r_i5 = -i(Vvdd5)
echo RESULT i_outp=$&r_i_outp i_outn=$&r_i_outn i_vinp=$&r_i_vinp i_vinn=$&r_i_vinn i_bus0=$&r_i_bus0 i_bus1=$&r_i_bus1 i_vcm_rb=$&r_i_vcm_rb i_vref_rb=$&r_i_vref_rb i_vcm_pad=$&r_i_vcm_pad i_vref_pad=$&r_i_vref_pad en_3v3=$&r_en_3v3 en_3v3_b=$&r_en_3v3_b en5=$&r_en5 en5_b=$&r_en5_b oa5=$&r_oa5 oa5_b=$&r_oa5_b bg5=$&r_bg5 bg5_b=$&r_bg5_b bs5=$&r_bs5 bs5_b=$&r_bs5_b i3=$&r_i3 i5=$&r_i5
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
