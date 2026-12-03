#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""The split output pad (netlist/source: pad part gf180mcu_IOPadDiff2Single, d2s_slot, d2s_sys) run through the same
benches as l2-output-pad's scripts/l2_output_pad/sim_split_cut.py, to reproduce its cut G7 rows on this
netlist: section 1 (slot powered and enabled: gain, offset, I_Q, I(DVDD), loop T0 / fc / PM, closed-loop BW) and section
3 (slot vdd_5v0 / vdd_3v3 gated off, pad forced through 1 kOhm from 0 V, 1 V and DVDD, the dead domain loaded by rload).

The benches and measurements are sim_split_cut's own functions (gain, measure, d2s_sim.loop / acl); only the netlist
differs: here it is netlist/source as drawn and checked (scripts/check_split.py), arranged as sim_split_cut expects
(the 11-pin cell named gf180mcu_IOPadDiff2Single = d2s_sys with the slot supply behind rgate / rload, instances Xs / Xp;
d2s_loopfix with the loop broken at vfb; the pad part renamed d2s_padpart).

    python3 scripts/sim_split.py [--sec 1,3]    -> verification/sim/results/split_gabs.md
"""
import argparse, os, re, shutil, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.dirname(HERE)
ROOT = os.path.normpath(os.path.join(MAC, '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'l2_output_pad'))
import d2s_sim as S  # noqa: E402
SRC0 = S.SRC
OUT = os.path.join(MAC, 'verification', 'sim', 'results', 'split_gabs.md')
PINS = 'DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b'
X = 'en_hvd en_bd vfb dabp a dabn b'.split()   # core-edge nets (cut G7)


def folder(links=True):
    d = tempfile.mkdtemp(prefix='split_mine_')
    for f in os.listdir(SRC0):
        if os.path.isfile(os.path.join(SRC0, f)):
            shutil.copy(os.path.join(SRC0, f), d)
    pad = open(os.path.join(SRC0, 'gf180mcu_IOPadDiff2Single.spice')).read()
    pad = re.sub(r'(\.(subckt|ends) )gf180mcu_IOPadDiff2Single\b', r'\1d2s_padpart', pad)
    slot = open(os.path.join(SRC0, 'd2s_slot.spice')).read()

    def sys_cell(name, pins, loopfix):
        # as sim_split_cut's wrapper: the slot side of each core-edge net (<n>_s) joins the pad side through 1 mOhm
        # (RLN_<n>); with links=False the two sides are one net. In d2s_loopfix the slot's vfb is the loop-break pin.
        sn = lambda n: ('vfb' if (loopfix and n == 'vfb') else (n + '_s' if links else n))  # noqa: E731
        s = [f'.subckt {name} {pins} rgate=1 rload=1e12 rgate3=1 rload3=1e12',
             'RG5 DVDD vdd_s {rgate}', 'RL5 vdd_s DVSS {rload}', 'RG3 VDD vdd3_s {rgate3}', 'RL3 vdd3_s DVSS {rload3}',
             'Xs vdd_s DVSS vdd3_s vinp vinn vref iref en_3v3 en_3v3_b ' + ' '.join(sn(n) for n in X) + ' d2s_slot',
             'Xp DVDD DVSS VDD VSS pad ' + ' '.join(('ana' if (loopfix and n == 'vfb') else n) for n in X) + ' d2s_padpart']
        if links:
            s += [f'RLN_{n} {n}_s {n} 1m' for n in X if not (loopfix and n == 'vfb')]
        s.append(f'.ends {name}')
        return s

    cells = sys_cell('gf180mcu_IOPadDiff2Single', PINS, False) + sys_cell(
        'd2s_loopfix', PINS.replace('pad vinp', 'pad vfb vinp'), True)
    os.makedirs(os.path.join(d, 'unsplit'), exist_ok=True)   # d2s_sim reads its DUT top from TOPFILE (unsplit/)
    open(os.path.join(d, S.TOPFILE), 'w').write(pad + '\n' + slot + '\n' + '\n'.join(cells) + '\n')
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sec', default='1,3')
    sec = {int(s) for s in ap.parse_args().sec.split(',')}
    import sim_split_cut as C   # l2-output-pad's benches
    S.SRC = folder()
    S.fixture_loop = lambda: ''
    lines = ['# Split output pad, cut G7, on this netlist (sim_split_cut benches, typical, 27 C)', '',
             'Made by `python3 scripts/sim_split.py`: netlist/source split (pad part, d2s_slot, d2s_sys, checked by '
             'scripts/check_split.py) through the benches of `scripts/l2_output_pad/sim_split_cut.py`. Reference: its '
             'cut G7 rows in `docs/migration/l2-output-pad/results/split_cut_tt.txt`. As there, each core-edge net is two nodes '
             '(slot side, pad side) joined by 1 mOhm. Section 3 also without those links (one net): with the slot dead, '
             'en_hvd / en_bd are undriven in G7 and set by leakage only, so the dead-slot operating point is ill-conditioned '
             'and need not be unique (1 kOhm, 5.5 V: see the second table).']
    if 1 in sec:
        lines += ['', '## 1. Slot powered and enabled (vd = 0, load 1 kOhm to vref = 1.0 V)', '',
                  '| netlist | DVDD (V) | gain | offset (mV) | I_Q out (uA) | I(DVDD) (uA) | T0 (dB) | fc (MHz) | PM (deg) | BW (MHz) |',
                  '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
        for v in (3.0, 5.5):
            r = C.gain(v)
            o = C.measure('G7', v, 'on')
            r.update(S.loop(vdd=v))
            r.update(S.acl(vdd=v))
            lines.append(f"| this netlist | {v} | {r.get('gain', float('nan')):.4f} | {r.get('offset', float('nan')) * 1e3:.2f}"
                         f" | {o.get('iqp', float('nan')) * 1e6:.1f} | {-o.get('i(vdvdd)', float('nan')) * 1e6:.1f}"
                         f" | {r.get('T0_db', float('nan')):.1f} | {r.get('fc', float('nan')) / 1e6:.2f}"
                         f" | {r.get('pm', float('nan')):.1f} | {r.get('bw', float('nan')) / 1e6:.2f} |")
            print(lines[-1], flush=True)
    if 3 in sec:
        lines += ['', '## 3. Slot unpowered (vdd_5v0 and vdd_3v3 gated off, ring up, VDD 3.3 V), pad forced through 1 kOhm', '',
                  '| netlist | rload | DVDD (V) | V source (V) | I into pad (uA) | V(OP gates a) | V(b) | V(en_hvd) | V(slot vdd_5v0) | back-power (uA) | I(DVDD) (uA) | I_Q out (uA) |',
                  '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
        for links in (True, False):
          S.SRC = folder(links)
          tag = 'this netlist' if links else 'this netlist, one net (no 1 mOhm links)'
          for rload in ('10k', '1k'):
            for v in (3.0, 5.5):
                for vp in (0.0, 1.0, v):
                    o = C.measure('G7', v, 'dead', vpad=vp, rload=rload)
                    if 'error' in o:
                        lines.append(f'| {tag} | {rload} | {v} | {vp} | ERROR {o["error"][:150]} |')
                        continue
                    vs = o.get('v(x1.vdd_s)')
                    bp = vs / (1e4 if rload == '10k' else 1e3) * 1e6
                    lines.append(f"| {tag} | {rload} | {v} | {vp:.1f} | {-o['ipad'] * 1e6:.2f} | {o['vg']:.3f} | {o['v(x1.b)']:.3f}"
                                 f" | {o['v(x1.en_hvd)']:.3f} | {vs:.3f} | {bp:.1f} | {-o['i(vdvdd)'] * 1e6:.2f} | {o['iqp'] * 1e6:.3f} |")
                    print(lines[-1], flush=True)
    S.SRC = SRC0
    open(OUT, 'w').write('\n'.join(lines) + '\n')
    print('wrote', OUT)


if __name__ == '__main__':
    main()
