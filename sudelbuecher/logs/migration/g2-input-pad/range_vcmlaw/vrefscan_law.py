# vref band for INL <= 2 mV over u = +-0.35 V (deck INL definition, scripts/sim/vrefscan_inl.py) at g2-slot's vcm law
# vcm = 0.35 + 0.25 vdd (1.10 / 1.175 / 1.60 / 1.725 V), MOS ss / typical / ff, R typical, -40 / 27 / 125 C, ideal iref.
import sys, os, itertools, numpy as np
from multiprocessing import Pool
REPO = '/home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/scripts/sim'
sys.path.insert(0, REPO); os.chdir(REPO)
from vrefscan_inl import inl, CS, TS, LIM
LAW = {3.0: 1.10, 3.3: 1.175, 5.0: 1.60, 5.5: 1.725}
VREFS = [round(v, 3) for v in np.arange(0.20, 1.401, 0.02)]
if __name__ == '__main__':
    jobs = [(vdd, t, c, LAW[vdd], v) for vdd in LAW for t in TS for c in CS for v in VREFS]
    with Pool(4) as p: R = dict(p.map(inl, jobs))
    print("# vref band (contiguous, worst of ss / typical / ff <= 2 mV over +-0.35 V) at the vcm law; vref 0.20 .. 1.40 step 0.02")
    print("vdd|vcm|temp|vref_lo|vref_hi|INL_min_mV|worst INL (mV) at vref 0.48 / 0.56 / 0.60 / 0.66 / 0.74 / 0.80 / 0.86 / 0.94")
    for vdd in LAW:
        for t in TS:
            w = np.array([max(R[(vdd, t, c, LAW[vdd], v)] for c in CS) for v in VREFS])
            i0 = int(np.nanargmin(w)); ok = w <= LIM; i = j = i0
            while i > 0 and ok[i - 1]: i -= 1
            while j < len(VREFS) - 1 and ok[j + 1]: j += 1
            pts = ' / '.join(f'{w[VREFS.index(round(v, 3))]:.2f}' for v in [0.48, 0.56, 0.60, 0.66, 0.74, 0.80, 0.86, 0.94])
            print(f"{vdd}|{LAW[vdd]}|{t}|{'<' if i == 0 else ''}{VREFS[i]:.2f}|{'>' if j == len(VREFS)-1 else ''}{VREFS[j]:.2f}|{w[i0]:.3f}|{pts}")
