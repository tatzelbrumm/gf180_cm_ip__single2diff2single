# Floor redesign sweep (owner 12 Dec: lower the output floor, vcm fixed at 1.12 V). Variants of the unsplit netlist
# (= s2d_sys) by text substitution in a temporary copy of netlist/source; window as scripts/sim/dc.py (input-referred
# deviation <= 2 mV, contiguous around u = 0), worst over 5 MOS (resistor tied) x -40 / 27 / 125 C; vcm 1.12, vref 0.65.
# Usage: python3 floor_sweep.py VARIANT [VARIANT ...]   (names in VARIANTS)
import sys, os, re, shutil, tempfile, itertools, numpy as np
from multiprocessing import Pool
REPO = '/home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff'
sys.path.insert(0, REPO + '/scripts/sim'); os.chdir(REPO + '/scripts/sim')
import tb
from ng import run, TMP
SRC = REPO + '/netlist/source'
PAD = os.path.normpath(REPO + '/../gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice')
CS = ['typical', 'ss', 'ff', 'sf', 'fs']; TS = [-40, 27, 125]

def casc(w, l, nf):
    return {rf'^(X(CX|CY|CXC|CYC) \S+ vbnc \S+ vss nfet_06v0) W=10u L=2u nf=1': rf'\1 W={w}u L={l}u nf={nf}'}
def sinks(k):
    return {r'^(X(SX|SY) \S+ vbn vss vss nfet_06v0) W=30u L=6u nf=5': rf'\1 W={30*k}u L=6u nf={5*k}',
            r'^(X(SXC|SYC) \S+ vbn vss vss nfet_06v0) W=18u L=6u nf=3': rf'\1 W={18*k}u L=6u nf={3*k}'}
def sinksn(k):   # sinks and their diode BN scaled together: same currents, k x the W/L
    d = sinks(k); d[r'^XBN vbn vbn vss vss nfet_06v0 W=6u L=6u nf=1'] = f'XBN vbn vbn vss vss nfet_06v0 W={6*k}u L=6u nf={k}'
    return d
def bnc(w, l):
    return {r'^XBNC vbnc vbnc vss vss nfet_06v0 W=1u L=15u nf=1': f'XBNC vbnc vbnc vss vss nfet_06v0 W={w}u L={l}u nf=1'}
VARIANTS = {
    'v0': {},
    'c30': casc(30, 3, 2),
    'c30_b8': {**casc(30, 3, 2), **bnc(1, 8)},
    'c30_b5': {**casc(30, 3, 2), **bnc(1, 5)},
    'c30_b3': {**casc(30, 3, 2), **bnc(1, 3)},
    'c30_s2_b5': {**casc(30, 3, 2), **sinks(2), **bnc(1, 5)},
    'c30_s2_b3': {**casc(30, 3, 2), **sinks(2), **bnc(1, 3)},
    'c30_s2_b2': {**casc(30, 3, 2), **sinks(2), **bnc(2, 3)},
    'b8': bnc(1, 8), 'b5': bnc(1, 5),
    'c30_b6': {**casc(30, 3, 2), **bnc(1, 6)}, 'c30_b7': {**casc(30, 3, 2), **bnc(1, 7)},
    'c30_s2_b6': {**casc(30, 3, 2), **sinks(2), **bnc(1, 6)}, 'c30_s2_b4': {**casc(30, 3, 2), **sinks(2), **bnc(1, 4)},
    'c30_n2_b5': {**casc(30, 3, 2), **sinksn(2), **bnc(1, 5)}, 'c30_n2_b4': {**casc(30, 3, 2), **sinksn(2), **bnc(1, 4)},
    'c30_n2_b6': {**casc(30, 3, 2), **sinksn(2), **bnc(1, 6)}, 'c30_n2_b3': {**casc(30, 3, 2), **sinksn(2), **bnc(1, 3)},
    'c20_s2_b5': {**casc(20, 2, 2), **sinks(2), **bnc(1, 5)},
}
def make(name):
    d = tempfile.mkdtemp(prefix=f'fl_{name}_', dir=TMP); os.makedirs(d + '/unsplit')
    subs = VARIANTS[name]; n = 0
    for f in ['s2d_units.spice', 's2d_mpdda.spice', 's2d_pd.spice', 's2d_pad_in.spice', 'unsplit/gf180mcu_IOPadSingle2Diff.spice']:
        t = open(f'{SRC}/{f}').read()
        for a, b in subs.items():
            t, k = re.subn(a, b, t, flags=re.M); n += k
        open(f'{d}/{f}', 'w').write(t)
    inc = ''.join(f'.include {d}/{f}\n' for f in ['s2d_units.spice', 's2d_mpdda.spice', 's2d_pd.spice', 's2d_pad_in.spice']) + \
          f'.include {PAD}\n.include {d}/unsplit/gf180mcu_IOPadSingle2Diff.spice\n'
    return inc, n
def job(a):
    inc, vdd, c, t = a
    tb.INC = inc
    d = tempfile.mkdtemp(dir=TMP); vref, vcm = 0.65, 1.12
    try:
        run(tb.bench(vdd, vcm, vref), f"dc Vpad {vref-1.0:.3f} {vref+1.0:.3f} 0.005\nwrdata {d}/dc.txt v(outp) v(outn)\n", c, t, keep=d)
        x = np.loadtxt(f'{d}/dc.txt')
    except Exception:
        return a[1:], None
    u = x[:, 0] - vref; op = x[:, 1]; on = x[:, 3]; vd = op - on
    i0 = int(np.argmin(abs(u))); sel = abs(u) <= 0.1 + 1e-9; g, b = np.polyfit(u[sel], vd[sel], 1)
    ok = abs((vd - (g * u + b)) / 2) <= 2e-3; lo = hi = i0
    while lo > 0 and ok[lo - 1]: lo -= 1
    while hi < len(u) - 1 and ok[hi + 1]: hi += 1
    return a[1:], (u[lo], u[hi], g, min(op[lo], on[lo]), min(op[hi], on[hi]), max(op[lo], on[lo]), max(op[hi], on[hi]))
if __name__ == '__main__':
    for name in sys.argv[1:]:
        inc, n = make(name)
        jobs = [(inc, vdd, c, t) for vdd in (3.0, 3.3, 5.0) for c in CS for t in TS]
        with Pool(4) as p: R = dict(p.map(job, jobs))
        out = [f'{name:12s} subs {n:2d}']
        for vdd in (3.0, 3.3, 5.0):
            rs = {k: r for k, r in R.items() if k[0] == vdd and r is not None}
            bad = sum(1 for k, r in R.items() if k[0] == vdd and r is None)
            lo = max(r[0] for r in rs.values()); hi = min(r[1] for r in rs.values())
            gmin = min(r[2] for r in rs.values()); gmax = max(r[2] for r in rs.values())
            fl = min(min(r[3], r[4]) for r in rs.values())
            out.append(f'{vdd}: {lo:+.3f}..{hi:+.3f} g {gmin:.4f}..{gmax:.4f} lowest-out {fl:.2f}' + (f' FAIL{bad}' if bad else ''))
        print(' | '.join(out), flush=True)
