#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""The deck's ac_params bench (verification/acceptance/templates/src: head_model.inc + head_d2s.inc + tb_ac.tb, the CACE
conditions substituted here) on d2s_sys and on variants of its pad part, to find what raises the closed-loop output
impedance at 1 kHz (g1-test-decks 9a1f520c: d2s_sys 10.305 Ohm at ff / ss R / 125 C / 3.0 V, run_131; unsplit 9.313).

DUT netlists (one file each, the d2s_sys wrapper renamed gf180mcu_IOPadDiff2Single as run_deck.py's design_top does):
  unsplit      netlist/source/unsplit/ (the reference)
  split        netlist/source as is (option (c): XPS 8u / 0.7u, XPDH L 30)
  xps_r1       XPS replaced by a 1 Ohm resistor a - ag
  no_xpdh      XPDH1 / XPDH2 removed
  xps_w<W>     XPS width W um (L 0.7 um, nf 1); xps_w<W>n<NF>: total width W um in NF fingers

    python3 scripts/sim_zout_split.py run131                 # run_131's corner, every variant
    python3 scripts/sim_zout_split.py sweep <variant> [...]  # all 180 ac_params conditions of the deck
"""
import itertools, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.dirname(HERE)
ROOT = os.path.normpath(os.path.join(MAC, '..', '..'))
SRC = os.path.join(MAC, 'netlist', 'source')
TPL = os.path.join(MAC, 'verification', 'acceptance', 'templates', 'src')
PADCELL = os.path.join(MAC, '..', 'gf180_cm_io', 'netlist', 'schematic', 'gf180_cm_io__asig_out.spice')
STDINV = os.path.join(MAC, '..', 'glue', 'std_inv_2', 'netlist', 'schematic', 'std_inv_2_magic.spice')
RUNS = os.environ.get('D2S_RUNDIR', '/home/user/work/runs')
OUTS = ('Acl_dB', 'f3dB', 'Peak_dB', 'PM_eq', 'PSRR_1k', 'PSRR_100k', 'CMRR_1k', 'Zout_1k', 'Zout_1M')
DEFAULTS = dict(vdd=3.3, vddio=3.3, v_ref=1.12, vicm=1.12, vterm=1.12, rload=1000, cload=1e-10, corner_mos='typical',
                corner_r='typical', corner_cap='typical', corner_dio='typical', temp=27, iref_sel=0, i_ref=5e-6, iref_on=1,
                mismatch=0, vd0=0, vdstep=0, vdamp=0, ven=3.3, ven0=3.3, venb=0, venb0=0, seed=12345, iterations=0,
                PDK_ROOT=os.environ.get('PDK_ROOT', '/foss/pdks'), PDK='gf180mcuD',
                root=MAC)   # CACE's root: the macro folder (root/../../scripts/acceptance)
RUN131 = dict(corner_mos='ff', corner_r='ss', vdd=3.0, temp=125)


def read(f):
    return open(os.path.join(SRC, f)).read()


def dut(variant):
    """one netlist file with the 11-pin top gf180mcu_IOPadDiff2Single"""
    inc = [read('units.spice'), read('bias_tree_pd.spice'), open(PADCELL).read(), open(STDINV).read()]
    if variant == 'unsplit':
        return '\n'.join(inc + [read('d2s_mpdda_pd.spice'), read(os.path.join('unsplit', 'gf180mcu_IOPadDiff2Single.spice'))])
    pad = read('gf180mcu_IOPadDiff2Single.spice')
    pad = re.sub(r'(\.(subckt|ends) )gf180mcu_IOPadDiff2Single\b', r'\1d2s_padpart', pad)
    if variant == 'xps_r1':
        pad, n = re.subn(r'^XPS a en_bdp ag DVDD pfet_06v0 .*$', 'RPS a ag 1', pad, flags=re.M)
        assert n == 1
    elif variant == 'no_xpdh':
        pad, n = re.subn(r'^XPDH[12] .*\n', '', pad, flags=re.M)
        assert n == 2
    elif variant.startswith('xps_w'):   # xps_w<W> or xps_w<W>n<NF> (total width W um, NF fingers)
        m = re.match(r'xps_w([\d.]+)(?:n(\d+))?$', variant)
        w, nf = m.group(1), m.group(2) or '1'
        pad, n = re.subn(r'^(XPS a en_bdp ag DVDD pfet_06v0) w=\S+ (l=\S+) nf=\S+', r'\1 w=%su \2 nf=%s' % (w, nf), pad, flags=re.M)
        assert n == 1
    else:
        assert variant == 'split', variant
    sysc = read('d2s_sys.spice').replace('gf180mcu_IOPadDiff2Single\n', 'd2s_padpart\n')
    sysc = re.sub(r'(\.(subckt|ends) )d2s_sys\b', r'\1gf180mcu_IOPadDiff2Single', sysc)
    assert 'd2s_padpart' in sysc
    return '\n'.join(inc + [pad, read('d2s_slot.spice'), sysc])


def subst(text, cond):
    def one(m):
        k, _, dflt = m.group(1).partition('=')
        return str(cond.get(k, dflt))
    text = re.sub(r'CACE\{([^}]*)\}', one, text)
    text = re.sub(r'CACE\[([^\]]*)\]', lambda m: repr(eval(m.group(1), {}, {})), text)
    return text


def deck(dutfile, cond):
    parts = []
    for f in ('head_model.inc', 'head_d2s.inc', 'tb_ac.tb'):
        t = open(os.path.join(TPL, f)).read()
        t = '\n'.join(l for l in t.splitlines() if not l.startswith('** INCLUDE'))
        parts.append(t)
    c = dict(DEFAULTS, **cond, DUT_path=dutfile, filename='zout', N=0)
    return subst('\n'.join(parts), c) + '\n.end\n'


def run(variant, cond):
    d = tempfile.mkdtemp(prefix='zout_', dir=RUNS if os.path.isdir(RUNS) else None)
    df = os.path.join(d, 'dut.spice')
    open(df, 'w').write(dut(variant))
    open(os.path.join(d, '.spiceinit'), 'w').write('set ngbehavior=hsa\nset ng_nomodcheck\noption noinit\nset num_threads=1\n')
    open(os.path.join(d, 'deck.spice'), 'w').write(deck(df, cond))
    r = subprocess.run(['ngspice', '-b', 'deck.spice'], cwd=d, capture_output=True, text=True, timeout=900)
    open(os.path.join(d, 'ngspice.log'), 'w').write(r.stdout + r.stderr)
    try:
        v = [float(x) for x in open(os.path.join(d, 'zout_0.data')).read().split()]
        return dict(zip(OUTS, v), dir=d)
    except Exception as e:  # noqa: BLE001
        return {'error': str(e), 'dir': d}


def conditions():
    return [dict(vdd=v, corner_mos=m, corner_r=r, temp=t) for v, m, r, t in
            itertools.product((3.0, 3.3, 5.0, 5.5), ('typical', 'ff', 'ss', 'sf', 'fs'), ('typical', 'ff', 'ss'), (-40, 27, 125))]


def main():
    if sys.argv[1] == 'run131':
        vs = sys.argv[2:] or ['unsplit', 'split', 'xps_r1', 'no_xpdh', 'xps_w16', 'xps_w24', 'xps_w32']
        with ThreadPoolExecutor(8) as ex:
            res = list(ex.map(lambda v: run(v, RUN131), vs))
        print('| variant | Zout 1 kHz (Ohm) | Zout 1 MHz (Ohm) | CMRR 1 kHz (dB) | PSRR 1 kHz (dB) | f3dB (MHz) | PM_eq (deg) |')
        print('| --- | --- | --- | --- | --- | --- | --- |')
        for v, r in zip(vs, res):
            if 'error' in r:
                print(f'| {v} | ERROR {r["dir"]} |')
                continue
            print(f"| {v} | {r['Zout_1k']:.3f} | {r['Zout_1M']:.1f} | {r['CMRR_1k']:.1f} | {r['PSRR_1k']:.1f} | {r['f3dB'] / 1e6:.3f} | {r['PM_eq']:.2f} |")
    else:
        for v in sys.argv[2:]:
            cs = conditions()
            with ThreadPoolExecutor(8) as ex:
                res = list(ex.map(lambda c: run(v, c), cs))
            ok = [(c, r) for c, r in zip(cs, res) if 'error' not in r]
            c, r = max(ok, key=lambda x: x[1]['Zout_1k'])
            cm = min(ok, key=lambda x: x[1]['CMRR_1k'])
            print(f"{v}: {len(ok)} / {len(cs)} runs; Zout_1k max {r['Zout_1k']:.3f} Ohm at {c}; CMRR_1k min {cm[1]['CMRR_1k']:.1f} dB at {cm[0]}; "
                  f"Zout_1M max {max(x[1]['Zout_1M'] for x in ok):.1f}; PM_eq min {min(x[1]['PM_eq'] for x in ok):.2f}", flush=True)


if __name__ == '__main__':
    main()
