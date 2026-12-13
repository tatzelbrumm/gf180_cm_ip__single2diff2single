v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {CACE template (startup) written by scripts/g2slot/cace_cores.py from oa_core_pd_tb.sch (drawing unchanged).} 160 -1700 0 0 0.4 0.4 {}
T {oa_core_pd_tb: Oguey-Aebischer core alone: unit current, supply, start-up, disable.} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = oa_core_pd. vdd from Vvdd5 (dc, or a 1 us ramp in the start-up case); en / en_b at vdd_5v0 levels (from s16_ctrl's oa5 / oa5_b in the slot).} -80 -1840 0 0 0.33 0.33 {}
T {Stand-in [N1] (code block STANDIN): the readout, a copy of P0 (4 / 4 um) and of its cascode P0C (1 / 1 um) on the core's gate lines vpg / vpc, into an ammeter Vrd at 2.0 V: the unit current a distribution leg copies 20 x.} -80 -1804 0 0 0.33 0.33 {}
T {Cases: on (op), off (op, en = 0), startup (vdd and en ramp 0 -> vdd in 1 us). Limits and kinds: results/oa_core_pd_tb_*.md.} -80 -1768 0 0 0.33 0.33 {}
C {oa_core_pd.sym} 900 -900 0 0 {name=x1}
N -80 -220 1360 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=Vvdd5
value="dc \{vdd\} pwl(0 \{vdd0\} \{tr\} \{vdd\})"}
N 0 -330 0 -1500 {lab=vdd5}
N 0 -270 0 -220 {lab=GND}
N 0 -1500 900 -1500 {lab=vdd5}
C {devices/lab_pin.sym} 0 -1500 0 0 {name=l2
sig_type=std_logic lab=vdd5}
N 900 -960 900 -1500 {lab=vdd5}
N 900 -840 900 -220 {lab=GND}
C {devices/vsource.sym} 240 -300 0 0 {name=Ven
value="dc \{en_v\} pwl(0 \{en0\} \{tr\} \{en_v\})"}
N 240 -270 240 -220 {lab=GND}
N 240 -330 240 -920 {lab=en}
N 240 -920 800 -920 {lab=en}
C {devices/lab_pin.sym} 240 -920 0 0 {name=l3
sig_type=std_logic lab=en}
C {devices/vsource.sym} 400 -300 0 0 {name=Venb
value="dc \{enb_v\}"}
N 400 -270 400 -220 {lab=GND}
N 400 -330 400 -900 {lab=en_b}
N 400 -900 800 -900 {lab=en_b}
C {devices/lab_pin.sym} 400 -900 0 0 {name=l4
sig_type=std_logic lab=en_b}
N 1000 -900 1060 -900 {lab=vpc}
C {devices/lab_pin.sym} 1060 -900 0 1 {name=l5
sig_type=std_logic lab=vpc}
N 1000 -920 1060 -920 {lab=vpg}
C {devices/lab_pin.sym} 1060 -920 0 1 {name=l6
sig_type=std_logic lab=vpg}
C {devices/code_shown.sym} -80 -60 0 0 {name=MODEL
only_toplevel=true
value="
* gf180mcuD: MOS corner and resistor corner (CACE conditions corner_mos, corner_r); MOS-cap, BJT, diode typical
.include CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/design.ngspice
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice CACE\{corner_mos=typical\}
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice res_CACE\{corner_r=typical\}
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice moscap_typical
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice bjt_typical
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice diode_typical
.temp CACE\{temp=27\}
"}
C {devices/code_shown.sym} 1100 -60 0 0 {name=STANDIN
only_toplevel=true
value="* [N1] readout of the unit current: a copy of P0 and of its cascode P0C (the bias_dist_pd leg's unit), into 2.0 V
XRP0 rp0 vpg vdd5 vdd5 pfet_06v0 W=4u L=4u nf=1
XRP0C rd vpc rp0 vdd5 pfet_06v0 W=1u L=1u nf=1
Vrd rd 0 2.0"}
C {devices/code_shown.sym} 2400 -60 0 0 {name=NGSPICE
only_toplevel=true
value=".include CACE\{DUT_path\}
.param vdd=CACE\{vdd=3.3\} tr=1u en_v=\{vdd\} en0=0 enb_v=0 vdd0=0
.option klu
.control
* as block_tb.py: supply and enable ramp 0 -> vdd in tr = 1 us; 90 % of the value at 8 us, after the ramp
tran 10n 8u 0 20n
meas tran a_fin find i(Vrd) at=7.9u
let l90 = 0.9*a_fin
meas tran a_t90 when i(Vrd)=$&l90 cross=1
let T90 = a_t90 - 1e-6
let Fin = a_fin
echo $&T90 $&Fin > CACE\{filename\}_CACE\{N\}.data
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
