* NGSPICE file created from bd_h0_mirror.ext - technology: gf180mcuD

.subckt bd_h0_mirror vpg_h0 c_s2d_iref_hb c_d2s_iref_hb vdd
X0 vdd vpg_h0 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=26.72p ps=0.13824m w=1u l=4u
X1 vdd vpg_h0 c_s2d_iref_hb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X2 vdd vpg_h0 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X3 vdd vpg_h0 c_d2s_iref_hb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X4 vdd vpg_h0 c_d2s_iref_hb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X5 vdd vpg_h0 vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X6 vdd vpg_h0 c_s2d_iref_hb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X7 vdd vpg_h0 vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X8 c_s2d_iref_hb vpg_h0 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X9 vdd vpg_h0 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X10 c_d2s_iref_hb vpg_h0 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X11 vdd vpg_h0 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X12 vdd vpg_h0 vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X13 c_s2d_iref_hb vpg_h0 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X14 c_d2s_iref_hb vpg_h0 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X15 vdd vpg_h0 vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
.ends

