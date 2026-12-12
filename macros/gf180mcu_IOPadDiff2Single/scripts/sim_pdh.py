#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""The pad part's pull-down XPDH1 / XPDH2 on en_hvd (split option (c)) at L 30 um, where l2-output-pad's floorplan fits
it (FLOORPLAN_SPLIT.md, claude/l2-output-pad 41578f29: the L 50 cell does not fit the 75 um pad part).

1. The stack alone, gate = drain = DVDD (en_hvd high, enabled), L 50 and L 30, over mos corners x temperature x DVDD:
   the current it draws from the slot's en_hvd driver.
2. In the split pad (d2s_sys, enabled, vd = 0, 1 kOhm to vref): I(XPDH) and V(en_hvd) against DVDD, same corners
   (does en_delay still drive en_hvd to the rail?).
3. Dead slot (sim_split_cut's dead-domain cases are run by scripts/sim_split.py --sec 3): not repeated here.

    python3 scripts/sim_pdh.py   -> verification/sim/results/pdh_l30.md
"""
import os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import d2s_sim as S  # noqa: E402
import sim_split  # noqa: E402

OUT = os.path.join(MAC, 'verification', 'sim', 'results', 'pdh_l30.md')
MOS = ('typical', 'ff', 'ss', 'fs', 'sf')
TEMPS = (-40, 27, 125)
VDDS = (3.0, 5.5)


def ng(deck):
    d = tempfile.mkdtemp(prefix='pdh_', dir=S.RUNROOT if os.path.isdir(S.RUNROOT) else None)
    open(os.path.join(d, '.spiceinit'), 'w').write(S.SPICEINIT)
    open(os.path.join(d, 'deck.spice'), 'w').write(deck)
    r = subprocess.run(['ngspice', '-b', 'deck.spice'], cwd=d, capture_output=True, text=True, timeout=300)
    return {k: float(v) for k, v in re.findall(r'^(\w+) = ([-+\d.eE]+)', r.stdout, re.M)}


def stack(L, mos, temp, v):
    deck = f"""* XPDH stack alone
{S.models(mos)}
.temp {temp}
.option gmin=1e-12 abstol=1e-15 reltol=1e-4
VEN en 0 {v}
XPDH1 en en pdh 0 nfet_06v0 w=0.5u l={L}u nf=1
XPDH2 pdh en 0 0 nfet_06v0 w=0.5u l={L}u nf=1
.control
op
let ipd = -i(VEN)
print ipd
.endc
.end
"""
    return ng(deck).get('ipd', float('nan'))


def system(mos, temp, v):
    deck = S.head(mos, 'typical', temp) + S.bench(v, 1.0, 'ideal') + """
RL pad vref 1k
.control
op
let ipd = @m.x1.xp.xpdh2.m0[id]
let ven = v(x1.en_hvd)
let vdd = v(DVDD)
let vpad = v(pad)
print ipd ven vdd vpad
.endc
.end
"""
    return ng(deck)


def main():
    cases = [(m, t, v) for v in VDDS for m in MOS for t in TEMPS]
    with ThreadPoolExecutor(8) as ex:
        s50 = list(ex.map(lambda c: stack(50, *c), cases))
        s30 = list(ex.map(lambda c: stack(30, *c), cases))
    S.SRC = sim_split.folder()   # the split netlist as sim_split arranges it (d2s_sys as the 11-pin cell)
    with ThreadPoolExecutor(8) as ex:
        sy = list(ex.map(lambda c: system(*c), cases))
    L = ['# XPDH1 / XPDH2 at L 30 um (pull-down on en_hvd in the pad part)', '',
         'Made by `python3 scripts/sim_pdh.py`. W 0.5 um each, two in series, the upper one diode-connected. '
         'Reason for L 30: l2-output-pad FLOORPLAN_SPLIT.md (the L 50 cell does not fit the 75 um pad part).', '',
         '## Enabled: current from the en_hvd driver', '',
         'Stack alone = gate and drain at DVDD. In d2s_sys = the split pad enabled (vd = 0, 1 kOhm to vref = 1.0 V, iref 5 uA), '
         'I(XPDH2) and V(en_hvd) (driven by en_delay in the slot).', '',
         '| DVDD (V) | mos | T (C) | stack L 50 (uA) | stack L 30 (uA) | d2s_sys I(XPDH) (uA) | d2s_sys DVDD - V(en_hvd) (mV) | V(pad) (V) |',
         '| --- | --- | --- | --- | --- | --- | --- | --- |']
    for (m, t, v), a, b, r in zip(cases, s50, s30, sy):
        L.append(f"| {v} | {m} | {t} | {a * 1e6:.2f} | {b * 1e6:.2f} | {r.get('ipd', float('nan')) * 1e6:.2f} | "
                 f"{(r.get('vdd', float('nan')) - r.get('ven', float('nan'))) * 1e3:.3f} | {r.get('vpad', float('nan')):.4f} |")
    for v in VDDS:
        sel = [(b, r) for (m, t, vv), b, r in zip(cases, s30, sy) if vv == v]
        tt = [b for (m, t, vv), b in zip(cases, s30) if vv == v and m == 'typical' and t == 27][0]
        L.append('')
        L.append(f"DVDD {v} V, L 30: typical 27 C {tt * 1e6:.2f} uA; over corners and temperatures "
                 f"{min(b for b, _ in sel) * 1e6:.2f} .. {max(b for b, _ in sel) * 1e6:.2f} uA (stack alone), "
                 f"en_hvd at most {max((r['vdd'] - r['ven']) for _, r in sel if 'ven' in r) * 1e3:.3f} mV below DVDD in d2s_sys.")
    open(OUT, 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[-4:]))
    print('wrote', OUT)


if __name__ == '__main__':
    main()
