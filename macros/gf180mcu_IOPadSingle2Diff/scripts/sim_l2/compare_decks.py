#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Side-by-side table of two CACE summaries of the same deck (session l2-input-pad): the extracted layout (pex) and
the source netlist (src), row by row (same deck, same row order).
usage: compare_decks.py <pex summary.md> <src summary.md> [out.md]"""
import sys


def rows(path):
    out = []
    for line in open(path):
        if line.startswith("| ") and not line.startswith("| :") and "Parameter" not in line:
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) >= 10:
                out.append(dict(name=c[0], res=c[2], minl=c[3], minv=c[4], typv=c[6], maxl=c[7], maxv=c[8],
                                st=c[9]))
    return out


a, b = rows(sys.argv[1]), rows(sys.argv[2])
assert len(a) == len(b), (len(a), len(b))
L = ["| Parameter | Result | Limits (min / max) | Source netlist: min / typ / max | Extracted layout: min / typ / max | Status (extracted) | Status (source) |",
     "| --- | --- | --- | --- | --- | --- | --- |"]
npass = nfail = 0
for x, y in zip(a, b):
    assert x["name"] == y["name"] and x["res"] == y["res"], (x, y)
    L.append(f"| {x['name']} | {x['res']} | {x['minl']} / {x['maxl']} | {y['minv']} / {y['typv']} / {y['maxv']} | "
             f"{x['minv']} / {x['typv']} / {x['maxv']} | {x['st']} | {y['st']} |")
    if "Pass" in x["st"]:
        npass += 1
    else:
        nfail += 1
L.append("")
L.append(f"Extracted layout: {npass} pass, {nfail} fail; source netlist: "
         f"{sum('Pass' in y['st'] for y in b)} pass, {sum('Pass' not in y['st'] for y in b)} fail.")
txt = "\n".join(L) + "\n"
print(txt)
if len(sys.argv) > 3:
    open(sys.argv[3], "w").write(txt)
