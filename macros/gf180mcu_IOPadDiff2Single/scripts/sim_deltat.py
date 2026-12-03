#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Pad part and slot part at different temperatures (split option (c)): what a temperature difference between the
75 um pad and slot_16 does to gain, offset, I_Q, I(DVDD), loop phase margin and closed-loop bandwidth.

ngspice 47 has one circuit temperature: BSIM4 instances accept `dtemp` but ignore it (also with the cards switched to
BSIM4 4.8), `temp` is not an instance parameter (RUNLOG 2026-12-03). So the pad part's MOS get their temperature
offset dT as an equivalent threshold shift and mobility factor, fitted per device:
  - the whole split netlist d2s_sys is flattened (netlist/source, the pad cell, the glue std_inv_2), one line per device;
  - each MOS is simulated alone at its own operating point (Vds, Vbs from the isothermal op at the slot temperature T,
    Vgs swept -0.15 .. +0.40 V around its operating value, towards conduction; a device that is off or a closed
    switch there (|Vgs| < 0.5 V or |Vds| < 50 mV) at |Vgs| 1.2 V, |Vds| 1.0 V, Vbs 0): target = the PDK device at T + dT,
    model = a copy of the PDK wrapper (pfet_06v0_dss_dt, ...) at T with delvto += dvt, mulu0 *= mu and its drain / source
    ballast resistors at dtemp = dT; dvt and mu are fitted by least squares on ln|Id| (Gauss-Newton, two steps);
  - resistors (ppolyf), diodes and MOS capacitors take dtemp = dT directly (exact in their PDK models).
Validation first: dT applied to EVERY device (uniform), against the true circuit at .temp T + dT. Then dT on the pad
part only (pad - slot = -20, +10, +20, +40 K, slot at 27 C), at DVDD 3.0 / 5.5 V, typical models.

    python3 scripts/sim_deltat.py [-j 8]   -> verification/sim/results/deltat_split.md
"""
import argparse, math, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import d2s_sim as S  # noqa: E402
import check_split as CS  # noqa: E402

OUT = os.path.join(MAC, 'verification', 'sim', 'results', 'deltat_split.md')
SRC = S.SRC
PDKLIB = os.path.join(S.PDKNG, 'sm141064.ngspice')
PADCELL = os.path.join(MAC, '..', 'gf180_cm_io', 'netlist', 'schematic', 'gf180_cm_io__asig_out.spice')
# the PDK wrapper of each MOS model and the .lib section it is defined in for the typical corner
MOSSEC = {'nfet_06v0_dss': 'nfet_06v0_t', 'pfet_06v0_dss': 'pfet_06v0_t', 'nfet_06v0': 'fets_mm', 'pfet_06v0': 'fets_mm',
          'nfet_03v3': 'fets_mm', 'pfet_03v3': 'fets_mm'}
DTEMP = re.compile(r'^(ppolyf_|diode_|cap_)')
T0 = 27
DTS = (-20, 10, 20, 40)
VDDS = (3.0, 5.5)
SW = np.round(np.arange(-0.15, 0.40001, 0.025), 4)
PINS = 'DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b'.split()


# ---------------------------------------------------------------- the flat netlist
def cells():
    files = [os.path.join(SRC, f) for f in ('units.spice', 'bias_tree_pd.spice', 'gf180mcu_IOPadDiff2Single.spice',
                                             'd2s_slot.spice', 'd2s_sys.spice')] + [PADCELL, S.STDINV]
    return CS.read(files)


def flatten(cs, top='d2s_sys'):
    """[(path, letter, model, [nets], {param: value})], every parameter evaluated where it is numeric"""
    out = []

    def walk(cell, pfx, netmap, env):
        ports, dflt, insts = cs[cell]
        e = {}
        for k, v in dflt.items():
            try:
                e[k] = CS.num(v, env)
            except Exception:  # noqa: BLE001
                pass
        e.update(env)
        g = lambda n: netmap.get(n, (pfx + n) if pfx else n)  # noqa: E731
        for name, nets, model, kv in insts:
            path = pfx + name
            if model in cs:
                senv = {}
                for k, v in kv.items():
                    try:
                        senv[k] = CS.num(v, e)
                    except Exception:  # noqa: BLE001
                        pass
                walk(model, path + '.', {sp: g(n) for sp, n in zip(cs[model][0], nets)}, senv)
            else:
                pv = {}
                for k, v in kv.items():
                    try:
                        pv[k] = CS.num(v, e)
                    except Exception:  # noqa: BLE001
                        pv[k] = v
                out.append((path, name[0].upper(), model, [g(n) for n in nets], pv))

    walk(top, '', {p: p for p in cs[top][0]}, {})
    return out


def nn(n):
    """flat net name (ngspice-safe); the 11 pins keep theirs"""
    return n if n in PINS else 'n_' + re.sub(r'[^A-Za-z0-9_]', '_', n)


def iname(path, letter):
    return letter + '_' + re.sub(r'[^A-Za-z0-9_]', '_', path).lower()


def wrappers():
    """the PDK MOS wrappers, renamed <model>_dt, with dvt / mu on m0 and dtemp passed to the ballast resistors"""
    t = open(PDKLIB).read()
    out = []
    for model, sec in MOSSEC.items():
        m = re.search(r'^\.lib %s\n(.*?)^\.endl' % re.escape(sec), t, re.M | re.S)
        sm = re.search(r'^\.subckt %s (.*?)\n(.*?)^\.ends' % re.escape(model), m.group(1), re.M | re.S)
        head, body = sm.group(1), sm.group(2)
        body = re.sub(r"delvto='([^']*)'", r"delvto='\1+dvt'", body)
        body = re.sub(r"mulu0='([^']*)'", r"mulu0='(\1)*mu'", body)
        assert '+dvt' in body and ')*mu' in body, model
        body = re.sub(r'^(xr[12] .*)$', r'\1 dtemp=dtemp', body, flags=re.M)
        out.append(f'.subckt {model}_dt {head} dvt=0 mu=1\n{body}.ends {model}_dt\n')
    return '\n'.join(out)


def fmt(v):
    return ('%.6g' % v) if isinstance(v, float) else str(v)


def flat_text(devs, region, dt, fit, loopfix=False):
    """region: 'pad' | 'all' | None; fit: {path: (dvt, mu)} for the MOS in the region"""
    name = 'd2s_loopfix' if loopfix else 'gf180mcu_IOPadDiff2Single'
    pins = PINS[:5] + (['vfb'] if loopfix else []) + PINS[5:]
    lines = [f'.subckt {name} ' + ' '.join(pins)]
    for path, letter, model, nets, pv in devs:
        if loopfix:   # the loop break: the slot's vfb is the pin, the pad's vfb is ana
            nets = [('vfb' if not path.startswith('Xpad.') else 'ana') if n == 'vfb' else n for n in nets]
        hot = region == 'all' or (region == 'pad' and path.startswith('Xpad.'))
        p = dict(pv)
        mdl = model
        if hot and dt:
            if model in MOSSEC:
                mdl = model + '_dt'
                dvt, mu = fit[path]
                p.update(dvt=dvt, mu=mu, dtemp=float(dt))
            elif DTEMP.match(model):
                p['dtemp'] = float(dt)
        nl = [n if n in ('vfb', 'ana') and loopfix else nn(n) for n in nets]
        lines.append(f'{iname(path, letter)} ' + ' '.join(nl) + f' {mdl} ' + ' '.join(f'{k}={fmt(v)}' for k, v in p.items()))
    lines.append(f'.ends {name}')
    return '\n'.join(lines) + '\n'


def folder(devs, region, dt, fit):
    d = tempfile.mkdtemp(prefix='dT_')
    for f in os.listdir(SRC):
        if os.path.isfile(os.path.join(SRC, f)):
            shutil.copy(os.path.join(SRC, f), d)
    os.makedirs(os.path.join(d, 'unsplit'))
    txt = wrappers() + '\n' + flat_text(devs, region, dt, fit) + '\n' + flat_text(devs, region, dt, fit, loopfix=True)
    open(os.path.join(d, S.TOPFILE), 'w').write(txt)
    return d


# ---------------------------------------------------------------- ngspice
def ng(deck, tag='dT'):
    d = tempfile.mkdtemp(prefix=tag + '_', dir=S.RUNROOT if os.path.isdir(S.RUNROOT) else None)
    open(os.path.join(d, '.spiceinit'), 'w').write(S.SPICEINIT)
    open(os.path.join(d, 'deck.spice'), 'w').write(deck)
    r = subprocess.run(['ngspice', '-b', 'deck.spice'], cwd=d, capture_output=True, text=True, timeout=1800)
    open(os.path.join(d, 'ngspice.log'), 'w').write(r.stdout + r.stderr)
    return d, r.stdout + r.stderr


def mos_devs(devs):
    return [x for x in devs if x[2] in MOSSEC]


def opbias(devs, vdd):
    """node voltages at every MOS terminal, isothermal at T0, enabled, vd = 0, 1 kOhm to vref"""
    S.SRC = folder(devs, None, 0, {})
    nodes = sorted({nn(n) for x in mos_devs(devs) for n in x[3]})
    deck = S.head('typical', 'typical', T0) + S.bench(vdd, 1.0, 'ideal') + 'RL pad vref 1k\n.control\nop\n'
    deck += ''.join(f'print v(x1.{n})\n' if n not in PINS else '' for n in nodes)
    deck += '.endc\n.end\n'
    d, out = ng(deck, 'dTop')
    S.SRC = SRC
    v = {k.lower(): float(x) for k, x in re.findall(r'^v\(x1\.(\S+)\)\s*=\s*([-+\d.eE]+)', out, re.M)}
    pinv = {'DVDD': vdd, 'DVSS': 0.0, 'VDD': 3.3, 'VSS': 0.0, 'vref': 1.0, 'vinp': 1.0, 'vinn': 1.0, 'en_3v3': 3.3,
            'en_3v3_b': 0.0}
    for p, x in pinv.items():
        v[p.lower()] = x
    missing = [n for n in nodes if n.lower() not in v and n not in ('pad', 'iref')]
    assert not missing, (missing[:5], out[-1500:])
    v['pad'] = 1.0
    v['iref'] = v.get('iref', 0.6)
    return v


def calib_deck(md, bias, temp, variant, vals, over):
    """all MOS alone, each at its own (Vds, Vbs), Vgs = Vgs_op +- sweep (towards conduction); variant: 'pdk' or 'dt'"""
    s = [f'* calibration {variant}', S.models('typical'), wrappers() if variant == 'dt' else '', f'.temp {temp}',
         '.option gmin=1e-15 abstol=1e-15 reltol=1e-6', 'VSW sw 0 0']
    for k, (path, letter, model, nets, pv) in enumerate(md):
        d, g, src, b = [bias[nn(n).lower()] for n in nets[:4]]
        pmos = model.startswith('p')
        vgs, vds, vbs = g - src, d - src, b - src
        sgn = -1 if pmos else 1
        if path in over:   # off or switch at the operating point: calibrate at a standard conducting bias
            vgs, vds, vbs = sgn * 1.2, sgn * 1.0, 0.0
        p = dict(pv)
        mdl = model
        if variant == 'dt':
            mdl = model + '_dt'
            dvt, mu, dtv = vals[path]
            p.update(dvt=dvt, mu=mu, dtemp=dtv)
        s += [f'VD{k} d{k} 0 {vds:.6g}', f'EG{k} g{k} 0 vol=\'{vgs:.6g} + {sgn}*v(sw)\'', f'VB{k} b{k} 0 {vbs:.6g}',
              f'X{k} d{k} g{k} 0 b{k} {mdl} ' + ' '.join(f'{kk}={fmt(vv)}' for kk, vv in p.items())]
    s += ['.control', 'dc VSW %g %g %g' % (SW[0], SW[-1], SW[1] - SW[0])]
    s += [f'wrdata cal{k}.txt i(VD{k})' for k in range(len(md))]
    s += ['.endc', '.end']
    return '\n'.join(s) + '\n'


def calib_run(md, bias, temp, variant, vals, over):
    d, out = ng(calib_deck(md, bias, temp, variant, vals, over), 'dTcal')
    res = []
    for k in range(len(md)):
        a = np.loadtxt(os.path.join(d, f'cal{k}.txt'))
        res.append(np.abs(a[:, 1]))
    return res


def fit(devs, vdd, dt, j):
    """{path: (dvt, mu)} for every MOS at DVDD vdd and temperature offset dt, plus the rms fit error in ln Id per device"""
    md = mos_devs(devs)
    bias = opbias(devs, vdd)
    vals = {x[0]: (0.0, 1.0, float(dt)) for x in md}
    over = set()
    for path, letter, model, nets, pv in md:
        d, g, src, b = [bias[nn(n).lower()] for n in nets[:4]]
        sgn = -1 if model.startswith('p') else 1
        if sgn * (g - src) < 0.5 or abs(d - src) < 0.05:
            over.add(path)
    with ThreadPoolExecutor(j) as ex:
        ft = ex.submit(calib_run, md, bias, T0 + dt, 'pdk', None, over)
        base = [ex.submit(calib_run, md, bias, T0, 'dt', vals, over)]
    tgt = ft.result()
    cur = base[0].result()
    for it in range(2):
        pv = {p: (v[0] + 0.005, v[1], v[2]) for p, v in vals.items()}
        pm = {p: (v[0], v[1] * 1.05, v[2]) for p, v in vals.items()}
        with ThreadPoolExecutor(j) as ex:
            f1, f2 = ex.submit(calib_run, md, bias, T0, 'dt', pv, over), ex.submit(calib_run, md, bias, T0, 'dt', pm, over)
        r1, r2 = f1.result(), f2.result()
        new = {}
        for k, x in enumerate(md):
            ok = (tgt[k] > 1e-13) & (cur[k] > 1e-13) & (r1[k] > 1e-13) & (r2[k] > 1e-13)
            if ok.sum() < 3:
                new[x[0]] = vals[x[0]]
                continue
            y = np.log(tgt[k][ok]) - np.log(cur[k][ok])
            J = np.column_stack([(np.log(r1[k][ok]) - np.log(cur[k][ok])) / 0.005,
                                 (np.log(r2[k][ok]) - np.log(cur[k][ok])) / math.log(1.05)])
            # columns scaled to unit norm, a little ridge (devices that stay off barely see mu), steps limited
            sc = np.linalg.norm(J, axis=0) + 1e-30
            Js = J / sc
            dx = np.linalg.solve(Js.T @ Js + 1e-6 * np.eye(2), Js.T @ y) / sc
            dx = np.clip(dx, [-0.2, -0.5], [0.2, 0.5])
            dvt, mu, dtv = vals[x[0]]
            new[x[0]] = (dvt + dx[0], mu * math.exp(dx[1]), dtv)
        vals = new
        cur = calib_run(md, bias, T0, 'dt', vals, over)
    err = {}
    for k, x in enumerate(md):
        ok = (tgt[k] > 1e-13) & (cur[k] > 1e-13)
        err[x[0]] = float(np.sqrt(np.mean((np.log(tgt[k][ok]) - np.log(cur[k][ok])) ** 2))) if ok.any() else float('nan')
    return {p: (v[0], v[1]) for p, v in vals.items()}, err, over


# ---------------------------------------------------------------- metrics on a folder
def metrics(src, vdd, temp, opfing):
    S.SRC = src
    S.fixture_loop = lambda: ''
    r = {}
    deck = S.head('typical', 'typical', temp) + S.bench(vdd, 1.0, 'ideal') + """RL pad vref 1k
.control
dc VD -1 1 0.02
let vo = v(pad)-v(vref)
wrdata g.txt vo
op
let iq = %s
let idd = -i(VDVDD)
print iq idd
.endc
.end
""" % ' + '.join(f'@m.x1.{f}.m0[id]' for f in opfing)
    d, out = ng(deck, 'dTm')
    try:
        a = np.loadtxt(os.path.join(d, 'g.txt'))
        r['gain'], r['offset'] = np.polyfit(a[:, 0], a[:, 1], 1)
        r.update({k: float(v) for k, v in re.findall(r'^(iq|idd)\s*=\s*([-+\d.eE]+)', out, re.M)})
    except Exception as e:  # noqa: BLE001
        r['error'] = str(e) + out[-800:]
    r.update(S.loop(temp=temp, vdd=vdd))
    r.update(S.acl(temp=temp, vdd=vdd))
    S.SRC = SRC
    return r


def row(label, r):
    g = lambda k, s=1.0, p=2: ('%.*f' % (p, r[k] * s)) if k in r else 'n/a'  # noqa: E731
    return (f"| {label} | {g('gain', 1, 5)} | {g('offset', 1e3, 3)} | {g('iq', 1e6, 1)} | {g('idd', 1e6, 1)} | "
            f"{g('T0_db', 1, 1)} | {g('fc', 1e-6, 3)} | {g('pm', 1, 2)} | {g('bw', 1e-6, 2)} |")


HDR = ['| case | gain | offset (mV) | I_Q out (uA) | I(DVDD) (uA) | T0 (dB) | fc (MHz) | PM (deg) | BW (MHz) |',
       '| --- | --- | --- | --- | --- | --- | --- | --- | --- |']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-j', type=int, default=8)
    a = ap.parse_args()
    devs = flatten(cells())
    opf = [iname(p, l) for p, l, m, n, v in devs if re.match(r'^Xpad\.Xpad\.XMP\d+$', p)]
    assert len(opf) == 10, opf
    L = ['# Pad part and slot at different temperatures (split option (c), typical models)', '', __doc__.split('\n\n')[0], '',
         f'Flat netlist: {len(devs)} devices, {len(mos_devs(devs))} MOS ({sum(1 for x in mos_devs(devs) if x[0].startswith("Xpad."))} in the pad part). '
         'I_Q = sum of the 10 OP fingers. Method and its validation: see the docstring of `scripts/sim_deltat.py`.', '']
    fits = {}
    for v in VDDS:
        for dt in DTS:
            fits[(v, dt)] = fit(devs, v, dt, a.j)[:2]
            e = fits[(v, dt)][1]
            pad = [x for p, x in e.items() if p.startswith('Xpad.')]
            print(f'fit {v} V dT {dt}: rms ln Id error max {max(e.values()):.4f} (pad part {max(pad):.4f})', flush=True)
    L += ['## Fit quality (rms error of ln Id over the Vgs sweep, i.e. relative current error)', '',
          '| DVDD (V) | dT (K) | all MOS: max | all MOS: median | pad part MOS: max | dvt / mu of the OP fingers |', '| --- | --- | --- | --- | --- | --- |']
    for (v, dt), (fv, e) in fits.items():
        pad = [x for p, x in e.items() if p.startswith('Xpad.')]
        op = fv['Xpad.Xpad.XMP0']
        L.append(f'| {v} | {dt:+d} | {max(e.values()):.4f} | {float(np.median(list(e.values()))):.4f} | {max(pad):.4f} | '
                 f'{op[0] * 1e3:+.2f} mV / {op[1]:.4f} |')
    jobs = []
    for v in VDDS:
        jobs.append(('isothermal %g C (flat netlist)' % T0, v, folder(devs, None, 0, {}), T0))
        for dt in DTS:
            fv = fits[(v, dt)][0]
            jobs.append((f'uniform {dt:+d} K, TRUE (.temp {T0 + dt})', v, folder(devs, None, 0, {}), T0 + dt))
            jobs.append((f'uniform {dt:+d} K, equivalent (method)', v, folder(devs, 'all', dt, fv), T0))
            jobs.append((f'pad part {dt:+d} K vs slot (slot {T0} C)', v, folder(devs, 'pad', dt, fv), T0))
    # separate processes: d2s_sim reads its netlist folder from a module global (S.SRC); threads would mix the folders
    with ProcessPoolExecutor(a.j) as ex:
        res = list(ex.map(metrics, [jb[2] for jb in jobs], [jb[1] for jb in jobs], [jb[3] for jb in jobs], [opf] * len(jobs)))
    for v in VDDS:
        L += ['', f'## DVDD {v} V: validation (uniform dT, true vs equivalent) and pad part vs slot', ''] + HDR
        for jb, r in zip(jobs, res):
            if jb[1] == v:
                L.append(row(jb[0], r))
    open(OUT, 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
