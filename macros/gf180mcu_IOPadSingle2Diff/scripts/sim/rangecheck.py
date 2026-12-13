# Input window per supply / vref (as the v8 floor-redesign battery, docs/migration/g2-input-pad/SUMMARY.md section 9):
# input-referred deviation from the small-signal line (fit |u| <= 0.1 V) <= 2 mV, contiguous around u = 0, u = pad - vref;
# worst case over 5 MOS corners (resistors typical) x the given temperatures, ideal iref 5 uA, unsplit netlist (= s2d_sys).
# Also the outputs at the limiting corner's window edges. Sweep vref -+ 1.0 V in 10 mV steps ('*' = window reaches the end).
# Usage: python3 rangecheck.py --vdd 3.0,3.3,5.0,5.5 --vcm 1.12 --vref 0.47,0.65,0.81 [--temps -40,27,125]
import sys, os, argparse, tempfile, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from tb import bench
from ng import run, TMP
CS = ['typical', 'ss', 'ff', 'sf', 'fs']
def job(a):
    vdd, vcm, vref, c, t = a
    d = tempfile.mkdtemp(dir=TMP)
    try:
        run(bench(vdd, vcm, vref), f"dc Vpad {vref-1.0:.3f} {vref+1.0:.3f} 0.01\nwrdata {d}/dc.txt v(outp) v(outn)\n", c, t, keep=d)
        x = np.loadtxt(f'{d}/dc.txt')
    except Exception:
        return a, None
    u = x[:, 0] - vref; op = x[:, 1]; on = x[:, 3]; vd = op - on
    i0 = int(np.argmin(abs(u))); sel = abs(u) <= 0.1 + 1e-9
    g, b = np.polyfit(u[sel], vd[sel], 1)
    ok = abs((vd - (g * u + b)) / 2) <= 2e-3
    lo = hi = i0
    while lo > 0 and ok[lo - 1]: lo -= 1
    while hi < len(u) - 1 and ok[hi + 1]: hi += 1
    return a, (u[lo], u[hi], min(op[lo], on[lo]), max(op[lo], on[lo]), min(op[hi], on[hi]), max(op[hi], on[hi]),
               lo == 0, hi == len(u) - 1, g)
if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    fl = lambda s: [float(x) for x in s.split(',')]
    ap.add_argument('--vdd', type=fl, default=[3.0, 3.3, 5.0, 5.5]); ap.add_argument('--vcm', type=float, default=1.12)
    ap.add_argument('--vref', type=fl, default=[0.47, 0.65, 0.81]); ap.add_argument('--temps', type=fl, default=[-40, 27, 125])
    a = ap.parse_args()
    jobs = [(v, a.vcm, r, c, t) for v in a.vdd for r in a.vref for c in CS for t in a.temps]
    with Pool(4) as p: R = dict(p.map(job, jobs))
    print(f"# worst case over {len(CS)} MOS corners x {'/'.join(f'{t:g}' for t in a.temps)} C (resistors typical), vcm {a.vcm} V:")
    print("# u_lo = max over corners, u_hi = min over corners; pad = vref + u; outputs (low/high) at the limiting corner's edge")
    print("vdd|vref|u_lo|u_hi|pad_lo|pad_hi|lo_edge corner, outs|hi_edge corner, outs|gain min..max|fails")
    for v in a.vdd:
        for r in a.vref:
            rs = {(c, t): R[(v, a.vcm, r, c, t)] for c in CS for t in a.temps}
            bad = sum(1 for x in rs.values() if x is None); good = {k: x for k, x in rs.items() if x is not None}
            klo = max(good, key=lambda k: good[k][0]); khi = min(good, key=lambda k: good[k][1]); rl, rh = good[klo], good[khi]
            gs = [x[8] for x in good.values()]
            print(f"{v}|{r}|{rl[0]:+.2f}{'*' if rl[6] else ''}|{rh[1]:+.2f}{'*' if rh[7] else ''}|{r+rl[0]:.2f}|{r+rh[1]:.2f}|"
                  f"{klo[0]} {klo[1]:g}C {rl[2]:.2f}/{rl[3]:.2f}|{khi[0]} {khi[1]:g}C {rh[4]:.2f}/{rh[5]:.2f}|{min(gs):.4f}..{max(gs):.4f}|{bad}")
