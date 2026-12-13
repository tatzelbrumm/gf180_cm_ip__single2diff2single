"""Smoke check (typical models, 27 / 125 C, op): s16_switch_matrix with its three s16_bias_rx receivers.
Run: python3 run_sm_bias_smoke.py (needs xschem, ngspice, PDK_ROOT)."""
import sys, subprocess, re, os
sys.path.insert(0,os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../scripts/g2slot')))
from simlib import header
import tempfile
S=tempfile.mkdtemp(prefix='sm_smoke_')
X=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../schematic/xschem'))
subprocess.run(['xschem','--rcfile',X+'/xschemrc','-n','-s','-q','-x','--no_x','--tcl','set top_is_subckt 1','-o',S,X+'/s16_switch_matrix.sch'],
               cwd=X,env=dict(os.environ,PWD=X),capture_output=True)
net=open(S+'/s16_switch_matrix.spice').read()
assert 'IS MISSING' not in net
def bits(sig=0,bin_=0,bout=0,brb=0,iref=0,vcm=0,vref=0,mon=0):
    d=[0]*24
    def put(v,lo,n):
        for k in range(n): d[lo+k]=(v>>k)&1
    put(sig,0,3);put(bin_,3,2);put(bout,5,2);put(brb,7,2);put(iref,9,2);put(vcm,13,2);put(vref,15,2);put(mon,17,2)
    d[20]=1; d[21]=0
    return d
def deck(code,temp):
    d=bits(**code)
    din=' '.join(f'din{k}' for k in range(23,-1,-1)); dout=' '.join(f'dout{k}' for k in range(11,-1,-1))
    s=header(temp=temp).replace(' klu','')
    s+='.include /foss/pdks/gf180mcuD/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice\n'
    s+=net.split('\n',1)[1] if net.startswith('**') else net
    s+=f"""
Vdd5 vdd5 0 5
Vdd3 vdd3 0 3.3
Ven enable 0 3.3
"""+''.join(f"Vd{k} din{k} 0 {3.3*d[k]}\n" for k in range(24))+f"""
* harness currents, sourced into the slot
Ib0 0 ibias0 5u
Ib1 0 ibias1 5u
* stand-ins for the bias_dist_pd legs on i_oa / i_bg: 5 uA PMOS mirror (20u/4u nf 2) from vdd5
Iro vgo 0 5u
XPRO vgo vgo vdd5 vdd5 pfet_06v0 W=20u L=4u nf=2
XPOO i_oa vgo vdd5 vdd5 pfet_06v0 W=20u L=4u nf=2
Irb vgb 0 5u
XPRB vgb vgb vdd5 vdd5 pfet_06v0 W=20u L=4u nf=2
XPOB i_bg vgb vdd5 vdd5 pfet_06v0 W=20u L=4u nf=2
* consumers: NMOS input diodes behind 0 V ammeters
Vas s2d_iref ns 0
XNS ns ns 0 0 nfet_06v0 W=6u L=6u nf=1
Vad d2s_iref nd 0
XND nd nd 0 0 nfet_06v0 W=6u L=6u nf=1
Var irb nr 0
XNR nr nr 0 0 nfet_06v0 W=6u L=6u nf=1
Vcmr vcm_rb 0 1.65
Vrfr vref_rb 0 1.1
Vvb vbias 0 1.65
Vop outp 0 2.5
Von outn 0 2.5
Rb0 analog_bus0 0 1meg
Rb1 analog_bus1 0 1meg
Rb2 analog_bus2 0 1meg
Rb3 analog_bus3 0 1meg
XDUT vdd5 vdd3 0 enable {din} ibias0 ibias1 en_s2d en_d2s en_oa en_oa_b en_bg en_bg_b en_rb en_rb_b bch_s2d_b bch_d2s_b
+ {dout} outp vinp outn vinn analog_bus0 analog_bus1 vcm_rb vcm vbias analog_bus2 vref_rb vref i_oa s2d_iref i_bg d2s_iref irb analog_bus3 s16_switch_matrix
.control
op
print i(vas) i(vad) i(var) v(s2d_iref) v(d2s_iref) v(irb) v(i_oa) v(i_bg) v(xdut.i_hb0) v(xdut.i_hb1) v(xdut.i_ext) v(ibias0) v(ibias1) v(en_rb) v(en_oa) v(en_bg)
print i(vdd5) i(vdd3)
.endc
.end
"""
    return s
cases={'A: BIN=10 BOUT=00 BRB=10':dict(bin_=2,bout=0,brb=2),'B: BIN=00 BOUT=00 BRB=01':dict(bin_=0,bout=0,brb=1),
       'C: BIN=01 BOUT=10 BRB=00':dict(bin_=1,bout=2,brb=0)}
for t in (27,125):
    for nm,c in cases.items():
        fn=f"{S}/d_{t}_{nm[0]}.cir"; open(fn,'w').write(deck(c,t))
        r=subprocess.run(['ngspice','-b',fn],capture_output=True,text=True,timeout=300)
        vals=dict(re.findall(r'^([\w().\-]+) = ([-\d.e+]+)',r.stdout,re.M))
        def g(k): return float(vals.get(k,'nan'))
        print(f"{t:3d}C {nm:26s} Is2d {g('i(vas)')*1e6:8.4f} uA  Id2s {g('i(vad)')*1e6:8.4f} uA  Irb {g('i(var)')*1e6:8.4f} uA | "
              f"v_ioa {g('v(i_oa)'):.3f} v_ibg {g('v(i_bg)'):.3f} v_hb0 {g('v(xdut.i_hb0)'):.3f} v_hb1 {g('v(xdut.i_hb1)'):.3f} v_ext {g('v(xdut.i_ext)'):.3f} | en_oa {g('v(en_oa)'):.2f} en_bg {g('v(en_bg)'):.2f} | I5 {-g('i(vdd5)')*1e6:.2f} uA I3 {-g('i(vdd3)')*1e6:.2f} uA")
        if 'nan' in str(g('i(vas)')): print(r.stdout[-1500:], r.stderr[-1500:])
