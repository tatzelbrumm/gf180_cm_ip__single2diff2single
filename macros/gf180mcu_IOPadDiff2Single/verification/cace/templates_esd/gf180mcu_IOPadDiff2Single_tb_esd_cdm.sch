v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
C {gf180mcu_IOPadDiff2Single.sym} 900 -600 0 0 {name=xdut}
N 860 -780 860 -860 {lab=dvdd}
N 860 -860 530 -860 {lab=dvdd}
C {devices/res.sym} 500 -860 1 0 {name=Rring_dvdd value=CACE\{r_ring_dvdd\} footprint=1206 device=resistor m=1}
N 470 -860 180 -860 {lab=rdvdd}
N 180 -860 180 -700 {lab=rdvdd}
C {devices/lab_wire.sym} 690 -860 0 0 {name=l1 sig_type=std_logic lab=dvdd}
C {devices/lab_wire.sym} 320 -860 0 0 {name=l2 sig_type=std_logic lab=rdvdd}
N 860 -420 860 -380 {lab=dvss}
N 860 -380 530 -380 {lab=dvss}
C {devices/res.sym} 500 -380 1 0 {name=Rring_dvss value=CACE\{r_ring_dvss\} footprint=1206 device=resistor m=1}
N 470 -380 180 -380 {lab=rdvss}
N 180 -380 180 -540 {lab=rdvss}
C {devices/lab_wire.sym} 690 -380 0 0 {name=l3 sig_type=std_logic lab=dvss}
C {devices/lab_wire.sym} 320 -380 0 0 {name=l4 sig_type=std_logic lab=rdvss}
C {esd_clamp_dvss.sym} 200 -620 0 0 {name=xclamp}
C {devices/capa.sym} 300 -620 0 0 {name=Cring m=1 value=CACE\{c_ring\} footprint=1206 device="ceramic capacitor"}
N 300 -650 300 -860 {lab=rdvdd}
N 300 -590 300 -380 {lab=rdvss}
T {ring decoupling} 310 -700 0 0 0.2 0.2 {}
N 220 -700 220 -740 {lab=vdd}
C {devices/lab_pin.sym} 220 -740 0 1 {name=l5 sig_type=std_logic lab=vdd}
N 220 -540 220 -500 {lab=vss}
C {devices/lab_pin.sym} 220 -500 0 1 {name=l6 sig_type=std_logic lab=vss}
T {rail clamp of a gf180mcu_ocd_io power pad} 80 -800 0 0 0.25 0.25 {}
N 940 -780 940 -820 {lab=vdd}
C {devices/lab_pin.sym} 940 -820 0 1 {name=l7 sig_type=std_logic lab=vdd}
N 940 -420 940 -380 {lab=vss}
C {devices/lab_pin.sym} 940 -380 0 1 {name=l8 sig_type=std_logic lab=vss}
C {devices/res.sym} 940 -350 0 0 {name=Rsub value=CACE\{r_sub\} footprint=1206 device=resistor m=1}
N 940 -320 860 -320 {lab=dvss}
N 860 -320 860 -380 {lab=dvss}
N 720 -720 680 -720 {lab=en_hvd}
C {devices/lab_pin.sym} 680 -720 0 0 {name=l9 sig_type=std_logic lab=en_hvd}
N 720 -680 680 -680 {lab=vfb}
C {devices/lab_pin.sym} 680 -680 0 0 {name=l10 sig_type=std_logic lab=vfb}
N 720 -640 680 -640 {lab=vabp}
C {devices/lab_pin.sym} 680 -640 0 0 {name=l11 sig_type=std_logic lab=vabp}
N 720 -600 680 -600 {lab=a}
C {devices/lab_pin.sym} 680 -600 0 0 {name=l12 sig_type=std_logic lab=a}
N 720 -560 680 -560 {lab=vcn2}
C {devices/lab_pin.sym} 680 -560 0 0 {name=l13 sig_type=std_logic lab=vcn2}
N 720 -520 680 -520 {lab=b}
C {devices/lab_pin.sym} 680 -520 0 0 {name=l14 sig_type=std_logic lab=b}
N 720 -480 680 -480 {lab=vabn}
C {devices/lab_pin.sym} 680 -480 0 0 {name=l15 sig_type=std_logic lab=vabn}
C {devices/capa.sym} 480 -180 0 0 {name=Cc_en_hvd m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 555 -180 0 0 {name=Rc_en_hvd value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 480 -210 555 -210 {lab=en_hvd}
C {devices/lab_pin.sym} 480 -210 0 0 {name=l16 sig_type=std_logic lab=en_hvd}
C {devices/capa.sym} 630 -180 0 0 {name=Cc_vfb m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 705 -180 0 0 {name=Rc_vfb value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 630 -210 705 -210 {lab=vfb}
C {devices/lab_pin.sym} 630 -210 0 0 {name=l17 sig_type=std_logic lab=vfb}
C {devices/capa.sym} 780 -180 0 0 {name=Cc_vabp m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 855 -180 0 0 {name=Rc_vabp value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 780 -210 855 -210 {lab=vabp}
C {devices/lab_pin.sym} 780 -210 0 0 {name=l18 sig_type=std_logic lab=vabp}
C {devices/capa.sym} 930 -180 0 0 {name=Cc_a m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 1005 -180 0 0 {name=Rc_a value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 930 -210 1005 -210 {lab=a}
C {devices/lab_pin.sym} 930 -210 0 0 {name=l19 sig_type=std_logic lab=a}
C {devices/capa.sym} 1080 -180 0 0 {name=Cc_vcn2 m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 1155 -180 0 0 {name=Rc_vcn2 value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 1080 -210 1155 -210 {lab=vcn2}
C {devices/lab_pin.sym} 1080 -210 0 0 {name=l20 sig_type=std_logic lab=vcn2}
C {devices/capa.sym} 1230 -180 0 0 {name=Cc_b m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 1305 -180 0 0 {name=Rc_b value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 1230 -210 1305 -210 {lab=b}
C {devices/lab_pin.sym} 1230 -210 0 0 {name=l21 sig_type=std_logic lab=b}
C {devices/capa.sym} 1380 -180 0 0 {name=Cc_vabn m=1 value=CACE\{c_core\} footprint=1206 device="ceramic capacitor"}
C {devices/res.sym} 1455 -180 0 0 {name=Rc_vabn value=CACE\{r_core\} footprint=1206 device=resistor m=1}
N 1380 -210 1455 -210 {lab=vabn}
C {devices/lab_pin.sym} 1380 -210 0 0 {name=l22 sig_type=std_logic lab=vabn}
N 440 -150 1475 -150 {lab=dvss}
C {devices/lab_pin.sym} 440 -150 0 0 {name=l23 sig_type=std_logic lab=dvss}
C {devices/res.sym} 320 -180 0 0 {name=Rvdd value=1meg footprint=1206 device=resistor m=1}
C {devices/lab_pin.sym} 320 -210 0 0 {name=l24 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 320 -150 0 1 {name=l25 sig_type=std_logic lab=vss}
T {slot-side pins: c_core || r_core to DVSS (the slot is not simulated)} 440 -270 0 0 0.25 0.25 {}
C {devices/res.sym} 1280 -600 1 0 {name=Rcdm value=CACE\{r_cdm\} footprint=1206 device=resistor m=1}
C {devices/ind.sym} 1440 -600 1 0 {name=Lcdm m=1 value=CACE\{l_cdm\} footprint=1206 device=inductor}
N 1080 -600 1250 -600 {lab=pad}
C {devices/lab_wire.sym} 1160 -600 0 0 {name=l26 sig_type=std_logic lab=pad}
N 1310 -600 1410 -600 {lab=pl}
N 1470 -600 1560 -600 {lab=plate}
N 1560 -600 1560 -40 {lab=plate}
C {devices/lab_wire.sym} 1560 -600 0 1 {name=l27 sig_type=std_logic lab=plate}
C {devices/capa.sym} -20 -70 0 0 {name=Cb_dvss m=1 value="CACE\{c_b_dvss\} ic=CACE\{vcdm\}" footprint=1206 device="ceramic capacitor"}
N -20 -100 -20 -380 {lab=rdvss}
N -20 -380 180 -380 {lab=rdvss}
C {devices/capa.sym} -240 -70 0 0 {name=Cb_dvdd m=1 value="CACE\{c_b_dvdd\} ic=CACE\{vcdm\}" footprint=1206 device="ceramic capacitor"}
N -240 -100 -240 -860 {lab=rdvdd}
N -240 -860 180 -860 {lab=rdvdd}
C {devices/capa.sym} 1680 -70 0 0 {name=Cb_vss m=1 value="CACE\{c_b_vss\} ic=CACE\{vcdm\}" footprint=1206 device="ceramic capacitor"}
C {devices/lab_pin.sym} 1680 -100 0 1 {name=l28 sig_type=std_logic lab=vss}
C {devices/capa.sym} 1880 -70 0 0 {name=Cb_vdd m=1 value="CACE\{c_b_vdd\} ic=CACE\{vcdm\}" footprint=1206 device="ceramic capacitor"}
C {devices/lab_pin.sym} 1880 -100 0 1 {name=l29 sig_type=std_logic lab=vdd}
N -280 -40 1920 -40 {lab=plate}
N -20 -380 -100 -380 {lab=rdvss}
C {devices/res.sym} -100 -350 0 0 {name=Rref value=1m footprint=1206 device=resistor m=1}
C {devices/gnd.sym} -100 -320 0 0 {name=l0g lab=0}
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
T {Template: ESD CDM (field-induced) - gf180mcu_IOPadDiff2Single} 60 -1240 0 0 0.45 0.45 {}
T {chip frame: every chip node starts at 0 V, the field plate at -vcdm (.ic); the body capacitances c_b_* hold the charge; the pad touches the grounded pogo (R_cdm, L_cdm) at t = 0.} 60 -1190 0 0 0.25 0.25 {}
T {Device stresses: scripts/esd/esd_probes.py on the simulated DUT netlist (schematic or rcx), sourced after the transient; per-device table <simpath>/*_devices.csv.} 60 -1160 0 0 0.25 0.25 {}
C {devices/title.sym} 160 420 0 0 {name=l0t author="Christoph Maier"}
