#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Enable / disable transients of the split output pad (cut G7) against the unsplit pad: the same devices, now in two
parts joined by the seven core-edge nets (en_hvd en_bd vfb dabp a dabn b). Asked for by the coordinator after the
split; the deck (g1-test-decks) runs the full enable_3v3 / enable_5v0 parameters on d2s_sys later.

Bench = the deck's tb_enable (head_d2s.inc): en_3v3 edge at 1 us (5 ns), vd = 0, vref = 1.0 V, 1 kOhm to vref || 100 pF,
iref 5 uA. Netlists: the split (netlist/source as sim_split.py arranges it, d2s_sys as the 11-pin cell, each core-edge
signal ONE net as in d2s_sys: with sim_split_cut's 1 mOhm links the enable glitch moved by up to 53 mV although
nothing physical changes; one net reproduces the unsplit glitch, RUNLOG 2026-12-03) and the unsplit (netlist/source/unsplit/), both with CMA / CMB as linear
capacitors (the deck's 'linc' workaround: ngspice cannot step the disabled-state transient with cap_nmos_06v0_b; values
from verification/sim/results/cmiller.json). Measured after the edge: pad - vref max / min, t_settle (last exit from
the 1 mV band around the final value), I(DVDD) at the end, the OP-gate node a before the edge and its minimum in the
2 us after it.

    python3 scripts/sim_enable_split.py [-j 8]   -> verification/sim/results/enable_split.md
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import d2s_sim as S  # noqa: E402
import sim_split  # noqa: E402

OUT = os.path.join(MAC, 'verification', 'sim', 'results', 'enable_split.md')
SRC0 = S.SRC
CM = json.load(open(os.path.join(MAC, 'verification', 'sim', 'results', 'cmiller.json')))['3.3']
MOS = ('typical', 'ff', 'ss')
TEMPS = (-40, 27, 125)
VDDS = (3.0, 5.5)


def linc(path):
    t = open(path).read()
    n = 0
    for inst, val in (('XCMA', CM['cma_q_pF']), ('XCMB', CM['cmb_q_pF'])):
        t, k = re.subn(rf'^{inst} (\S+) (\S+) cap_nmos_06v0_b[^\n]*$', lambda m: f'C{inst[1:]} {m.group(1)} {m.group(2)} {val:.3f}p', t, flags=re.M)
        n += k
    assert n == 2, path
    open(path, 'w').write(t)


def folders():
    sp = sim_split.folder(links=False)   # one net per core-edge signal, as in d2s_sys
    linc(os.path.join(sp, S.TOPFILE))
    us = tempfile.mkdtemp(prefix='unsplit_linc_')
    for f in os.listdir(SRC0):
        if os.path.isfile(os.path.join(SRC0, f)):
            shutil.copy(os.path.join(SRC0, f), us)
    os.makedirs(os.path.join(us, 'unsplit'))
    shutil.copy(os.path.join(SRC0, S.TOPFILE), os.path.join(us, S.TOPFILE))
    linc(os.path.join(us, S.TOPFILE))
    return {'split': sp, 'unsplit': us}


def deck(src, mos, temp, vdd, up):
    S.SRC = src   # head() reads S.SRC when it writes the includes
    h = S.head(mos, 'typical', temp)
    v0, v1 = (0, 3.3) if up else (3.3, 0)
    b = S.bench(vdd, 1.0, 'ideal')
    b = re.sub(r'^VEN en 0 .*$', f'VEN en 0 pulse({v0} {v1} 1u 5n 5n 1 2)', b, flags=re.M)
    b = re.sub(r'^VENB enb 0 .*$', f'VENB enb 0 pulse({v1} {v0} 1u 5n 5n 1 2)', b, flags=re.M)
    tstop = 20e-6 if up else 10e-6
    extra = "let aa = v(x1.a)\nmeas tran a_pre find aa at=0.99u\nmeas tran a_min min aa from=1u to=3u\n"   # the OP gates
    return h + b + f"""RL pad vref 1k
CL pad 0 100p
.options savecurrents method=gear reltol=1e-4
.control
tran 5n {tstop}
let e = v(pad) - v(vref)
meas tran e_end find e at={tstop * 0.999}
meas tran gmax max e from=1u to={tstop * 0.999}
meas tran gmin min e from=1u to={tstop * 0.999}
let ee = abs(e - e_end)
let t1 = 1
let eemax = 1
meas tran eemax max ee from=1u to={tstop * 0.999}
meas tran t1 when ee=1m cross=last from=1u to={tstop * 0.999}
if t1 > 0.5
  if eemax < 1m
    let t1 = 1u
  end
end
let tset = t1 - 1u
let iio = -i(VDVDD)
meas tran iio_end find iio at={tstop * 0.999}
{extra}print tset e_end gmax gmin iio_end
.endc
.end
"""


def run(args):
    """One transient; if it gives no result (the disabled-state initial op can fail gmin and source stepping, and the
    transient then stalls before the edge), once more with itl1 = itl2 = 500 (as the deck's tb_drive); marked 'retry'."""
    name, src, mos, temp, vdd, up = args
    for retry in (False, True):
        d = tempfile.mkdtemp(prefix='ens_', dir=S.RUNROOT if os.path.isdir(S.RUNROOT) else None)
        open(os.path.join(d, '.spiceinit'), 'w').write(S.SPICEINIT)
        dk = deck(src, mos, temp, vdd, up)
        if retry:
            dk = dk.replace('.options savecurrents method=gear reltol=1e-4', '.options savecurrents method=gear reltol=1e-4 itl1=500 itl2=500')
        open(os.path.join(d, 'deck.spice'), 'w').write(dk)
        try:
            r = subprocess.run(['ngspice', '-b', 'deck.spice'], cwd=d, capture_output=True, text=True, timeout=1500)
            out = r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            out = 'TIMEOUT'
        open(os.path.join(d, 'ngspice.log'), 'w').write(out)
        v = {k.lower(): float(x) for k, x in re.findall(r'^(\w+)\s*=\s*([-+\d.eE]+)', out, re.M)}
        v['dir'], v['retry'] = d, retry
        if 'tset' in v:
            break
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-j', type=int, default=8)
    a = ap.parse_args()
    fs = folders()
    S.fixture_loop = lambda: ''
    cases = [(n, fs[n], m, t, v, up) for up in (True, False) for v in VDDS for m in MOS for t in TEMPS for n in ('unsplit', 'split')]
    with ThreadPoolExecutor(a.j) as ex:
        res = list(ex.map(run, cases))
    f = lambda r, k, s=1.0, p=2: ('%.*f' % (p, r[k] * s)) if k in r else 'n/a'  # noqa: E731
    L = ['# Enable / disable transients: split (cut G7) against unsplit', '',
         'Made by `python3 scripts/sim_enable_split.py` (bench of the deck\'s tb_enable: en_3v3 edge at 1 us, vd = 0, '
         'vref 1.0 V, 1 kOhm || 100 pF, iref 5 uA; CMA / CMB linear, the deck\'s linc workaround). Limits of the deck: '
         't_on <= 5 us, pad - vref within +-400 mV after the enable edge.', '']
    for up in (True, False):
        L += ['## ' + ('Enable (en_3v3 0 -> 3.3 V)' if up else 'Disable (en_3v3 3.3 -> 0 V)'), '',
              '| DVDD (V) | mos | T (C) | netlist | t_settle (us) | max pad - vref (mV) | min pad - vref (mV) | final pad - vref (mV) | I(DVDD) end (uA) | a before (V) | min a 1-3 us (V) |',
              '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
        for c, r in zip(cases, res):
            if c[5] != up:
                continue
            L.append(f'| {c[4]} | {c[2]} | {c[3]} | {c[0]}{" (retry)" if r.get("retry") else ""} | {f(r, "tset", 1e6)} | {f(r, "gmax", 1e3, 1)} | {f(r, "gmin", 1e3, 1)} | '
                     f'{f(r, "e_end", 1e3)} | {f(r, "iio_end", 1e6, 1)} | {f(r, "a_pre", 1, 3)} | {f(r, "a_min", 1, 3)} |')
        L.append('')
    bad = [c for c, r in zip(cases, res) if 'tset' not in r]
    L.append('(retry) = the first run gave no result (disabled-state initial op failed, transient stalled before the edge); rerun with itl1 = itl2 = 500.')
    L.append(f'Runs without a result: {len(bad)}' + ('' if not bad else ': ' + '; '.join(f'{c[0]} {c[2]} {c[3]} C {c[4]} V {"up" if c[5] else "down"}' for c in bad)))
    open(OUT, 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))
    S.SRC = SRC0


if __name__ == '__main__':
    main()
