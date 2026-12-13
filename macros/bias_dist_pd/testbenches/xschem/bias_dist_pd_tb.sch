v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {bias_dist_pd_tb: Distribution alone (13 Dec: per-channel legs, receivers inside): leg currents per source, mixed codes, switches, compliance, supply.} -80 -2000 0 0 0.5 0.5 {}
T {DUT x1 = bias_dist_pd. Outputs irb, ivcm, s2d_iref, d2s_iref, iref into ammeters Vo0 / Vov / Vo1 / Vo2 / Voi at vo (1.0 V; 0.7 / 1.4 V in the compliance cases: the NMOS diode range, INTERFACE.md).} -80 -1940 0 0 0.33 0.33 {}
T {Select lines from the channel codes sirb / ss2d / sd2s (0 OA, 1 BG, 2 harness, 3 external) and siref (0 none, 1 OA, 2 BG); receivers fed by 5 uA into iin_h0 / iin_h1 / iin_e and enabled by eh0 / eh1 / ee; output switches by eo.} -80 -1904 0 0 0.33 0.33 {}
T {Stand-ins (STANDIN): [N1] the OA core's gate lines from diode-connected copies of P0 / P0C fed by the unit current (0.244 uA); [N2] the bandgap core's gate lines from copies of PB / PBC fed by 5 uA, vpc_bg = vpg_bg - 0.38 V.} -80 -1868 0 0 0.33 0.33 {}
T {Cases: all channels on one source (on_oa / on_bg / on_hb / on_ext), mixed codes, output switches off, compliance.} -80 -1832 0 0 0.33 0.33 {}
C {bias_dist_pd.sym} 7200 -1380 0 0 {name=x1}
N -80 -220 8200 -220 {lab=GND}
C {devices/gnd.sym} -80 -220 0 0 {name=l1
lab=GND}
C {devices/vsource.sym} 0 -300 0 0 {name=Vvdd5
value="dc \{vdd\} pwl(0 \{vdd0\} \{tr\} \{vdd\})"}
N 0 -330 0 -1600 {lab=vdd5}
N 0 -270 0 -220 {lab=GND}
N 0 -1600 7200 -1600 {lab=vdd5}
C {devices/lab_pin.sym} 0 -1600 0 0 {name=l2
sig_type=std_logic lab=vdd5}
N 7200 -1440 7200 -1600 {lab=vdd5}
N 7200 -500 7200 -220 {lab=GND}
N 6980 -1380 7040 -1380 {lab=vpg_oa}
C {devices/lab_pin.sym} 6980 -1380 0 0 {name=l3
sig_type=std_logic lab=vpg_oa}
N 6980 -1360 7040 -1360 {lab=vpc_oa}
C {devices/lab_pin.sym} 6980 -1360 0 0 {name=l4
sig_type=std_logic lab=vpc_oa}
N 6980 -1340 7040 -1340 {lab=vpg_bg}
C {devices/lab_pin.sym} 6980 -1340 0 0 {name=l5
sig_type=std_logic lab=vpg_bg}
N 6980 -1320 7040 -1320 {lab=vpc_bg}
C {devices/lab_pin.sym} 6980 -1320 0 0 {name=l6
sig_type=std_logic lab=vpc_bg}
C {devices/isource.sym} 880 -300 2 0 {name=Ih0
value="dc \{ih0\}"}
N 880 -270 880 -220 {lab=GND}
N 880 -330 880 -1300 {lab=iin_h0}
N 880 -1300 7040 -1300 {lab=iin_h0}
C {devices/lab_pin.sym} 880 -1300 0 0 {name=l7
sig_type=std_logic lab=iin_h0}
C {devices/vsource.sym} 1040 -300 0 0 {name=Veh0
value="dc \{eh0\}"}
N 1040 -270 1040 -220 {lab=GND}
N 1040 -330 1040 -1280 {lab=en_h0}
N 1040 -1280 7040 -1280 {lab=en_h0}
C {devices/lab_pin.sym} 1040 -1280 0 0 {name=l8
sig_type=std_logic lab=en_h0}
C {devices/isource.sym} 1200 -300 2 0 {name=Ih1
value="dc \{ih1\}"}
N 1200 -270 1200 -220 {lab=GND}
N 1200 -330 1200 -1260 {lab=iin_h1}
N 1200 -1260 7040 -1260 {lab=iin_h1}
C {devices/lab_pin.sym} 1200 -1260 0 0 {name=l9
sig_type=std_logic lab=iin_h1}
C {devices/vsource.sym} 1360 -300 0 0 {name=Veh1
value="dc \{eh1\}"}
N 1360 -270 1360 -220 {lab=GND}
N 1360 -330 1360 -1240 {lab=en_h1}
N 1360 -1240 7040 -1240 {lab=en_h1}
C {devices/lab_pin.sym} 1360 -1240 0 0 {name=l10
sig_type=std_logic lab=en_h1}
C {devices/isource.sym} 1520 -300 2 0 {name=Ie
value="dc \{ie\}"}
N 1520 -270 1520 -220 {lab=GND}
N 1520 -330 1520 -1220 {lab=iin_e}
N 1520 -1220 7040 -1220 {lab=iin_e}
C {devices/lab_pin.sym} 1520 -1220 0 0 {name=l11
sig_type=std_logic lab=iin_e}
C {devices/vsource.sym} 1680 -300 0 0 {name=Vee
value="dc \{ee\}"}
N 1680 -270 1680 -220 {lab=GND}
N 1680 -330 1680 -1200 {lab=en_e}
N 1680 -1200 7040 -1200 {lab=en_e}
C {devices/lab_pin.sym} 1680 -1200 0 0 {name=l12
sig_type=std_logic lab=en_e}
C {devices/vsource.sym} 1840 -300 0 0 {name=Verb
value="dc \{eo\}"}
N 1840 -270 1840 -220 {lab=GND}
N 1840 -330 1840 -1180 {lab=en_rb_b}
N 1840 -1180 7040 -1180 {lab=en_rb_b}
C {devices/lab_pin.sym} 1840 -1180 0 0 {name=l13
sig_type=std_logic lab=en_rb_b}
C {devices/vsource.sym} 2000 -300 0 0 {name=Ves
value="dc \{eo\}"}
N 2000 -270 2000 -220 {lab=GND}
N 2000 -330 2000 -1160 {lab=bch_s2d_b}
N 2000 -1160 7040 -1160 {lab=bch_s2d_b}
C {devices/lab_pin.sym} 2000 -1160 0 0 {name=l14
sig_type=std_logic lab=bch_s2d_b}
C {devices/vsource.sym} 2160 -300 0 0 {name=Ved
value="dc \{eo\}"}
N 2160 -270 2160 -220 {lab=GND}
N 2160 -330 2160 -1140 {lab=bch_d2s_b}
N 2160 -1140 7040 -1140 {lab=bch_d2s_b}
C {devices/lab_pin.sym} 2160 -1140 0 0 {name=l15
sig_type=std_logic lab=bch_d2s_b}
C {devices/vsource.sym} 2320 -300 0 0 {name=Virboa
value="dc \{sirb==0?vdd:0\}"}
N 2320 -270 2320 -220 {lab=GND}
N 2320 -330 2320 -1120 {lab=irb_oa}
N 2320 -1120 7040 -1120 {lab=irb_oa}
C {devices/lab_pin.sym} 2320 -1120 0 0 {name=l16
sig_type=std_logic lab=irb_oa}
C {devices/vsource.sym} 2480 -300 0 0 {name=Virboab
value="dc \{sirb==0?0:vdd\}"}
N 2480 -270 2480 -220 {lab=GND}
N 2480 -330 2480 -1100 {lab=irb_oa_b}
N 2480 -1100 7040 -1100 {lab=irb_oa_b}
C {devices/lab_pin.sym} 2480 -1100 0 0 {name=l17
sig_type=std_logic lab=irb_oa_b}
C {devices/vsource.sym} 2640 -300 0 0 {name=Virbbg
value="dc \{sirb==1?vdd:0\}"}
N 2640 -270 2640 -220 {lab=GND}
N 2640 -330 2640 -1080 {lab=irb_bg}
N 2640 -1080 7040 -1080 {lab=irb_bg}
C {devices/lab_pin.sym} 2640 -1080 0 0 {name=l18
sig_type=std_logic lab=irb_bg}
C {devices/vsource.sym} 2800 -300 0 0 {name=Virbbgb
value="dc \{sirb==1?0:vdd\}"}
N 2800 -270 2800 -220 {lab=GND}
N 2800 -330 2800 -1060 {lab=irb_bg_b}
N 2800 -1060 7040 -1060 {lab=irb_bg_b}
C {devices/lab_pin.sym} 2800 -1060 0 0 {name=l19
sig_type=std_logic lab=irb_bg_b}
C {devices/vsource.sym} 2960 -300 0 0 {name=Virbhb
value="dc \{sirb==2?vdd:0\}"}
N 2960 -270 2960 -220 {lab=GND}
N 2960 -330 2960 -1040 {lab=irb_hb}
N 2960 -1040 7040 -1040 {lab=irb_hb}
C {devices/lab_pin.sym} 2960 -1040 0 0 {name=l20
sig_type=std_logic lab=irb_hb}
C {devices/vsource.sym} 3120 -300 0 0 {name=Virbhbb
value="dc \{sirb==2?0:vdd\}"}
N 3120 -270 3120 -220 {lab=GND}
N 3120 -330 3120 -1020 {lab=irb_hb_b}
N 3120 -1020 7040 -1020 {lab=irb_hb_b}
C {devices/lab_pin.sym} 3120 -1020 0 0 {name=l21
sig_type=std_logic lab=irb_hb_b}
C {devices/vsource.sym} 3280 -300 0 0 {name=Virbext
value="dc \{sirb==3?vdd:0\}"}
N 3280 -270 3280 -220 {lab=GND}
N 3280 -330 3280 -1000 {lab=irb_ext}
N 3280 -1000 7040 -1000 {lab=irb_ext}
C {devices/lab_pin.sym} 3280 -1000 0 0 {name=l22
sig_type=std_logic lab=irb_ext}
C {devices/vsource.sym} 3440 -300 0 0 {name=Virbextb
value="dc \{sirb==3?0:vdd\}"}
N 3440 -270 3440 -220 {lab=GND}
N 3440 -330 3440 -980 {lab=irb_ext_b}
N 3440 -980 7040 -980 {lab=irb_ext_b}
C {devices/lab_pin.sym} 3440 -980 0 0 {name=l23
sig_type=std_logic lab=irb_ext_b}
C {devices/vsource.sym} 3600 -300 0 0 {name=Vs2doa
value="dc \{ss2d==0?vdd:0\}"}
N 3600 -270 3600 -220 {lab=GND}
N 3600 -330 3600 -960 {lab=s2d_oa}
N 3600 -960 7040 -960 {lab=s2d_oa}
C {devices/lab_pin.sym} 3600 -960 0 0 {name=l24
sig_type=std_logic lab=s2d_oa}
C {devices/vsource.sym} 3760 -300 0 0 {name=Vs2doab
value="dc \{ss2d==0?0:vdd\}"}
N 3760 -270 3760 -220 {lab=GND}
N 3760 -330 3760 -940 {lab=s2d_oa_b}
N 3760 -940 7040 -940 {lab=s2d_oa_b}
C {devices/lab_pin.sym} 3760 -940 0 0 {name=l25
sig_type=std_logic lab=s2d_oa_b}
C {devices/vsource.sym} 3920 -300 0 0 {name=Vs2dbg
value="dc \{ss2d==1?vdd:0\}"}
N 3920 -270 3920 -220 {lab=GND}
N 3920 -330 3920 -920 {lab=s2d_bg}
N 3920 -920 7040 -920 {lab=s2d_bg}
C {devices/lab_pin.sym} 3920 -920 0 0 {name=l26
sig_type=std_logic lab=s2d_bg}
C {devices/vsource.sym} 4080 -300 0 0 {name=Vs2dbgb
value="dc \{ss2d==1?0:vdd\}"}
N 4080 -270 4080 -220 {lab=GND}
N 4080 -330 4080 -900 {lab=s2d_bg_b}
N 4080 -900 7040 -900 {lab=s2d_bg_b}
C {devices/lab_pin.sym} 4080 -900 0 0 {name=l27
sig_type=std_logic lab=s2d_bg_b}
C {devices/vsource.sym} 4240 -300 0 0 {name=Vs2dhb
value="dc \{ss2d==2?vdd:0\}"}
N 4240 -270 4240 -220 {lab=GND}
N 4240 -330 4240 -880 {lab=s2d_hb}
N 4240 -880 7040 -880 {lab=s2d_hb}
C {devices/lab_pin.sym} 4240 -880 0 0 {name=l28
sig_type=std_logic lab=s2d_hb}
C {devices/vsource.sym} 4400 -300 0 0 {name=Vs2dhbb
value="dc \{ss2d==2?0:vdd\}"}
N 4400 -270 4400 -220 {lab=GND}
N 4400 -330 4400 -860 {lab=s2d_hb_b}
N 4400 -860 7040 -860 {lab=s2d_hb_b}
C {devices/lab_pin.sym} 4400 -860 0 0 {name=l29
sig_type=std_logic lab=s2d_hb_b}
C {devices/vsource.sym} 4560 -300 0 0 {name=Vs2dext
value="dc \{ss2d==3?vdd:0\}"}
N 4560 -270 4560 -220 {lab=GND}
N 4560 -330 4560 -840 {lab=s2d_ext}
N 4560 -840 7040 -840 {lab=s2d_ext}
C {devices/lab_pin.sym} 4560 -840 0 0 {name=l30
sig_type=std_logic lab=s2d_ext}
C {devices/vsource.sym} 4720 -300 0 0 {name=Vs2dextb
value="dc \{ss2d==3?0:vdd\}"}
N 4720 -270 4720 -220 {lab=GND}
N 4720 -330 4720 -820 {lab=s2d_ext_b}
N 4720 -820 7040 -820 {lab=s2d_ext_b}
C {devices/lab_pin.sym} 4720 -820 0 0 {name=l31
sig_type=std_logic lab=s2d_ext_b}
C {devices/vsource.sym} 4880 -300 0 0 {name=Vd2soa
value="dc \{sd2s==0?vdd:0\}"}
N 4880 -270 4880 -220 {lab=GND}
N 4880 -330 4880 -800 {lab=d2s_oa}
N 4880 -800 7040 -800 {lab=d2s_oa}
C {devices/lab_pin.sym} 4880 -800 0 0 {name=l32
sig_type=std_logic lab=d2s_oa}
C {devices/vsource.sym} 5040 -300 0 0 {name=Vd2soab
value="dc \{sd2s==0?0:vdd\}"}
N 5040 -270 5040 -220 {lab=GND}
N 5040 -330 5040 -780 {lab=d2s_oa_b}
N 5040 -780 7040 -780 {lab=d2s_oa_b}
C {devices/lab_pin.sym} 5040 -780 0 0 {name=l33
sig_type=std_logic lab=d2s_oa_b}
C {devices/vsource.sym} 5200 -300 0 0 {name=Vd2sbg
value="dc \{sd2s==1?vdd:0\}"}
N 5200 -270 5200 -220 {lab=GND}
N 5200 -330 5200 -760 {lab=d2s_bg}
N 5200 -760 7040 -760 {lab=d2s_bg}
C {devices/lab_pin.sym} 5200 -760 0 0 {name=l34
sig_type=std_logic lab=d2s_bg}
C {devices/vsource.sym} 5360 -300 0 0 {name=Vd2sbgb
value="dc \{sd2s==1?0:vdd\}"}
N 5360 -270 5360 -220 {lab=GND}
N 5360 -330 5360 -740 {lab=d2s_bg_b}
N 5360 -740 7040 -740 {lab=d2s_bg_b}
C {devices/lab_pin.sym} 5360 -740 0 0 {name=l35
sig_type=std_logic lab=d2s_bg_b}
C {devices/vsource.sym} 5520 -300 0 0 {name=Vd2shb
value="dc \{sd2s==2?vdd:0\}"}
N 5520 -270 5520 -220 {lab=GND}
N 5520 -330 5520 -720 {lab=d2s_hb}
N 5520 -720 7040 -720 {lab=d2s_hb}
C {devices/lab_pin.sym} 5520 -720 0 0 {name=l36
sig_type=std_logic lab=d2s_hb}
C {devices/vsource.sym} 5680 -300 0 0 {name=Vd2shbb
value="dc \{sd2s==2?0:vdd\}"}
N 5680 -270 5680 -220 {lab=GND}
N 5680 -330 5680 -700 {lab=d2s_hb_b}
N 5680 -700 7040 -700 {lab=d2s_hb_b}
C {devices/lab_pin.sym} 5680 -700 0 0 {name=l37
sig_type=std_logic lab=d2s_hb_b}
C {devices/vsource.sym} 5840 -300 0 0 {name=Vd2sext
value="dc \{sd2s==3?vdd:0\}"}
N 5840 -270 5840 -220 {lab=GND}
N 5840 -330 5840 -680 {lab=d2s_ext}
N 5840 -680 7040 -680 {lab=d2s_ext}
C {devices/lab_pin.sym} 5840 -680 0 0 {name=l38
sig_type=std_logic lab=d2s_ext}
C {devices/vsource.sym} 6000 -300 0 0 {name=Vd2sextb
value="dc \{sd2s==3?0:vdd\}"}
N 6000 -270 6000 -220 {lab=GND}
N 6000 -330 6000 -660 {lab=d2s_ext_b}
N 6000 -660 7040 -660 {lab=d2s_ext_b}
C {devices/lab_pin.sym} 6000 -660 0 0 {name=l39
sig_type=std_logic lab=d2s_ext_b}
C {devices/vsource.sym} 6160 -300 0 0 {name=Virefoa
value="dc \{siref==1?vdd:0\}"}
N 6160 -270 6160 -220 {lab=GND}
N 6160 -330 6160 -640 {lab=iref_oa}
N 6160 -640 7040 -640 {lab=iref_oa}
C {devices/lab_pin.sym} 6160 -640 0 0 {name=l40
sig_type=std_logic lab=iref_oa}
C {devices/vsource.sym} 6320 -300 0 0 {name=Virefoab
value="dc \{siref==1?0:vdd\}"}
N 6320 -270 6320 -220 {lab=GND}
N 6320 -330 6320 -620 {lab=iref_oa_b}
N 6320 -620 7040 -620 {lab=iref_oa_b}
C {devices/lab_pin.sym} 6320 -620 0 0 {name=l41
sig_type=std_logic lab=iref_oa_b}
C {devices/vsource.sym} 6480 -300 0 0 {name=Virefbg
value="dc \{siref==2?vdd:0\}"}
N 6480 -270 6480 -220 {lab=GND}
N 6480 -330 6480 -600 {lab=iref_bg}
N 6480 -600 7040 -600 {lab=iref_bg}
C {devices/lab_pin.sym} 6480 -600 0 0 {name=l42
sig_type=std_logic lab=iref_bg}
C {devices/vsource.sym} 6640 -300 0 0 {name=Virefbgb
value="dc \{siref==2?0:vdd\}"}
N 6640 -270 6640 -220 {lab=GND}
N 6640 -330 6640 -580 {lab=iref_bg_b}
N 6640 -580 7040 -580 {lab=iref_bg_b}
C {devices/lab_pin.sym} 6640 -580 0 0 {name=l43
sig_type=std_logic lab=iref_bg_b}
N 7360 -1220 7560 -1220 {lab=iref}
C {devices/lab_pin.sym} 7560 -1220 0 1 {name=l44
sig_type=std_logic lab=iref}
C {devices/vsource.sym} 7560 -300 0 0 {name=Voi
value="dc \{vo\}"}
N 7560 -330 7560 -1220 {lab=iref}
N 7560 -270 7560 -220 {lab=GND}
N 7360 -1260 7720 -1260 {lab=d2s_iref}
C {devices/lab_pin.sym} 7720 -1260 0 1 {name=l45
sig_type=std_logic lab=d2s_iref}
C {devices/vsource.sym} 7720 -300 0 0 {name=Vo2
value="dc \{vo\}"}
N 7720 -330 7720 -1260 {lab=d2s_iref}
N 7720 -270 7720 -220 {lab=GND}
N 7360 -1300 7880 -1300 {lab=s2d_iref}
C {devices/lab_pin.sym} 7880 -1300 0 1 {name=l46
sig_type=std_logic lab=s2d_iref}
C {devices/vsource.sym} 7880 -300 0 0 {name=Vo1
value="dc \{vo\}"}
N 7880 -330 7880 -1300 {lab=s2d_iref}
N 7880 -270 7880 -220 {lab=GND}
N 7360 -1340 8040 -1340 {lab=ivcm}
C {devices/lab_pin.sym} 8040 -1340 0 1 {name=l47
sig_type=std_logic lab=ivcm}
C {devices/vsource.sym} 8040 -300 0 0 {name=Vov
value="dc \{vo\}"}
N 8040 -330 8040 -1340 {lab=ivcm}
N 8040 -270 8040 -220 {lab=GND}
N 7360 -1380 8200 -1380 {lab=irb}
C {devices/lab_pin.sym} 8200 -1380 0 1 {name=l48
sig_type=std_logic lab=irb}
C {devices/vsource.sym} 8200 -300 0 0 {name=Vo0
value="dc \{vo\}"}
N 8200 -330 8200 -1380 {lab=irb}
N 8200 -270 8200 -220 {lab=GND}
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
value="* [N1] OA core stand-in: diode-connected copies of P0 (4 / 4) and P0C (1 / 1) fed by the unit current ioa
XSP0 vpg_oa vpg_oa vdd5 vdd5 pfet_06v0 W=4u L=4u nf=1
XSP0C vpc_oa vpc_oa vpg_oa vdd5 pfet_06v0 W=1u L=1u nf=1
IOA vpc_oa 0 \{ioa\}
* [N2] bandgap core stand-in: copies of PB (24 / 4 nf 4) and PBC (12 / 1 nf 2), vpg_bg fed by ibg; vpc_bg = vpg_bg - vcas
XSPB spb vpg_bg vdd5 vdd5 pfet_06v0 W=24u L=4u nf=4
XSPBC vpg_bg vpc_bg spb vdd5 pfet_06v0 W=12u L=1u nf=2
IBG vpg_bg 0 \{ibg\}
VCAS vpg_bg vpc_bg \{vcas\}"}
C {devices/code_shown.sym} 2400 -60 0 0 {name=NGSPICE
only_toplevel=true
value=".param vdd=3.3 vdd0=\{vdd\} tr=1u iu=0.244u ioa=\{iu\} ibg=5u vcas=0.38 vo=1.0 sirb=0 ss2d=0 sd2s=0 siref=1 ih0=5u ih1=5u ie=5u eh0=\{vdd\} eh1=\{vdd\} ee=\{vdd\} eo=0
.option klu
.control
op
let r_i0 = i(Vo0)
let r_iv = i(Vov)
let r_i1 = i(Vo1)
let r_i2 = i(Vo2)
let r_ii = i(Voi)
echo RESULT i0=$&r_i0 iv=$&r_iv i1=$&r_i1 i2=$&r_i2 ii=$&r_ii
.endc"}
C {devices/title.sym} 160 1100 0 0 {name=l0
author="g2-slot (block testbench)"}
