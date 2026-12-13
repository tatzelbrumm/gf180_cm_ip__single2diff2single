# Static output CM trim by the width of BN (sinks get W_SX/W_BN x 5 uA), on the v7 working-tree sources (BNK in).
# CM error at u = 0 for vcm 1.12 / vref 0.65 (six corners, 3.0 and 3.3 V) and at the tran deck's vcm = vref = 1.2 V,
# 3.0 V; window and gain as floor_sweep.py. Usage: python3 trim_test.py VARIANT ...
import sys, os, numpy as np, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import floor_sweep as fs, cm_sweep as cs, tb
from ng import run, TMP
from multiprocessing import Pool
BN = r'^XBN bnx vbn vss vss nfet_06v0 W=12u L=6u nf=2$'
def bn(w): return {BN: f'XBN bnx vbn vss vss nfet_06v0 W={w}u L=6u nf=2'}
fs.VARIANTS = {'v7': {}, 'bn12p6': bn(12.6), 'bn13p2': bn(13.2), 'bn11p4': bn(11.4), 'bn12p15': bn(12.15), 'bn12p2': bn(12.2)}
def job12(a):
    inc, vdd, c, t = a; tb.INC = inc; d = tempfile.mkdtemp(dir=TMP)
    run(tb.bench(vdd, 1.2, 1.2), f"op\nwrdata {d}/op.txt v(outp) v(outn)\n", c, t, keep=d)
    x = np.loadtxt(f'{d}/op.txt').ravel(); return a[1:], ((x[1] + x[3]) / 2 - 1.2) * 1e3
if __name__ == '__main__':
    for name in sys.argv[1:]:
        inc, n = fs.make(name)
        with Pool(4) as p:
            C = dict(p.map(cs.job, [(inc, v, c, t) for v in (3.0, 3.3) for c, t in cs.CT]))
            C12 = dict(p.map(job12, [(inc, 3.0, c, t) for c in ('ss', 'typical') for t in (-40, 27, 125)]))
            R = dict(p.map(fs.job, [(inc, v, c, t) for v in (3.0, 3.3) for c in fs.CS for t in fs.TS]))
        out = [f'{name:7s} subs {n}']
        for vdd in (3.0, 3.3):
            rs = [r for k, r in R.items() if k[0] == vdd and r is not None]
            out.append(f'{vdd}: {max(r[0] for r in rs):+.3f}..{min(r[1] for r in rs):+.3f} g {min(r[2] for r in rs):.4f}')
        cm = list(C.values())
        out.append(f'cm1.12 {min(cm):+.1f}..{max(cm):+.1f} typ3.3 {C[(3.3, "typical", 27)]:+.1f}')
        out.append('cm1.2@3.0 ' + ' '.join(f'{c[0]}{t}:{v:+.1f}' for (vd, c, t), v in C12.items()))
        print(' | '.join(out), flush=True)
