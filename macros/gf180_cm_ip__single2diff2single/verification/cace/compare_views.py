#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Case-by-case comparison of two runs of the round-trip deck on the same case list (run_deck --cases), e.g. the
schematic and the rcx view of the representative subset. Writes results/COMPARE_<a>_vs_<b>.md.

    python3 compare_views.py design_subset rcx_subset
"""
import glob
import os
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
SCALE = {"mV": 1e3, "uA": 1e6, "MHz": 1e-6}


def rows(run):
    out = {}
    for f in glob.glob(os.path.join(HERE, "results", run, "parameters", "*__*.md")):
        lines = [l.strip().strip("|").split("|") for l in open(f) if l.startswith("| run")]
        head = [h.strip() for h in lines[0]]
        for r in lines[1:]:
            out[os.path.basename(f)[:-3]] = dict(zip(head, [c.strip() for c in r]))
    return out


def fmt(v, unit):
    try:
        x = float(v)
    except ValueError:
        return v or "-"
    if x >= 9.98e9:
        return "failed"
    return f"{x * SCALE.get(unit, 1):.4g}"


def main():
    a, b = sys.argv[1], sys.argv[2]
    ds = yaml.safe_load(open(os.path.join(HERE, "gf180_cm_ip__single2diff2single.yaml")))
    cases = {f"{c['group']}__{c['id']}": c for c in yaml.safe_load(open(os.path.join(HERE, "subset.yaml")))}
    ra, rb = rows(a), rows(b)
    out = [f"# {a} vs {b}, case by case", "",
           "Values in the deck's units; 'failed' = the deck's placeholder (no value). OPok: 1 working op, -1 zero-current "
           "state at the op, -2 the analysis left it, 0 no op.", ""]
    for g, p in ds["parameters"].items():
        qs = list(p["spec"])
        out += [f"## {g}", "", "| Case | Conditions | Quantity | Limit | " + a + " | " + b + " |",
                "| --- | --- | --- | --- | ---: | ---: |"]
        for k, c in cases.items():
            if c["group"] != g:
                continue
            cond = ", ".join(f"{x} {y}" for x, y in c["conditions"].items())
            for q in qs:
                s = p["spec"][q]
                u = s.get("unit", "")
                mn, mx = s["minimum"]["value"], s["maximum"]["value"]
                lim = "" if mn == mx == "any" else f"{'' if mn == 'any' else mn} ... {'' if mx == 'any' else mx} {u}"
                out.append(f"| {c['id']} | {cond} | {q} | {lim} | {fmt(ra.get(k, {}).get(q, ''), u)} | "
                           f"{fmt(rb.get(k, {}).get(q, ''), u)} |")
                cond = ""
        out.append("")
    dst = os.path.join(HERE, "results", f"COMPARE_{a}_vs_{b}.md")
    open(dst, "w").write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
