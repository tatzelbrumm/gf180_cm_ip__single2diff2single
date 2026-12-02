#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Report of the matched-variation exploration (task item 5): one table per corner set (macro quantities against
the overall result) from macros/slot_16/verification/acceptance/matched/results/<model>/.

    matched_report.py [--model behav]   ->  docs/migration/g1-test-decks/MATCHED_VARIATION_<model>.md
"""
import argparse
import glob
import os

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DECK = "macros/slot_16/verification/acceptance/matched"
# overall limits (docs/SPEC.md); key: (min, max)
LIM = {"Gain_s2d": (1.99, 2.01), "f3dB_s2d": (1e6, None), "PM_s2d": (60, None), "Gain_d2s": (0.49, 0.51),
       "PM_d2s": (60, None), "IqP": (150e-6, 300e-6), "Gain_rt": (0.975, 1.025), "f3dB_rt": (0.64e6, None),
       "Err_rt": (None, 6.5e-3)}
MACRO = ["Iref", "IR", "Vcm", "Vref", "f3dB_s2d", "Swing_s2d", "PM_s2d", "Iq_s2d", "PM_d2s", "IqP", "Iq_d2s",
         "Hdrm_s2d"]
ORDER = ["matched_params", "const5u_params", "matched_3v0_params", "mm_params", "broken_refss_padff_params",
         "broken_refff_padss_params", "broken_temp_params", "broken_supply_params"]


def read(md):
    rows, head = [], None
    for line in open(md):
        if not line.startswith("|") or line.startswith("| :"):
            continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if head is None:
            head = c
        else:
            rows.append(dict(zip(head, c)))
    return head, rows


def f(x):
    try:
        return float(x)
    except ValueError:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="behav")
    a = ap.parse_args()
    pdir = os.path.join(REPO, DECK, "results", a.model, "parameters")
    out = [f"# Matched-variation exploration, model `{a.model}`", "",
           f"Written by `python3 scripts/acceptance/matched_report.py --model {a.model}` from "
           f"`{DECK}/results/{a.model}/parameters/*.md` (every run with its conditions). Overall limits from "
           "docs/SPEC.md: " + ", ".join(f"{k} {v[0] if v[0] is not None else ''}..{v[1] if v[1] is not None else ''}"
                                         for k, v in LIM.items()) + ".", ""]
    for name in ORDER:
        md = os.path.join(pdir, name + ".md")
        if not os.path.isfile(md):
            continue
        head, rows = read(md)
        conds = [h for h in head[1:] if h not in MACRO and h not in LIM and h not in ("Gain_rt",)]
        conds = [h for h in head[1:head.index("Iref")]]
        if rows and any(str(v).startswith("[") for v in rows[0].values()):
            out += [f"## {name}", "", "Iterations collated by CACE (one row of lists): see the parameter file; "
                    "the behavioural models carry no mismatch, so every iteration is identical.", ""]
            continue
        fails = []
        for r in rows:
            bad = [k for k, (lo, hi) in LIM.items() if f(r.get(k, "")) is None
                   or (lo is not None and f(r[k]) < lo) or (hi is not None and f(r[k]) > hi)]
            if bad:
                fails.append((r, bad))
        out += [f"## {name}", "", f"{len(rows)} runs, overall limits failed in {len(fails)}.", "",
                "| Quantity | min | max | spread (max-min)/mean |", "| --- | ---: | ---: | ---: |"]
        for q in MACRO + list(LIM):
            vals = [f(r.get(q, "")) for r in rows if f(r.get(q, "")) is not None]
            if not vals or q in MACRO and q in LIM and MACRO.index(q) < 0:
                continue
            mean = sum(vals) / len(vals)
            sp = f"{100 * (max(vals) - min(vals)) / abs(mean):.1f} %" if mean else "n/a"
            out.append(f"| {q}{' (limited)' if q in LIM else ''} | {min(vals):.4g} | {max(vals):.4g} | {sp} |")
        if fails:
            out += ["", "Runs that fail an overall limit (conditions; failed quantities with value):", ""]
            for r, bad in fails[:24]:
                c = ", ".join(f"{h} {r[h]}" for h in conds)
                out.append(f"- {c}: " + ", ".join(f"{b} {r.get(b)}" for b in bad) + f"; Iref {r['Iref']}, IR {r['IR']}, "
                           f"Vref {r['Vref']}, Hdrm_s2d {r['Hdrm_s2d']}")
            if len(fails) > 24:
                out.append(f"- ... and {len(fails) - 24} more (see the parameter file)")
        out.append("")
    dst = os.path.join(REPO, "docs", "migration", "g1-test-decks", f"MATCHED_VARIATION_{a.model}.md")
    open(dst, "w").write("\n".join(out) + "\n")
    print("wrote", os.path.relpath(dst, REPO))


if __name__ == "__main__":
    main()
