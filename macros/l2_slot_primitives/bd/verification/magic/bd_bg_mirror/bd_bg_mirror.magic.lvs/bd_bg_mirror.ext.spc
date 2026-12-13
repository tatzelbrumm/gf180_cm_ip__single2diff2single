* NGSPICE file created from bd_bg_mirror.ext - technology: gf180mcuD

.subckt bd_bg_mirror vpg_bg c_d2s_iref_bg c_ivcm_bg c_irb_bg c_s2d_iref_bg c_iref_bg
+ vdd
X0 c_s2d_iref_bg vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X1 c_d2s_iref_bg vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X2 vdd vpg_bg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=58.4p ps=0.2928m w=1u l=4u
X3 vdd vpg_bg c_irb_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X4 c_s2d_iref_bg vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X5 vdd vpg_bg c_iref_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X6 vdd vpg_bg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X7 vdd vpg_bg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X8 vdd vpg_bg c_ivcm_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X9 vdd vpg_bg c_ivcm_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X10 vdd vpg_bg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X11 c_iref_bg vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X12 c_irb_bg vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X13 vdd vpg_bg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X14 vdd vpg_bg c_d2s_iref_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X15 c_iref_bg vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X16 c_irb_bg vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X17 vdd vpg_bg c_irb_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X18 c_ivcm_bg vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X19 vdd vpg_bg c_d2s_iref_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X20 vdd vpg_bg vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X21 vdd vpg_bg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X22 vdd vpg_bg c_s2d_iref_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X23 vdd vpg_bg c_s2d_iref_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X24 vdd vpg_bg vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X25 c_d2s_iref_bg vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X26 c_ivcm_bg vpg_bg vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X27 vdd vpg_bg c_iref_bg vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
.ends

