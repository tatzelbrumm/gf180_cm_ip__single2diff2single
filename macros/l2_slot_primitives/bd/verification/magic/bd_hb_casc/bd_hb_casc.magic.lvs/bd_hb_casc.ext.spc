* NGSPICE file created from bd_hb_casc.ext - technology: gf180mcuD

.subckt bd_hb_casc vdd c_irb_hb c_ivcm_hb d_irb ivcm vpcl_irb_hb
X0 d_irb vpcl_irb_hb c_irb_hb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X1 ivcm vpcl_irb_hb c_ivcm_hb vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X2 c_ivcm_hb vpcl_irb_hb ivcm vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X3 c_irb_hb vpcl_irb_hb d_irb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
.ends

