#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Row-by-row comparison of a CACE summary (deck order) of the output-pad deck with g2-output-pad's combined
results/design/summary.md (rows grouped by the PARTS of combine_summary.py). Usage: compare_rows.py RESULT_FOLDER [REF_FOLDER]
REF_FOLDER (deck-order summary) replaces the combined summary as the reference."""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import combine_summary as cs
def cells(l): return [x.strip() for x in l.strip().strip("|").split("|")]
def deckrows(folder):
    t = [l.rstrip() for l in open(os.path.join(D, "results", folder, "summary.md")) if l.startswith("|")][2:]
    assert len(t) == cs.NROWS, (folder, len(t))
    return [cells(l) for l in t]
def combined():
    out = {}
    blocks = [l for l in open(os.path.join(D, "results", "design", "summary.md")) if l.startswith("|") and "Parameter" not in l and not l.startswith("| :")]
    it = iter(blocks)
    for folder, model, groups, note in cs.PARTS:
        for g in [x.strip() for x in groups.split(",")]:
            a, b = cs.SLICES[g]
            for i in range(a, b):
                out[i] = (cells(next(it)), folder)
    return out
group_of = {i: g for g, (a, b) in cs.SLICES.items() for i in range(a, b)}
new = deckrows(sys.argv[1])
ref = {i: (r, sys.argv[2]) for i, r in enumerate(deckrows(sys.argv[2]))} if len(sys.argv) > 2 else combined()
st = lambda R: (len(R), sum("Pass" in r[-1] for r in R), sum("Fail" in r[-1] for r in R), sum("Error" in r[-1] for r in R), sum("Skip" in r[-1] for r in R))
print("new (rows, pass, fail, error, skip):", st(new))
same = skip = 0
diffs = []
def num(s):
    m = re.match(r"^\s*(-?[0-9.]+(?:[eE][-+]?[0-9]+)?)", s.replace("​", ""))
    return float(m.group(1)) if m else None
for i, r in enumerate(new):
    if "Skip" in r[-1]:
        skip += 1; continue
    o, src = ref[i]
    if r[3:] == o[3:]:
        same += 1; continue
    rel = 0.0
    for a, b in zip(r[3:-1], o[3:-1]):
        x, y = num(a), num(b)
        if x is not None and y is not None and x != y:
            rel = max(rel, abs(x - y) / max(abs(y), 1e-30))
    diffs.append((rel, i, r, o, src))
print(f"compared {len(new) - skip}: identical {same}, differing {len(diffs)}, skipped {skip}")
big = [d for d in diffs if d[0] > 1e-3 or d[2][-1] != d[3][-1]]
print(f"differing by more than 0.1 % or in status: {len(big)}; largest relative change of the rest: "
      f"{max([d[0] for d in diffs if d not in big], default=0):.2e}")
for rel, i, r, o, src in sorted(big, key=lambda d: d[1]):
    print(f"#{i} [{group_of[i]}] {r[0]} (rel {rel:.2%}, ref {src})\n   ref: {' | '.join(o[3:])}\n   new: {' | '.join(r[3:])}")
