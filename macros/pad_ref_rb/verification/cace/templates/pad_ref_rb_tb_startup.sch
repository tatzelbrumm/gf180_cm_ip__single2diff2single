v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
C {oa_core_pd.sym} 600 -700 0 0 {name=XC}
C {bg_core_pd.sym} 640 -420 0 0 {name=XB}
C {bias_dist_pd.sym} 1000 -550 0 0 {name=XD}
C {pad_ref_rb.sym} 1560 -560 0 0 {name=XR}
C {symbols/nfet_06v0.sym} 1160 -420 0 0 {name=L1
L=4u
W=10u
nf=1
m=1
model=nfet_06v0
spiceprefix=X}
C {symbols/nfet_06v0.sym} 1280 -420 0 0 {name=L2
L=4u
W=10u
nf=1
m=1
model=nfet_06v0
spiceprefix=X}
C {bypass_cap.sym} 1800 -400 0 0 {name=XCBM area=576}
C {bypass_cap.sym} 1980 -400 0 0 {name=XCBR area=1296}
N 700 -720 820 -720 {lab=vpg_oa}
N 820 -720 820 -640 {lab=vpg_oa}
N 820 -640 900 -640 {lab=vpg_oa}
N 700 -700 800 -700 {lab=vpc_oa}
N 800 -700 800 -620 {lab=vpc_oa}
N 800 -620 900 -620 {lab=vpc_oa}
N 700 -460 760 -460 {lab=vpg_bg}
N 760 -460 760 -600 {lab=vpg_bg}
N 760 -600 900 -600 {lab=vpg_bg}
N 700 -440 780 -440 {lab=vpc_bg}
N 780 -440 780 -580 {lab=vpc_bg}
N 780 -580 900 -580 {lab=vpc_bg}
N 1100 -640 1200 -640 {lab=ir}
C {devices/vsource.sym} 1230 -640 3 0 {name=Vam value=0 savecurrent=false}
N 1260 -640 1400 -640 {lab=irr}
N 1400 -640 1400 -590 {lab=irr}
N 1400 -590 1460 -590 {lab=irr}
N 1100 -620 1180 -620 {lab=iout1}
N 1180 -620 1180 -450 {lab=iout1}
N 1140 -420 1140 -450 {lab=iout1}
N 1140 -450 1180 -450 {lab=iout1}
N 1180 -420 1180 -390 {lab=0}
C {devices/gnd.sym} 1180 -390 0 0 {name=g_1180_390 lab=0}
N 1100 -600 1300 -600 {lab=iout2}
N 1300 -600 1300 -450 {lab=iout2}
N 1260 -420 1260 -450 {lab=iout2}
N 1260 -450 1300 -450 {lab=iout2}
N 1300 -420 1300 -390 {lab=0}
C {devices/gnd.sym} 1300 -390 0 0 {name=g_1300_390 lab=0}
N 1100 -580 1360 -580 {lab=ivcm}
N 1360 -580 1360 -530 {lab=ivcm}
N 1360 -530 1460 -530 {lab=ivcm}
N 600 -760 600 -780 {lab=vdd}
C {devices/lab_pin.sym} 600 -780 0 1 {name=l_vdd_600_780 sig_type=std_logic lab=vdd}
N 660 -480 660 -520 {lab=vdd}
C {devices/lab_pin.sym} 660 -520 0 1 {name=l_vdd_660_520 sig_type=std_logic lab=vdd}
N 1000 -680 1000 -700 {lab=vdd}
C {devices/lab_pin.sym} 1000 -700 0 1 {name=l_vdd_1000_700 sig_type=std_logic lab=vdd}
N 1560 -630 1560 -650 {lab=vb}
C {devices/lab_pin.sym} 1560 -650 0 1 {name=l_vb_1560_650 sig_type=std_logic lab=vb}
C {devices/gnd.sym} 600 -640 0 0 {name=g_600_640 lab=0}
C {devices/gnd.sym} 1000 -420 0 0 {name=g_1000_420 lab=0}
C {devices/gnd.sym} 1560 -490 0 0 {name=g_1560_490 lab=0}
N 640 -360 640 -330 {lab=0}
C {devices/gnd.sym} 640 -330 0 0 {name=g_640_330 lab=0}
N 500 -720 480 -720 {lab=oaen}
C {devices/lab_pin.sym} 480 -720 0 0 {name=l_oaen_480_720 sig_type=std_logic lab=oaen}
N 500 -700 480 -700 {lab=oaenb}
C {devices/lab_pin.sym} 480 -700 0 0 {name=l_oaenb_480_700 sig_type=std_logic lab=oaenb}
N 580 -440 560 -440 {lab=en}
C {devices/lab_pin.sym} 560 -440 0 0 {name=l_en_560_440 sig_type=std_logic lab=en}
N 1460 -570 1440 -570 {lab=en}
C {devices/lab_pin.sym} 1440 -570 0 0 {name=l_en_1440_570 sig_type=std_logic lab=en}
N 580 -400 560 -400 {lab=en_b}
C {devices/lab_pin.sym} 560 -400 0 0 {name=l_en_b_560_400 sig_type=std_logic lab=en_b}
N 1460 -550 1440 -550 {lab=en_b}
C {devices/lab_pin.sym} 1440 -550 0 0 {name=l_en_b_1440_550 sig_type=std_logic lab=en_b}
N 900 -560 880 -560 {lab=z}
C {devices/lab_pin.sym} 880 -560 0 0 {name=l_z_880_560 sig_type=std_logic lab=z}
N 900 -540 880 -540 {lab=z}
C {devices/lab_pin.sym} 880 -540 0 0 {name=l_z_880_540 sig_type=std_logic lab=z}
N 900 -520 880 -520 {lab=z}
C {devices/lab_pin.sym} 880 -520 0 0 {name=l_z_880_520 sig_type=std_logic lab=z}
N 900 -500 880 -500 {lab=sel}
C {devices/lab_pin.sym} 880 -500 0 0 {name=l_sel_880_500 sig_type=std_logic lab=sel}
N 900 -480 880 -480 {lab=selb}
C {devices/lab_pin.sym} 880 -480 0 0 {name=l_selb_880_480 sig_type=std_logic lab=selb}
N 1660 -570 1700 -570 {lab=vcm}
C {devices/lab_pin.sym} 1700 -570 0 1 {name=l_vcm_1700_570 sig_type=std_logic lab=vcm}
N 1660 -550 1700 -550 {lab=vref}
C {devices/lab_pin.sym} 1700 -550 0 1 {name=l_vref_1700_550 sig_type=std_logic lab=vref}
N 1800 -460 1800 -480 {lab=vcm}
C {devices/lab_pin.sym} 1800 -480 0 1 {name=l_vcm_1800_480 sig_type=std_logic lab=vcm}
C {devices/gnd.sym} 1800 -340 0 0 {name=g_1800_340 lab=0}
N 1980 -460 1980 -480 {lab=vref}
C {devices/lab_pin.sym} 1980 -480 0 1 {name=l_vref_1980_480 sig_type=std_logic lab=vref}
C {devices/gnd.sym} 1980 -340 0 0 {name=g_1980_340 lab=0}
C {devices/vsource.sym} 300 0 0 0 {name=Vdd value="dc \{vdd\} PWL(0 0 \{tr\} \{vdd\})" savecurrent=false}
N 300 -30 300 -70 {lab=vdd}
C {devices/lab_pin.sym} 300 -70 0 1 {name=l_vdd_300_70 sig_type=std_logic lab=vdd}
C {devices/vsource.sym} 460 0 0 0 {name=Vb value="dc \{vdd\} PWL(0 0 \{tr\} \{vdd\})" savecurrent=false}
N 460 -30 460 -70 {lab=vb}
C {devices/lab_pin.sym} 460 -70 0 1 {name=l_vb_460_70 sig_type=std_logic lab=vb}
C {devices/vsource.sym} 620 0 0 0 {name=Ven value="dc \{vdd\} PWL(0 0 \{tr\} \{vdd\})" savecurrent=false}
N 620 -30 620 -70 {lab=en}
C {devices/lab_pin.sym} 620 -70 0 1 {name=l_en_620_70 sig_type=std_logic lab=en}
C {devices/vsource.sym} 780 0 0 0 {name=Venb value="0" savecurrent=false}
N 780 -30 780 -70 {lab=en_b}
C {devices/lab_pin.sym} 780 -70 0 1 {name=l_en_b_780_70 sig_type=std_logic lab=en_b}
C {devices/vsource.sym} 940 0 0 0 {name=Voaen value="dc \{vdd*(1-ref)\} PWL(0 0 \{tr\} \{vdd*(1-ref)\})" savecurrent=false}
N 940 -30 940 -70 {lab=oaen}
C {devices/lab_pin.sym} 940 -70 0 1 {name=l_oaen_940_70 sig_type=std_logic lab=oaen}
C {devices/vsource.sym} 1100 0 0 0 {name=Voaenb value="dc \{vdd*ref\} PWL(0 0 \{tr\} \{vdd*ref\})" savecurrent=false}
N 1100 -30 1100 -70 {lab=oaenb}
C {devices/lab_pin.sym} 1100 -70 0 1 {name=l_oaenb_1100_70 sig_type=std_logic lab=oaenb}
C {devices/vsource.sym} 1260 0 0 0 {name=Vsel value="dc \{vdd*ref\} PWL(0 0 \{tr\} \{vdd*ref\})" savecurrent=false}
N 1260 -30 1260 -70 {lab=sel}
C {devices/lab_pin.sym} 1260 -70 0 1 {name=l_sel_1260_70 sig_type=std_logic lab=sel}
C {devices/vsource.sym} 1420 0 0 0 {name=Vselb value="dc \{vdd*(1-ref)\} PWL(0 0 \{tr\} \{vdd*(1-ref)\})" savecurrent=false}
N 1420 -30 1420 -70 {lab=selb}
C {devices/lab_pin.sym} 1420 -70 0 1 {name=l_selb_1420_70 sig_type=std_logic lab=selb}
C {devices/vsource.sym} 1580 0 0 0 {name=Vz value="0" savecurrent=false}
N 1580 -30 1580 -70 {lab=z}
C {devices/lab_pin.sym} 1580 -70 0 1 {name=l_z_1580_70 sig_type=std_logic lab=z}
N 240 30 1580 30 {lab=0}
C {devices/gnd.sym} 240 30 0 0 {name=g_240_-30 lab=0}
T {pad_ref_rb: replica bias with the slot's reference chain (the rb_v6 bench drawn)} 300 -1120 0 0 0.7 0.7 {}
T {Written by scripts/g2slot/cace_rb.py: edit the generator, not this sheet. DUT XR = pad_ref_rb on its own supply vb
(Ib = its current without the reference). XC / XB / XD: oa_core_pd, bg_core_pd, bias_dist_pd as in slot_16; iref = dist
output 0 through the ammeter Vam; ivcm = the bandgap leg; outputs 1 / 2 into NMOS diodes (10 / 4 um). XCBM / XCBR: the slot's
bypass_cap macros on vcm (576 um2) / vref (1296 um2). ref = 0: OA reference; ref = 1: bandgap (OA core powered down).
CACE: vcm / vref / currents at the DC operating point; start-up from the transient (ramp tr = 1 us, 99 % of the 80 .. 100 us value).} 300 -1050 0 0 0.35 0.35 {}
C {devices/code_shown.sym} 300 120 0 0 {name=MODEL only_toplevel=true
value="
* gf180mcuD: MOS and resistor corners independent; MOS-cap, BJT, diode typical
.include CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/design.ngspice
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice CACE\{corner_mos=typical\}
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice res_CACE\{corner_r=typical\}
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice moscap_typical
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice bjt_typical
.lib CACE\{PDK_ROOT\}/CACE\{PDK\}/libs.tech/ngspice/sm141064.ngspice diode_typical
* the neighbours (source netlists; their symbols are primitives in templates/)
.include CACE\{root\}/../oa_core_pd/netlist/source/oa_core_pd.spice
.include CACE\{root\}/../bg_core_pd/netlist/source/bg_core_pd.spice
.include CACE\{root\}/../bias_dist_pd/netlist/source/bias_dist_pd.spice
.include CACE\{root\}/../bypass_cap/netlist/source/bypass_cap.spice
.param vdd=CACE\{vdd=5.0\} ref=CACE\{ref=0\} tr=1u
"}
C {devices/code_shown.sym} 1500 120 0 0 {name=NGSPICE simulator=ngspice only_toplevel=true
value="
.include CACE\{DUT_path\}
.temp CACE\{temp=27\}
* rshunt 1 TOhm: without it the transient stalls (timestep too small) with the sheets' ad/as/pd/ps
* junction expressions; the slot benches use the same (vref differs by 0.15 mV at typical 5.0 V)
.option savecurrents=0 rshunt=1e12
.control
tran 0.1u 100u 0 0.2u
* a_*: a meas named like a node would shadow it
meas tran a_vcm avg v(vcm) from=80u to=100u
meas tran a_vref avg v(vref) from=80u to=100u
meas tran a_ib avg i(Vb) from=80u to=100u
meas tran a_iref avg i(Vam) from=80u to=100u
let lcm = 0.99*a_vcm
let lref = 0.99*a_vref
meas tran a_tcm when v(vcm)=$&lcm cross=1
meas tran a_tref when v(vref)=$&lref cross=1
* SI units; CACE scales to the deck's units
let Vcm = a_vcm
let Vref = a_vref
let Ib = -a_ib
let Iref = a_iref
let Tcm = a_tcm - 1e-6
let Tref = a_tref - 1e-6
echo $&Vcm $&Vref $&Ib $&Iref $&Tcm $&Tref > CACE\{filename\}_CACE\{N\}.data
.endc
"}
