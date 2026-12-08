#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Supply path of a layout from its Magic rcx netlist (scripts/layout/rcx_magic.sh; session l2-input-pad, task R):
the effective resistance from the supply port node to every source / drain terminal of the FETs on that net, per device
size. --wire shorts the resistors that end on a device terminal (Magic's ".t" nodes: contacts and diffusion), which
the routing does not change, so what remains is the wiring.

usage: supply_path.py <cell.rcx.spc> <net> [--wire]      e.g. supply_path.py rcx/s2d_slot.rcx.spc vdd --wire
"""
import re
import sys
from collections import defaultdict

import numpy as np


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    wire = "--wire" in sys.argv
    f, net = args[0], args[1]
    txt = open(f).read().replace("\n+", " ")
    res, dev = [], []
    for line in txt.split("\n"):
        p = line.split()
        if not p:
            continue
        if p[0].startswith("R") and len(p) >= 4 and p[1].split(".")[0] == net and p[2].split(".")[0] == net:
            r = float(p[3])
            if wire and (".t" in p[1] or ".t" in p[2]):
                r = 1e-6
            res.append((p[1], p[2], r))
        elif p[0].startswith("X"):
            k = next((i for i, x in enumerate(p) if x in ("pfet_06v0", "nfet_06v0")), None)
            if k is None:
                continue
            w, ln = re.search(r"\bw=([0-9.]+)u", line), re.search(r"\bl=([0-9.]+)u", line)
            dev.append((p[k], p[1:k], w.group(1) if w else "?", ln.group(1) if ln else "?"))
    nodes = sorted({n for a, b, _ in res for n in (a, b)} | {net})
    ix = {n: i for i, n in enumerate(nodes)}
    G = np.zeros((len(nodes), len(nodes)))
    for a, b, r in res:
        g = 1.0 / max(r, 1e-6)
        i, j = ix[a], ix[b]
        G[i, i] += g
        G[j, j] += g
        G[i, j] -= g
        G[j, i] -= g
    keep = [i for i in range(len(nodes)) if i != ix[net]]
    Z = np.linalg.pinv(G[np.ix_(keep, keep)])
    pos = {nodes[i]: k for k, i in enumerate(keep)}
    grp = defaultdict(list)
    for kind, t, w, ln in dev:
        for term in (t[0], t[2]):
            if term.split(".")[0] == net:
                grp[(kind, w, ln)].append(0.0 if term == net else (Z[pos[term], pos[term]] if term in pos else np.nan))
    print(f"{f}: {len(res)} resistors on {net}{' (wiring only)' if wire else ''}")
    for (kind, w, ln), v in sorted(grp.items(), key=lambda kv: -np.nanmax(kv[1])):
        print(f"  {kind} w={w} l={ln}: {len(v)} S/D terminals on {net}, R_eff {np.nanmin(v):.2f} .. {np.nanmax(v):.2f} Ohm")


if __name__ == "__main__":
    main()
