#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Netlist each sheet of schematic/xschem with xschem (as a .subckt) and compare with netlist/source, device by
device: model, terminal nets, W / L / nf (MOS), r_width / r_length (resistors), c_width / c_length (capacitors),
area / pj / m (diodes), port order. Exit 1 on any difference.
Run: python3 check_sheets.py [cell ...]; SHEETS=<folder> checks the sheets there instead of schematic/xschem.
--unsplit: check the unsplit pad sheet (schematic/xschem_unsplit) against netlist/source/unsplit/ (split of 2026-12-03)."""
import os, re, sys, subprocess, shutil
import gen_sheets as G

OUT = '/home/user/work/xnet'
# sheets to check: the drawn sheets in schematic/xschem (default) or another folder (SHEETS=..., e.g. the drafts)
SCHDIR = os.environ.get('SHEETS', G.SCH)
UNSPLIT = '--unsplit' in sys.argv
if UNSPLIT:
    sys.argv.remove('--unsplit')
    SCHDIR = os.path.join(G.MAC, 'schematic', 'xschem_unsplit')
    G.CELLS = [('unsplit/gf180mcu_IOPadDiff2Single.spice', 'gf180mcu_IOPadDiff2Single', {})]


def xnet(sub):
    os.makedirs(OUT, exist_ok=True)
    f = os.path.join(OUT, sub + '.spice')
    if os.path.exists(f):
        os.remove(f)
    env = dict(os.environ, PWD=SCHDIR)
    r = subprocess.run(['xschem', '--rcfile', os.path.join(SCHDIR, 'xschemrc'), '-n', '-s', '-q', '-x', '--no_x',
                        '--tcl', 'set top_is_subckt 1', '-o', OUT, os.path.join(SCHDIR, sub + '.sch')],
                       cwd=SCHDIR, env=env, capture_output=True, text=True)
    txt = open(f).read()
    if 'IS MISSING' in txt:
        raise SystemExit('missing symbol in ' + sub)
    return txt


def parse_x(txt, sub):
    t = re.sub(r'\n\+', ' ', txt)
    m = re.search(r'^\.subckt %s (.*?)$(.*?)^\.ends' % sub, t, re.M | re.S)
    ports = [p for p in m.group(1).split() if '=' not in p]
    devs = {}
    for line in m.group(2).splitlines():
        line = line.strip()
        if not line or line[0] in '*.':
            continue
        kv = dict(re.findall(r'(\w+)=(\'[^\']*\'|"[^"]*"|\S+)', line))
        toks = re.sub(r'(\w+)\s*=\s*(\'[^\']*\'|"[^"]*"|\S+)', '', line).split()
        devs[toks[0]] = dict(toks=toks, kv=kv, line=line)
    return ports, devs


def main():
    bad = 0
    only = sys.argv[1:]
    for fn, sub, dirs in G.CELLS:
        if only and sub not in only:
            continue
        sports, sdevs = G.parse(fn, sub)
        xports, xdevs = parse_x(xnet(sub), sub)
        if [p.lower() for p in sports] != [p.lower() for p in xports]:
            print(sub, 'PORT ORDER', sports, xports); bad += 1
        # the sheet's own pins: xschem takes the header from the .sym, so a pin missing on the sheet passes unseen there
        spins = re.findall(r'^C \{devices/(?:i|o|io)pin\.sym\}[^{]*\{[^}]*lab=([^ }]+)', open(os.path.join(SCHDIR, sub + '.sch')).read(), re.M)
        if sorted(p.lower() for p in spins) != sorted(p.lower() for p in sports):
            print(sub, 'SHEET PINS', sorted(set(sports) - set(spins)), 'missing,', sorted(set(spins) - set(sports)), 'extra'); bad += 1
        for d in sdevs:
            n = d['name']
            x = xdevs.get(n) or xdevs.get(n.upper())
            if x is None:
                print(sub, n, 'MISSING in sheet'); bad += 1; continue
            if d['model'] == 'bsource':
                if x['toks'][1:3] != d['nets']:
                    print(sub, n, 'nets', d['nets'], x['toks'][1:3]); bad += 1
                continue
            nn = len(d['nets'])
            xn = x['toks'][1:1 + nn]
            xm = x['toks'][1 + nn]
            if xm != d['model']:
                print(sub, n, 'model', d['model'], xm); bad += 1
            same = [a.lower() for a in xn] == [a.lower() for a in d['nets']]
            if not same and d['model'] in G.RES:   # the two ends of a resistor are interchangeable (body stays 3rd)
                same = [a.lower() for a in xn] == [a.lower() for a in [d['nets'][1], d['nets'][0]] + d['nets'][2:]]
            if not same:
                print(sub, n, 'nets', d['nets'], xn); bad += 1
            v, kv = d['val'], {k.lower(): val for k, val in x['kv'].items()}
            checks = []
            if d['model'] in G.MOS:
                checks = [('w', 'w'), ('l', 'l'), ('nf', 'nf')] + ([('d_sab', 'd_sab'), ('s_sab', 's_sab')] if 'dss' in d['model'] else [])
            elif d['model'] in G.RES:
                checks = [('r_width', 'r_width'), ('r_length', 'r_length')]
            elif d['model'].startswith('cap_'):
                checks = [('c_width', 'c_width'), ('c_length', 'c_length')]
            for sk, xk in checks:
                a = float(v.get(sk, 1)); b = G.num(kv[xk].strip("'"))
                if abs(a - b) > 1e-12 * max(1, abs(a) * 1e9):
                    print(sub, n, sk, a, b); bad += 1
            if d['model'].startswith('diode_'):
                ar = eval(kv['area'].strip("'").replace('u', 'e-6')); pj = eval(kv['pj'].strip("'").replace('u', 'e-6'))
                if abs(ar - v['area']) > 1e-15 or abs(pj - v['pj']) > 1e-9 or int(kv.get('m', 1)) != int(v.get('m', 1)):
                    print(sub, n, 'diode', v, kv); bad += 1
        extra = set(k.upper() for k in xdevs) - set(d['name'].upper() for d in sdevs)
        if extra:
            print(sub, 'EXTRA in sheet', extra); bad += 1
        print('%-28s %3d devices, %s' % (sub, len(sdevs), 'ok' if not bad else 'differences so far: %d' % bad))
    print('MISMATCHES', bad)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
