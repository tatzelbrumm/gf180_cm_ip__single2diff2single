v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {s2d_pad_in: gutted analog input pad gf180_cm_io__asig_in (g1-pad-devices) with its clamp gate tie-offs} 60 -540 0 0 0.4 0.4 {}
T {the pad cell keeps the primary diodes and the CDM diodes; its 8 + 8 clamp fingers are held off} 60 -495 0 0 0.25 0.25 {}
T {RN, RP: ppolyf_u_1k_6p0 1u / 5u, as in the extracted layout (l2-input-pad back-annotation: body VSS)} 60 -470 0 0 0.25 0.25 {}
T {ana: the protected node to the amplifier input} 60 -445 0 0 0.25 0.25 {}
C {devices/iopin.sym} 60 -360 0 1 {name=p_DVDD lab=DVDD}
C {devices/iopin.sym} 60 360 0 1 {name=p_DVSS lab=DVSS}
C {devices/iopin.sym} 60 -400 0 1 {name=p_VDD lab=VDD}
C {devices/iopin.sym} 60 400 0 1 {name=p_VSS lab=VSS}
C {devices/iopin.sym} 1000 -20 0 0 {name=p_PAD lab=PAD}
C {devices/iopin.sym} 1000 20 0 0 {name=p_ana lab=ana}
C {gf180_cm_io__asig_in.sym} 700 0 0 0 {name=Xpad}
N 60 -400 740 -400 {lab=VDD}
N 740 -400 740.0 -190.0 {lab=VDD}
N 60 -360 660 -360 {lab=DVDD}
N 660 -360 660.0 -190.0 {lab=DVDD}
N 60 360 660 360 {lab=DVSS}
N 660 360 660.0 190.0 {lab=DVSS}
N 60 400 740 400 {lab=VSS}
N 740 400 740.0 190.0 {lab=VSS}
N 840.0 -20.0 1000 -20 {lab=PAD}
N 840.0 20.0 1000 20 {lab=ana}
N 540 -150 560.0 -150.0 {lab=ng}
N 540 10 560.0 10.0 {lab=pg}
N 540 -130 560.0 -130.0 {lab=ng}
N 540 30 560.0 30.0 {lab=pg}
N 540 -110 560.0 -110.0 {lab=ng}
N 540 50 560.0 50.0 {lab=pg}
N 540 -90 560.0 -90.0 {lab=ng}
N 540 70 560.0 70.0 {lab=pg}
N 540 -70 560.0 -70.0 {lab=ng}
N 540 90 560.0 90.0 {lab=pg}
N 540 -50 560.0 -50.0 {lab=ng}
N 540 110 560.0 110.0 {lab=pg}
N 540 -30 560.0 -30.0 {lab=ng}
N 540 130 560.0 130.0 {lab=pg}
N 540 -10 560.0 -10.0 {lab=ng}
N 540 150 560.0 150.0 {lab=pg}
N 540 -150 540 -10 {lab=ng}
N 540 10 540 150 {lab=pg}
C {devices/lab_wire.sym} 540 -150 0 0 {name=l1 sig_type=std_logic lab=ng}
C {devices/lab_wire.sym} 540 150 0 0 {name=l2 sig_type=std_logic lab=pg}
C {symbols/ppolyf_u_1k_6p0.sym} 440 -130 0 0 {name=RP W=1u L=5u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
C {symbols/ppolyf_u_1k_6p0.sym} 360 170 2 1 {name=RN W=1u L=5u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
N 440 -160 440 -360 {lab=DVDD}
N 440 -100 440 80 {lab=pg}
N 440 80 540 80 {lab=pg}
N 360 200 360 360 {lab=DVSS}
N 360 140 360 -80 {lab=ng}
N 360 -80 540 -80 {lab=ng}
N 420 -130 400 -130 {lab=VSS}
C {devices/lab_pin.sym} 400 -130 0 0 {name=l3 sig_type=std_logic lab=VSS}
N 340 170 320 170 {lab=VSS}
C {devices/lab_pin.sym} 320 170 0 0 {name=l4 sig_type=std_logic lab=VSS}
