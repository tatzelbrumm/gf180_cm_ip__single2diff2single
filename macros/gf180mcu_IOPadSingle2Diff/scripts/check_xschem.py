#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Round-trip check: netlist each sheet with xschem and compare it device by device with the source subcircuit.

    python3 -I scripts/check_xschem.py [--sheets DIR] [--log FILE] [--unsplit] [cell ...]

--unsplit: check the unsplit amplifier sheet (schematic/xschem_unsplit) against netlist/source/unsplit/.

For every cell (default: the seven cells of scripts/gen_xschem.py) the sheet DIR/<cell>.sch is netlisted with
xschem in batch mode as a .subckt (top_is_subckt 1), with DIR/xschemrc, absolute paths and PWD set; the old netlist
is deleted first and the result is searched for "IS MISSING". The first .subckt of the result is compared with the
.subckt of the same name in netlist/source/*.spice:
  - port order (from the .sym) and the sheet's pin names (from *.PININFO; xschem takes the .subckt header from
    the .sym, so a renamed sheet pin shows only there);
  - the set of device names (xschem writes X<name> for PDK devices with spiceprefix=X, as the source does);
  - per device: model, nets in terminal order, and the sizes W L nf m / r_width r_length / c_width c_length /
    area pj m / resistor value (missing m counts as 1; xschem's extra ad as pd ps nrd nrs sa sb sd par d_sab s_sab
    are not compared).
Exit status 0 only if every cell matches. Pure Python standard library; needs xschem on PATH, PDK_ROOT and PDK.
"""
import os, re, subprocess, sys, tempfile, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_xschem as G

SIZE_KEYS = ['w', 'l', 'nf', 'm', 'r_width', 'r_length', 'c_width', 'c_length', 'area', 'pj', 'value']


def num(v):
    v = v.strip().strip("'\"").replace(' ', '')
    m = re.match(r'^([-+\d.eE]+)([a-zA-Z]*)$', v)
    if not m:
        return v
    sc = {'': 1, 'f': 1e-15, 'p': 1e-12, 'n': 1e-9, 'u': 1e-6, 'm': 1e-3, 'k': 1e3, 'meg': 1e6, 'g': 1e9}
    s = m.group(2).lower()
    try:
        return float(m.group(1)) * sc.get(s, 1)
    except ValueError:
        return v


def norm_params(dev):
    name, model, nets, p = dev
    P = {k.lower(): v for k, v in p.items()}
    out = {}
    for k in SIZE_KEYS:
        if k in P:
            v = P[k]
            out[k] = v.strip("'").replace(' ', '') if k in ('area', 'pj') else num(v)
    if model not in ('res',) and 'm' not in out and not model.startswith('diode_'):
        out['m'] = 1.0
    if model.startswith('diode_') and 'm' not in out:
        out['m'] = 1.0
    if 'nf' not in out and 'fet' in model:
        out['nf'] = 1.0
    return out


def netlist(sheet_dir, cell, outdir):
    sch = os.path.join(sheet_dir, cell + '.sch')
    rc = os.path.join(sheet_dir, 'xschemrc')
    out = os.path.join(outdir, cell + '.spice')
    if os.path.exists(out):
        os.remove(out)
    env = dict(os.environ, PWD=sheet_dir)
    env.setdefault('PDK_ROOT', '/foss/pdks')
    env.setdefault('PDK', 'gf180mcuD')
    p = subprocess.run(['xschem', '--rcfile', rc, '-n', '-s', '-q', '-x', '--no_x', '--tcl', 'set top_is_subckt 1',
                        '-o', outdir, sch], cwd=sheet_dir, env=env, capture_output=True, text=True, timeout=120)
    msg = (p.stdout + p.stderr).strip()
    if not os.path.exists(out):
        return None, f'xschem status {p.returncode}, no netlist written. {msg[-500:]}'
    return out, f'xschem status {p.returncode}' + (f'; {msg[-300:]}' if msg else '')


def parse_xschem(path, cell):
    txt = open(path).read()
    missing = 'IS MISSING' in txt
    lines = []
    for raw in txt.split('\n'):
        if raw.startswith('+') and lines:
            lines[-1] += ' ' + raw[1:]
        else:
            lines.append(raw)
    pins, devs, inside, pininfo = None, [], False, None
    for l in lines:
        s = l.strip()
        low = s.lower()
        if low.startswith('.subckt ') and pins is None:
            p = s.split()
            if p[1] == cell:
                pins = [x for x in p[2:] if '=' not in x]
                inside = True
            continue
        if inside and s.startswith('*.PININFO') and pininfo is None:
            pininfo = [t.rsplit(':', 1)[0] for t in s.split()[1:]]
            continue
        if inside and low.startswith('.ends'):
            break
        if inside and s and not s.startswith('*') and s[0] in 'XxRrCcDd':
            devs.append(G.parse_dev(s))
    return pins, devs, missing, pininfo


def compare(cell, src, xs):
    errs = []
    spins, sdevs = src['pins'], src['devs']
    xpins, xdevs, missing, pininfo = xs
    if missing:
        errs.append('netlist contains IS MISSING')
    if xpins is None:
        return errs + [f'no .subckt {cell} in the xschem netlist']
    if xpins != spins:
        errs.append(f'ports (symbol): source {spins} / sheet {xpins}')
    # the .subckt header comes from the .sym; the sheet's own pin names are only in *.PININFO
    if pininfo is None or sorted(pininfo) != sorted(spins):
        errs.append(f'sheet pins (*.PININFO) {pininfo} / source ports {spins}')
    S = {d[0].lower(): d for d in sdevs}
    X = {d[0].lower(): d for d in xdevs}
    for n in sorted(set(S) - set(X)):
        errs.append(f'{S[n][0]}: missing in the sheet')
    for n in sorted(set(X) - set(S)):
        errs.append(f'{X[n][0]}: in the sheet only')
    for n in sorted(set(S) & set(X)):
        s, x = S[n], X[n]
        if s[1].lower() != x[1].lower():
            errs.append(f'{s[0]}: model {s[1]} / {x[1]}')
        if [a.lower() for a in s[2]] != [a.lower() for a in x[2]]:
            errs.append(f'{s[0]}: nets {s[2]} / {x[2]}')
        ps, px = norm_params(s), norm_params(x)
        for k in sorted(set(ps) | set(px)):
            a, b = ps.get(k), px.get(k)
            if isinstance(a, float) and isinstance(b, float):
                if abs(a - b) > 1e-9 * max(abs(a), abs(b), 1e-18):
                    errs.append(f'{s[0]}: {k} {a} / {b}')
            elif a != b:
                errs.append(f'{s[0]}: {k} {a} / {b}')
    return errs


def main():
    args = sys.argv[1:]
    sheet_dir = os.path.join(G.MACRO, 'schematic', 'xschem')
    log = None
    if '--sheets' in args:
        i = args.index('--sheets'); sheet_dir = os.path.abspath(args[i + 1]); del args[i:i + 2]
    if '--log' in args:
        i = args.index('--log'); log = args[i + 1]; del args[i:i + 2]
    if '--unsplit' in args:   # the unsplit amplifier (schematic/xschem_unsplit, netlist/source/unsplit)
        args.remove('--unsplit')
        if '--sheets' not in sys.argv:
            sheet_dir = os.path.join(G.MACRO, 'schematic', 'xschem_unsplit')
        subs = G.parse(G.FILES[:4] + ['unsplit/gf180mcu_IOPadSingle2Diff.spice'])
        cells = args or ['gf180mcu_IOPadSingle2Diff']
    else:
        subs = G.parse()
        cells = args or G.CELLS
    outdir = tempfile.mkdtemp(prefix='check_xschem_')
    report, bad = [], 0
    for cell in cells:
        path, msg = netlist(sheet_dir, cell, outdir)
        if path is None:
            report.append(f'FAIL {cell}: {msg}'); bad += 1; continue
        errs = compare(cell, subs[cell], parse_xschem(path, cell))
        n = len(subs[cell]['devs'])
        if errs:
            bad += 1
            report.append(f'FAIL {cell}: {len(errs)} difference(s) ({msg})')
            report += ['    ' + e for e in errs]
        else:
            report.append(f'PASS {cell}: {n} devices, {len(subs[cell]["pins"])} ports equal to the source ({msg})')
    report.append(f'{len(cells) - bad} of {len(cells)} sheets match; netlists in {outdir}')
    text = '\n'.join(report)
    print(text)
    if log:
        open(log, 'w').write(text + '\n')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
