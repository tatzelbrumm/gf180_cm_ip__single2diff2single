v {xschem version=3.4.5 file_version=1.2}
C {devices/iopin.sym} 100 -100 0 1 {name=p_vss
lab=vss}
C {devices/iopin.sym} 100 -400 0 1 {name=p_vcm
lab=vcm}
C {devices/iopin.sym} 100 -460 0 1 {name=p_vref
lab=vref}
N 100 -400 300 -400 {lab=vcm}
N 300 -400 300 -250 {lab=vcm}
N 100 -460 500 -460 {lab=vref}
N 500 -460 500 -250 {lab=vref}
N 100 -100 600 -100 {lab=vss}
N 300 -190 300 -100 {lab=vss}
N 500 -190 500 -100 {lab=vss}
C {symbols/cap_nmos_06v0_b.sym} 300 -220 0 0 {name=CBM
W=24e-6
L=24e-6
model=cap_nmos_06v0_b
spiceprefix=X
m=1}
C {symbols/cap_nmos_06v0_b.sym} 500 -220 0 0 {name=CBR
W=36e-6
L=36e-6
model=cap_nmos_06v0_b
spiceprefix=X
m=1}
C {devices/title.sym} 160 -40 0 0 {name=l0
author="C. Maier (IHP) / g2-slot"}
T {bypass_rb (gf180mcuD): bypass capacitors of the replica outputs, cap_nmos_06v0_b (gate on the node, body on vss):} 60 -600 0 0 0.3 0.3 {}
T {CBM 24 x 24 um on vcm, CBR 36 x 36 um on vref. Drawn after the IHP sheet bypass_rb (there NMOS used as capacitors).} 60 -574 0 0 0.3 0.3 {}
P 10 5 265 -272.5 335 -272.5 335 -167.5 265 -167.5 265 -272.5 {dash=6}
T {[P] capb_vcm} 270 -294.5 0 0 0.25 0.25 {layer=10}
P 10 5 465 -272.5 535 -272.5 535 -167.5 465 -167.5 465 -272.5 {dash=6}
T {[P] capb_vref} 470 -294.5 0 0 0.25 0.25 {layer=10}
