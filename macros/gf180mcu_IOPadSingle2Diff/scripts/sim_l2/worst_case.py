#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Worst case of every row of a CACE run, with its conditions (session l2-input-pad, task V).

Reads the deck yaml, <results>/summary.md (CACE's table: status, min / typ / max) and <results>/parameters/<group>.md
(run_deck.py's copies of CACE's per-run tables: conditions and raw SI values of every run). For each row (a spec
entry of a parameter group, in deck order) it picks the worst run:
- max limit only: the largest value; min limit only: the smallest; both: the smallest margin to either limit;
- no limit ("any"): the run of the largest |value| (reported, not judged).
Prints a markdown table; with a third argument, writes it there, plus counts.

usage: worst_case.py <deck.yaml> <results dir> [out.md]
"""
import math
import os
import sys

import yaml

PREFIX = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "µ": 1e-6, "m": 1e-3, "k": 1e3, "M": 1e6, "G": 1e9}
BASE = ("V", "A", "Hz", "s", "F", "V/rtHz", "Ohm", "W")


def scale(unit):
    """factor from the raw SI value of the table to the display unit of the spec"""
    if not unit:
        return 1.0
    if unit in BASE:
        return 1.0
    if unit[0] in PREFIX and unit[1:] in BASE:
        return 1.0 / PREFIX[unit[0]]
    return 1.0                                  # dB, deg, %, unitless


def lim(spec, key):
    v = (spec.get(key) or {}).get("value", "any")
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def summary_rows(path):
    out = []
    for line in open(path):
        if line.startswith("| ") and not line.startswith("| :") and "Parameter" not in line:
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) >= 10:
                out.append(dict(name=c[0], res=c[2], minv=c[4], typv=c[6], maxv=c[8], st=c[9].split()[0] if c[9].split() else c[9]))
    return out


def table(path):
    rows, head = [], None
    for line in open(path):
        if not line.startswith("|") or line.startswith("| :"):
            continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if head is None:
            head = c
        else:
            rows.append(dict(zip(head, c)))
    return head or [], rows


def f(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def fmt(v):
    return "-" if v is None else f"{v:.4g}"


def main():
    deck, res = sys.argv[1], sys.argv[2]
    d = yaml.safe_load(open(deck))
    srows = summary_rows(os.path.join(res, "summary.md"))
    L = ["| Group | Row | Unit | Min limit | Max limit | Status | Worst value | Worst case (run, conditions) | Runs |",
         "| --- | --- | --- | ---: | ---: | --- | ---: | --- | ---: |"]
    k = 0
    counts, runs_total = {}, 0
    for gname, g in d["parameters"].items():
        pt = os.path.join(res, "parameters", gname + ".md")
        head, rows = table(pt) if os.path.exists(pt) else ([], [])
        runs_total += len(rows)
        conds = [h for h in head if h in g.get("conditions", {})]
        for var, spec in g["spec"].items():
            s = srows[k] if k < len(srows) else None
            k += 1
            st = s["st"] if s else "?"
            counts[st] = counts.get(st, 0) + 1
            if st == "Skip" or not rows:
                continue
            unit = spec.get("unit", "")
            fac = scale(unit)
            lo, hi = lim(spec, "minimum"), lim(spec, "maximum")
            vals = [(f(r.get(var)), r) for r in rows]
            good = [(v * fac, r) for v, r in vals if v is not None]
            nbad = len(vals) - len(good)
            if not good:
                L.append(f"| {gname} | {spec.get('display', var)} | {unit} | {fmt(lo)} | {fmt(hi)} | {st} | - | no value in {len(vals)} runs | {len(vals)} |")
                continue
            if hi is not None and lo is None:
                v, r = max(good, key=lambda t: t[0])
            elif lo is not None and hi is None:
                v, r = min(good, key=lambda t: t[0])
            elif lo is not None and hi is not None:
                v, r = min(good, key=lambda t: min(t[0] - lo, hi - t[0]))
            else:
                v, r = max(good, key=lambda t: abs(t[0]))
            cs = ", ".join(f"{c} {r[c]}" for c in conds)
            extra = f"; {nbad} runs without a value" if nbad else ""
            L.append(f"| {gname} | {spec.get('display', var)} | {unit} | {fmt(lo)} | {fmt(hi)} | {st} | {v:.4g} | "
                     f"{r.get('run', '?')}: {cs}{extra} | {len(vals)} |")
    assert k == len(srows), (k, len(srows))
    txt = (f"Rows: {k}; status counts {counts}; runs in the per-parameter tables: {runs_total}.\n\n" + "\n".join(L) + "\n")
    print(txt)
    if len(sys.argv) > 3:
        open(sys.argv[3], "w").write(txt)


if __name__ == "__main__":
    main()
