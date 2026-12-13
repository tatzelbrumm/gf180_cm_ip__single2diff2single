# Why the gf180 window is smaller than IHP's: window at IHP's nominal conditions (vref = vcm = 1.2 V, 1 mV and 2 mV,
# typical 27 C 3.3 V) and at the worst corner (ss -40 C 3.0 V), outputs at the window edges, and the op point of the
# devices that set the output floor (sink SX, cascode CX) and ceiling (F-unit input pair and tail).
# Unsplit netlist (= s2d_sys). Simulation only.
import sys, os, tempfile, numpy as np
REPO = '/home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/scripts/sim'
sys.path.insert(0, REPO); os.chdir(REPO)
from tb import bench
from ng import run, TMP
def window(vdd, vcm, vref, c, t):
    d = tempfile.mkdtemp(dir=TMP)
    run(bench(vdd, vcm, vref), f"dc Vpad {vref-1.2:.3f} {vref+1.2:.3f} 0.005\nwrdata {d}/dc.txt v(outp) v(outn)\n", c, t, keep=d)
    x = np.loadtxt(f'{d}/dc.txt'); u = x[:, 0] - vref; op = x[:, 1]; on = x[:, 3]; vd = op - on
    i0 = int(np.argmin(abs(u))); sel = abs(u) <= 0.1 + 1e-9; g, b = np.polyfit(u[sel], vd[sel], 1)
    err = abs((vd - (g * u + b)) / 2); res = {}
    for lim in (1e-3, 2e-3):
        ok = err <= lim; lo = hi = i0
        while lo > 0 and ok[lo - 1]: lo -= 1
        while hi < len(u) - 1 and ok[hi + 1]: hi += 1
        res[lim] = (u[lo], u[hi], (op[lo], on[lo]), (op[hi], on[hi]))
    return res
DEV = {'sink SX': 'x1.xa.xs.xsx', 'cascode CX': 'x1.xa.xs.xcx', 'load LP': 'x1.xa.xs.xlp', 'load casc LPC': 'x1.xa.xs.xlpc',
       'F1 tail Ta': 'x1.xa.xs.xf1.xta', 'F1 input Ma': 'x1.xa.xs.xf1.xma', 'F1 input Mb': 'x1.xa.xs.xf1.xmb'}
def op(vdd, vcm, vref, c, t):
    ctl = 'op\n' + ''.join(f'echo RES {n}.{p} = $&@m.{n}.m0[{p}]\n' for n in DEV.values() for p in ('id', 'vds', 'vgs', 'vdsat', 'vth'))
    ctl += ''.join(f'echo RES {k} = $&v({k})\n' for k in ('x1.xa.xs.x', 'x1.vbnc', 'x1.vbn', 'x1.vbpc', 'x1.vbp', 'outp'))
    v, o = run(bench(vdd, vcm, vref), ctl, c, t)
    return v
for vdd, c, t in [(3.3, 'typical', 27), (3.0, 'ss', -40), (3.0, 'typical', 27)]:
    print(f'== {vdd} V {c} {t} C, vcm = vref = 1.2 V')
    for lim, (lo, hi, el, eh) in window(vdd, 1.2, 1.2, c, t).items():
        print(f'  window {lim*1e3:.0f} mV: u {lo:+.3f} .. {hi:+.3f} (pad {1.2+lo:.2f} .. {1.2+hi:.2f}); outputs at low edge {el[0]:.2f}/{el[1]:.2f}, at high edge {eh[0]:.2f}/{eh[1]:.2f}')
    v = op(vdd, 1.2, 1.2, c, t)
    print('  nodes: ' + ', '.join(f'{k} {v[k]:.3f}' for k in ('x1.xa.xs.x', 'x1.vbnc', 'x1.vbn', 'x1.vbpc', 'x1.vbp', 'outp') if k in v))
    for name, n in DEV.items():
        try:
            print(f'  {name:14s} id {abs(v[n+".id"])*1e6:6.2f} uA  vds {abs(v[n+".vds"]):.3f}  vgs {abs(v[n+".vgs"]):.3f}  vth {abs(v[n+".vth"]):.3f}  vdsat {abs(v[n+".vdsat"]):.3f}')
        except KeyError:
            print(f'  {name}: ?')
