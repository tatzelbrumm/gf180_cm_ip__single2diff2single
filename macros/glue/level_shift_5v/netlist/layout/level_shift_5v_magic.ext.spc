* NGSPICE file created from level_shift_5v.ext - technology: gf180mcuD

.subckt level_shift_5v in_n in_p out vdd vss
X0 vdd a_344_n394# a_808_n302# vdd pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X1 out a_808_n302# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X2 vdd a_344_n394# a_256_n302# vdd pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X3 out a_808_n302# vdd vdd pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X4 vss in_p a_256_n302# vss nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X5 vss in_n a_344_n394# vss nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X6 a_344_n394# a_256_n302# vdd vdd pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X7 vss a_808_n302# out vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X8 a_344_n394# in_n vss vss nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X9 a_344_n394# a_256_n302# vdd vdd pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X10 a_808_n302# a_344_n394# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X11 out a_808_n302# vdd vdd pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X12 vss a_344_n394# a_808_n302# vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X13 vdd a_808_n302# out vdd pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X14 vdd a_808_n302# out vdd pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X15 vdd a_344_n394# a_808_n302# vdd pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X16 out a_808_n302# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X17 a_256_n302# in_p vss vss nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X18 vss a_808_n302# out vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X19 vdd a_344_n394# a_256_n302# vdd pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
.ends

