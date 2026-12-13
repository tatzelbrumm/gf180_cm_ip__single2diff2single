# CM error (output CM - vcm at u = 0) of floor-redesign variants; the variants are applied to the pre-resize sources
# (git worktree of claude/g2-input-pad HEAD before the resize, path BASE). vcm 1.12, vref 0.65.
# Usage: python3 cm_sweep.py BASE VARIANT [VARIANT ...]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import floor_sweep as fs
from multiprocessing import Pool
import tempfile, tb
from ng import run, TMP
CT = [('typical', 27), ('sf', -40), ('sf', 27), ('fs', 125), ('ss', -40), ('ff', 125)]
def job(a):
    inc, vdd, c, t = a; tb.INC = inc; d = tempfile.mkdtemp(dir=TMP)
    run(tb.bench(vdd, 1.12, 0.65), f"op\nwrdata {d}/op.txt v(outp) v(outn)\n", c, t, keep=d)
    x = np.loadtxt(f'{d}/op.txt').ravel(); return a[1:], ((x[1] + x[3]) / 2 - 1.12) * 1e3
fs.VARIANTS.update({'n2': fs.sinksn(2), 'b6': fs.bnc(1, 6), 'c30_n2': {**fs.casc(30, 3, 2), **fs.sinksn(2)},
                    'n2_b6': {**fs.sinksn(2), **fs.bnc(1, 6)}})
if __name__ == '__main__':
    fs.SRC = sys.argv[1] + '/macros/gf180mcu_IOPadSingle2Diff/netlist/source'
    for name in sys.argv[2:]:
        inc, n = fs.make(name)
        jobs = [(inc, vdd, c, t) for vdd in (3.0, 3.3) for c, t in CT]
        with Pool(4) as p: R = dict(p.map(job, jobs))
        print(f'{name:12s} subs {n:2d} | ' + ' '.join(f'{v}/{c}/{t}:{R[(v, c, t)]:+.1f}' for v in (3.0, 3.3) for c, t in CT), flush=True)
