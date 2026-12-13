v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
C {slot_16.sym} 0 0 0 0 {name=x1}
C {gf180mcu_IOPadSingle2Diff.sym} 700 -500 0 1 {name=XP0}
C {gf180mcu_IOPadDiff2Single.sym} 1200 -120 0 0 {name=XP1}
N 160 -520 220 -520 {lab=s0_outp}
N 220 -520 220 -580 {lab=s0_outp}
N 220 -580 520 -580 {lab=s0_outp}
N 160 -480 260 -480 {lab=s0_outn}
N 260 -480 260 -620 {lab=s0_outn}
N 260 -620 520 -620 {lab=s0_outn}
N 160 -440 300 -440 {lab=vcm}
N 300 -440 300 -460 {lab=vcm}
N 300 -460 520 -460 {lab=vcm}
N 160 -400 340 -400 {lab=vref}
N 340 -400 340 -540 {lab=vref}
N 340 -540 520 -540 {lab=vref}
N 160 -360 380 -360 {lab=s0_vbp}
N 380 -360 380 -500 {lab=s0_vbp}
N 380 -500 520 -500 {lab=s0_vbp}
N 160 -320 420 -320 {lab=s0_x}
N 420 -320 420 -420 {lab=s0_x}
N 420 -420 520 -420 {lab=s0_x}
N 160 -280 460 -280 {lab=s0_y}
N 460 -280 460 -380 {lab=s0_y}
N 460 -380 520 -380 {lab=s0_y}
C {devices/lab_wire.sym} 190 -440 0 0 {name=lw_vcm sig_type=std_logic lab=vcm}
C {devices/lab_wire.sym} 190 -400 0 0 {name=lw_vref sig_type=std_logic lab=vref}
N 100 560 100 580 {lab=s0_xc}
C {devices/lab_pin.sym} 100 580 1 1 {name=ls_xc sig_type=std_logic lab=s0_xc}
N 580 -320 580 -300 {lab=s0_xc}
C {devices/lab_pin.sym} 580 -300 1 1 {name=lp_xc sig_type=std_logic lab=s0_xc}
N 140 560 140 580 {lab=s0_yc}
C {devices/lab_pin.sym} 140 580 1 1 {name=ls_yc sig_type=std_logic lab=s0_yc}
N 620 -320 620 -300 {lab=s0_yc}
C {devices/lab_pin.sym} 620 -300 1 1 {name=lp_yc sig_type=std_logic lab=s0_yc}
N 160 -240 1020 -240 {lab=en_hvd}
N 160 -200 1020 -200 {lab=s1_vfb}
N 160 -160 1020 -160 {lab=s1_vabp}
N 160 -120 1020 -120 {lab=s1_a}
N 160 -80 1020 -80 {lab=s1_vcn2}
N 160 -40 1020 -40 {lab=s1_b}
N 160 0 1020 0 {lab=s1_vabn}
C {devices/lab_wire.sym} 190 -240 0 0 {name=lw_en_hvd sig_type=std_logic lab=en_hvd}
N 160 40 200 40 {lab=do0}
C {devices/lab_pin.sym} 200 40 0 1 {name=ldo0 sig_type=std_logic lab=do0}
N 160 80 200 80 {lab=do1}
C {devices/lab_pin.sym} 200 80 0 1 {name=ldo1 sig_type=std_logic lab=do1}
N 160 120 200 120 {lab=do2}
C {devices/lab_pin.sym} 200 120 0 1 {name=ldo2 sig_type=std_logic lab=do2}
N 160 160 200 160 {lab=do3}
C {devices/lab_pin.sym} 200 160 0 1 {name=ldo3 sig_type=std_logic lab=do3}
N 160 200 200 200 {lab=do4}
C {devices/lab_pin.sym} 200 200 0 1 {name=ldo4 sig_type=std_logic lab=do4}
N 160 240 200 240 {lab=do5}
C {devices/lab_pin.sym} 200 240 0 1 {name=ldo5 sig_type=std_logic lab=do5}
N 160 280 200 280 {lab=do6}
C {devices/lab_pin.sym} 200 280 0 1 {name=ldo6 sig_type=std_logic lab=do6}
N 160 320 200 320 {lab=do7}
C {devices/lab_pin.sym} 200 320 0 1 {name=ldo7 sig_type=std_logic lab=do7}
N 160 360 200 360 {lab=do8}
C {devices/lab_pin.sym} 200 360 0 1 {name=ldo8 sig_type=std_logic lab=do8}
N 160 400 200 400 {lab=do9}
C {devices/lab_pin.sym} 200 400 0 1 {name=ldo9 sig_type=std_logic lab=do9}
N 160 440 200 440 {lab=do10}
C {devices/lab_pin.sym} 200 440 0 1 {name=ldo10 sig_type=std_logic lab=do10}
N 160 480 200 480 {lab=do11}
C {devices/lab_pin.sym} 200 480 0 1 {name=ldo11 sig_type=std_logic lab=do11}
N 880 -500 920 -500 {lab=padin}
C {devices/res.sym} 950 -500 1 0 {name=Rsrc value=50 m=1}
N 980 -500 1040 -500 {lab=padsrc}
C {devices/lab_wire.sym} 1020 -500 0 1 {name=lw_padsrc sig_type=std_logic lab=padsrc}
C {devices/bsource.sym} 1040 -470 0 0 {name=Bpad VAR=V FUNC="v(vref)+0.1" m=1}
C {devices/gnd.sym} 1040 -440 0 0 {name=lg_pad lab=0}
C {devices/lab_wire.sym} 900 -500 0 0 {name=lw_padin sig_type=std_logic lab=padin}
N 1380 -120 1460 -120 {lab=padout}
C {devices/res.sym} 1460 -90 0 0 {name=Rload value=1k m=1}
C {devices/gnd.sym} 1460 -60 0 0 {name=lg_load lab=0}
C {devices/lab_wire.sym} 1420 -120 0 0 {name=lw_padout sig_type=std_logic lab=padout}
C {devices/gnd.sym} 660 -320 0 0 {name=lg_p0_dvss lab=0}
C {devices/gnd.sym} 740 -320 0 0 {name=lg_p0_vss lab=0}
N 660 -680 660 -840 {lab=ring}
N 740 -680 740 -880 {lab=vddd}
C {devices/gnd.sym} 1160 60 0 0 {name=lg_p1_dvss lab=0}
C {devices/gnd.sym} 1240 60 0 0 {name=lg_p1_vss lab=0}
N 1160 -300 1160 -840 {lab=ring}
N 1240 -300 1240 -880 {lab=vddd}
C {devices/vsource.sym} -2900 900 0 0 {name=Vddd value="\{vdd3\}" savecurrent=false}
N -2900 870 -2900 -880 {lab=vddd}
N -2900 -880 1240 -880 {lab=vddd}
C {devices/lab_wire.sym} -2840 -880 0 0 {name=lw_vddd_l sig_type=std_logic lab=vddd}
C {devices/lab_wire.sym} 1180 -880 0 1 {name=lw_vddd_r sig_type=std_logic lab=vddd}
C {devices/vsource.sym} -2760 900 0 0 {name=Vring value="\{vdd5\}" savecurrent=false}
N -2760 870 -2760 -840 {lab=ring}
N -2760 -840 1160 -840 {lab=ring}
C {devices/lab_wire.sym} -2700 -840 0 0 {name=lw_ring_l sig_type=std_logic lab=ring}
C {devices/lab_wire.sym} 1100 -840 0 1 {name=lw_ring_r sig_type=std_logic lab=ring}
C {devices/vsource.sym} -2620 900 0 0 {name=V5 value="PWL(0 0 5u \{vdd5\})" savecurrent=false}
N -2620 870 -2620 -800 {lab=vdd_5v0}
N -2620 -800 20 -800 {lab=vdd_5v0}
C {devices/lab_wire.sym} -2560 -800 0 0 {name=lw_vdd_5v0_l sig_type=std_logic lab=vdd_5v0}
C {devices/lab_wire.sym} -40 -800 0 1 {name=lw_vdd_5v0_r sig_type=std_logic lab=vdd_5v0}
C {devices/vsource.sym} -2480 900 0 0 {name=V3 value="PWL(0 0 5u \{vdd3\})" savecurrent=false}
N -2480 870 -2480 -760 {lab=vdd_3v3}
N -2480 -760 -20 -760 {lab=vdd_3v3}
C {devices/lab_wire.sym} -2420 -760 0 0 {name=lw_vdd_3v3_l sig_type=std_logic lab=vdd_3v3}
C {devices/lab_wire.sym} -80 -760 0 1 {name=lw_vdd_3v3_r sig_type=std_logic lab=vdd_3v3}
N -20 -560 -20 -760 {lab=vdd_3v3}
N 20 -560 20 -800 {lab=vdd_5v0}
C {devices/vsource.sym} -2320 900 0 0 {name=Ven value="PWL(0 0 5u 0 10u \{vdd3*ben\})" savecurrent=false}
N -2320 870 -2320 -520 {lab=enable}
N -2320 -520 -160 -520 {lab=enable}
C {devices/lab_wire.sym} -2260 -520 0 0 {name=lw_enable sig_type=std_logic lab=enable}
C {devices/vsource.sym} -2180 900 0 0 {name=Vd0 value="\{vdd3*b0\}" savecurrent=false}
N -2180 870 -2180 -480 {lab=d0}
N -2180 -480 -160 -480 {lab=d0}
C {devices/lab_wire.sym} -2120 -480 0 0 {name=lw_d0 sig_type=std_logic lab=d0}
C {devices/vsource.sym} -2040 900 0 0 {name=Vd1 value="\{vdd3*b1\}" savecurrent=false}
N -2040 870 -2040 -440 {lab=d1}
N -2040 -440 -160 -440 {lab=d1}
C {devices/lab_wire.sym} -1980 -440 0 0 {name=lw_d1 sig_type=std_logic lab=d1}
C {devices/vsource.sym} -1900 900 0 0 {name=Vd2 value="\{vdd3*b2\}" savecurrent=false}
N -1900 870 -1900 -400 {lab=d2}
N -1900 -400 -160 -400 {lab=d2}
C {devices/lab_wire.sym} -1840 -400 0 0 {name=lw_d2 sig_type=std_logic lab=d2}
C {devices/vsource.sym} -1760 900 0 0 {name=Vd3 value="\{vdd3*b3\}" savecurrent=false}
N -1760 870 -1760 -360 {lab=d3}
N -1760 -360 -160 -360 {lab=d3}
C {devices/lab_wire.sym} -1700 -360 0 0 {name=lw_d3 sig_type=std_logic lab=d3}
C {devices/vsource.sym} -1620 900 0 0 {name=Vd4 value="\{vdd3*b4\}" savecurrent=false}
N -1620 870 -1620 -320 {lab=d4}
N -1620 -320 -160 -320 {lab=d4}
C {devices/lab_wire.sym} -1560 -320 0 0 {name=lw_d4 sig_type=std_logic lab=d4}
C {devices/vsource.sym} -1480 900 0 0 {name=Vd5 value="\{vdd3*b5\}" savecurrent=false}
N -1480 870 -1480 -280 {lab=d5}
N -1480 -280 -160 -280 {lab=d5}
C {devices/lab_wire.sym} -1420 -280 0 0 {name=lw_d5 sig_type=std_logic lab=d5}
C {devices/vsource.sym} -1340 900 0 0 {name=Vd6 value="\{vdd3*b6\}" savecurrent=false}
N -1340 870 -1340 -240 {lab=d6}
N -1340 -240 -160 -240 {lab=d6}
C {devices/lab_wire.sym} -1280 -240 0 0 {name=lw_d6 sig_type=std_logic lab=d6}
C {devices/bsource.sym} -1180 900 0 0 {name=Bf0 VAR=V FUNC="v(vcm)+0.2" m=1}
N -1180 870 -1180 -200 {lab=f0}
N -1180 -200 -630 -200 {lab=f0}
C {devices/lab_wire.sym} -1120 -200 0 0 {name=lw_f0 sig_type=std_logic lab=f0}
C {devices/res.sym} -600 -200 1 0 {name=Rf0 value=\{rfeed\} m=1}
N -570 -200 -160 -200 {lab=bus0}
C {devices/lab_wire.sym} -200 -200 0 1 {name=lw_bus0 sig_type=std_logic lab=bus0}
C {devices/bsource.sym} -1040 900 0 0 {name=Bf1 VAR=V FUNC="v(vcm)-0.2" m=1}
N -1040 870 -1040 -160 {lab=f1}
N -1040 -160 -510 -160 {lab=f1}
C {devices/lab_wire.sym} -980 -160 0 0 {name=lw_f1 sig_type=std_logic lab=f1}
C {devices/res.sym} -480 -160 1 0 {name=Rf1 value=\{rfeed\} m=1}
N -450 -160 -160 -160 {lab=bus1}
C {devices/lab_wire.sym} -200 -160 0 1 {name=lw_bus1 sig_type=std_logic lab=bus1}
C {devices/vsource.sym} -900 900 0 0 {name=Ve2 value=1.25 savecurrent=false}
N -900 870 -900 -120 {lab=e2}
N -900 -120 -630 -120 {lab=e2}
C {devices/lab_wire.sym} -840 -120 0 0 {name=lw_e2 sig_type=std_logic lab=e2}
C {devices/res.sym} -600 -120 1 0 {name=Re2 value=\{rext\} m=1}
N -570 -120 -160 -120 {lab=bus2}
C {devices/lab_wire.sym} -200 -120 0 1 {name=lw_bus2 sig_type=std_logic lab=bus2}
C {devices/vsource.sym} -760 900 0 0 {name=Ve3 value=0.55 savecurrent=false}
N -760 870 -760 -80 {lab=e3}
N -760 -80 -510 -80 {lab=e3}
C {devices/lab_wire.sym} -700 -80 0 0 {name=lw_e3 sig_type=std_logic lab=e3}
C {devices/res.sym} -480 -80 1 0 {name=Re3 value=\{rext\} m=1}
N -450 -80 -160 -80 {lab=bus3}
C {devices/lab_wire.sym} -200 -80 0 1 {name=lw_bus3 sig_type=std_logic lab=bus3}
C {devices/res.sym} -360 900 0 0 {name=Rb0 value=100Meg m=1}
N -360 870 -360 -200 {lab=bus0}
C {devices/res.sym} -280 900 0 0 {name=Rb1 value=100Meg m=1}
N -280 870 -280 -160 {lab=bus1}
N -2900 930 20 930 {lab=0}
N -20 560 -20 930 {lab=0}
N 20 560 20 930 {lab=0}
C {devices/gnd.sym} -2960 930 0 0 {name=lg_bus lab=0}
N -2960 930 -2900 930 {lab=0}
T {slot_16: references and supply currents per mode (CACE template, task V row 6)} -2900 -1300 0 0 0.8 0.8 {}
T {Written by scripts/g2slot/cace_slot16.py: edit the generator, not this sheet.
DUT x1 = slot_16 (schematic view: netlist of slot_16.sch; rcx view: the extracted delivered slot_16).
XP0 / XP1: the input / output pad parts (templates/pad_parts.spice), loads of the slot's core-edge pins.
Power-up transient (owner 13 Dec): vdd_3v3 and vdd_5v0 ramp 0 -> V in 5 us, enable 5 -> 10 us, 120 us; values = averages
over 96 .. 120 us. The DC op was ill-conditioned at some corners (several DC states). MOS caps linear 2.0 / 2.1 fF/um2
(templates/caps_lin.spice, as slot_modes.py): the PDK form stalls transients; the end values do not depend on C(V).
Mode (condition mode): 0 default (OA) 1 bandgap 2 swap 3 mon 4 feed (bus0/1 = vcm +- 0.2 V via 1 kOhm)
5 ext (bus2/3 = 1.25 / 0.55 V via 10 kOhm) 6 disabled. Input pad: vref + 0.1 V through 50 Ohm; output pad: 1 kOhm.} -2900 -1200 0 0 0.4 0.4 {}
C {devices/code_shown.sym} -2900 1060 0 0 {name=MODEL only_toplevel=true
value="
* ---- MOS capacitors linear, BEFORE the PDK libraries (ngspice keeps the first .subckt of a name)
.include CACE\{templates\}/caps_lin.spice
* ---- gf180mcuD models: MOS corner and resistor corner varied independently (conditions corner_mos,
*      corner_r); MOS-cap, BJT, diode corners typical
.include CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/design.ngspice
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice CACE\{corner_mos=typical\}
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice res_CACE\{corner_r=typical\}
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice moscap_typical
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice bjt_typical
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice diode_typical
.include CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice
* ---- the pad parts (loads of the slot's core-edge pins)
.include CACE\{templates\}/pad_parts.spice
"}
C {devices/code_shown.sym} -1400 1060 0 0 {name=PARAMS only_toplevel=true
value="
* ---- supplies and mode -> dig_in bits (scripts/g2slot/slot_modes.py CASES; key = dig_in3 1, dig_in4 0)
.param vdd3=CACE\{vdd3=3.3\} vdd5=CACE\{vdd5=5.0\} mode=CACE\{mode=0\}
.param ben = \{mode==6 ? 0 : 1\}
.param b0 = \{mode==2 || mode==4 ? 1 : 0\}
.param b1 = \{mode==3 || mode==4 ? 1 : 0\}
.param b2 = \{mode==4 ? 1 : 0\}
.param b3 = \{mode>=1 && mode<=5 ? 1 : 0\}
.param b4 = 0
.param b5 = \{mode==5 ? 1 : 0\}
.param b6 = \{mode==1 ? 1 : 0\}
.param rfeed = \{mode==4 ? 1e3 : 1e12\}
.param rext = \{mode==5 ? 1e4 : 1e12\}
"}
C {devices/code_shown.sym} -200 1060 0 0 {name=NGSPICE simulator=ngspice only_toplevel=true
value="
.include CACE\{DUT_path\}
.temp CACE\{temp\}
* power-up transient; no KLU; rshunt as slot_modes.py
.option savecurrents=0 rshunt=1e12
.control
tran 0.5u 120u 0 0.2u
* a_*: a meas named like a node would shadow it
meas tran a_vcm avg v(vcm) from=96u to=120u
meas tran a_vref avg v(vref) from=96u to=120u
meas tran a_enh avg v(en_hvd) from=96u to=120u
meas tran a_i5 avg i(V5) from=96u to=120u
meas tran a_i3 avg i(V3) from=96u to=120u
meas tran a_ir avg i(Vring) from=96u to=120u
meas tran a_id avg i(Vddd) from=96u to=120u
meas tran a_po avg v(padout) from=96u to=120u
* SI units (A, V): CACE scales to the deck's display units (uA, nA)
let Vcm = a_vcm
let Vref = a_vref
let Ven_hvd = a_enh
let Ivdd5 = -a_i5
let Ivdd3 = -a_i3
let Iring = -a_ir
let Ivddd = -a_id
let Vpadout = a_po
echo $&Vcm $&Vref $&Ven_hvd $&Ivdd5 $&Ivdd3 $&Iring $&Ivddd $&Vpadout > CACE\{filename\}_CACE\{N\}.data
.endc
"}
