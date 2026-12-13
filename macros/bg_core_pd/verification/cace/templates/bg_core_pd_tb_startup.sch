v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {CACE template (startup) written by scripts/g2slot/cace_cores.py from bg_core_pd_tb.sch (drawing unchanged).} 160 -1700 0 0 0.4 0.4 {}
T {bg_core_pd_tb: Bandgap core alone: unit current x the pads' unit resistor (tracking), temperature, supply, start-up, disable.} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = bg_core_pd. vdd from Vvdd5 (dc, or a 1 us ramp in the start-up case); en / en_b at vdd_5v0 levels.} -80 -1840 0 0 0.33 0.33 {}
T {Stand-in [N1] (STANDIN): the readout, a copy of PB (24 / 4 um nf 4) and PBC (12 / 1 um nf 2) on vpg / vpc, into a copy of the pads' unit resistor R_unit (4 x 36.3 um stripes of ppolyf_u_1k_6p0): v(rd) = I x R_unit.} -80 -1804 0 0 0.33 0.33 {}
T {Cases: on (op), off (op), startup (1 us ramp).} -80 -1768 0 0 0.33 0.33 {}
C {bg_core_pd.sym} 860 -900 0 0 {name=x1}
N -80 -220 1280 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=Vvdd5
value="dc \{vdd\} pwl(0 \{vdd0\} \{tr\} \{vdd\})"}
N 0 -330 0 -1500 {lab=vdd5}
N 0 -270 0 -220 {lab=GND}
N 0 -1500 880 -1500 {lab=vdd5}
C {devices/lab_pin.sym} 0 -1500 0 0 {name=l2
sig_type=std_logic lab=vdd5}
N 880 -960 880 -1500 {lab=vdd5}
N 860 -840 860 -220 {lab=GND}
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
N 400 -330 400 -880 {lab=en_b}
N 400 -880 800 -880 {lab=en_b}
C {devices/lab_pin.sym} 400 -880 0 0 {name=l4
sig_type=std_logic lab=en_b}
N 920 -920 980 -920 {lab=vpc}
C {devices/lab_pin.sym} 980 -920 0 1 {name=l5
sig_type=std_logic lab=vpc}
N 920 -940 980 -940 {lab=vpg}
C {devices/lab_pin.sym} 980 -940 0 1 {name=l6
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
value="* [N1] readout: a copy of PB and its cascode PBC (a bias_dist_pd BG leg, 1 : 1) into the pads' unit resistor
XRPB rpb vpg vdd5 vdd5 pfet_06v0 W=24u L=4u nf=4
XRPBC rd vpc rpb vdd5 pfet_06v0 W=12u L=1u nf=2
* R_unit: the pads' unit resistor, 4 stripes of ppolyf_u_1k_6p0 1 x 36.3 um in series
XRU1 rd ru1 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRU2 ru1 ru2 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRU3 ru2 ru3 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRU4 ru3 0 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u"}
C {devices/code_shown.sym} 2400 -60 0 0 {name=NGSPICE
only_toplevel=true
value=".include CACE\{DUT_path\}
.param vdd=CACE\{vdd=3.3\} tr=1u en_v=\{vdd\} en0=0 enb_v=0 vdd0=0
.option klu
.control
* as block_tb.py: supply and enable ramp 0 -> vdd in tr = 1 us; 90 % of the value at 8 us, after the ramp
tran 10n 8u 0 20n
meas tran a_fin find v(rd) at=7.9u
let l90 = 0.9*a_fin
meas tran a_t90 when v(rd)=$&l90 cross=1
let T90 = a_t90 - 1e-6
let Fin = a_fin
echo $&T90 $&Fin > CACE\{filename\}_CACE\{N\}.data
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
