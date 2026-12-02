#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Acceptance runs of gf180mcu_IOPadDiff2Single at schematic level (task G2-output-pad).

Groups (each writes verification/sim/results/<group>.csv):
  corners   5 MOS corners x 3 resistor corners x -40/27/125 C x DVDD 3.0/3.3/5.0/5.5 V: dc + loop + closed loop (100 pF)
  loads     5 MOS corners x 3 temperatures x 10p/100p/300p/1n at 3.3 V: loop and closed loop
  drive     short-circuit currents and output swing (vd = +-3 V, 1 kOhm to vref) over corners and supplies
  stress    pad forced from -1 V to DVDD + 1 V: enabled, disabled, ring unpowered; device voltages at 5.5 V
  mc        mismatch Monte Carlo at tt, 27 C, 3.3 V and 3.0 V
  track     joint corners at 3.3 V (and 3.0 V) with iref following the unit resistor and with an ideal 5 uA
Usage: accept.py <group> [-j N]
"""
import os, sys, csv, json, math, itertools, argparse
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import d2s_sim as S
import dump_op

RES = os.path.join(S.MAC, 'verification', 'sim', 'results')
MOS = ['typical', 'ff', 'ss', 'fs', 'sf']
RESC = ['typical', 'ff', 'ss']
TEMPS = [-40, 27, 125]
VDDS = [3.0, 3.3, 5.0, 5.5]
VREF = 1.0


def write(group, rows):
    os.makedirs(RES, exist_ok=True)
    keys = []
    for r in rows:
        for k in r:
            if k not in keys and k != 'log':
                keys.append(k)
    with open(os.path.join(RES, group + '.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, keys, extrasaction='ignore')
        w.writeheader()
        for r in rows:
            w.writerow({k: (float(v) if isinstance(v, (np.floating,)) else v) for k, v in r.items() if k != 'log'})
    print('wrote', os.path.join(RES, group + '.csv'), len(rows))


def pmap(f, cases, j):
    with ProcessPoolExecutor(j) as ex:
        return list(ex.map(f, cases))


# ---------------------------------------------------------------- corners
def f_corner(c):
    mos, res, t, vdd, iref, cl = c
    r = dict(mos=mos, res=res, temp=t, vdd=vdd, iref=iref, cl=cl)
    d = S.dc(mos=mos, res=res, temp=t, vdd=vdd, vref=VREF, iref=iref)
    r.update({k: d.get(k) for k in ('gain', 'offset_vd0', 'inl', 'iq_p', 'iq_n', 'idd', 'imin_out', 'error')})
    l = S.loop(mos=mos, res=res, temp=t, vdd=vdd, vref=VREF, iref=iref, load_c=cl)
    r.update({k: l.get(k) for k in ('T0_db', 'fc', 'pm', 'gm_db')})
    a = S.acl(mos=mos, res=res, temp=t, vdd=vdd, vref=VREF, iref=iref, load_c=cl)
    r.update({k: a.get(k) for k in ('bw', 'peak_db')})
    return r


def g_corners(j):
    cases = [(m, rc, t, v, 'ideal', '100p') for m in MOS for rc in RESC for t in TEMPS for v in VDDS]
    write('corners', pmap(f_corner, cases, j))


def g_loads(j):
    cases = [(m, 'typical', t, 3.3, 'ideal', cl) for m in MOS for t in TEMPS for cl in ('10p', '100p', '300p', '1n')]
    write('loads', pmap(f_corner, cases, j))


def g_track(j):
    cases = [(m, rc, t, v, ir, '100p') for ir in ('track', 'ideal') for m in MOS for rc in RESC for t in TEMPS
             for v in (3.0, 3.3)]
    rows = pmap(f_corner, cases, j)
    # usable swing per case
    sw = pmap(f_swing1, [(r['mos'], r['res'], r['temp'], r['vdd'], r['iref']) for r in rows], j)
    for r, s in zip(rows, sw):
        r.update(s)
    write('track', rows)


def g_trackoa(j):
    """Tracking comparison with the slot's real reference (g2-slot's Oguey-Aebischer core + distribution leg on the
    same supply; its own supply current is not in the ring current), joint corners at 3.0 / 3.3 / 5.0 V."""
    cases = [(m, rc, t, v, 'oa', '100p') for m in MOS for rc in RESC for t in TEMPS for v in (3.0, 3.3, 5.0)]
    write('track_oa', pmap(f_corner, cases, j))


# ---------------------------------------------------------------- swing / drive
def swing_deck(mos, res, t, vdd, iref, extra):
    return S.head(mos, res, t) + S.bench(vdd, VREF, iref) + extra


def f_swing(c, both=True):
    """Linear output range: vd swept over +-6 V with vref at mid-supply and at 1.0 V; range of pad where the
    error against the straight line through the vd = 0 point with gain 0.5 stays within 10 mV."""
    mos, res, t, vdd, iref = c
    out = {}
    for tag, vr in ((('', VREF), ('_mid', vdd / 2)) if both else (('', VREF),)):
        deck = S.head(mos, res, t) + S.bench(vdd, vr, iref) + """
RL pad vref 1k
.control
dc VD -6 6 0.04
wrdata sw.txt v(pad)
.endc
.end
"""
        d, o = S.run(deck, 'sw')
        try:
            a = np.loadtxt(os.path.join(d, 'sw.txt'))
            vd, vp = a[:, 0], a[:, 1]
            i0 = np.argmin(np.abs(vd))
            err = vp - (vp[i0] + 0.5 * vd)
            ok = np.abs(err) <= 10e-3
            lo = i0
            while lo > 0 and ok[lo - 1]:
                lo -= 1
            hi = i0
            while hi < len(vd) - 1 and ok[hi + 1]:
                hi += 1
            out['vout_lin_min' + tag] = vp[lo]
            out['vout_lin_max' + tag] = vp[hi]
            out['vout_min' + tag] = vp.min()
            out['vout_max' + tag] = vp.max()
        except Exception as e:
            out['error' + tag] = str(e)
    return out


def f_swing1(c):
    return f_swing(c, both=False)


def f_drive(c):
    mos, res, t, vdd = c
    r = dict(mos=mos, res=res, temp=t, vdd=vdd)
    r.update(f_swing((mos, res, t, vdd, 'ideal')))
    # short circuit: pad forced; vd drives the output towards the other rail
    for tag, vpad, vd in (('isc_source', 0.0, 3.0), ('isc_sink', vdd, -3.0)):
        deck = S.head(mos, res, t) + S.bench(vdd, VREF, 'ideal', vd=vd) + f"""
VPAD pad 0 {vpad}
.control
op
print i(VPAD) > isc.txt
.endc
.end
"""
        d, o = S.run(deck, 'isc')
        try:
            r[tag] = abs(float(open(os.path.join(d, 'isc.txt')).read().split('=')[1]))
        except Exception as e:
            r[tag] = None
            r['error'] = o[-500:]
    return r


def g_drive(j):
    cases = [(m, 'typical', t, v) for m in ('typical', 'ss', 'ff') for t in TEMPS for v in VDDS]
    write('drive', pmap(f_drive, cases, j))


# ---------------------------------------------------------------- stress / first criteria
def f_padsweep(c):
    """Pad forced from -1 V to DVDD + 1 V; current into the pad and the class-AB gates."""
    mos, t, vdd, state = c
    en = state == 'on'
    if state == 'unpowered':
        # ring off: DVDD and DVSS at 0 V (supply switched off, low impedance), core and slot logic off as well
        deck = S.head(mos, 'typical', t) + S.bench(0.0, 0.0, 'ideal', en=False, vcore=0.0).replace(
            'VSLOT vslot 0 3.3', 'VSLOT vslot 0 0') + """
VPAD pad 0 0
.control
dc VPAD -1 6.5 0.05
wrdata ps.txt i(VPAD) v(x1.a) v(x1.b) v(x1.ana)
.endc
.end
"""
    else:
        deck = S.head(mos, 'typical', t) + S.bench(vdd, VREF, 'ideal', en=en) + f"""
VPAD pad 0 0
.control
dc VPAD -1 {vdd + 1} 0.05
wrdata ps.txt i(VPAD) v(x1.a) v(x1.b) v(x1.ana)
.endc
.end
"""
    d, o = S.run(deck, 'ps')
    a = np.loadtxt(os.path.join(d, 'ps.txt'))
    vp = a[:, 0]
    ip = -a[:, 1]          # current into the pad
    r = dict(mos=mos, temp=t, vdd=vdd, state=state)
    def at(v):
        return float(np.interp(v, vp, ip))
    hi = vdd if state != 'unpowered' else 5.5
    for v in (-1.0, -0.5, 0.0, 1.0, hi / 2, hi, hi + 0.5, hi + 1.0):
        if v <= vp.max() + 1e-9:
            r['ipad_at_%.2f' % v] = at(v)
    inside = (vp >= 0) & (vp <= (vdd if state != 'unpowered' else 0.0))
    r['ipad_max_inside'] = float(np.max(np.abs(ip[inside]))) if inside.any() else None
    r['ana_min'] = float(a[:, 7].min())
    r['ana_max'] = float(a[:, 7].max())
    return r


def f_float(c):
    """Ring unpowered and floating (1 MOhm to ground, DVSS = 0), pad driven through 1 kOhm: back-powering of the ring."""
    mos, t = c
    deck = S.head(mos, 'typical', t) + S.bench(0.0, 0.0, 'ideal', en=False, vcore=0.0).replace(
        'VSLOT vslot 0 3.3', 'VSLOT vslot 0 0').replace('VDVDD DVDD 0 0.0', 'RDVDD DVDD 0 1meg') + """
VSRC src 0 0
RS src pad 1k
.control
dc VSRC 0 6.5 0.1
wrdata fl.txt v(pad) v(DVDD) i(VSRC) v(x1.a) v(x1.b)
.endc
.end
"""
    d, o = S.run(deck, 'fl')
    a = np.loadtxt(os.path.join(d, 'fl.txt'))
    r = dict(mos=mos, temp=t)
    for vs in (1.0, 3.3, 5.5, 6.5):
        i = np.argmin(np.abs(a[:, 0] - vs))
        r['vsrc_%.1f_vpad' % vs] = a[i, 1]
        r['vsrc_%.1f_vdvdd' % vs] = a[i, 3]
        r['vsrc_%.1f_isrc_mA' % vs] = -a[i, 5] * 1e3
    return r


def g_float(j):
    write('float', pmap(f_float, [(m, t) for m in ('typical', 'ff', 'ss') for t in TEMPS], j))


def g_stress(j):
    cases = [(m, t, v, st) for m in ('typical', 'ff', 'ss') for t in TEMPS for v in (3.3, 5.5) for st in ('on', 'off')]
    cases += [(m, t, 0.0, 'unpowered') for m in ('typical', 'ff', 'ss') for t in TEMPS]
    write('stress', pmap(f_padsweep, cases, j))
    # device voltages at 5.5 V over the states that occur
    states = []
    for vd in (-3, -1, 0, 1, 3):
        states.append(('en vd=%g' % vd, dict(vdd=5.5, vd=vd)))
    rows = []
    worst = {}
    for mos in ('typical', 'ff', 'ss'):
        for t in (-40, 125):
            for name, kw in states:
                op = dump_op.op_table(mos=mos, temp=t, **kw)
                for dev, v in op.items():
                    vgs, vds = v.get('vgs', 0), v.get('vds', 0)
                    vgd = vgs - vds
                    w = worst.setdefault(dev, dict(dev=dev, vgs=0, vds=0, vgd=0))
                    for k, x in (('vgs', vgs), ('vds', vds), ('vgd', vgd)):
                        if abs(x) > abs(w[k]):
                            w[k] = x
                            w[k + '_case'] = '%s %s %s' % (mos, t, name)
    write('devvolt_5v5_enabled', sorted(worst.values(), key=lambda w: -max(abs(w['vgs']), abs(w['vds']), abs(w['vgd']))))
    # disabled and pad forced, 5.5 V: op at pad = 0 and pad = 5.5 V
    worst = {}
    for mos in ('typical',):
        for vpad in (0.0, 5.5, None):
            deck = S.head(mos, 'typical', 27) + S.bench(5.5, VREF, 'ideal', en=False) + (
                f"VPAD pad 0 {vpad}\n" if vpad is not None else "RL pad vref 1k\n") + """
.control
op
show m : vgs vds
.endc
.end
"""
            d, o = S.run(deck, 'opoff')
            cols = None
            vals = {}
            for line in o.splitlines():
                tt = line.split()
                if tt and tt[0] == 'device':
                    cols = tt[1:]
                elif cols and tt and tt[0] in ('vgs', 'vds') and len(tt) == len(cols) + 1:
                    for c, x in zip(cols, tt[1:]):
                        vals.setdefault(c, {})[tt[0]] = float(x)
            for dev, v in vals.items():
                vgs, vds = v.get('vgs', 0), v.get('vds', 0)
                w = worst.setdefault(dev, dict(dev=dev, vgs=0, vds=0, vgd=0))
                for k, x in (('vgs', vgs), ('vds', vds), ('vgd', vgs - vds)):
                    if abs(x) > abs(w[k]):
                        w[k] = x
                        w[k + '_case'] = 'disabled pad=%s' % vpad
    write('devvolt_5v5_disabled', sorted(worst.values(), key=lambda w: -max(abs(w['vgs']), abs(w['vds']), abs(w['vgd']))))


def f_off(c):
    mos, t, vdd = c
    deck = S.head(mos, 'typical', t) + S.bench(vdd, VREF, 'ideal', en=False) + f"""
VPAD pad 0 0
.control
let ip = 0*time
dc VPAD 0 {vdd} {vdd/2}
wrdata off.txt i(VPAD) i(VDVDD)
.endc
.end
"""
    d, o = S.run(deck, 'off')
    a = np.loadtxt(os.path.join(d, 'off.txt'))
    return dict(mos=mos, temp=t, vdd=vdd, ileak_pad_0=-a[0, 1], ileak_pad_mid=-a[1, 1], ileak_pad_vdd=-a[2, 1],
                iring_off_max=float(np.max(np.abs(a[:, 3]))))


def g_off(j):
    cases = [(m, t, v) for m in MOS for t in TEMPS for v in VDDS]
    write('off', pmap(f_off, cases, j))


# ---------------------------------------------------------------- supply rejection
def f_psrr(c):
    mos, t, vdd = c
    deck = S.head(mos, 'typical', t) + S.bench(vdd, VREF, 'ideal').replace('VDVDD DVDD 0 %s' % vdd, 'VDVDD DVDD 0 %s ac 1' % vdd) + """
RL pad vref 1k
CL pad 0 100p
.control
op
ac dec 20 10 1e7
wrdata ps.txt db(v(pad))
.endc
.end
"""
    d, o = S.run(deck, 'psrr')
    a = np.loadtxt(os.path.join(d, 'ps.txt'))
    f, g = a[:, 0], a[:, 1]
    # PSRR = closed-loop signal gain (0.5, -6.02 dB) over supply gain
    return dict(mos=mos, temp=t, vdd=vdd, psrr_1k=-6.0206 - float(np.interp(3, np.log10(f), g)),
                psrr_100k=-6.0206 - float(np.interp(5, np.log10(f), g)), psrr_1M=-6.0206 - float(np.interp(6, np.log10(f), g)))


def g_psrr(j):
    cases = [(m, t, v) for m in MOS for t in TEMPS for v in VDDS]
    write('psrr', pmap(f_psrr, cases, j))


# ---------------------------------------------------------------- vref window
def f_vref(c):
    mos, t, vdd, vr = c
    d = S.dc(mos=mos, temp=t, vdd=vdd, vref=vr)
    return dict(mos=mos, temp=t, vdd=vdd, vref=vr, **{k: d.get(k) for k in ('gain', 'inl', 'offset_vd0', 'iq_p', 'error')})


def g_vref(j):
    combos = [('typical', 27), ('ss', -40), ('ss', 125), ('ff', -40), ('ff', 125)]
    cases = [(m, t, v, round(vr, 2)) for (m, t) in combos for v in VDDS
             for vr in np.arange(0.2, v - 0.7 + 1e-9, 0.1 if v < 4 else 0.25)]
    write('vref', pmap(f_vref, cases, j))


# ---------------------------------------------------------------- Monte Carlo
def f_mc(c):
    seed, vdd = c
    d = S.dc(vdd=vdd, mc=True, seed=seed)
    return dict(seed=seed, vdd=vdd, **{k: d.get(k) for k in ('gain', 'offset_vd0', 'inl', 'iq_p', 'idd', 'error')})


def g_mc(j, n=60):
    cases = [(s, v) for v in (3.3, 3.0) for s in range(1, n + 1)]
    write('mc', pmap(f_mc, cases, j))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('group')
    ap.add_argument('-j', type=int, default=4)
    a = ap.parse_args()
    globals()['g_' + a.group](a.j)
