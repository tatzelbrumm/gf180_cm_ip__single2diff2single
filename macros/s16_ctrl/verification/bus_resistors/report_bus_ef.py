#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Tables of sim_bus_ef.py's results (results/*.json) as Markdown, to stdout."""
import json, os, sys
from collections import defaultdict

D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results')


def load(stage):
    p = os.path.join(D, f'{stage}.json')
    return json.load(open(p)) if os.path.exists(p) else []


def rk(L):
    return 'none' if L == 0 else f'{L} k'


def fmt_f(hz):
    if hz is None:
        return '–'
    return f'{hz / 1e6:.2f} MHz' if hz >= 1e6 else f'{hz / 1e3:.1f} kHz' if hz >= 1e3 else f'{hz:.0f} Hz'


CB = ['10p', '50p', '200p', '1n']

typ = load('typ')
if typ:
    print('## Typical, 27 C\n')
    loops = {}; closed = {}
    for a, r in typ:
        kind, vdd, corner, temp, L, c, mode = a[:7]
        if kind == 'loop':
            loops[(vdd, L, c, mode, a[7])] = r
        else:
            closed[(vdd, L, c, mode)] = r
    for vdd in sorted({k[0] for k in closed}):
        A = closed[(vdd, 0, '0', 'A')]
        la = [loops[(vdd, 0, '0', 'A', m)] for m in ('dm', 'cm')]
        print(f'### Ring {vdd} V\n')
        print(f'Mode A (no bus): closed-loop bandwidth {fmt_f(A["bw_out_MHz"] * 1e6)}, '
              f'loop fc {la[0]["fc_MHz"]:.2f} MHz, phase margin DM {la[0]["pm"]:.1f} / CM {la[1]["pm"]:.1f} deg.\n')
        print('Mode E / F. Each cell: closed-loop bandwidth pad to outp - outn | pad to the bus lines at the instrument '
              '| lowest phase margin of the DM and CM loops (deg).\n')
        print('| RB0 / RB1 | ' + ' | '.join(f'Cbus {c}' for c in CB) + ' |')
        print('| --- |' + ' --- |' * len(CB))
        for L in sorted({k[1] for k in closed if k[3] == 'E'}):
            cells = []
            for c in CB:
                r = closed.get((vdd, L, c, 'E')); l2 = [loops.get((vdd, L, c, 'E', m)) for m in ('dm', 'cm')]
                if not r or 'err' in r or any(x is None or 'err' in x for x in l2):
                    cells.append('err'); continue
                pm = min(x['pm'] for x in l2 if x['pm'] is not None)
                cells.append(f'{fmt_f(r["bw_out_MHz"] * 1e6)} \\| {fmt_f((r["bw_bus_kHz"] or 0) * 1e3)} \\| {pm:.0f}')
            print(f'| {rk(L)} | ' + ' | '.join(cells) + ' |')
        print()

cor = load('corners')
if cor:
    print('## Corners: 5 MOS corners x -40 / 27 / 125 C x ring 3.0 / 3.3 / 5.5 V\n')
    g = defaultdict(list)
    for a, r in cor:
        kind, vdd, corner, temp, L, c, mode, lm = a
        g[(mode, L, c)].append((a, r))
    print('| Mode | RB0 / RB1 | Cbus | runs | errors | PM min (deg), where | GM min (dB) | loop fc range | 0 dB crossings max |')
    print('| --- | --- | --- | --- | --- | --- | --- | --- | --- |')
    for key in sorted(g, key=lambda k: (k[0] != 'A', k[1], CB.index(k[2]) if k[2] in CB else -1)):
        rs = g[key]; ok = [(a, r) for a, r in rs if 'err' not in r and r.get('pm') is not None]
        if not ok:
            print(f'| {key[0]} | {rk(key[1])} | {key[2]} | {len(rs)} | {len(rs)} | | | | |'); continue
        a, r = min(ok, key=lambda x: x[1]['pm'])
        gm = min((x[1]['gm'] for x in ok if x[1]['gm'] is not None), default=None)
        fcs = [x[1]['fc_MHz'] * 1e6 for x in ok]
        print(f'| {key[0]} | {rk(key[1]) if key[0] == "E" else "–"} | {key[2] if key[0] == "E" else "–"} | {len(rs)} | '
              f'{len(rs) - len(ok)} | {r["pm"]:.1f} ({a[7]}, {a[2]}, {a[3]} C, {a[1]} V) | '
              f'{gm:.1f} | {fmt_f(min(fcs))} .. {fmt_f(max(fcs))} | {max(x[1]["ncross"] for x in ok)} |')
    print()

dc = load('dc')
if dc:
    print('## DC: a 1 MOhm instrument on each bus line (pad at vref + 0.25 V, ideal outp - outn = 0.5 V)\n')
    print('| Ring | Corner | RB0 / RB1 | outp - outn, A (mV) | E, no load | E, 1 MOhm | error | common mode shift (mV) | bus lines, 1 MOhm (mV) |')
    print('| --- | --- | --- | --- | --- | --- | --- | --- | --- |')
    for a, r in sorted(dc, key=lambda x: (x[0][1], x[0][2], x[0][4])):
        kind, vdd, corner, temp, L = a
        if 'err' in r:
            print(f'| {vdd} | {corner} {temp} C | {rk(L)} | err | | | | | |'); continue
        err = (r['vd_E1M'] - r['vd_A']) / r['vd_A'] * 100
        print(f'| {vdd} V | {corner} {temp} C | {rk(L)} | {r["vd_A"] * 1e3:.1f} | {r["vd_E"] * 1e3:.1f} | '
              f'{r["vd_E1M"] * 1e3:.1f} | {err:+.1f} % | {(r["vc_E1M"] - r["vc_A"]) * 1e3:+.0f} | '
              f'{r["vline_E1M"] * 1e3:.1f} |')
    print()

tr = load('tran')
if tr:
    print('## Transient: pad step 0.1 V (outp - outn step 0.2 V), linear MOS load capacitors\n')
    print('| Ring | Corner | Mode | RB0 / RB1 | Cbus | outp - outn: overshoot, 1 % settling | bus lines: overshoot, 1 % settling |')
    print('| --- | --- | --- | --- | --- | --- | --- |')
    for a, r in sorted(tr, key=lambda x: (x[0][1], x[0][2], x[0][6] != 'A', x[0][4], x[0][5])):
        kind, vdd, corner, temp, L, c, mode = a
        if 'err' in r:
            print(f'| {vdd} V | {corner} {temp} C | {mode} | {rk(L)} | {c} | err: {r["err"][:60]} | |'); continue
        o = r['out']; b = r.get('bus')
        print(f'| {vdd} V | {corner} {temp} C | {mode} | {rk(L) if mode == "E" else "–"} | {c if mode == "E" else "–"} | '
              f'{o["overshoot_pct"]:.1f} %, {o["settle1pct_us"]:.2f} us | '
              + (f'{b["overshoot_pct"]:.1f} %, {b["settle1pct_us"]:.2f} us |' if b else '– |'))
    print()
