* NGSPICE file created from analog_pswitch_small.ext - technology: gf180mcuD

.subckt analog_pswitch_small in out dvdd dvss avss enable avdd
X0 gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y enable dvss dvss nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X1 gf180mcu_as_sc_mcu7t3v3__inv_4_1.Y gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y dvss dvss nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X2 dvdd enable gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y dvdd pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X3 dvdd gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y gf180mcu_as_sc_mcu7t3v3__inv_4_1.Y dvdd pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X4 avdd a_11907_2140# a_11907_1772# avdd pfet_05v0 ad=0.13p pd=1.02u as=0.22p ps=1.88u w=0.5u l=0.5u
X5 dvss gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y gf180mcu_as_sc_mcu7t3v3__inv_4_1.Y dvss nfet_03v3 ad=0.52p pd=3.04u as=0.26p ps=1.52u w=1u l=0.28u
X6 dvss enable gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y dvss nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X7 dvdd a_10514_2428# a_10558_2330# dvdd pfet_03v3 ad=0.4752p pd=3.04u as=0.5292p ps=3.14u w=1.08u l=1.03u
X8 avss gf180mcu_as_sc_mcu7t3v3__inv_4_1.Y a_11907_2140# avss nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X9 avdd a_11907_1772# sw_lvl_shift_0.outn avdd pfet_05v0 ad=0.88p pd=4.88u as=0.52p ps=2.52u w=2u l=0.5u
D0 dvss enable diode_nd2ps_03v3 pj=1.83u area=0.209p
X10 a_10514_2428# a_10558_2330# dvss dvss nfet_03v3 ad=0.44p pd=2.88u as=0.49p ps=2.98u w=1u l=1.03u
X11 avss sw_lvl_shift_0.outn sw_lvl_shift_0.out avss nfet_05v0 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.6u
X12 in sw_lvl_shift_0.outn out avdd pfet_05v0 ad=1.56p pd=6.52u as=2.64p ps=12.88u w=6u l=0.5u
X13 out sw_lvl_shift_0.outn in avdd pfet_05v0 ad=2.64p pd=12.88u as=1.56p ps=6.52u w=6u l=0.5u
X14 gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y enable dvdd dvdd pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
X15 gf180mcu_as_sc_mcu7t3v3__inv_4_1.Y gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y dvdd dvdd pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
D1 enable dvdd diode_pd2nw_03v3 pj=1.93u area=0.2295p
X16 sw_lvl_shift_0.outn a_11907_1772# avss avss nfet_05v0 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.6u
X17 avdd sw_lvl_shift_0.outn sw_lvl_shift_0.out avdd pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X18 avss gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y a_11907_1772# avss nfet_05v0 ad=0.88p pd=4.88u as=0.88p ps=4.88u w=2u l=0.6u
X19 sw_lvl_shift_0.outn a_11907_1772# avdd avdd pfet_05v0 ad=0.52p pd=2.52u as=0.52p ps=2.52u w=2u l=0.5u
X20 gf180mcu_as_sc_mcu7t3v3__inv_4_1.Y gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y dvss dvss nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X21 dvdd enable gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y dvdd pfet_03v3 ad=0.7176p pd=3.8u as=0.3588p ps=1.9u w=1.38u l=0.28u
X22 sw_lvl_shift_0.out sw_lvl_shift_0.outn avdd avdd pfet_05v0 ad=0.52p pd=2.52u as=0.88p ps=4.88u w=2u l=0.5u
X23 gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y enable dvss dvss nfet_03v3 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.28u
X24 avss a_11907_1772# sw_lvl_shift_0.outn avss nfet_05v0 ad=0.44p pd=2.88u as=0.26p ps=1.52u w=1u l=0.6u
X25 sw_lvl_shift_0.out sw_lvl_shift_0.outn avss avss nfet_05v0 ad=0.26p pd=1.52u as=0.44p ps=2.88u w=1u l=0.6u
X26 dvss enable gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y dvss nfet_03v3 ad=0.52p pd=3.04u as=0.26p ps=1.52u w=1u l=0.28u
X27 out sw_lvl_shift_0.outn in avdd pfet_05v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=0.5u
X28 dvdd gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y gf180mcu_as_sc_mcu7t3v3__inv_4_1.Y dvdd pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X29 in sw_lvl_shift_0.outn out avdd pfet_05v0 ad=1.56p pd=6.52u as=1.56p ps=6.52u w=6u l=0.5u
X30 dvss gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y gf180mcu_as_sc_mcu7t3v3__inv_4_1.Y dvss nfet_03v3 ad=0.26p pd=1.52u as=0.26p ps=1.52u w=1u l=0.28u
X31 gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y enable dvdd dvdd pfet_03v3 ad=0.3588p pd=1.9u as=0.3588p ps=1.9u w=1.38u l=0.28u
X32 a_11907_2140# a_11907_1772# avdd avdd pfet_05v0 ad=0.22p pd=1.88u as=0.13p ps=1.02u w=0.5u l=0.5u
X33 gf180mcu_as_sc_mcu7t3v3__inv_4_1.Y gf180mcu_as_sc_mcu7t3v3__inv_4_0.Y dvdd dvdd pfet_03v3 ad=0.3588p pd=1.9u as=0.6072p ps=3.64u w=1.38u l=0.28u
.ends

