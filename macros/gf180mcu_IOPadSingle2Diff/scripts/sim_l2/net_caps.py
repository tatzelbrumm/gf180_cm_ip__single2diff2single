#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Capacitance per net of a Magic extraction (pex_magic.sh, raw <top>.pex.spc): for each named net the sum of the
extracted capacitors on it (to ground and coupling), and its largest coupling partners. Session l2-input-pad.

Magic's C elements are wiring and junction-perimeter capacitance of the layout; device capacitances (gate, junction
area) stay in the device models. So the sum is what the layout adds to the net.

usage: net_caps.py <top>.pex.spc net [net ...]      prints a markdown table (fF)
"""
import collections
import re
import sys

SUF = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "a": 1e-18}


def val(v):
    m = re.match(r"^([-+0-9.eE]+)([fpnua]?)", v.lower())
    return float(m.group(1)) * SUF.get(m.group(2), 1.0)


def main():
    spc, nets = sys.argv[1], sys.argv[2:]
    text = open(spc).read().replace("\n+", " ")
    tot = collections.Counter()
    pair = collections.defaultdict(collections.Counter)
    for line in text.splitlines():
        if not line.startswith("C"):
            continue
        t = line.split()
        a, b, c = t[1], t[2], val(t[3])
        for x, y in ((a, b), (b, a)):
            tot[x] += c
            pair[x][y] += c
    print("| net | C total (fF) | largest partners (fF) |")
    print("| --- | --- | --- |")
    for n in nets:
        top = ", ".join(f"{p} {c * 1e15:.2f}" for p, c in pair[n].most_common(4))
        print(f"| `{n}` | {tot[n] * 1e15:.2f} | {top} |")


if __name__ == "__main__":
    main()
