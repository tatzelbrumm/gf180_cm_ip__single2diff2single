#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Worst cases of a round-trip deck run, from the per-parameter tables CACE wrote (results/<run>/parameters/*.md)
and the limits of the deck. Writes results/<run>/WORST_CASES.md.

    python3 worst_cases.py [RUN]          (RUN: the results folder name, default design)

Per quantity, over the runs on the working operating point (OPok 1): fails against the deck's limits, min and max with
the conditions of each. Runs with OPok 0 (ngspice found no operating point; every result the failing placeholder) count as not run. Runs with
OPok -1 (the slot reference in its zero-current state) are listed separately with their conditions: they are results of
the deck, but not of the working circuit.
"""
import glob
import os
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
# the CACE tables hold the values as ngspice wrote them (SI units); the deck limits are in the spec units
SCALE = {"mV": 1e3, "uA": 1e6, "MHz": 1e-6}


def table(path):
    rows = [l.strip().strip("|").split("|") for l in open(path) if l.startswith("| run")
            or (l.startswith("| run_"))]
    head = [h.strip() for h in rows[0]]
    return head, [[c.strip() for c in r] for r in rows[1:]]


def num(s):
    try:
        return float(s)
    except ValueError:
        return None


def main():
    run = sys.argv[1] if len(sys.argv) > 1 else "design"
    ds = yaml.safe_load(open(os.path.join(HERE, "gf180_cm_ip__single2diff2single.yaml")))
    out = [f"# Worst cases, results/{run}", "",
           "From the CACE tables in `parameters/` and the limits of the deck (`worst_cases.py`), values converted to the "
           "deck's units. OPok 1: working operating point; 0: no operating point (not run); -1 / -2: the slot reference in its "
           "zero-current state at the op / during the analysis (listed below).", "",
           "| Group | Quantity | Limit | Runs (working op) | Not run (no op) | Zero-current state | Measure failed (working op) | Fail (working op) | Min (conditions) | Max (conditions) |",
           "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |"]
    dead = []
    for pname, p in ds["parameters"].items():
        # full grid: <group>.md; subset (run_deck --cases): one table per case, <group>__<id>.md
        fs = sorted(glob.glob(os.path.join(HERE, "results", run, "parameters", pname + ".md")) +
                    glob.glob(os.path.join(HERE, "results", run, "parameters", pname + "__*.md")))
        if not fs:
            out.append(f"| {pname} | (no table) | | | | | | | | |")
            continue
        head, rows = table(fs[0])
        head = head + ["case"]
        rows = [r + [os.path.basename(fs[0])[:-3].partition("__")[2]] for r in rows]
        for f in fs[1:]:
            h2, r2 = table(f)
            rows += [[dict(zip(h2, r)).get(h, "") for h in head[:-1]] + [os.path.basename(f)[:-3].partition("__")[2]]
                     for r in r2]
        conds = [h for h in head[1:] if h in p.get("conditions", {}) or h in ds["default_conditions"]]
        for q, s in p["spec"].items():
            if q not in head:
                continue
            i = head.index(q)
            mn = s.get("minimum", {}).get("value", "any")
            mx = s.get("maximum", {}).get("value", "any")
            unit = s.get("unit", "")
            vals = []
            nrun = ndead = nmf = 0
            for r in rows:
                v = num(r[i])
                ok = num(r[head.index("OPok")]) if "OPok" in head else 1
                c = ", ".join(f"{h} {r[head.index(h)]}" for h in conds)
                if r[-1]:
                    c = (f"case {r[-1]}, " + c).rstrip(", ")
                if v is None or ok == 0:
                    nrun += 1
                    continue
                if ok in (-1, -2):
                    ndead += 1
                    if q == "OPok":
                        dead.append(f"{pname}: {c} ({'op' if ok == -1 else 'during the analysis'})")
                    continue
                if v >= 9.98e9:
                    nmf += 1  # the deck's failing placeholder: the measure gave no single value
                    continue
                vals.append((v * SCALE.get(unit, 1), c))
            fail = nmf + sum(1 for v, _ in vals if (mn != "any" and v < mn) or (mx != "any" and v > mx))
            lim = f"{mn} ... {mx} {unit}".replace("any ... ", "<= ").replace(" ... any", " min").strip()
            if mn == "any" and mx == "any":
                lim = "none (reported)"
            lo = min(vals) if vals else (None, "")
            hi = max(vals) if vals else (None, "")
            if q == "OPok":
                continue
            out.append(f"| {pname} | {q} | {lim} | {len(vals)} | {nrun} | {ndead} | {nmf} | {fail} | "
                       f"{lo[0]:.6g} ({lo[1]}) | {hi[0]:.6g} ({hi[1]}) |" if vals else
                       f"| {pname} | {q} | {lim} | 0 | {nrun} | {ndead} | {nmf} | {nmf} | | |")
    out += ["", f"## Runs in the zero-current state ({len(dead)})", ""] + [f"- {d}" for d in dead]
    dst = os.path.join(HERE, "results", run, "WORST_CASES.md")
    open(dst, "w").write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
