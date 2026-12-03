# Input window with g2-slot's vcm law (coordinator, 2026-12-03 12:04 UTC). Simulation only, unsplit netlist
# (= s2d_sys, scripts/check_split.py). Window as in scripts/sim/dc.py: input-referred deviation from the small-signal
# line (fit |u| <= 0.1 V) <= 2 mV, contiguous around u = 0; u = pad - vref. Corners: 5 MOS (resistor corner tied)
# x -40 / 27 / 125 C, ideal iref 5 uA. Per case also the outputs at the window edges (limit attribution):
# an edge is "output" limited if an output is within 0.15 V of its floor (~0.75 V) or ceiling (~vdd - 1.55 V) there.
# Usage: python3 rangecheck.py > rangecheck.txt   (from anywhere; needs the repo at REPO)
import sys, os, itertools, tempfile, numpy as np
from multiprocessing import Pool
REPO = '/home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/scripts/sim'
sys.path.insert(0, REPO); os.chdir(REPO)
from tb import bench
from ng import run, TMP
CS = ['typical', 'ss', 'ff', 'sf', 'fs']; TS = [-40, 27, 125]
LAW = {3.0: [1.10], 3.3: [1.175], 5.0: [1.52, 1.60, 1.70], 5.5: [1.64, 1.725, 1.82]}
VREF = {3.0: [0.47, 0.65, 0.81], 3.3: [0.47, 0.65, 0.81], 5.0: [0.47, 0.65, 0.758, 0.80, 0.81, 1.0],
        5.5: [0.47, 0.65, 0.758, 0.80, 0.81, 1.0]}
def job(a):
    vdd, vcm, vref, c, t = a
    d = tempfile.mkdtemp(dir=TMP)
    ctl = f"dc Vpad {vref-1.0:.3f} {vref+1.0:.3f} 0.01\nwrdata {d}/dc.txt v(outp) v(outn)\n"
    try:
        run(bench(vdd, vcm, vref), ctl, c, t, keep=d)
        x = np.loadtxt(f'{d}/dc.txt')
    except Exception as e:
        return a, None
    u = x[:, 0] - vref; op = x[:, 1]; on = x[:, 3]; vd = op - on
    i0 = int(np.argmin(abs(u))); sel = abs(u) <= 0.1 + 1e-9
    g, b = np.polyfit(u[sel], vd[sel], 1)
    ok = abs((vd - (g * u + b)) / 2) <= 2e-3
    lo = hi = i0
    while lo > 0 and ok[lo - 1]: lo -= 1
    while hi < len(u) - 1 and ok[hi + 1]: hi += 1
    return a, (u[lo], u[hi], min(op[lo], on[lo]), max(op[lo], on[lo]), min(op[hi], on[hi]), max(op[hi], on[hi]),
               lo == 0, hi == len(u) - 1)
if __name__ == '__main__':
    jobs = [(vdd, vcm, vref, c, t) for vdd in LAW for vcm in LAW[vdd] for vref in VREF[vdd] for c in CS for t in TS]
    with Pool(4) as p: R = dict(p.map(job, jobs))
    print("# worst case over 15 corners: u_lo (max over corners) .. u_hi (min over corners); lowest pad = vref + u_lo;")
    print("# outputs at the limiting corner's edges; limit: 'out-floor' / 'out-ceil' if an output is within 0.15 V of")
    print("# 0.75 V / vdd-1.55 V at that edge, else 'input'; '*' = window reaches the sweep end (vref -+ 1.0 V)")
    print("vdd|vcm|vref|u_lo|u_hi|pad_lo|pad_hi|lo_edge: corner, outs, limit|hi_edge: corner, outs, limit|fails")
    for vdd in LAW:
        for vcm in LAW[vdd]:
            for vref in VREF[vdd]:
                rs = {(c, t): R[(vdd, vcm, vref, c, t)] for c in CS for t in TS}
                bad = [k for k, r in rs.items() if r is None]
                good = {k: r for k, r in rs.items() if r is not None}
                klo = max(good, key=lambda k: good[k][0]); khi = min(good, key=lambda k: good[k][1])
                rl, rh = good[klo], good[khi]
                def lim(omin, omax):
                    if omin < 0.75 + 0.15: return 'out-floor'
                    if omax > vdd - 1.55 - 0.15: return 'out-ceil'
                    return 'input'
                print(f"{vdd}|{vcm}|{vref}|{rl[0]:+.2f}{'*' if rl[6] else ''}|{rh[1]:+.2f}{'*' if rh[7] else ''}|"
                      f"{vref+rl[0]:.2f}|{vref+rh[1]:.2f}|{klo[0]} {klo[1]}C {rl[2]:.2f}/{rl[3]:.2f} {lim(rl[2], rl[3])}|"
                      f"{khi[0]} {khi[1]}C {rh[4]:.2f}/{rh[5]:.2f} {lim(rh[4], rh[5])}|{len(bad)}")
