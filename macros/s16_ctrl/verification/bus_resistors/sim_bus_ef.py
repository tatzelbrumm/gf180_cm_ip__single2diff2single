#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Bus resistors RB0 / RB1 in signal modes E and F (s16_switch_matrix revision 2, TO CONFIRM 3).

In E (= A tapped to the bus) and F (= B tapped to the bus) the input pad's outputs outp / outn drive, besides the
output pad's inputs, one branch each to the analog bus:

    outp -- XSB1 (xgate, vdd = vdd_5v0 = DVDD) -- bus0 -- RB0 -- analog_bus0 pin -- harness bus switch
         (analog_switch_med, analog_ena) -- bus line: on-chip wiring, the other 17 slots' switches, pad, package,
         board, instrument = Cbus [, Rload]

and outn the same to bus 1. E and F load the input pad identically (F only swaps which output-pad input each
output drives through lx), so one bench covers both.

The input pad is the unsplit gf180mcu_IOPadSingle2Diff of the g2-input-pad session, with its own benches
(macros/gf180mcu_IOPadSingle2Diff/scripts/sim: tb.py, loop.py, ng.py): 0.5 pF per output (the load target for the
switches, route and output-pad inputs) plus the laid-out wiring capacitance (170 fF each, 52 fF between).
The bus branch is added on top: real xgate and analog_switch_med netlists of macros/glue, the PDK poly resistor.

Analyses, per resistor length L (ppolyf_u_1k_6p0, W 1 um: about 1 kOhm per um; L 0 = no resistor):
  loop   differential and common-mode loop gain of the input pad (loop.py's method): phase margin, gain margin, fc
  ac     closed-loop pad -> (outp - outn) and pad -> (bus0 - bus1 at the instrument): -3 dB bandwidth, peaking
  dc     outp - outn with a 1 MOhm instrument on each bus line against none (vpad = vref + 0.25 V)
  tran   pad step 0.1 V: overshoot and 1 % settling of outp - outn and of the bus lines (linear MOS load caps)

Usage: python3 sim_bus_ef.py <out_dir> [stage ...]   stages: typ corners dc tran (default: all)
"""
import itertools, os, sys, tempfile, json
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
PADSIM = os.path.join(ROOT, 'macros', 'gf180mcu_IOPadSingle2Diff', 'scripts', 'sim')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'results')
os.makedirs(OUT, exist_ok=True)
os.environ.setdefault('S2D_TMP', os.path.join(OUT, 'run'))
sys.path.insert(0, PADSIM)
from ng import run, TMP          # noqa: E402
from tb import INC, WIRING       # noqa: E402

XG = os.path.join(ROOT, 'macros', 'glue', 'xgate', 'netlist', 'schematic', 'xgate_magic.spice')
MED = os.path.join(ROOT, 'macros', 'glue', 'analog_switch_med', 'netlist', 'schematic', 'analog_switch_med_magic.spice')
LINCAP = os.path.join(ROOT, 'macros', 'gf180mcu_IOPadSingle2Diff', 'netlist', 'sim', 's2d_mpdda_lincap.spice')


def vbias(vdd):
    """vcm / vref as the pad's own loop sweeps use them (loopsweep.py)."""
    return (1.1, 0.8) if vdd < 3.2 else (1.2, 1.0)


def branch(L, cbus, rload=None, mode='E'):
    """The two bus branches of mode E / F. mode 'A': no branch (sb off, its off capacitance neglected)."""
    if mode == 'A':
        return ''
    def res(k, a, b):
        return f"Rrb{k} {a} {b} 1m" if L == 0 else f"XRB{k} {a} {b} 0 ppolyf_u_1k_6p0 r_width=1u r_length={L}u"
    s = f""".include {XG}
.include {MED}
Vsb_ena sb_ena 0 dc {{vddx}}
Vsb_enab sb_enab 0 0
Vh_d3 h_d3 0 3.3
Vh_en h_en 0 3.3
* sb switches of the slot (xgate ports: ena_b vdd in out vss ena), vdd = vdd_5v0 = the ring DVDD
Xsb1 sb_enab DVDD outp bus0 0 sb_ena xgate
Xsb2 sb_enab DVDD outn bus1 0 sb_ena xgate
{res(0, 'bus0', 'pin0')}
{res(1, 'bus1', 'pin1')}
* harness per-slot bus switches (analog_switch_med: dvdd dvss avdd in avss enable out), avdd = the 5 V ring
Xh0 h_d3 0 DVDD pin0 0 h_en line0 analog_switch_med
Xh1 h_d3 0 DVDD pin1 0 h_en line1 analog_switch_med
Cline0 line0 0 {cbus}
Cline1 line1 0 {cbus}
"""
    if rload:
        s += f"Rld0 line0 0 {rload}\nRld1 line1 0 {rload}\n"
    return s


def loop(vdd, corner, temp, L, cbus, mode='E', lm='dm', cl='0.5p'):
    """Loop gain of the input pad (copy of loop.py's bench, with the bus branches added)."""
    vcm, vref = vbias(vdd)
    d = tempfile.mkdtemp(dir=TMP)
    sn = '-0.5' if lm == 'dm' else '0.5'
    body = INC + f"""
Vdvdd DVDD 0 {vdd}
Iiref 0 iref 5u
Vvcm vcm 0 {vcm}
Vvref vref 0 {vref}
Ven en_3v3 0 3.3
Venb en_3v3_b 0 0
Vpad pad 0 {vref}
Xp DVDD 0 VDD 0 pad ana s2d_pad_in
Vvdd VDD 0 3.3
Xt DVDD 0 iref vbp vbn vbpc vbnc en_3v3 en_3v3_b s2d_bias_tree
Xa DVDD 0 ana vref vcm outp outn vfbp vfbn vbp vbn vbpc vbnc en_3v3 en_3v3_b s2d_mpdda_pd
Clp outp 0 {cl}
Cln outn 0 {cl}
{WIRING}Lp outp vfbp 1e12
Ln outn vfbn 1e12
Cp vfbp sp 1
Cn vfbn sn 1
Vsp sp 0 dc 0 ac 0.5
Vsn sn 0 dc 0 ac {sn}
{branch(L, cbus, mode=mode).replace('{vddx}', str(vdd))}
"""
    ctl = f"ac dec 40 1 1e9\nwrdata {d}/ac.txt v(outp) v(outn)\n"
    v, o = run(body, ctl, corner, temp, keep=d)
    a = np.loadtxt(f'{d}/ac.txt')
    f = a[:, 0]; op = a[:, 1] + 1j * a[:, 2]; on = a[:, 4] + 1j * a[:, 5]
    T = -(op - on) if lm == 'dm' else -(op + on)
    mag = 20 * np.log10(abs(T)); ph = np.unwrap(np.angle(T)) * 180 / np.pi
    i = np.where(mag < 0)[0]
    if len(i) == 0:
        return dict(dc=mag[0], fc_MHz=None, pm=None, gm=None)
    i = i[0]
    fc = np.interp(0, [mag[i], mag[i - 1]], [f[i], f[i - 1]])
    phc = np.interp(0, [mag[i], mag[i - 1]], [ph[i], ph[i - 1]])
    j = np.where(ph <= -180)[0]
    # several 0 dB crossings (a load doublet can lift the gain again): report the last one as well
    k = np.where((mag[:-1] >= 0) & (mag[1:] < 0))[0]
    fc_last = f[k[-1]] if len(k) else fc
    pm_last = 180 + ph[k[-1]] if len(k) else 180 + phc
    return dict(dc=float(mag[0]), fc_MHz=float(fc / 1e6), pm=float(180 + phc), gm=float(-mag[j[0]]) if len(j) else None,
                ncross=int(len(k)), fc_last_MHz=float(fc_last / 1e6), pm_last=float(pm_last))


def pad_bench(vdd, vpad_dc, L, cbus, rload=None, mode='E', ac=False, lincap=False, step=None, cl='0.5p'):
    vcm, vref = vbias(vdd)
    inc = INC
    if lincap:  # the two MOS load capacitors as linear ones (transient only; ngspice stalls on cap_nmos_06v0)
        inc = '\n'.join(f'.include {LINCAP}' if l.endswith('/s2d_mpdda.spice') else l for l in INC.split('\n'))
        assert LINCAP in inc
    if step:
        vp = f"pwl(0 {vpad_dc} 2u {vpad_dc} 2.002u {vpad_dc + step})"
    else:
        vp = f"dc {vpad_dc}" + (" ac 1" if ac else "")
    return inc + f"""
Vdvdd DVDD 0 {vdd}
Vvdd VDD 0 3.3
Iiref 0 iref 5u
Vvcm vcm 0 {vcm}
Vvref vref 0 {vref}
Ven en_3v3 0 3.3
Venb en_3v3_b 0 0
Vpad pad 0 {vp}
X1 DVDD 0 VDD 0 pad outp outn vcm vref iref en_3v3 en_3v3_b gf180mcu_IOPadSingle2Diff
Clp outp 0 {cl}
Cln outn 0 {cl}
{WIRING}{branch(L, cbus, rload, mode).replace('{vddx}', str(vdd))}
"""


def bw(f, h):
    m = abs(h); g0 = m[0]
    i = np.where(m < g0 / np.sqrt(2))[0]
    if len(i) == 0:
        return None, 20 * np.log10(m.max() / g0)
    i = i[0]
    return float(np.interp(g0 / np.sqrt(2), [m[i], m[i - 1]], [f[i], f[i - 1]])), float(20 * np.log10(m.max() / g0))


def closed(vdd, corner, temp, L, cbus, mode='E'):
    vcm, vref = vbias(vdd)
    d = tempfile.mkdtemp(dir=TMP)
    b = pad_bench(vdd, vref, L, cbus, mode=mode, ac=True)
    probes = "v(outp) v(outn)" + ("" if mode == 'A' else " v(line0) v(line1)")
    v, o = run(b, f"ac dec 40 100 1e9\nwrdata {d}/ac.txt {probes}\n", corner, temp, keep=d)
    a = np.loadtxt(f'{d}/ac.txt'); f = a[:, 0]
    ho = (a[:, 1] + 1j * a[:, 2]) - (a[:, 4] + 1j * a[:, 5])
    r = dict(gain_dB=float(20 * np.log10(abs(ho[0]))))
    r['bw_out_MHz'], r['peak_out_dB'] = bw(f, ho)
    if r['bw_out_MHz']: r['bw_out_MHz'] /= 1e6
    if mode != 'A':
        hb = (a[:, 7] + 1j * a[:, 8]) - (a[:, 10] + 1j * a[:, 11])
        r['gain_bus_dB'] = float(20 * np.log10(abs(hb[0])))
        r['bw_bus_kHz'], r['peak_bus_dB'] = bw(f, hb)
        if r['bw_bus_kHz']: r['bw_bus_kHz'] /= 1e3
    return r


def dcload(vdd, corner, temp, L, cbus='10p', rload='1meg'):
    vcm, vref = vbias(vdd)
    res = {}
    for tag, rl, mode in (('A', None, 'A'), ('E', None, 'E'), ('E_1M', rload, 'E')):
        d = tempfile.mkdtemp(dir=TMP)
        b = pad_bench(vdd, vref + 0.25, L, cbus, rl, mode)
        ctl = ("op\nlet vd=v(outp)-v(outn)\nlet vc=(v(outp)+v(outn))/2\necho RES vd = $&vd\necho RES vc = $&vc\n" +
               ("" if mode == 'A' else "let vl=v(line0)-v(line1)\necho RES vl = $&vl\n"))
        v, o = run(b, ctl, corner, temp, keep=d)
        res[tag] = v
    return dict(vd_A=res['A']['vd'], vd_E=res['E']['vd'], vd_E1M=res['E_1M']['vd'],
                vline_E=res['E'].get('vl'), vline_E1M=res['E_1M'].get('vl'),
                vc_A=res['A']['vc'], vc_E1M=res['E_1M']['vc'])


def tran(vdd, corner, temp, L, cbus, mode='E'):
    vcm, vref = vbias(vdd)
    d = tempfile.mkdtemp(dir=TMP)
    b = pad_bench(vdd, vref, L, cbus, mode=mode, lincap=True, step=0.1)
    probes = "v(outp) v(outn)" + ("" if mode == 'A' else " v(line0) v(line1)")
    tstop = 200e-6
    v, o = run(b, f"tran 20n {tstop}\nwrdata {d}/tr.txt {probes}\n", corner, temp, keep=d, timeout=900)
    a = np.loadtxt(f'{d}/tr.txt'); t = a[:, 0]
    def metr(y):
        y0 = np.mean(y[(t > 1.5e-6) & (t < 2e-6)]); y1 = y[-1]; dy = y1 - y0
        after = t > 2e-6
        ov = (max(y[after].max() - y1, 0) / abs(dy) * 100) if dy > 0 else (max(y1 - y[after].min(), 0) / abs(dy) * 100)
        bad = np.where(after & (abs(y - y1) > 0.01 * abs(dy)))[0]
        ts = (t[bad[-1]] - 2e-6) * 1e6 if len(bad) else 0.0
        return dict(step_mV=float(dy * 1e3), overshoot_pct=float(ov), settle1pct_us=float(ts))
    r = dict(out=metr(a[:, 1] - a[:, 3]))
    if mode != 'A':
        r['bus'] = metr(a[:, 5] - a[:, 7])
    return r


LS = [0, 2, 5, 10, 20, 50, 100, 200, 500]   # um: no resistor, ..., 5k (proposed), ..., 50k (revision 1), ... 500k
LC = [0, 5, 50, 200]                        # the subset for the corner, DC and transient stages
CB = ['10p', '50p', '200p', '1n']


def job(a):
    kind, args = a
    try:
        return a, dict(loop=loop, closed=closed, dcload=dcload, tran=tran)[kind](*args)
    except Exception as e:  # keep the sweep going; the error shows in the table
        return a, {'err': str(e)[:200]}


def pool(jobs):
    with Pool(4) as p:
        return p.map(job, jobs)


def stage_typ():
    jobs = []
    for vdd in (3.0, 3.3, 5.0):
        jobs += [('loop', (vdd, 'typical', 27, 0, '0', 'A', m)) for m in ('dm', 'cm')]
        jobs += [('closed', (vdd, 'typical', 27, 0, '0', 'A'))]
        for L, c in itertools.product(LS, CB):
            jobs += [('loop', (vdd, 'typical', 27, L, c, 'E', m)) for m in ('dm', 'cm')]
            jobs += [('closed', (vdd, 'typical', 27, L, c, 'E'))]
    return pool(jobs)


def stage_corners():
    jobs = []
    for vdd, corner, temp in itertools.product((3.0, 3.3, 5.5), ('typical', 'ss', 'ff', 'sf', 'fs'), (-40, 27, 125)):
        jobs += [('loop', (vdd, corner, temp, 0, '0', 'A', m)) for m in ('dm', 'cm')]
        for L, c in itertools.product(LC, CB):
            jobs += [('loop', (vdd, corner, temp, L, c, 'E', m)) for m in ('dm', 'cm')]
    return pool(jobs)


def stage_dc():
    jobs = [('dcload', (vdd, corner, temp, L)) for vdd, (corner, temp), L in
            itertools.product((3.0, 3.3, 5.5), (('typical', 27), ('ss', 125), ('ff', -40)), LC)]
    return pool(jobs)


def stage_tran():
    jobs = []
    for vdd, (corner, temp) in itertools.product((3.0, 5.5), (('typical', 27), ('ss', 125), ('ff', -40))):
        jobs += [('tran', (vdd, corner, temp, 0, '0', 'A'))]
        jobs += [('tran', (vdd, corner, temp, L, c, 'E')) for L, c in itertools.product(LC, ('10p', '50p'))]
    return pool(jobs)


if __name__ == '__main__':
    stages = sys.argv[2:] or ['typ', 'corners', 'dc', 'tran']
    for s in stages:
        R = dict(typ=stage_typ, corners=stage_corners, dc=stage_dc, tran=stage_tran)[s]()
        with open(os.path.join(OUT, f'{s}.json'), 'w') as fh:
            json.dump([[list(a[0:1]) + list(a[1]), r] for a, r in R], fh, indent=0, default=float)
        print(s, len(R), 'runs,', sum(1 for _, r in R if 'err' in r), 'errors')
