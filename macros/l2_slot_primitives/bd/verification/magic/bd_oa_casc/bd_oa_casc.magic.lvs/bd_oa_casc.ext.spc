* NGSPICE file created from bd_oa_casc.ext - technology: gf180mcuD

.subckt bd_oa_casc vdd c_irb_oa c_ivcm_oa d_irb ivcm vpcl_irb_oa
X0 d_irb vpcl_irb_oa c_irb_oa vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X1 ivcm vpcl_irb_oa c_ivcm_oa vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X2 d_irb vpcl_irb_oa c_irb_oa vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X3 c_ivcm_oa vpcl_irb_oa ivcm vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X4 ivcm vpcl_irb_oa c_ivcm_oa vdd pfet_06v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=1u
X5 c_irb_oa vpcl_irb_oa d_irb vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X6 d_irb vpcl_irb_oa c_irb_oa vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X7 ivcm vpcl_irb_oa c_ivcm_oa vdd pfet_06v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=1u
X8 c_ivcm_oa vpcl_irb_oa ivcm vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
X9 c_irb_oa vpcl_irb_oa d_irb vdd pfet_06v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=1u
.ends

