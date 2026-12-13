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
N 820 -720 820 -550 {lab=vpg_oa}
N 820 -550 840 -550 {lab=vpg_oa}
N 700 -700 800 -700 {lab=vpc_oa}
N 800 -700 800 -530 {lab=vpc_oa}
N 800 -530 840 -530 {lab=vpc_oa}
N 700 -460 760 -460 {lab=vpg_bg}
N 760 -460 760 -510 {lab=vpg_bg}
N 760 -510 840 -510 {lab=vpg_bg}
N 700 -440 780 -440 {lab=vpc_bg}
N 780 -440 780 -490 {lab=vpc_bg}
N 780 -490 840 -490 {lab=vpc_bg}
N 1160 -550 1260 -550 {lab=ir}
C {devices/vsource.sym} 1290 -550 3 0 {name=Vam value=0 savecurrent=false}
N 1320 -550 1400 -550 {lab=irr}
N 1400 -550 1400 -590 {lab=irr}
N 1400 -590 1460 -590 {lab=irr}
N 1160 -470 1180 -470 {lab=s2d_iref}
N 1180 -470 1180 -450 {lab=s2d_iref}
N 1140 -420 1140 -450 {lab=s2d_iref}
N 1140 -450 1180 -450 {lab=s2d_iref}
N 1180 -420 1180 -390 {lab=0}
C {devices/gnd.sym} 1180 -390 0 0 {name=g_1180_390 lab=0}
N 1160 -430 1300 -430 {lab=d2s_iref}
N 1300 -430 1300 -450 {lab=d2s_iref}
N 1260 -420 1260 -450 {lab=d2s_iref}
N 1260 -450 1300 -450 {lab=d2s_iref}
N 1300 -420 1300 -390 {lab=0}
C {devices/gnd.sym} 1300 -390 0 0 {name=g_1300_390 lab=0}
N 1160 -510 1360 -510 {lab=ivcm}
N 1360 -510 1360 -530 {lab=ivcm}
N 1360 -530 1460 -530 {lab=ivcm}
N 600 -760 600 -780 {lab=vdd}
C {devices/lab_pin.sym} 600 -780 0 1 {name=l_vdd_600_780 sig_type=std_logic lab=vdd}
N 660 -480 660 -520 {lab=vdd}
C {devices/lab_pin.sym} 660 -520 0 1 {name=l_vdd_660_520 sig_type=std_logic lab=vdd}
N 1000 -610 1000 -630 {lab=vdd}
C {devices/lab_pin.sym} 1000 -630 0 1 {name=l_vdd_1000_630 sig_type=std_logic lab=vdd}
N 1560 -630 1560 -650 {lab=vb}
C {devices/lab_pin.sym} 1560 -650 0 1 {name=l_vb_1560_650 sig_type=std_logic lab=vb}
C {devices/gnd.sym} 600 -640 0 0 {name=g_600_640 lab=0}
C {devices/gnd.sym} 1000 330 0 0 {name=g_1000_-330 lab=0}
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
N 840 -470 820 -470 {lab=0}
C {devices/lab_pin.sym} 820 -470 0 0 {name=l_0_820_470 sig_type=std_logic lab=0}
N 840 -450 820 -450 {lab=z}
C {devices/lab_pin.sym} 820 -450 0 0 {name=l_z_820_450 sig_type=std_logic lab=z}
N 840 -430 820 -430 {lab=0}
C {devices/lab_pin.sym} 820 -430 0 0 {name=l_0_820_430 sig_type=std_logic lab=0}
N 840 -410 820 -410 {lab=z}
C {devices/lab_pin.sym} 820 -410 0 0 {name=l_z_820_410 sig_type=std_logic lab=z}
N 840 -390 820 -390 {lab=0}
C {devices/lab_pin.sym} 820 -390 0 0 {name=l_0_820_390 sig_type=std_logic lab=0}
N 840 -370 820 -370 {lab=z}
C {devices/lab_pin.sym} 820 -370 0 0 {name=l_z_820_370 sig_type=std_logic lab=z}
N 840 -350 820 -350 {lab=z}
C {devices/lab_pin.sym} 820 -350 0 0 {name=l_z_820_350 sig_type=std_logic lab=z}
N 840 -330 820 -330 {lab=z}
C {devices/lab_pin.sym} 820 -330 0 0 {name=l_z_820_330 sig_type=std_logic lab=z}
N 840 -310 820 -310 {lab=z}
C {devices/lab_pin.sym} 820 -310 0 0 {name=l_z_820_310 sig_type=std_logic lab=z}
N 840 -290 820 -290 {lab=selb}
C {devices/lab_pin.sym} 820 -290 0 0 {name=l_selb_820_290 sig_type=std_logic lab=selb}
N 840 -270 820 -270 {lab=sel}
C {devices/lab_pin.sym} 820 -270 0 0 {name=l_sel_820_270 sig_type=std_logic lab=sel}
N 840 -250 820 -250 {lab=sel}
C {devices/lab_pin.sym} 820 -250 0 0 {name=l_sel_820_250 sig_type=std_logic lab=sel}
N 840 -230 820 -230 {lab=selb}
C {devices/lab_pin.sym} 820 -230 0 0 {name=l_selb_820_230 sig_type=std_logic lab=selb}
N 840 -210 820 -210 {lab=z}
C {devices/lab_pin.sym} 820 -210 0 0 {name=l_z_820_210 sig_type=std_logic lab=z}
N 840 -190 820 -190 {lab=vdd}
C {devices/lab_pin.sym} 820 -190 0 0 {name=l_vdd_820_190 sig_type=std_logic lab=vdd}
N 840 -170 820 -170 {lab=z}
C {devices/lab_pin.sym} 820 -170 0 0 {name=l_z_820_170 sig_type=std_logic lab=z}
N 840 -150 820 -150 {lab=vdd}
C {devices/lab_pin.sym} 820 -150 0 0 {name=l_vdd_820_150 sig_type=std_logic lab=vdd}
N 840 -130 820 -130 {lab=selb}
C {devices/lab_pin.sym} 820 -130 0 0 {name=l_selb_820_130 sig_type=std_logic lab=selb}
N 840 -110 820 -110 {lab=sel}
C {devices/lab_pin.sym} 820 -110 0 0 {name=l_sel_820_110 sig_type=std_logic lab=sel}
N 840 -90 820 -90 {lab=sel}
C {devices/lab_pin.sym} 820 -90 0 0 {name=l_sel_820_90 sig_type=std_logic lab=sel}
N 840 -70 820 -70 {lab=selb}
C {devices/lab_pin.sym} 820 -70 0 0 {name=l_selb_820_70 sig_type=std_logic lab=selb}
N 840 -50 820 -50 {lab=z}
C {devices/lab_pin.sym} 820 -50 0 0 {name=l_z_820_50 sig_type=std_logic lab=z}
N 840 -30 820 -30 {lab=vdd}
C {devices/lab_pin.sym} 820 -30 0 0 {name=l_vdd_820_30 sig_type=std_logic lab=vdd}
N 840 -10 820 -10 {lab=z}
C {devices/lab_pin.sym} 820 -10 0 0 {name=l_z_820_10 sig_type=std_logic lab=z}
N 840 10 820 10 {lab=vdd}
C {devices/lab_pin.sym} 820 10 0 0 {name=l_vdd_820_-10 sig_type=std_logic lab=vdd}
N 840 30 820 30 {lab=selb}
C {devices/lab_pin.sym} 820 30 0 0 {name=l_selb_820_-30 sig_type=std_logic lab=selb}
N 840 50 820 50 {lab=sel}
C {devices/lab_pin.sym} 820 50 0 0 {name=l_sel_820_-50 sig_type=std_logic lab=sel}
N 840 70 820 70 {lab=sel}
C {devices/lab_pin.sym} 820 70 0 0 {name=l_sel_820_-70 sig_type=std_logic lab=sel}
N 840 90 820 90 {lab=selb}
C {devices/lab_pin.sym} 820 90 0 0 {name=l_selb_820_-90 sig_type=std_logic lab=selb}
N 840 110 820 110 {lab=z}
C {devices/lab_pin.sym} 820 110 0 0 {name=l_z_820_-110 sig_type=std_logic lab=z}
N 840 130 820 130 {lab=vdd}
C {devices/lab_pin.sym} 820 130 0 0 {name=l_vdd_820_-130 sig_type=std_logic lab=vdd}
N 840 150 820 150 {lab=z}
C {devices/lab_pin.sym} 820 150 0 0 {name=l_z_820_-150 sig_type=std_logic lab=z}
N 840 170 820 170 {lab=vdd}
C {devices/lab_pin.sym} 820 170 0 0 {name=l_vdd_820_-170 sig_type=std_logic lab=vdd}
N 840 190 820 190 {lab=z}
C {devices/lab_pin.sym} 820 190 0 0 {name=l_z_820_-190 sig_type=std_logic lab=z}
N 840 210 820 210 {lab=vdd}
C {devices/lab_pin.sym} 820 210 0 0 {name=l_vdd_820_-210 sig_type=std_logic lab=vdd}
N 840 230 820 230 {lab=z}
C {devices/lab_pin.sym} 820 230 0 0 {name=l_z_820_-230 sig_type=std_logic lab=z}
N 840 250 820 250 {lab=vdd}
C {devices/lab_pin.sym} 820 250 0 0 {name=l_vdd_820_-250 sig_type=std_logic lab=vdd}
N 1160 -390 1180 -390 {lab=0}
C {devices/lab_pin.sym} 1180 -390 0 1 {name=l_0_1180_390 sig_type=std_logic lab=0}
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
C {devices/vsource.sym} 300 600 0 0 {name=Vdd value="dc \{vdd\} PWL(0 0 \{tr\} \{vdd\})" savecurrent=false}
N 300 570 300 530 {lab=vdd}
C {devices/lab_pin.sym} 300 530 0 1 {name=l_vdd_300_-530 sig_type=std_logic lab=vdd}
C {devices/vsource.sym} 460 600 0 0 {name=Vb value="dc \{vdd\} PWL(0 0 \{tr\} \{vdd\})" savecurrent=false}
N 460 570 460 530 {lab=vb}
C {devices/lab_pin.sym} 460 530 0 1 {name=l_vb_460_-530 sig_type=std_logic lab=vb}
C {devices/vsource.sym} 620 600 0 0 {name=Ven value="dc \{vdd\} PWL(0 0 \{tr\} \{vdd\})" savecurrent=false}
N 620 570 620 530 {lab=en}
C {devices/lab_pin.sym} 620 530 0 1 {name=l_en_620_-530 sig_type=std_logic lab=en}
C {devices/vsource.sym} 780 600 0 0 {name=Venb value="0" savecurrent=false}
N 780 570 780 530 {lab=en_b}
C {devices/lab_pin.sym} 780 530 0 1 {name=l_en_b_780_-530 sig_type=std_logic lab=en_b}
C {devices/vsource.sym} 940 600 0 0 {name=Voaen value="dc \{vdd*(1-ref)\} PWL(0 0 \{tr\} \{vdd*(1-ref)\})" savecurrent=false}
N 940 570 940 530 {lab=oaen}
C {devices/lab_pin.sym} 940 530 0 1 {name=l_oaen_940_-530 sig_type=std_logic lab=oaen}
C {devices/vsource.sym} 1100 600 0 0 {name=Voaenb value="dc \{vdd*ref\} PWL(0 0 \{tr\} \{vdd*ref\})" savecurrent=false}
N 1100 570 1100 530 {lab=oaenb}
C {devices/lab_pin.sym} 1100 530 0 1 {name=l_oaenb_1100_-530 sig_type=std_logic lab=oaenb}
C {devices/vsource.sym} 1260 600 0 0 {name=Vsel value="dc \{vdd*ref\} PWL(0 0 \{tr\} \{vdd*ref\})" savecurrent=false}
N 1260 570 1260 530 {lab=sel}
C {devices/lab_pin.sym} 1260 530 0 1 {name=l_sel_1260_-530 sig_type=std_logic lab=sel}
C {devices/vsource.sym} 1420 600 0 0 {name=Vselb value="dc \{vdd*(1-ref)\} PWL(0 0 \{tr\} \{vdd*(1-ref)\})" savecurrent=false}
N 1420 570 1420 530 {lab=selb}
C {devices/lab_pin.sym} 1420 530 0 1 {name=l_selb_1420_-530 sig_type=std_logic lab=selb}
C {devices/vsource.sym} 1580 600 0 0 {name=Vz value="0" savecurrent=false}
N 1580 570 1580 530 {lab=z}
C {devices/lab_pin.sym} 1580 530 0 1 {name=l_z_1580_-530 sig_type=std_logic lab=z}
N 240 630 1580 630 {lab=0}
C {devices/gnd.sym} 240 630 0 0 {name=g_240_-630 lab=0}
T {pad_ref_rb: replica bias with the slot's reference chain (the rb_v6 bench drawn)} 300 -1120 0 0 0.7 0.7 {}
T {Written by scripts/g2slot/cace_rb.py: edit the generator, not this sheet. DUT XR = pad_ref_rb on its own supply vb
(Ib = its current without the reference). XC / XB / XD: oa_core_pd, bg_core_pd, bias_dist_pd as in slot_16; iref = dist
output irb through the ammeter Vam; ivcm follows it (BRB); s2d_iref / d2s_iref into NMOS diodes; receivers and IREF off. XCBM / XCBR: the slot's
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
