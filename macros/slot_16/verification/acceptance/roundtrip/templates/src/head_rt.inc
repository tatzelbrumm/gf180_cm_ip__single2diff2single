** INCLUDE head_model.inc
** BLOCK SOURCES
* ---- ring DVDD / DVSS, the pads' 3.3 V side VDD, slot vdd_5v0 = ring behind its switch
VDVDD dvdd 0 dc CACE{vdd} ac 0
VVDD vdd3 0 dc CACE{vddio=3.3}
Vslot vslot 0 dc CACE{vdd}
* ---- one iref leg per pad, same corner as the pads (iref_sel 0 ideal, 1 slot reference / placeholder)
* slot_bias = 1: the DUT makes vcm, vref and the iref legs itself (design model with the slot); the testbench
* sources are then disconnected (1 GOhm) and the checks read the node voltages
.param sb=CACE{slot_bias=0}
Xiri iref_in vslot 0 acc_iref sel=CACE{iref_sel=0} i0=CACE{i_ref=5e-6} on={CACE{iref_on=1}*(1 - sb)}
Xiro iref_out vslot 0 acc_iref sel=CACE{iref_sel=0} i0=CACE{i_ref=5e-6} on={CACE{iref_on=1}*(1 - sb)}
Ven en 0 dc CACE{ven=3.3}
Venb enb 0 dc CACE{venb=0}
* ---- slot bias (ideal here; the replica bias has its own deck): vcm of both pads, vref of the input pad
Vcm vcm0 0 dc CACE{v_cm=1.25}
Rvcm vcm0 vcm {sb > 0.5 ? 1e9 : 1e-3}
Vref vref0 0 dc CACE{v_ref=0.5}
Rvref vref0 vref {sb > 0.5 ? 1e9 : 1e-3}
* ---- the source at the input pad: vin0 (+ a step of vstep at 1 us), through rsrc
Vpin src 0 dc CACE{vin0=0.5} ac 0 pulse(CACE[CACE{vin0=0.5} - CACE{vstep=0}/2] CACE[CACE{vin0=0.5} + CACE{vstep=0}/2] 1u 1n 1n 4u 10u)
Rsrc src pad_in CACE{rsrc=50}
* ---- load at the output pad (dc: unloaded as IHP tier 1; ac / tran: 1 kOhm and 100 pF as the output pad deck)
RL pad_out vterm CACE{rload=1e9}
* the load returns to the actual vcm (Vterm adds an offset, 0 by default)
Vterm vterm vterm0 dc 0
Evterm vterm0 0 vcm 0 1
CL pad_out 0 CACE{cload=1e-12}
XDUT dvdd 0 vdd3 0 pad_in pad_out vcm vref iref_in iref_out en enb roundtrip_s2d_d2s
