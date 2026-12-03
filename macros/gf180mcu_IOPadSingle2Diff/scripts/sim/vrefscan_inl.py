# vref range for INL <= 2 mV over u = pad - vref = +-0.35 V, at fixed vcm (coordinator, replica-bias limit proposal).
# INL as in the acceptance deck (templates/src/tb_dc.tb): Gain = (vd(+0.1) - vd(-0.1)) / 0.2,
# dev = |vd - vd(0) - Gain*u| / Gain, INL = max dev over the sweep u = -0.35 .. +0.35 V (5 mV steps).
# Usage: python3 vrefscan_inl.py [vcm] [vref_lo vref_hi vref_step] > out.txt
# Sweeps MOS corners ss / typical / ff, resistors typical, -40 / 27 / 125 C, supplies 3.0 / 3.3 / 5.0 / 5.5 V, ideal iref 5 uA.
import sys, itertools, tempfile, numpy as np
from multiprocessing import Pool
from tb import bench
from ng import run, TMP
VDDS = [3.0, 3.3, 5.0, 5.5]; TS = [-40, 27, 125]; CS = ['ss', 'typical', 'ff']; UMAX = 0.35; LIM = 2.0
def inl(a):
    vdd, t, c, vcm, vref = a
    d = tempfile.mkdtemp(dir=TMP)
    ctl = f"dc Vpad {vref-UMAX:.4f} {vref+UMAX+1e-6:.4f} 0.005\nwrdata {d}/dc.txt v(outp) v(outn)\n"
    try:
        run(bench(vdd, vcm, vref), ctl, c, t, keep=d)
        x = np.loadtxt(f'{d}/dc.txt')
        u = x[:, 0] - vref; vd = x[:, 1] - x[:, 3]
        at = lambda uu: np.interp(uu, u, vd)
        g = (at(0.1) - at(-0.1)) / 0.2
        return a, float(np.max(np.abs(vd - at(0.0) - g * u)) / g * 1e3)
    except Exception:
        return a, float('nan')
if __name__ == '__main__':
    vcm = float(sys.argv[1]) if len(sys.argv) > 1 else 1.12
    lo, hi, st = (float(v) for v in sys.argv[2:5]) if len(sys.argv) > 4 else (0.20, 1.50, 0.02)
    vrefs = [round(v, 4) for v in np.arange(lo, hi + st / 2, st)]
    jobs = list(itertools.product(VDDS, TS, CS, [vcm], vrefs))
    with Pool(4) as p: R = dict(p.map(inl, jobs))
    print(f"# INL (deck definition) over u = +-{UMAX} V, vcm {vcm} V, MOS ss/typical/ff, R typical, ideal iref 5 uA;"
          f" vref {lo} .. {hi} V step {st} V")
    print("# per supply and temperature: worst INL over the three corners at each vref, and the contiguous vref range"
          f" (around the minimum) with worst INL <= {LIM} mV")
    print("vdd|temp|vref_lo|vref_hi|INL_min_mV|at_vref|nan")
    for vdd, t in itertools.product(VDDS, TS):
        w = np.array([max(R[(vdd, t, c, vcm, v)] for c in CS) for v in vrefs])
        nn = int(np.isnan(w).sum()); i0 = int(np.nanargmin(w)); ok = w <= LIM
        i, j = i0, i0
        while i > 0 and ok[i - 1]: i -= 1
        while j < len(vrefs) - 1 and ok[j + 1]: j += 1
        el = '<' if i == 0 else ''; eh = '>' if j == len(vrefs) - 1 else ''
        print(f"{vdd}|{t}|{el}{vrefs[i]:.2f}|{eh}{vrefs[j]:.2f}|{w[i0]:.3f}|{vrefs[i0]:.2f}|{nn}")
    print("\n# raw: vdd|temp|corner|vref|INL_mV")
    for k in jobs: print(f"{k[0]}|{k[1]}|{k[2]}|{k[4]}|{R[k]:.3f}")
