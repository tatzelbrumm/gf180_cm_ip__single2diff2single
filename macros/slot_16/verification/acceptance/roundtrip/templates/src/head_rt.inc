** INCLUDE head_model.inc
** BLOCK SOURCES
* ---- ring DVDD / DVSS, the pads' 3.3 V side VDD, slot vdd_5v0 = ring behind its switch
VDVDD dvdd 0 dc CACE{vdd} ac 0
VVDD vdd3 0 dc CACE{vddio=3.3}
Vslot vslot 0 dc CACE{vdd}
* ---- one iref leg per pad, same corner as the pads (iref_sel 0 ideal, 1 slot reference / placeholder)
Xiri iref_in vslot 0 acc_iref sel=CACE{iref_sel=0} i0=CACE{i_ref=5e-6} on=CACE{iref_on=1}
Xiro iref_out vslot 0 acc_iref sel=CACE{iref_sel=0} i0=CACE{i_ref=5e-6} on=CACE{iref_on=1}
Ven en 0 dc CACE{ven=3.3}
Venb enb 0 dc CACE{venb=0}
* ---- slot bias (ideal here; the replica bias has its own deck): vcm of both pads, vref of the input pad
Vcm vcm 0 dc CACE{v_cm=1.25}
Vref vref 0 dc CACE{v_ref=0.5}
* ---- the source at the input pad: vin0 (+ a step of vstep at 1 us), through rsrc
Vpin src 0 dc CACE{vin0=0.5} ac 0 pulse(CACE[CACE{vin0=0.5} - CACE{vstep=0}/2] CACE[CACE{vin0=0.5} + CACE{vstep=0}/2] 1u 1n 1n 4u 10u)
Rsrc src pad_in CACE{rsrc=50}
* ---- load at the output pad (dc: unloaded as IHP tier 1; ac / tran: 1 kOhm and 100 pF as the output pad deck)
RL pad_out vterm CACE{rload=1e9}
Vterm vterm 0 dc CACE{v_cm=1.25}
CL pad_out 0 CACE{cload=1e-12}
XDUT dvdd 0 vdd3 0 pad_in pad_out vcm vref iref_in iref_out en enb roundtrip_s2d_d2s
