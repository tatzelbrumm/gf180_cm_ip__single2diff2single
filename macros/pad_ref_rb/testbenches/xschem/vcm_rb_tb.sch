v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {vcm_rb_tb: vcm generator alone: vcm = ivcm x RVCM buffered; window, follower error, load, disable.} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = vcm_rb. Load on vcm: an ideal current iload (0, +-0.1 uA).} -80 -1840 0 0 0.33 0.33 {}
T {Stand-ins (STANDIN): [N-vbp] the tree's vbp from a diode-connected copy of BP (8 / 4 um) fed by 2 uA (the tree's NBP current at iref = 5 uA); [N-ivcm] the bandgap leg as a current following 1 / R (the bandgap's typical I x R_unit across a copy of R_unit).} -80 -1804 0 0 0.33 0.33 {}
T {Cases: on, load +0.1 / -0.1 uA, off (en_b = 1, ivcm and the tree off).} -80 -1768 0 0 0.33 0.33 {}
C {vcm_rb.sym} 1060 -900 0 0 {name=x1}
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
N 1060 -980 1060 -1500 {lab=vdd5}
N 1060 -820 1060 -220 {lab=GND}
N 900 -940 960 -940 {lab=ivcm}
C {devices/lab_pin.sym} 900 -940 0 0 {name=l3
sig_type=std_logic lab=ivcm}
N 900 -920 960 -920 {lab=vbp}
C {devices/lab_pin.sym} 900 -920 0 0 {name=l4
sig_type=std_logic lab=vbp}
C {devices/vsource.sym} 560 -300 0 0 {name=Venb
value="dc \{enb_v\}"}
N 560 -270 560 -220 {lab=GND}
N 560 -330 560 -880 {lab=en_b}
N 560 -880 960 -880 {lab=en_b}
C {devices/lab_pin.sym} 560 -880 0 0 {name=l5
sig_type=std_logic lab=en_b}
N 1160 -900 1360 -900 {lab=vcm}
C {devices/lab_pin.sym} 1360 -900 0 1 {name=l6
sig_type=std_logic lab=vcm}
C {devices/isource.sym} 1360 -300 0 0 {name=Iload
value="dc \{iload\}"}
N 1360 -330 1360 -900 {lab=vcm}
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
value="* [N-vbp] the tree's vbp: a diode-connected copy of BP (8 / 4) fed by ibp (2 uA, NBP = 2 / 5 of NI at iref 5 uA)
XSBP vbp vbp vdd5 vdd5 pfet_06v0 W=8u L=4u nf=1
IBP vbp 0 \{ibp\}
* [N-ivcm] the bandgap leg: a current that follows 1 / R of the resistor stripe. An ideal vbgi across a copy of the
*   pads' unit resistor R_unit (vbgi = the bandgap's typical I x R_unit at this supply: 0.7644 V at 3.0 V + 11.16 mV/V,
*   bg_core_pd_tb / tracking.txt @ cd9e1fb1); its current, scaled by kv, flows into ivcm (CCCS FIV)
VBGI rsa 0 \{vbgi\}
XRS1 rsa rs1 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRS2 rs1 rs2 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRS3 rs2 rs3 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRS4 rs3 0 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
FIV ivcm 0 VBGI \{kv\}"}
C {devices/code_shown.sym} 2400 -60 0 0 {name=NGSPICE
only_toplevel=true
value=".param vdd=3.3 vdd0=\{vdd\} tr=1u ibp=2u vbgi=\{0.7644+0.01116*(vdd-3.0)\} kv=1 iload=0 enb_v=0
.option klu
.control
op
let r_vcm = v(vcm)
let r_verr = v(vcm) - v(ivcm)
let r_idut = -i(Vvdd5)
echo RESULT vcm=$&r_vcm verr=$&r_verr idut=$&r_idut
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
