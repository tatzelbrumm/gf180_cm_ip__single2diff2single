* NGSPICE file created from glue_demo_row.ext - technology: gf180mcuD

.subckt glue_demo_row vdd vss en_b sig_in sig_out en ls_in_n ls_in_p ls_out inv_a
+ inv_x
X0 sig_out en_b sig_in vdd pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X1 vss ls_in_n a_2170_1888# vss nfet_05v0 ad=1.76p pd=8.88u as=1.04p ps=4.52u w=4u l=0.6u
X2 a_2170_1888# a_2082_1980# vdd vdd pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X3 ls_out a_2634_1980# vdd vdd pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X4 ls_out a_2634_1980# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X5 vss a_2170_1888# a_2634_1980# vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X6 vdd a_2634_1980# ls_out vdd pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X7 vdd a_2170_1888# a_2082_1980# vdd pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X8 ls_out a_2634_1980# vdd vdd pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X9 a_2082_1980# ls_in_p vss vss nfet_05v0 ad=1.04p pd=4.52u as=1.76p ps=8.88u w=4u l=0.6u
X10 vdd a_2634_1980# ls_out vdd pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
X11 sig_out en sig_in vss nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X12 ls_out a_2634_1980# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X13 a_2170_1888# ls_in_n vss vss nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
X14 inv_x inv_a vdd vdd pfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.5u
X15 vss a_2634_1980# ls_out vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X16 vdd a_2170_1888# a_2082_1980# vdd pfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.5u
X17 a_2634_1980# a_2170_1888# vss vss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X18 inv_x inv_a vss vss nfet_05v0 ad=0.44p pd=2.88u as=0.44p ps=2.88u w=1u l=0.6u
X19 vdd a_2170_1888# a_2634_1980# vdd pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X20 vss a_2634_1980# ls_out vss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X21 a_2170_1888# a_2082_1980# vdd vdd pfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.5u
X22 vdd a_2170_1888# a_2634_1980# vdd pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X23 vss ls_in_p a_2082_1980# vss nfet_05v0 ad=1.04p pd=4.52u as=1.04p ps=4.52u w=4u l=0.6u
.ends

