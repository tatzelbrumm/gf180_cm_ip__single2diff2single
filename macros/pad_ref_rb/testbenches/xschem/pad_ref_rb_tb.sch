v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {pad_ref_rb_tb: Replica bias (tree + vcm + vref + bypass): the deck's vcm / vref / Ib rows, power-down.} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = pad_ref_rb. iref = 5 uA ideal (distribution leg); vcm / vref loaded by 1 pF.} -80 -1840 0 0 0.33 0.33 {}
T {Stand-in (STANDIN): [N-ivcm] the bandgap leg as a current following 1 / R. Ib = I(vdd) of the block alone; the deck's model also contains the bandgap core and the vcm leg; the owner's 35 / 46 uA limit applies there (LIMIT_CHANGES 95f8bf7a).} -80 -1804 0 0 0.33 0.33 {}
T {Cases: on, off (en = 0, iref = ivcm = 0).} -80 -1768 0 0 0.33 0.33 {}
C {pad_ref_rb.sym} 1220 -900 0 0 {name=x1}
N -80 -220 1680 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=Vvdd5
value="dc \{vdd\} pwl(0 \{vdd0\} \{tr\} \{vdd\})"}
N 0 -330 0 -1500 {lab=vdd5}
N 0 -270 0 -220 {lab=GND}
N 0 -1500 1220 -1500 {lab=vdd5}
C {devices/lab_pin.sym} 0 -1500 0 0 {name=l2
sig_type=std_logic lab=vdd5}
N 1220 -970 1220 -1500 {lab=vdd5}
N 1220 -830 1220 -220 {lab=GND}
C {devices/isource.sym} 240 -300 2 0 {name=Iref
value="dc \{iref\}"}
N 240 -270 240 -220 {lab=GND}
N 240 -330 240 -930 {lab=iref}
N 240 -930 1120 -930 {lab=iref}
C {devices/lab_pin.sym} 240 -930 0 0 {name=l3
sig_type=std_logic lab=iref}
C {devices/vsource.sym} 400 -300 0 0 {name=Ven
value="dc \{en_v\}"}
N 400 -270 400 -220 {lab=GND}
N 400 -330 400 -910 {lab=en}
N 400 -910 1120 -910 {lab=en}
C {devices/lab_pin.sym} 400 -910 0 0 {name=l4
sig_type=std_logic lab=en}
C {devices/vsource.sym} 560 -300 0 0 {name=Venb
value="dc \{enb_v\}"}
N 560 -270 560 -220 {lab=GND}
N 560 -330 560 -890 {lab=en_b}
N 560 -890 1120 -890 {lab=en_b}
C {devices/lab_pin.sym} 560 -890 0 0 {name=l5
sig_type=std_logic lab=en_b}
N 1060 -870 1120 -870 {lab=ivcm}
C {devices/lab_pin.sym} 1060 -870 0 0 {name=l6
sig_type=std_logic lab=ivcm}
N 1320 -890 1520 -890 {lab=vref}
C {devices/lab_pin.sym} 1520 -890 0 1 {name=l7
sig_type=std_logic lab=vref}
C {devices/capa.sym} 1520 -300 0 0 {name=Cvref
value=1p
m=1}
N 1520 -330 1520 -890 {lab=vref}
N 1520 -270 1520 -220 {lab=GND}
N 1320 -910 1680 -910 {lab=vcm}
C {devices/lab_pin.sym} 1680 -910 0 1 {name=l8
sig_type=std_logic lab=vcm}
C {devices/capa.sym} 1680 -300 0 0 {name=Cvcm
value=1p
m=1}
N 1680 -330 1680 -910 {lab=vcm}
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
C {devices/code_shown.sym} 1100 -60 0 0 {name=STANDIN
only_toplevel=true
value="* [N-ivcm] the bandgap leg: a current that follows 1 / R of the resistor stripe. An ideal vbgi across a copy of the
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
value=".param vdd=3.3 vdd0=\{vdd\} tr=1u iref=5u vbgi=\{0.7644+0.01116*(vdd-3.0)\} kv=1 en_v=\{vdd\} enb_v=0
.option klu
.control
op
let r_vcm = v(vcm)
let r_vref = v(vref)
let r_ib = -i(Vvdd5)
echo RESULT vcm=$&r_vcm vref=$&r_vref ib=$&r_ib
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
