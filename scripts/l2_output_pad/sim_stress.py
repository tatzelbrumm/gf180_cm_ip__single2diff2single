#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""First criteria of COMMON_RULES on the extracted output pad (typical, 27 C), next to the source netlist where useful:

  (1) headroom at DVDD = 3.0 V: linear output range at vref 1.0 V (vd swept -3 .. +3 V, error <= 10 mV against the
      straight line fitted over vd = -1 .. +1 V; the measure of g2-output-pad, which reports pad 0.31 .. 1.69 V);

  (2) the largest |Vgs|, |Vgd|, |Vds| of every MOS device class at DVDD = 5.5 V, enabled (vd = -1, 0, +1 V) and
      disabled;
  (3) the pad pin forced through 1 kOhm (the bench's load) to -1 / -0.5 V and DVDD + 0.5 / + 1 V (ring up, enabled and
      disabled), and with the ring unpowered (DVDD = VDD = 0 V, pad forced 0 ... 5.5 V): current into the pad, the
      pad voltage, and the largest device voltages.

The pad's own ESD devices are in the extracted netlist (kept blocks of the gutted pad). Device voltages are taken from
the node voltages of the flat extracted netlist; the limits are 6.0 V for the 6 V devices (*_06v0*) and 3.6 V for the
3.3 V devices (the two std_inv_2 on VDD).

    python3 scripts/l2_output_pad/sim_stress.py [--pex <extracted .spice>]
"""
import argparse
import subprocess

_run0 = subprocess.run


def _run_long(*a, **k):
    """d2s_sim.run allows ngspice 180 s; the flat extracted netlist needs longer (sweeps, 60 us transients)."""
    if k.get("timeout"):
        k["timeout"] = 3600
    return _run0(*a, **k)


subprocess.run = _run_long
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sim_extracted as X
import numpy as np

S = X.S
LIMIT = {"06v0": 6.0, "03v3": 3.6}
RSRC = "1k"            # source impedance of the forcing source in (3): the bench's load resistance


def devices(pex):
    """MOS devices of the extracted top cell: (name, model, d, g, s, b)."""
    t = open(pex).read().replace("\n+", " ")
    out = []
    for line in t.split("\n"):
        tok = line.split()
        if len(tok) >= 6 and tok[0][0] in "XxMm" and re.match(r"[np]fet_\w+", tok[5]):
            out.append((tok[0], tok[5], *tok[1:5]))
    return out


def port_map(pex):
    t = open(pex).read()
    m = re.search(r"^\.subckt\s+(\S+)(.*?)\n(?!\+)", t, re.M | re.S)
    ports = m.group(2).replace("\n+", " ").split()
    bench = "DVDD 0 VDD 0 pad vinp vinn vref iref en enb".split()
    pm = {}
    for p in ports:
        q = {"PAD": "pad"}.get(p, p)
        if q in X.PORTS.split():
            pm[p.lower()] = bench[X.PORTS.split().index(q)].lower()
    return pm


def node_v(vals, pm, n):
    n = n.lower()
    if n in ("0", "gnd"):
        return 0.0
    if n in pm:
        return 0.0 if pm[n] == "0" else vals[pm[n]]
    return vals.get(f"x1.xe.{n}")


def op_case(vdd, vcore, vd, en, pad_v=None):
    """One operating point; returns ({node: V}, I into the pad pin from the forcing source or None)."""
    b = S.bench(vdd, vd=vd, en=en, vcore=vcore)
    if not en:
        b = b.replace(f"VENB enb 0 {vcore}", "VENB enb 0 0")    # en_3v3_b is unused: tie low
    load = "RL pad vref 1k" if pad_v is None else f"VPAD padf 0 {pad_v}\nRPAD padf pad {RSRC}"
    deck = S.head("typical", "typical", 27) + b + load + """
.control
op
print all > nodes.txt
""" + ("print i(VPAD) > ipad.txt\n" if pad_v is not None else "") + """.endc
.end
"""
    d, out = S.run(deck, "stress")
    vals = {}
    for fn in ("nodes.txt", "ipad.txt"):
        p = os.path.join(d, fn)
        if not os.path.exists(p):
            continue
        for line in open(p):
            mm = re.match(r"\s*(\S+)\s*=\s*(\S+)", line)
            if mm:
                try:
                    vals[mm.group(1).lower()] = float(mm.group(2))
                except ValueError:
                    pass
    if not vals:
        raise RuntimeError(out[-1500:])
    ip = vals.get("i(vpad)")
    return vals, (None if ip is None else -ip)


def stress(vals, devs, pm):
    worst = {}
    for name, model, d, g, s, b in devs:
        v = [node_v(vals, pm, n) for n in (d, g, s)]
        if None in v:
            continue
        vd_, vg, vs = v
        cls = "06v0" if "06v0" in model else "03v3"
        for k, x in (("vgs", vg - vs), ("vgd", vg - vd_), ("vds", vd_ - vs)):
            key = (cls, k)
            if key not in worst or abs(x) > abs(worst[key][0]):
                worst[key] = (x, name, model)
    return worst


def fmt(worst):
    parts, ok = [], True
    for cls in ("06v0", "03v3"):
        for k in ("vgs", "vgd", "vds"):
            if (cls, k) in worst:
                x, name, model = worst[(cls, k)]
                ok &= abs(x) <= LIMIT[cls]
                parts.append(f"{cls} |{k}| {abs(x):.2f}")
    return "; ".join(parts), ok


def headroom(vdd=3.0, tol=0.010):
    deck = S.head("typical", "typical", 27) + S.bench(vdd) + """
RL pad vref 1k
.control
dc VD -3 3 0.02
let vo = v(pad)-v(vref)
wrdata hr.txt vo
.endc
.end
"""
    d, out = S.run(deck, "headroom")
    a = S.wr(d, "hr.txt")
    vd, vo = a[:, 0], a[:, 1]
    m = np.abs(vd) <= 1.0
    k, c = np.polyfit(vd[m], vo[m], 1)
    ok = np.abs(vo - (k * vd + c)) <= tol
    i0 = int(np.argmin(np.abs(vd)))
    lo = i0
    while lo > 0 and ok[lo - 1]:
        lo -= 1
    hi = i0
    while hi < len(vd) - 1 and ok[hi + 1]:
        hi += 1
    return dict(k=k, vd_lo=vd[lo], vd_hi=vd[hi], pad_lo=1.0 + vo[lo], pad_hi=1.0 + vo[hi])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pex", default=os.path.join(X.MAC, "verification", "pex", "gf180mcu_IOPadDiff2Single.pex.spice"))
    a = ap.parse_args()
    pex = os.path.abspath(a.pex)
    S.DUT_FILES_SRC = list(S.DUT_FILES)
    devs, pm = devices(pex), port_map(pex)
    print(f"{len(devs)} MOS devices in {pex}; ports {pm}")
    print("\n## (1) headroom at DVDD = 3.0 V (vref 1.0 V, load 1 kOhm to vref)\n")
    print("| netlist | gain (fit +-1 V) | linear range of vd (V) | pad range (V) |\n|---|---|---|---|")
    for tag, files in (("source", list(X.S.DUT_FILES_SRC)), ("extracted", [X.wrap_pex(pex)])):
        S.DUT_FILES = files
        h = headroom()
        print(f"| {tag} | {h['k']:.4f} | {h['vd_lo']:+.2f} .. {h['vd_hi']:+.2f} | {h['pad_lo']:.3f} .. {h['pad_hi']:.3f} |",
              flush=True)
    S.DUT_FILES = [X.wrap_pex(pex)]
    print("\n## (2) device voltages at DVDD = 5.5 V (VDD 3.3 V, load 1 kOhm to vref = 1.0 V)\n")
    print("| case | largest device voltages (V) | within limits |\n|---|---|---|")
    allw = {}
    for en in (True, False):
        for vd in ((-1.0, 0.0, 1.0) if en else (0.0,)):
            vals, _ = op_case(5.5, 3.3, vd, en)
            w = stress(vals, devs, pm)
            for k, v in w.items():
                if k not in allw or abs(v[0]) > abs(allw[k][0]):
                    allw[k] = v
            s, ok = fmt(w)
            print(f"| {'enabled' if en else 'disabled'}, vd = {vd:+.1f} V, pad = {vals.get('pad', 0):.3f} V | {s} | "
                  f"{'yes' if ok else 'NO'} |", flush=True)
    print("\nworst devices:", {f"{c}/{k}": f"{v[0]:+.2f} V {v[1]} ({v[2]})" for (c, k), v in sorted(allw.items())})
    print("\n## (3) pad pin forced outside the rails / ring unpowered\n")
    print("| case | source (V, through 1 kOhm) | V(pad) (V) | I into pad (mA) | largest device voltages (V) | within limits |"
          "\n|---|---|---|---|---|---|")
    cases = []
    for en in (True, False):
        for pv in (-1.0, -0.5, 6.0, 6.5):
            cases.append((f"DVDD 5.5 V, {'enabled' if en else 'disabled'}", 5.5, 3.3, en, pv))
    for pv in (-0.5, 0.0, 1.0, 3.3, 5.5):
        cases.append(("DVDD = VDD = 0 (unpowered)", 0.0, 0.0, False, pv))
    for name, vdd, vcore, en, pv in cases:
        vals, ip = op_case(vdd, vcore, 0.0, en, pad_v=pv)
        s, ok = fmt(stress(vals, devs, pm))
        print(f"| {name} | {pv:+.1f} | {vals.get('pad', float('nan')):+.3f} | {ip * 1e3:+.3f} | {s} | "
              f"{'yes' if ok else 'NO'} |", flush=True)


if __name__ == "__main__":
    main()
