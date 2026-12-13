* NGSPICE file created from bd_ext_casc.ext - technology: gf180mcuD

.subckt bd_ext_casc vdd c_irb_ext c_ivcm_ext d_irb ivcm vpcl_irb_ext
X0 d_irb vpcl_irb_ext c_irb_ext vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X1 ivcm vpcl_irb_ext c_ivcm_ext vdd pfet_06v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=1u
X2 c_ivcm_ext vpcl_irb_ext ivcm vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
X3 c_irb_ext vpcl_irb_ext d_irb vdd pfet_06v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=1u
.ends

