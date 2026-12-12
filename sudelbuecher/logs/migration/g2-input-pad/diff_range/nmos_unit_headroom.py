# NMOS-input feedback unit: lowest gate voltage at 5 uA. NMOS W20 L1 nf2 (the unit's input size), bulk vss (no deep
# n-well), source held at 0.35 V (= tail Vdsat ~0.25 V + 0.1 V margin), drain 1.5 V; Vg where Id = 5 uA, per corner.
import sys, os, tempfile, numpy as np
REPO = '/home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/scripts/sim'
sys.path.insert(0, REPO); os.chdir(REPO)
from ng import run, TMP
body = """Vd d 0 1.5
Vs s 0 0.35
Vg g 0 1.0
XM d g s 0 nfet_06v0 W=20u L=1u nf=2
"""
for c in ['typical', 'ss', 'ff', 'sf', 'fs']:
    row = []
    for t in [-40, 27, 125]:
        d = tempfile.mkdtemp(dir=TMP)
        v, o = run(body, f"dc Vg 0.5 2.5 0.002\nwrdata {d}/i.txt -i(Vd)\n", c, t, keep=d)
        x = np.loadtxt(f'{d}/i.txt'); vg = np.interp(5e-6, x[:, 1], x[:, 0])
        row.append(vg)
    print(f"{c:8s} Vg(5 uA, Vs 0.35 V) at -40 / 27 / 125 C: " + ' / '.join(f'{a:.3f}' for a in row))
