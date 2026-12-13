* NGSPICE file created from bd_h1rx_mirror.ext - technology: gf180mcuD

.subckt bd_h1rx_mirror vpg_h1 c_ivcm_hb c_irb_hb vpg_h1_d vdd
X0 vdd vpg_h1 vpg_h1_d vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X1 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=37.28p ps=0.18976m w=1u l=4u
X2 vpg_h1_d vpg_h1 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X3 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X4 vdd vpg_h1 c_irb_hb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X5 vdd vpg_h1 c_ivcm_hb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X6 vpg_h1_d vpg_h1 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X7 c_ivcm_hb vpg_h1 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X8 vdd vpg_h1 c_ivcm_hb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X9 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X10 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X11 vdd vpg_h1 vpg_h1_d vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X12 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X13 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X14 c_ivcm_hb vpg_h1 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X15 c_irb_hb vpg_h1 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
X16 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.44p pd=2.88u as=0 ps=0 w=1u l=4u
X17 vdd vpg_h1 c_irb_hb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=4u
X18 vdd vpg_h1 vdd vdd pfet_06v0 ad=0.26p pd=1.52u as=0 ps=0 w=1u l=4u
X19 c_irb_hb vpg_h1 vdd vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=4u
.ends

