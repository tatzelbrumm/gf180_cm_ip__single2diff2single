** BLOCK MODEL
* ---- gf180mcuD models: MOS corner, resistor / MOS-cap / diode corners, mismatch switch (sm141064.ngspice)
.include CACE{PDK_ROOT}/CACE{PDK}/libs.tech/ngspice/design.ngspice
.lib CACE{PDK_ROOT}/CACE{PDK}/libs.tech/ngspice/sm141064.ngspice CACE{corner_mos=typical}
.lib CACE{PDK_ROOT}/CACE{PDK}/libs.tech/ngspice/sm141064.ngspice res_CACE{corner_r=typical}
.lib CACE{PDK_ROOT}/CACE{PDK}/libs.tech/ngspice/sm141064.ngspice moscap_CACE{corner_cap=typical}
.lib CACE{PDK_ROOT}/CACE{PDK}/libs.tech/ngspice/sm141064.ngspice diode_CACE{corner_dio=typical}
.param sw_stat_mismatch=CACE{mismatch=0}
* ---- reference current: iref_sel 0 = ideal i_ref, 1 = unit-resistor placeholder of the slot reference
.include CACE{root}/../../../../../scripts/acceptance/iref_source.spice
