#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Report of the task V subset deck (session l2-input-pad): one parameter block per case (<group>__S<nn>), several
views, each view one or more run_deck.py result folders (summary.md + parameters/<block>.md).

Writes markdown with
1. per view: cases run, rows pass / fail / not run;
2. per figure (group and spec entry): limits, and per view the worst case (value, case, conditions), pass / fail;
3. case by case: every row's value in every view, with its status.
Values are converted from the raw SI numbers of the per-run tables to the spec's unit.

usage: subset_report.py <deck.yaml> <label>=<dir>[,<dir>...] [<label>=<dir>...] [-o out.md]
"""
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worst_case import f, lim, scale, summary_rows, table  # noqa: E402


def load_view(deck, dirs):
    """{block: {"status": {var: st}, "row": {var: raw}, "conds": {...}}} merged over the dirs (a block run in one of them)"""
    out = {}
    for d in dirs:
        srows = summary_rows(os.path.join(d, "summary.md"))
        k = 0
        for block, p in deck["parameters"].items():
            pt = os.path.join(d, "parameters", block + ".md")
            head, rows = table(pt) if os.path.exists(pt) else ([], [])
            st = {}
            for var in p["spec"]:
                st[var] = srows[k]["st"] if k < len(srows) else "?"
                k += 1
            if rows:
                # single-valued conditions are not columns of CACE's table: take them from the deck
                conds = {c: (v.get("enumerate") or [v.get("typical")])[0] for c, v in p.get("conditions", {}).items()}
                out[block] = {"status": st, "row": rows[0], "conds": conds, "src": d}
        assert k == len(srows), (d, k, len(srows))
    return out


def val(spec, raw):
    v = f(raw)
    return None if v is None else v * scale(spec.get("unit", ""))


def fmt(v):
    return "-" if v is None else f"{v:.4g}"


def worst(spec, items):
    """items: [(value, case, conds)] -> the worst one by the spec's limits (no limit: largest |value|)"""
    lo, hi = lim(spec, "minimum"), lim(spec, "maximum")
    items = [t for t in items if t[0] is not None]
    if not items:
        return None
    if hi is not None and lo is None:
        return max(items, key=lambda t: t[0])
    if lo is not None and hi is None:
        return min(items, key=lambda t: t[0])
    if lo is not None and hi is not None:
        return min(items, key=lambda t: min(t[0] - lo, hi - t[0]))
    return max(items, key=lambda t: abs(t[0]))


def main():
    args = sys.argv[1:]
    out = None
    if "-o" in args:
        k = args.index("-o")
        out = args[k + 1]
        del args[k:k + 2]
    deck = yaml.safe_load(open(args[0]))
    views = []
    for a in args[1:]:
        lab, ds = a.split("=", 1)
        views.append((lab, load_view(deck, ds.split(","))))
    blocks = list(deck["parameters"])
    L = ["## 1. Counts per view", "", "| View | Cases run (of %d) | Rows pass | Rows fail | Rows not run |" % len(blocks),
         "| --- | ---: | ---: | ---: | ---: |"]
    for lab, v in views:
        c = {"Pass": 0, "Fail": 0}
        notrun = 0
        for b in blocks:
            for var in deck["parameters"][b]["spec"]:
                if b in v:
                    s = v[b]["status"][var]
                    c[s] = c.get(s, 0) + 1
                else:
                    notrun += 1
        other = {k: n for k, n in c.items() if k not in ("Pass", "Fail")}
        L.append(f"| {lab} | {len(v)} | {c['Pass']} | {c['Fail']} | {notrun}"
                 + (f" (+ status {other})" if other else "") + " |")
    # 2. per figure
    L += ["", "## 2. Worst case per figure", "",
          "| Group | Row | Unit | Min | Max | " + " | ".join(f"{lab}: worst (case: MOS/R/T/DVDD), pass / fail" for lab, _ in views) + " |",
          "| --- | --- | --- | ---: | ---: | " + " | ".join("---" for _ in views) + " |"]
    groups = {}
    for b in blocks:
        groups.setdefault(b.split("__")[0], []).append(b)
    for g, bs in groups.items():
        spec0 = deck["parameters"][bs[0]]["spec"]
        for var, spec in spec0.items():
            cells = []
            for lab, v in views:
                items, npass, nfail = [], 0, 0
                for b in bs:
                    if b in v:
                        st = v[b]["status"][var]
                        npass += st == "Pass"
                        nfail += st == "Fail"
                        items.append((val(spec, v[b]["row"].get(var)), b.split("__")[1], v[b]["conds"]))
                w = worst(spec, items)
                if not items:
                    cells.append("not run")
                elif w is None:
                    cells.append(f"no value ({len(items)} cases)")
                else:
                    cs = "/".join(str(w[2].get(k, "-")) for k in ("corner_mos", "corner_r", "temp", "vdd"))
                    cells.append(f"{fmt(w[0])} ({w[1]}: {cs}), {npass} / {nfail}")
            disp = spec.get("display", var).split(" ", 1)[-1] if spec.get("display", "").startswith("S") else spec.get("display", var)
            L.append(f"| {g} | {disp} | {spec.get('unit', '')} | {fmt(lim(spec, 'minimum'))} | {fmt(lim(spec, 'maximum'))} | "
                     + " | ".join(cells) + " |")
    # 3. case by case
    L += ["", "## 3. Case by case", "",
          "| Case | Row | Unit | Min | Max | " + " | ".join(lab for lab, _ in views) + " |",
          "| --- | --- | --- | ---: | ---: | " + " | ".join("---:" for _ in views) + " |"]
    for b in blocks:
        for var, spec in deck["parameters"][b]["spec"].items():
            cells = []
            for lab, v in views:
                if b not in v:
                    cells.append("not run")
                    continue
                st = v[b]["status"][var]
                x = val(spec, v[b]["row"].get(var))
                cells.append(f"{fmt(x)}" + (" **Fail**" if st == "Fail" else ""))
            disp = spec.get("display", var)
            L.append(f"| {b.split('__')[1]} | {disp.split(' ', 1)[-1]} | {spec.get('unit', '')} | {fmt(lim(spec, 'minimum'))} | "
                     f"{fmt(lim(spec, 'maximum'))} | " + " | ".join(cells) + " |")
    txt = "\n".join(L) + "\n"
    if out:
        open(out, "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
