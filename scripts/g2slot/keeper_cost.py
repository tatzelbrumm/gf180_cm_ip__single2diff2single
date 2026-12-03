"""Cost of a weak always-on keeper on level_shift_5v (one s16_ls5 bit: std_inv_2 x2 on vdd_3v3, level_shift_5v wired
inverted, hv_inv_1): N pfet_06v0 0.5/50 um in series from vdd_5v0 to the latch node S1_N (= 'bit off').
Usage: keeper_cost.py N. Per corner and vdd_5v0: static I(vdd_5v0) with the bit on (the keeper's price), the latch
state 180 us after vdd_3v3 drops while the bit is on, and after a vdd_5v0 power-up with vdd_3v3 off (ob high = off)."""
import subprocess, re, itertools, sys, os
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")); PDKR = os.environ["PDK_ROOT"] + "/gf180mcuD"
P = PDKR + "/libs.tech/ngspice"; G = ROOT + "/macros/slot_16/netlist/standins/glue_cells.spice"; AS = PDKR + "/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice"
def deck(corner,temp,v5,scen):
    # scen: 'on' bit on steady (static current); 'loss' bit on then vdd3 off at 20u; 'pup' vdd5 ramps with vdd3 off
    v3 = {'on':"PWL(0 0 2u 3.3)", 'loss':"PWL(0 0 2u 3.3 20u 3.3 21u 0)", 'pup':"0"}[scen]
    v5s = "PWL(0 0 10u %g)"%v5 if scen=='pup' else "PWL(0 0 2u %g)"%v5
    nodes = ["xl.s1_n"] + [f"k{i}" for i in range(1, N)] + ["v5"]
    keeper = "\n".join(f"XK{i} {nodes[i]} 0 {nodes[i+1]} v5 pfet_06v0 W=0.5u L=50u" for i in range(N))
    return f"""* keeper
.include {P}/design.ngspice
.lib {P}/sm141064.ngspice {corner}
.include {AS}
.include {G}
.temp {temp}
V3 v3 0 {v3}
V5 v5 0 {v5s}
Vin in 0 PWL(0 0 2u 0 4u 3.3)
XB v3 0 in inb std_inv_2
XI v3 0 inb in_d std_inv_2
XL in_d inb ob v5 0 level_shift_5v
XO v5 ob o 0 hv_inv_1
{keeper}
.option rshunt=1e12
.control
tran 0.1u 200u 0 0.5u
meas tran i_on avg i(v5) from=15u to=19u
meas tran ob_end find v(ob) at=199u
meas tran t_off when v(ob)=%g rise=last
echo MEAS i_on $&i_on ob_end $&ob_end t_off $&t_off
.endc
.end
"""%(v5/2)
for corner,temp in [("typical",27),("ff",-40),("ff",125),("ss",-40),("ss",125),("sf",125),("fs",125)]:
  for v5 in (3.0,5.5):
    out={}
    for scen in ("on","loss","pup"):
      r=subprocess.run(["ngspice","-b","/dev/stdin"],input=deck(corner,temp,v5,scen),capture_output=True,text=True,timeout=600).stdout
      m=re.search(r"MEAS i_on (\S+) ob_end (\S+) t_off (\S+)",r); out[scen]=m.groups() if m else ("ERR",)*3
    print(f"{corner:7s} {temp:4d}C vdd5 {v5}: on-bit I(vdd5) {-float(out['on'][0])*1e9:8.1f} nA | 3.3 V loss: ob end {float(out['loss'][1]):.2f} V, off at {out['loss'][2]} | power-up: ob end {float(out['pup'][1]):.2f} V",flush=True)
