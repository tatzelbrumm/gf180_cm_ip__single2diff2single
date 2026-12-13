"""Smoke check (typical models, op, 27 / 125 C) of the 13 Dec bias selection: s16_switch_matrix (decoder)
+ bias_dist_pd (with the three receivers) + oa_core_pd + bg_core_pd, consumers = NMOS diodes (6u/6u) behind 0 V ammeters.
Run: python3 run_sel_smoke.py (needs xschem, ngspice, PDK_ROOT)."""
import os, sys, re, subprocess, tempfile
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
sys.path.insert(0, R + '/scripts/g2slot')
from simlib import header
T = tempfile.mkdtemp(prefix='sel_smoke_')
X = R + '/macros/s16_ctrl/schematic/xschem'
subprocess.run(['xschem', '--rcfile', X + '/xschemrc', '-n', '-s', '-q', '-x', '--no_x', '--tcl', 'set top_is_subckt 1', '-o', T,
                X + '/s16_switch_matrix.sch'], cwd=X, env=dict(os.environ, PWD=X), capture_output=True)
net = open(T + '/s16_switch_matrix.spice').read()
assert 'IS MISSING' not in net
inc = ''.join(f'.include {R}/macros/{m}/netlist/source/{m}.spice\n' for m in ('bias_dist_pd', 'oa_core_pd', 'bg_core_pd'))
SELS = None
for l in open(R + '/macros/bias_dist_pd/netlist/source/bias_dist_pd.spice'):
    if l.startswith('.subckt bias_dist_pd'): PORTS = l.split()[2:]
SELS = PORTS[PORTS.index('bch_d2s_b') + 1:]
def bits(sig=0, bin_=0, bout=0, brb=0, iref=0, vcm=0, vref=0, mon=0, valid=1):
    d = [0] * 24
    for v, lo in ((sig, 0), (bin_, 3), (bout, 5), (brb, 7), (iref, 9), (vcm, 13), (vref, 15), (mon, 17)):
        for k in range(3 if lo == 0 else 2): d[lo + k] = (v >> k) & 1
    d[20] = valid
    return d
def deck(code, temp):
    d = bits(**code)
    din = ' '.join(f'din{k}' for k in range(23, -1, -1)); dout = ' '.join(f'dout{k}' for k in range(11, -1, -1))
    s = header(temp=temp).replace(' klu', '') + inc
    s += f'.include /foss/pdks/gf180mcuD/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice\n'
    s += net.split('\n', 1)[1]
    s += 'Vdd5 vdd5 0 5\nVdd3 vdd3 0 3.3\nVen enable 0 3.3\n' + ''.join(f'Vd{k} din{k} 0 {3.3 * d[k]}\n' for k in range(24))
    s += '''Ib0 0 ibias0 5u
Ib1 0 ibias1 5u
* external current on bus 3 (analog_bus3 pin), 5 uA sourced into the slot
Iext 0 analog_bus3 5u
Vas s2d_iref ns 0
XNS ns ns 0 0 nfet_06v0 W=6u L=6u nf=1
Vad d2s_iref nd 0
XND nd nd 0 0 nfet_06v0 W=6u L=6u nf=1
Var irb nr 0
XNR nr nr 0 0 nfet_06v0 W=6u L=6u nf=1
Vav ivcm nv 0
XNV nv nv 0 0 nfet_06v0 W=6u L=6u nf=1
Vcmr vcm_rb 0 1.65
Vrfr vref_rb 0 1.1
Vvb vbias 0 1.65
Vop outp 0 2.5
Von outn 0 2.5
Rb0 analog_bus0 0 1meg
Rb1 analog_bus1 0 1meg
Rb2 analog_bus2 0 1meg
XOA vdd5 0 vpg_oa vpc_oa en_oa en_oa_b oa_core_pd
XBG vdd5 0 vpg_bg vpc_bg en_bg en_bg_b bg_core_pd
'''
    s += f'XDUT vdd5 vdd3 0 enable {din} en_s2d en_d2s en_oa en_oa_b en_bg en_bg_b en_rb en_rb_b bch_s2d_b bch_d2s_b\n'
    s += f'+ {dout} outp vinp outn vinn analog_bus0 analog_bus1 vcm_rb vcm vbias analog_bus2 vref_rb vref analog_bus3\n'
    s += '+ ' + ' '.join(SELS) + ' bus3 en_rxe en_rxh0 en_rxh1 rx_ext_in s16_switch_matrix\n'
    s += ('XD vdd5 0 vpg_oa vpc_oa vpg_bg vpc_bg ibias0 en_rxh0 ibias1 en_rxh1 rx_ext_in en_rxe irb ivcm s2d_iref d2s_iref bus3 '
          'en_rb_b bch_s2d_b bch_d2s_b ' + ' '.join(SELS) + ' bias_dist_pd\n')
    s += '.control\nop\nprint i(vas) i(vad) i(var) i(vav) i(vdd5) v(en_oa) v(en_bg)\n.endc\n.end\n'
    return s
CASES = [  # (label, code, expected: s2d d2s irb ivcm)
    ('BIN 00 BOUT 00 BRB 00 (all OA)', dict(bin_=0, bout=0, brb=0)),
    ('BIN 01 BOUT 01 BRB 01 (all BG)', dict(bin_=1, bout=1, brb=1)),
    ('BIN 10 BOUT 10 BRB 10 (harness)', dict(bin_=2, bout=2, brb=2)),
    ('BIN 11 BOUT 11 BRB 11 (external)', dict(bin_=3, bout=3, brb=3)),
    ('BIN 00 BOUT 01 BRB 10 (mixed)', dict(bin_=0, bout=1, brb=2)),
    ('BIN 01 BOUT 10 BRB 01 (OA off)', dict(bin_=1, bout=2, brb=1)),
    ('BIN 11 BOUT 00 BRB 11 (no BG channel)', dict(bin_=3, bout=0, brb=3)),
    ('SIG 111 BIN 10 BOUT 10 BRB 10', dict(sig=7, bin_=2, bout=2, brb=2)),
    ('not valid', dict(valid=0)),
]
out = []
for t in (27, 125):
    for lab, c in CASES:
        fn = f'{T}/d_{t}_{len(out)}.cir'; open(fn, 'w').write(deck(c, t))
        r = subprocess.run(['ngspice', '-b', fn], capture_output=True, text=True, timeout=500)
        v = dict(re.findall(r'^([\w().\-]+) = ([-\d.e+]+)', r.stdout, re.M))
        g = lambda k: float(v.get(k, 'nan'))
        line = (f'{t:3d} C  {lab:34s} s2d {g("i(vas)")*1e6:7.3f}  d2s {g("i(vad)")*1e6:7.3f}  irb {g("i(var)")*1e6:7.3f}  '
                f'ivcm {g("i(vav)")*1e6:7.3f} uA | en_oa {g("v(en_oa)"):.1f} en_bg {g("v(en_bg)"):.1f} | I5 {-g("i(vdd5)")*1e6:6.1f} uA')
        print(line, flush=True); out.append(line)
        if line.count('nan'): print(r.stdout[-800:], r.stderr[-800:])
