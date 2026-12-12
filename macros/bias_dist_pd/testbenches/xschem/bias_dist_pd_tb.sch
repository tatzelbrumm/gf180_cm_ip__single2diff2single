v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {bias_dist_pd_tb: Distribution alone: leg currents, selection truth table, compliance, supply.} -80 -1900 0 0 0.5 0.5 {}
T {DUT x1 = bias_dist_pd. Outputs iout0..2 and ivcm into ammeters Vo0..2 / Vov at vo (1.0 V; 0.7 / 1.4 V in the compliance cases: the pads' NMOS diode range, INTERFACE.md).} -80 -1840 0 0 0.33 0.33 {}
T {Stand-ins (STANDIN): [N1] the OA core's gate lines from diode-connected copies of P0 / P0C fed by the unit current ioa (0.244 uA), with SVPG as a resistor rsv to vdd (1 TOhm on, 1 kOhm when the OA core is off: selbg = 1);} -80 -1804 0 0 0.33 0.33 {}
T {[N2] the bandgap core's gate lines from copies of PB / PBC fed by 5 uA (ibg), vpc_bg = vpg_bg - 0.38 V (Vcas; the core's own vpg - vpc, bg_core_pd_tb). The bandgap runs whenever the slot is enabled.} -80 -1768 0 0 0.33 0.33 {}
T {Cases: on_oa / on_bg (op), compliance (vo 0.7 / 1.4 V), truth table (16 op: selbg x en0_b..en2_b).} -80 -1732 0 0 0.33 0.33 {}
C {bias_dist_pd.sym} 2020 -900 0 0 {name=x1}
N -80 -220 2800 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=Vvdd5
value="dc \{vdd\} pwl(0 \{vdd0\} \{tr\} \{vdd\})"}
N 0 -330 0 -1500 {lab=vdd5}
N 0 -270 0 -220 {lab=GND}
N 0 -1500 2020 -1500 {lab=vdd5}
C {devices/lab_pin.sym} 0 -1500 0 0 {name=l2
sig_type=std_logic lab=vdd5}
N 2020 -1030 2020 -1500 {lab=vdd5}
N 2020 -770 2020 -220 {lab=GND}
N 1860 -990 1920 -990 {lab=vpg_oa}
C {devices/lab_pin.sym} 1860 -990 0 0 {name=l3
sig_type=std_logic lab=vpg_oa}
N 1860 -970 1920 -970 {lab=vpc_oa}
C {devices/lab_pin.sym} 1860 -970 0 0 {name=l4
sig_type=std_logic lab=vpc_oa}
N 1860 -950 1920 -950 {lab=vpg_bg}
C {devices/lab_pin.sym} 1860 -950 0 0 {name=l5
sig_type=std_logic lab=vpg_bg}
N 1860 -930 1920 -930 {lab=vpc_bg}
C {devices/lab_pin.sym} 1860 -930 0 0 {name=l6
sig_type=std_logic lab=vpc_bg}
C {devices/vsource.sym} 880 -300 0 0 {name=Ve0
value="dc \{e0\}"}
N 880 -270 880 -220 {lab=GND}
N 880 -330 880 -910 {lab=en0_b}
N 880 -910 1920 -910 {lab=en0_b}
C {devices/lab_pin.sym} 880 -910 0 0 {name=l7
sig_type=std_logic lab=en0_b}
C {devices/vsource.sym} 1040 -300 0 0 {name=Ve1
value="dc \{e1\}"}
N 1040 -270 1040 -220 {lab=GND}
N 1040 -330 1040 -890 {lab=en1_b}
N 1040 -890 1920 -890 {lab=en1_b}
C {devices/lab_pin.sym} 1040 -890 0 0 {name=l8
sig_type=std_logic lab=en1_b}
C {devices/vsource.sym} 1200 -300 0 0 {name=Ve2
value="dc \{e2\}"}
N 1200 -270 1200 -220 {lab=GND}
N 1200 -330 1200 -870 {lab=en2_b}
N 1200 -870 1920 -870 {lab=en2_b}
C {devices/lab_pin.sym} 1200 -870 0 0 {name=l9
sig_type=std_logic lab=en2_b}
C {devices/vsource.sym} 1360 -300 0 0 {name=Vsel
value="dc \{selv\}"}
N 1360 -270 1360 -220 {lab=GND}
N 1360 -330 1360 -850 {lab=selbg}
N 1360 -850 1920 -850 {lab=selbg}
C {devices/lab_pin.sym} 1360 -850 0 0 {name=l10
sig_type=std_logic lab=selbg}
C {devices/vsource.sym} 1520 -300 0 0 {name=Vselb
value="dc \{selbv\}"}
N 1520 -270 1520 -220 {lab=GND}
N 1520 -330 1520 -830 {lab=selbg_b}
N 1520 -830 1920 -830 {lab=selbg_b}
C {devices/lab_pin.sym} 1520 -830 0 0 {name=l11
sig_type=std_logic lab=selbg_b}
N 2120 -930 2320 -930 {lab=ivcm}
C {devices/lab_pin.sym} 2320 -930 0 1 {name=l12
sig_type=std_logic lab=ivcm}
C {devices/vsource.sym} 2320 -300 0 0 {name=Vov
value="dc \{vo\}"}
N 2320 -330 2320 -930 {lab=ivcm}
N 2320 -270 2320 -220 {lab=GND}
N 2120 -950 2480 -950 {lab=iout2}
C {devices/lab_pin.sym} 2480 -950 0 1 {name=l13
sig_type=std_logic lab=iout2}
C {devices/vsource.sym} 2480 -300 0 0 {name=Vo2
value="dc \{vo\}"}
N 2480 -330 2480 -950 {lab=iout2}
N 2480 -270 2480 -220 {lab=GND}
N 2120 -970 2640 -970 {lab=iout1}
C {devices/lab_pin.sym} 2640 -970 0 1 {name=l14
sig_type=std_logic lab=iout1}
C {devices/vsource.sym} 2640 -300 0 0 {name=Vo1
value="dc \{vo\}"}
N 2640 -330 2640 -970 {lab=iout1}
N 2640 -270 2640 -220 {lab=GND}
N 2120 -990 2800 -990 {lab=iout0}
C {devices/lab_pin.sym} 2800 -990 0 1 {name=l15
sig_type=std_logic lab=iout0}
C {devices/vsource.sym} 2800 -300 0 0 {name=Vo0
value="dc \{vo\}"}
N 2800 -330 2800 -990 {lab=iout0}
N 2800 -270 2800 -220 {lab=GND}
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
value="* [N1] OA core stand-in: diode-connected copies of P0 (4 / 4) and P0C (1 / 1) fed by the unit current ioa;
*      SVPG (the core's pull-up when off) as rsv: 1 TOhm while the OA core runs, 1 kOhm when it is off (selbg = 1)
XSP0 vpg_oa vpg_oa vdd5 vdd5 pfet_06v0 W=4u L=4u nf=1
XSP0C vpc_oa vpc_oa vpg_oa vdd5 pfet_06v0 W=1u L=1u nf=1
IOA vpc_oa 0 \{ioa\}
RSV vpg_oa vdd5 \{rsv\}
* [N2] bandgap core stand-in: copies of PB (24 / 4 nf 4) and PBC (12 / 1 nf 2), vpg_bg fed by ibg; vpc_bg = vpg_bg - vcas
XSPB spb vpg_bg vdd5 vdd5 pfet_06v0 W=24u L=4u nf=4
XSPBC vpg_bg vpc_bg spb vdd5 pfet_06v0 W=12u L=1u nf=2
IBG vpg_bg 0 \{ibg\}
VCAS vpg_bg vpc_bg \{vcas\}"}
C {devices/code_shown.sym} 2400 -60 0 0 {name=NGSPICE
only_toplevel=true
value=".param vdd=3.3 vdd0=\{vdd\} tr=1u iu=0.244u ioa=\{iu\} rsv=1T ibg=5u vcas=0.38 vo=1.0 selv=0 selbv=\{vdd\} e0=0 e1=0 e2=0
.option klu
.control
op
let r_i0 = i(Vo0)
let r_i1 = i(Vo1)
let r_i2 = i(Vo2)
let r_iv = i(Vov)
echo RESULT i0=$&r_i0 i1=$&r_i1 i2=$&r_i2 iv=$&r_iv
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
