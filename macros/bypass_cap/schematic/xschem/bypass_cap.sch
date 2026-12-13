v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
C {devices/iopin.sym} 100 -400 0 1 {name=p_c
lab=c}
C {devices/iopin.sym} 100 -100 0 1 {name=p_vss
lab=vss}
N 100 -400 300 -400 {lab=c}
N 300 -400 300 -250 {lab=c}
N 100 -100 300 -100 {lab=vss}
N 300 -190 300 -100 {lab=vss}
C {symbols/cap_nmos_06v0_b.sym} 300 -220 0 0 {name=C
W="'sqrt(area)*1e-6'"
L="'sqrt(area)*1e-6'"
model=cap_nmos_06v0_b
spiceprefix=X
m=1}
C {devices/title.sym} 160 -40 0 0 {name=l0
author="g2-slot"}
T {bypass_cap (gf180mcuD): a bypass capacitor of the slot, cap_nmos_06v0_b with the gate on c and the body on vss.} 60 -640 0 0 0.3 0.3 {}
T {Given by its gate area (parameter area, um2; about 1.8 .. 2.1 fF/um2 from 0 to 1.5 V). The sheet draws one square device;} 60 -614 0 0 0.3 0.3 {}
T {the layout chooses shape, aspect ratio and the split into parallel units, and back-annotates W / L / m (owner 13 Dec).} 60 -588 0 0 0.3 0.3 {}
T {Instances in slot_16: vcm_rb area 576 (was CBM 24 x 24 um), vref_rb area 1296 (was CBR 36 x 36 um) of pad_ref_rb's bypass_rb.} 60 -562 0 0 0.3 0.3 {}
