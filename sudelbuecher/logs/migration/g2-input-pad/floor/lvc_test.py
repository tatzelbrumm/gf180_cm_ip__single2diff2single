# BN as a cascoded diode (low-voltage cascode bias: BN drain at bnx under BNK, gate vbnc, so BN sees the sinks' drain
# voltage) on top of the resized sources in the working tree. Window/gain as floor_sweep.py, CM error as cm_sweep.py.
# Usage: python3 lvc_test.py VARIANT ...
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import floor_sweep as fs, cm_sweep as cs
from multiprocessing import Pool
BN = r'^XBN vbn vbn vss vss nfet_06v0 W=12u L=6u nf=2$'
def lvc(w, l, nf): return {BN: f'XBN bnx vbn vss vss nfet_06v0 W=12u L=6u nf=2\nXBNK vbn vbnc bnx vss nfet_06v0 W={w}u L={l}u nf={nf}'}
fs.VARIANTS = {'v6': {}, 'k6': lvc(6, 3, 1), 'k12': lvc(12, 3, 2), 'k3': lvc(3, 3, 1), 'k20': lvc(20, 3, 2), 'k24': lvc(24, 3, 2), 'k30': lvc(30, 3, 2)}
B5 = {r'^XBNC vbnc vbnc vss vss nfet_06v0 W=1u L=6u nf=1$': 'XBNC vbnc vbnc vss vss nfet_06v0 W=1u L=5u nf=1'}
fs.VARIANTS['k30_b5'] = {**lvc(30, 3, 2), **B5}
if __name__ == '__main__':
    for name in sys.argv[1:]:
        inc, n = fs.make(name)
        with Pool(4) as p:
            C = dict(p.map(cs.job, [(inc, v, c, t) for v in (3.0, 3.3) for c, t in cs.CT]))
            R = dict(p.map(fs.job, [(inc, v, c, t) for v in (3.0, 3.3, 5.0) for c in fs.CS for t in fs.TS]))
        out = [f'{name:5s} subs {n}']
        for vdd in (3.0, 3.3, 5.0):
            rs = [r for k, r in R.items() if k[0] == vdd and r is not None]; bad = sum(1 for k, r in R.items() if k[0] == vdd and r is None)
            out.append(f'{vdd}: {max(r[0] for r in rs):+.3f}..{min(r[1] for r in rs):+.3f} g {min(r[2] for r in rs):.4f}..{max(r[2] for r in rs):.4f}' + (f' FAIL{bad}' if bad else ''))
        cm = list(C.values())
        out.append(f'cm {min(cm):+.1f}..{max(cm):+.1f} mV (typ27 3.3: {C[(3.3, "typical", 27)]:+.1f})')
        print(' | '.join(out), flush=True)
