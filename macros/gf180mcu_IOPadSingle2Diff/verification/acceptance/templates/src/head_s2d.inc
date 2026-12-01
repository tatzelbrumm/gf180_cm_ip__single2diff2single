** INCLUDE head_model.inc
** BLOCK SOURCES
* ---- ring DVDD / DVSS (3.0 ... 5.5 V), pad 3.3 V side VDD / VSS (always on), slot vdd_5v0 = ring behind its switch
VDVDD dvdd 0 dc CACE{vdd} ac 0
VDVSS dvss 0 dc 0 ac 0
VVDD vdd3 0 dc CACE{vddio=3.3}
Vslot vslot 0 dc CACE{vdd}
* ---- iref sourced into the pad from the slot leg
Xir iref vslot 0 acc_iref sel=CACE{iref_sel=0} i0=CACE{i_ref=5e-6} on=CACE{iref_on=1}
* ---- enable (3.3 V logic) and its complement
Ven en 0 dc CACE{ven=3.3} pulse(CACE{ven0=3.3} CACE{ven=3.3} 1u 5n 5n 1 2)
Venb enb 0 dc CACE{venb=0} pulse(CACE{venb0=0} CACE{venb=0} 1u 5n 5n 1 2)
* ---- gate voltages from the slot's replica bias; the input: pad source = vref + u, through rsrc
Vref vref 0 dc CACE{v_ref=1.2} ac 0
Vcm vcm 0 dc CACE{v_cm=1.2} ac 0
Vu u 0 dc CACE{u0=0} ac 0 pulse(CACE[CACE{u0=0} - CACE{vstep=0}/2] CACE[CACE{u0=0} + CACE{vstep=0}/2] 1u 1n 1n 4u 10u)
Ein vsrc vref u 0 1
Rsrc vsrc pad CACE{rsrc=50}
* ---- load per output (next stage, routing; cload in pF)
Cp outp 0 CACE[CACE{cload=0.5}*1e-12]
Cn outn 0 CACE[CACE{cload=0.5}*1e-12]
* ---- the block under test (pins of docs/launch/G2_input_pad_TASK.md)
XDUT dvdd dvss vdd3 0 pad outp outn vcm vref iref en enb gf180mcu_IOPadSingle2Diff
