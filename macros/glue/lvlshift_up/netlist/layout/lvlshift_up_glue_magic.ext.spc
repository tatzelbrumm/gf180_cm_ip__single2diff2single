* NGSPICE file created from lvlshift_up_glue.ext - technology: gf180mcuD

.subckt lvlshift_up_glue DVSS DVDD IN INB OUT
X0 DVDD OUT a_18403_53764# DVDD pfet_06v0 ad=0.39p pd=2.02u as=0.66p ps=3.88u w=1.5u l=0.7u
X1 OUT a_18403_53764# DVDD DVDD pfet_06v0 ad=0.675p pd=3.9u as=0.39p ps=2.02u w=1.5u l=0.7u
X2 DVSS IN a_18403_53764# DVSS nfet_06v0 ad=0.39p pd=2.02u as=0.66p ps=3.88u w=1.5u l=0.7u
X3 OUT INB DVSS DVSS nfet_06v0 ad=0.675p pd=3.9u as=0.39p ps=2.02u w=1.5u l=0.7u
.ends

