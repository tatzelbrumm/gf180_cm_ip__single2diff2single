v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
C {gf180mcu_IOPadSingle2Diff.sym} 900 -600 0 0 {name=xdut}
N 940 -780 940 -860 {lab=dvdd}
N 940 -860 1270 -860 {lab=dvdd}
C {devices/res.sym} 1300 -860 1 0 {name=Rring_dvdd value=CACE\{r_ring_dvdd\} footprint=1206 device=resistor m=1}
N 1330 -860 1580 -860 {lab=rdvdd}
N 1580 -860 1580 -700 {lab=rdvdd}
C {devices/lab_wire.sym} 1100 -860 0 0 {name=l1 sig_type=std_logic lab=dvdd}
C {devices/lab_wire.sym} 1450 -860 0 0 {name=l2 sig_type=std_logic lab=rdvdd}
N 940 -420 940 -380 {lab=dvss}
N 940 -380 1270 -380 {lab=dvss}
C {devices/res.sym} 1300 -380 1 0 {name=Rring_dvss value=CACE\{r_ring_dvss\} footprint=1206 device=resistor m=1}
N 1330 -380 1580 -380 {lab=rdvss}
N 1580 -380 1580 -540 {lab=rdvss}
C {devices/lab_wire.sym} 1100 -380 0 0 {name=l3 sig_type=std_logic lab=dvss}
C {devices/lab_wire.sym} 1450 -380 0 0 {name=l4 sig_type=std_logic lab=rdvss}
C {esd_clamp_dvss.sym} 1600 -620 0 0 {name=xclamp}
C {devices/capa.sym} 1460 -620 0 0 {name=Cring m=1 value=CACE\{c_ring\} footprint=1206 device="ceramic capacitor"}
N 1460 -650 1460 -860 {lab=rdvdd}
N 1460 -590 1460 -380 {lab=rdvss}
T {ring decoupling} 1470 -700 0 0 0.2 0.2 {}
N 1620 -700 1620 -740 {lab=vdd}
C {devices/lab_pin.sym} 1620 -740 0 1 {name=l5 sig_type=std_logic lab=vdd}
N 1620 -540 1620 -500 {lab=vss}
C {devices/lab_pin.sym} 1620 -500 0 1 {name=l6 sig_type=std_logic lab=vss}
T {rail clamp of a gf180mcu_ocd_io power pad} 1480 -800 0 0 0.25 0.25 {}
N 860 -780 860 -820 {lab=vdd}
C {devices/lab_pin.sym} 860 -820 0 1 {name=l7 sig_type=std_logic lab=vdd}
N 860 -420 860 -380 {lab=vss}
C {devices/lab_pin.sym} 860 -380 0 1 {name=l8 sig_type=std_logic lab=vss}
C {devices/res.sym} 860 -350 0 0 {name=Rsub value=CACE\{r_sub\} footprint=1206 device=resistor m=1}
N 860 -320 940 -320 {lab=dvss}
N 940 -320 940 -380 {lab=dvss}
N 1080 -720 1120 -720 {lab=outn}
C {devices/lab_pin.sym} 1120 -720 0 1 {name=l9 sig_type=std_logic lab=outn}
N 1080 -680 1120 -680 {lab=outp}
C {devices/lab_pin.sym} 1120 -680 0 1 {name=l10 sig_type=std_logic lab=outp}
N 1080 -640 1120 -640 {lab=vref}
C {devices/lab_pin.sym} 1120 -640 0 1 {name=l11 sig_type=std_logic lab=vref}
N 1080 -600 1120 -600 {lab=vbp}
C {devices/lab_pin.sym} 1120 -600 0 1 {name=l12 sig_type=std_logic lab=vbp}
N 1080 -560 1120 -560 {lab=vcm}
C {devices/lab_pin.sym} 1120 -560 0 1 {name=l13 sig_type=std_logic lab=vcm}
N 1080 -520 1120 -520 {lab=x}
C {devices/lab_pin.sym} 1120 -520 0 1 {name=l14 sig_type=std_logic lab=x}
N 1080 -480 1120 -480 {lab=y}
C {devices/lab_pin.sym} 1120 -480 0 1 {name=l15 sig_type=std_logic lab=y}
C {devices/capa.sym} 420 -180 0 0 {name=Cc_outn m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 500 -180 0 0 {name=Rc_outn value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 420 -210 500 -210 {lab=outn}
C {devices/lab_pin.sym} 420 -210 0 0 {name=l16 sig_type=std_logic lab=outn}
C {devices/capa.sym} 600 -180 0 0 {name=Cc_outp m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 680 -180 0 0 {name=Rc_outp value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 600 -210 680 -210 {lab=outp}
C {devices/lab_pin.sym} 600 -210 0 0 {name=l17 sig_type=std_logic lab=outp}
C {devices/capa.sym} 780 -180 0 0 {name=Cc_vref m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 860 -180 0 0 {name=Rc_vref value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 780 -210 860 -210 {lab=vref}
C {devices/lab_pin.sym} 780 -210 0 0 {name=l18 sig_type=std_logic lab=vref}
C {devices/capa.sym} 960 -180 0 0 {name=Cc_vbp m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 1040 -180 0 0 {name=Rc_vbp value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 960 -210 1040 -210 {lab=vbp}
C {devices/lab_pin.sym} 960 -210 0 0 {name=l19 sig_type=std_logic lab=vbp}
C {devices/capa.sym} 1140 -180 0 0 {name=Cc_vcm m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 1220 -180 0 0 {name=Rc_vcm value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 1140 -210 1220 -210 {lab=vcm}
C {devices/lab_pin.sym} 1140 -210 0 0 {name=l20 sig_type=std_logic lab=vcm}
C {devices/capa.sym} 1320 -180 0 0 {name=Cc_x m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 1400 -180 0 0 {name=Rc_x value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 1320 -210 1400 -210 {lab=x}
C {devices/lab_pin.sym} 1320 -210 0 0 {name=l21 sig_type=std_logic lab=x}
C {devices/capa.sym} 1500 -180 0 0 {name=Cc_y m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 1580 -180 0 0 {name=Rc_y value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 1500 -210 1580 -210 {lab=y}
C {devices/lab_pin.sym} 1500 -210 0 0 {name=l22 sig_type=std_logic lab=y}
N 380 -150 1600 -150 {lab=dvss}
C {devices/lab_pin.sym} 380 -150 0 0 {name=l23 sig_type=std_logic lab=dvss}
C {devices/res.sym} 1680 -180 0 0 {name=Rvdd value=1meg footprint=1206 device=resistor m=1}
C {devices/lab_pin.sym} 1680 -210 0 0 {name=l24 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 1680 -150 0 1 {name=l25 sig_type=std_logic lab=vss}
T {slot-side pins: c_core || r_core to DVSS (the slot is not simulated)} 380 -270 0 0 0.25 0.25 {}
C {devices/res.sym} 520 -600 1 0 {name=Rcdm value=CACE\{r_cdm\} footprint=1206 device=resistor m=1}
C {devices/ind.sym} 360 -600 1 0 {name=Lcdm m=1 value=CACE\{l_cdm\} footprint=1206 device=inductor}
N 720 -600 550 -600 {lab=pad}
C {devices/lab_wire.sym} 630 -600 0 0 {name=l26 sig_type=std_logic lab=pad}
N 490 -600 390 -600 {lab=pl}
N 330 -600 240 -600 {lab=plate}
N 240 -600 240 -40 {lab=plate}
C {devices/lab_wire.sym} 240 -600 0 0 {name=l27 sig_type=std_logic lab=plate}
C {devices/capa.sym} 1780 -70 0 0 {name=Cb_dvss m=1 value="CACE\{c_b_dvss\} ic=CACE\{vcdm\}" footprint=1206 device="ceramic capacitor"}
N 1780 -100 1780 -380 {lab=rdvss}
N 1780 -380 1580 -380 {lab=rdvss}
C {devices/capa.sym} 2000 -70 0 0 {name=Cb_dvdd m=1 value="CACE\{c_b_dvdd\} ic=CACE\{vcdm\}" footprint=1206 device="ceramic capacitor"}
N 2000 -100 2000 -860 {lab=rdvdd}
N 2000 -860 1580 -860 {lab=rdvdd}
C {devices/capa.sym} 120 -70 0 0 {name=Cb_vss m=1 value="CACE\{c_b_vss\} ic=CACE\{vcdm\}" footprint=1206 device="ceramic capacitor"}
C {devices/lab_pin.sym} 120 -100 0 1 {name=l28 sig_type=std_logic lab=vss}
C {devices/capa.sym} -80 -70 0 0 {name=Cb_vdd m=1 value="CACE\{c_b_vdd\} ic=CACE\{vcdm\}" footprint=1206 device="ceramic capacitor"}
C {devices/lab_pin.sym} -80 -100 0 1 {name=l29 sig_type=std_logic lab=vdd}
N -120 -40 2040 -40 {lab=plate}
N 1780 -380 1860 -380 {lab=rdvss}
C {devices/res.sym} 1860 -350 0 0 {name=Rref value=1m footprint=1206 device=resistor m=1}
C {devices/gnd.sym} 1860 -320 0 0 {name=l0g lab=0}
C {devices/code_shown.sym} 60 60 0 0 {name=MODEL
only_toplevel=true
format="tcleval( @value )"
value="
.include $::180MCU_MODELS/design.ngspice
.lib $::180MCU_MODELS/sm141064.ngspice CACE\{corner_mos\}
.lib $::180MCU_MODELS/sm141064.ngspice CACE\{corner_res=res_typical\}
.include CACE\{root\}/../../../scripts/esd/moscap_linear.spice
.lib $::180MCU_MODELS/sm141064.ngspice diode_typical
.include CACE\{root\}/../../../scripts/esd/gf180mcu_ocd_io__dvss_folded.spice
"}
C {devices/code_shown.sym} 1000 60 0 0 {name=NGSPICE
only_toplevel=true
value="
.include CACE\{root\}/cace/netlist_esd/CACE\{view\}/CACE\{DUT_name\}.spice
.temp CACE\{temp\}
.ic v(plate)=CACE[-1*CACE\{vcdm\}]
.options wnflag=1 savecurrents method=gear reltol=1e-3 abstol=1e-9 vntol=1e-5 gmin=1e-12 itl4=50
.control
save all
tran 1p 3n 0 2p uic
shell python3 -I CACE\{root\}/../../../scripts/esd/esd_probes.py CACE\{root\}/cace/netlist_esd/CACE\{view\}/CACE\{DUT_name\}.spice CACE\{DUT_name\} CACE\{simpath\}/CACE\{filename\}_CACE\{N\}_eval.cir CACE\{simpath\}/CACE\{filename\}_CACE\{N\}_devices.csv
source CACE\{simpath\}/CACE\{filename\}_CACE\{N\}_eval.cir
let vpk = vecmax(abs(v(pad) - v(dvss)))
let ipk = vecmax(abs(i(lcdm)))
let vrail = vecmax(abs(v(dvdd) - v(dvss)))
let tend = vecmax(time)
echo $&tend $&vpk $&ipk $&vrail $&vox_core $&vox_esd $&vox_cap $&vds_esd $&jd_esd $&jd_dio > CACE\{simpath\}/CACE\{filename\}_CACE\{N\}.data
.endc
"}
T {Template: ESD CDM (field-induced) - gf180mcu_IOPadSingle2Diff} 60 -1240 0 0 0.45 0.45 {}
T {chip frame: every chip node starts at 0 V, the field plate at -vcdm (.ic); the body capacitances c_b_* hold the charge; the pad touches the grounded pogo (R_cdm, L_cdm) at t = 0.} 60 -1190 0 0 0.25 0.25 {}
T {Device stresses: scripts/esd/esd_probes.py on the simulated DUT netlist (schematic or rcx), sourced after the transient; per-device table <simpath>/*_devices.csv.} 60 -1160 0 0 0.25 0.25 {}
C {devices/title.sym} 160 420 0 0 {name=l0t author="Christoph Maier"}
