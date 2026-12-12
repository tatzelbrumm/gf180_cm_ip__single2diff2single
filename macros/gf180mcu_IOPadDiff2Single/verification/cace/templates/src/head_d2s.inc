** INCLUDE head_model.inc
** BLOCK SOURCES
* ---- ring DVDD / DVSS (3.0 ... 5.5 V), pad 3.3 V side VDD / VSS (always on), slot vdd_5v0 = ring behind its switch
VDVDD dvdd 0 dc CACE{vdd} ac 0
VDVSS dvss 0 dc 0 ac 0
VVDD vdd3 0 dc CACE{vddio=3.3}
Vslot vslot 0 dc CACE{vdd}
* ---- iref sourced into the pad from the slot leg
Xir iref vslot 0 acc_iref sel=CACE{iref_sel=0} i0=CACE{i_ref=5e-6} on=CACE{iref_on=1}
* ---- enable (3.3 V logic) and its complement; static unless ven0 / venb0 differ (edge at 1 us)
Ven en 0 dc CACE{ven=3.3} pulse(CACE{ven0=3.3} CACE{ven=3.3} 1u 5n 5n 1 2)
Venb enb 0 dc CACE{venb=0} pulse(CACE{venb0=0} CACE{venb=0} 1u 5n 5n 1 2)
* ---- output reference (gate) and the differential input around vicm: vinp - vinn = v(dp)
Vref vref 0 dc CACE{v_ref=1.65} ac 0
Vic vic 0 dc CACE{vicm=1.65} ac 0
Vd dp dps dc CACE{vd0=0} ac 0 pulse(CACE[CACE{vd0=0} - CACE{vdstep=0}/2] CACE[CACE{vd0=0} + CACE{vdstep=0}/2] 1u 1n 1n 4u 10u)
Vsin dps 0 dc 0 sin(0 CACE{vdamp=0} CACE{fin=10000})
Ep vinp vic dp 0 0.5
En vinn vic dp 0 -0.5
* ---- load: rload to vterm, cload; Itest for the output impedance; Rf / Vforce for the short-circuit test
RL pad vterm CACE{rload=1000}
Vterm vterm 0 CACE{vterm=1.65}
CL pad 0 CACE{cload=1e-10}
Itest 0 pad dc 0 ac 0
Rf pad force 1e12
Vforce force 0 dc CACE{vterm=1.65}
* ---- the block under test (pins of docs/launch/G2_output_pad_TASK.md)
XDUT dvdd dvss vdd3 0 pad vinp vinn vref iref en enb gf180mcu_IOPadDiff2Single
