#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Wiring capacitance per net of the extracted output pad (pex_magic.sh output): the sum of every capacitor with one
terminal on the net (to ground and coupling, each counted fully), and its largest coupling partners.

    python3 scripts/l2_output_pad/pex_netcap.py [<pex .spice>] [net ...]
"""
import os
import re
import sys
from collections import defaultdict

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PEX = os.path.join(R, "macros/gf180mcu_IOPadDiff2Single/verification/pex/gf180mcu_IOPadDiff2Single.pex.spice")
NETS = ["vbn", "en_hv", "vabp", "vabn", "vcn2", "vbp", "vbnc", "iref", "a", "b", "vfb", "x", "y", "l1", "l2", "pa", "pb"]
UNIT = {"f": 1e-15, "p": 1e-12, "a": 1e-18, "n": 1e-9}


def val(s):
    m = re.match(r"([\d.eE+-]+)([fpan]?)", s)
    return float(m.group(1)) * UNIT.get(m.group(2), 1.0)


def main():
    pex = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith(".spice") else PEX
    nets = [a for a in sys.argv[1:] if not a.endswith(".spice")] or NETS
    tot, pair = defaultdict(float), defaultdict(lambda: defaultdict(float))
    for line in open(pex):
        t = line.split()
        if len(t) >= 4 and t[0][0] in "Cc":
            a, b, c = t[1], t[2], val(t[3])
            tot[a] += c; tot[b] += c
            pair[a][b] += c; pair[b][a] += c
    print(f"{pex}\n| net | wiring C (fF) | largest partners (fF) |\n|---|---|---|")
    for n in nets:
        top = sorted(pair[n].items(), key=lambda kv: -kv[1])[:3]
        print(f"| {n} | {tot[n] * 1e15:.1f} | " + ", ".join(f"{k} {v * 1e15:.1f}" for k, v in top) + " |")


if __name__ == "__main__":
    main()
