#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""First criteria (2) and (3) of COMMON_RULES on the extracted output pad (typical, 27 C), from DC operating points:

  (2) the largest |Vgs|, |Vgd|, |Vds| of every MOS device class at DVDD = 5.5 V, enabled (vd = -1, 0, +1 V) and
      disabled;
  (3) the pad pin forced outside the rails (-0.7 / -0.3 V, DVDD + 0.3 / + 0.7 V; ring up, enabled and disabled) and
      with the ring unpowered (DVDD = VDD = 0, pad forced 0 ... 5.5 V): current into the pad and the largest device
      voltages.

The pad's own ESD devices are in the extracted netlist (kept blocks of the gutted pad). Device voltages are taken from
the node voltages of the flat extracted netlist; the limits are 6.0 V for the 6 V devices (*_06v0*) and 3.6 V for the
3.3 V devices (the two std_inv_2 on VDD).

    python3 scripts/l2_output_pad/sim_stress.py [--pex <extracted .spice>]
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sim_extracted as X

S = X.S
LIMIT = {"06v0": 6.0, "03v3": 3.6}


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
    load = "RL pad vref 1k" if pad_v is None else f"VPAD pad 0 {pad_v}"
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pex", default=os.path.join(X.MAC, "verification", "pex", "gf180mcu_IOPadDiff2Single.pex.spice"))
    a = ap.parse_args()
    pex = os.path.abspath(a.pex)
    S.DUT_FILES = [X.wrap_pex(pex)]
    devs, pm = devices(pex), port_map(pex)
    print(f"{len(devs)} MOS devices in {pex}; ports {pm}")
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
    print("| case | V(pad) forced (V) | I into pad (mA) | largest device voltages (V) | within limits |\n|---|---|---|---|---|")
    cases = []
    for en in (True, False):
        for pv in (-0.7, -0.3, 5.8, 6.2):
            cases.append((f"DVDD 5.5 V, {'enabled' if en else 'disabled'}", 5.5, 3.3, en, pv))
    for pv in (-0.3, 0.0, 1.0, 3.3, 5.5):
        cases.append(("DVDD = VDD = 0 (unpowered)", 0.0, 0.0, False, pv))
    for name, vdd, vcore, en, pv in cases:
        vals, ip = op_case(vdd, vcore, 0.0, en, pad_v=pv)
        s, ok = fmt(stress(vals, devs, pm))
        print(f"| {name} | {pv:+.1f} | {ip * 1e3:+.3f} | {s} | {'yes' if ok else 'NO'} |", flush=True)


if __name__ == "__main__":
    main()
