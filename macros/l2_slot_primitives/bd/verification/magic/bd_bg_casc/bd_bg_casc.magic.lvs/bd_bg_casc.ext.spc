* NGSPICE file created from bd_bg_casc.ext - technology: gf180mcuD

.subckt bd_bg_casc vdd c_irb_bg c_ivcm_bg d_irb ivcm vpcl_irb_bg
X0 d_irb vpcl_irb_bg c_irb_bg vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X1 ivcm vpcl_irb_bg c_ivcm_bg vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X2 c_ivcm_bg vpcl_irb_bg ivcm vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X3 c_irb_bg vpcl_irb_bg d_irb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
.ends

