#!/usr/bin/env python3
"""Capacitance of the Miller capacitors CMA (gate a, n-well pa ~ pad) and CMB (gate pb ~ pad, n-well b) over the
linear output range, from the PDK model cap_nmos_06v0_b: C/A = 1.293e-3 + 0.863e-3 tanh(1.052632 V + 0.736842),
V = V(gate) - V(n-well); A = 20 x 20 um. Node voltages from a DC sweep of vd (tt, 27 C, vref 1.0 V, 1 kOhm)."""
import os, numpy as np, json
import d2s_sim as S
A = 20e-6 * 20e-6
def c(v):
    return A * (1.293e-3 + 0.863e-3 * np.tanh(1.052632 * v + 0.736842))
out = {}
for vdd in (3.0, 3.3, 5.0, 5.5):
    deck = S.head('typical', 'typical', 27) + S.bench(vdd, 1.0, 'ideal') + """
RL pad vref 1k
.control
dc VD -2 2 0.02
wrdata cm.txt v(pad) v(x1.a) v(x1.b)
.endc
.end
"""
    d, o = S.run(deck, 'cm')
    a = np.loadtxt(os.path.join(d, 'cm.txt'))
    vd, pad, va, vb = a[:, 0], a[:, 1], a[:, 3], a[:, 5]
    lin = np.abs(pad - (pad[np.argmin(abs(vd))] + 0.5 * vd)) < 10e-3
    ca, cb = c(va - pad)[lin], c(pad - vb)[lin]
    out[vdd] = dict(pad_lo=float(pad[lin].min()), pad_hi=float(pad[lin].max()),
                    cma_min_pF=float(ca.min() * 1e12), cma_max_pF=float(ca.max() * 1e12), cma_q_pF=float(c(va - pad)[np.argmin(abs(vd))] * 1e12),
                    cmb_min_pF=float(cb.min() * 1e12), cmb_max_pF=float(cb.max() * 1e12), cmb_q_pF=float(c(pad - vb)[np.argmin(abs(vd))] * 1e12))
    print(vdd, {k: round(v, 3) for k, v in out[vdd].items()})
os.makedirs(os.path.join(S.MAC, 'verification', 'sim', 'results'), exist_ok=True)
json.dump(out, open(os.path.join(S.MAC, 'verification', 'sim', 'results', 'cmiller.json'), 'w'), indent=1)
