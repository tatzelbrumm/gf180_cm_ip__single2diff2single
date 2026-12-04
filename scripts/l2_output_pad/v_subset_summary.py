#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task V row 3, REPRESENTATIVE SUBSET (owner, 4 Dec): every case of gf180mcu_IOPadDiff2Single_subset.yaml with its
schematic and rcx value side by side, the limit and the verdict (run_v_subset.sh results).

  schematic  design (ac, static) / schq (tran, thd, enable: Miller caps in charge form)
  rcx        rcx (ac, static)    / rcxq (tran, thd, enable)

    python3 scripts/l2_output_pad/v_subset_summary.py  ->  verification/cace/results/SUBSET_RESULTS.md
"""
import os
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v_summary as V  # noqa: E402
import make_v_deck as M  # noqa: E402

PART = {"ac_load_params": "sub_ac", "ac_1nF_params": "sub_ac", "ac_params": "sub_ac", "tran_params": "sub_tr",
        "thd_params": "sub_tr", "enable_3v3_params": "sub_tr", "enable_5v0_params": "sub_tr"}
VIEW = {"schematic": ("schq", "design"), "rcx": ("rcxq", "rcx")}
SWEPT = ("cload", "rload", "pdstate", "vpad_rel")
# known deviations accepted by the owner (the limit stays): (entry, measure) -> note
KNOWN = {("ac_load_params__WM", "Peak_dB"): "known deviation, owner 4 Dec (LIMIT_CHANGES.md, migration 5e742513)"}


def model(view, g):
    q, p = VIEW[view]
    return q if PART.get(g) == "sub_tr" else p


def main():
    sub = yaml.safe_load(open(os.path.join(V.D, "gf180mcu_IOPadDiff2Single_subset.yaml")))["parameters"]
    out = ["# Representative subset: results per case, schematic vs rcx (task V row 3)", "",
           "Owner, 4 Dec: representative subset instead of the full grid (`../SUBSET.md`: the cases and why). Made by "
           "`python3 scripts/l2_output_pad/v_subset_summary.py` from `results/<model>_<part>/parameters/`. "
           "Schematic = `design` / `schq`, rcx = `rcx` / `rcxq` (the delivered extraction); tran, thd and enable with the "
           "Miller caps in charge form (`../README.md`). Values in the deck's units. FAIL = outside the SPEC limit; "
           "'-' = no value (the simulation or the measure gave none).", "",
           "| entry | case | measure | unit | limit | schematic | rcx | verdict |",
           "| --- | --- | --- | --- | --- | ---: | ---: | --- |"]
    n = dict(values=0, fail=0, nov=0)
    fails = []
    for g, cs, conds, why in M.SUBSET:
        e = f"{g}__{cs}"
        spec = sub[e]["spec"]
        tabs = {}
        for view in VIEW:
            f = os.path.join(V.RES, f"{model(view, g)}_{PART.get(g, 'sub_static')}", "parameters", f"{e}.md")
            tabs[view] = V.table(f) if os.path.isfile(f) else None
        ncase = max((len(t) for t in tabs.values() if t), default=0)
        for i in range(max(ncase, 1)):
            rs = {v: (t[i] if t and i < len(t) else None) for v, t in tabs.items()}
            ref = rs["rcx"] or rs["schematic"] or {}
            case = ", ".join(f"{k} {ref[k]}" for k in SWEPT if k in ref) or "-"
            for meas, s in spec.items():
                k = V.SCALE.get(s.get("unit", ""), 1.0)
                lo, hi = V.limit(s, "minimum"), V.limit(s, "maximum")
                lim = (f">= {lo:g}" if lo is not None else "") + (" " if lo is not None and hi is not None else "") + \
                      (f"<= {hi:g}" if hi is not None else "") or "none"
                cells, verdict = [], []
                for view in VIEW:
                    x = V.num(rs[view].get(meas)) if rs[view] else None
                    if rs[view] is None:
                        cells.append("not run")
                        continue
                    n["values"] += 1
                    if x is None:
                        n["nov"] += 1
                        cells.append("-")
                        verdict.append(f"{view}: no value")
                        continue
                    x *= k
                    cells.append(f"{x:.4g}")
                    if (lo is not None and x < lo) or (hi is not None and x > hi):
                        n["fail"] += 1
                        kn = KNOWN.get((e, meas))
                        verdict.append(f"{view} FAIL" + (f" ({kn})" if kn else ""))
                        fails.append(f"{e} ({case}) {meas} = {x:.4g} {s.get('unit', '')} on {view} (limit {lim})"
                                     + (f": FAIL, {kn}" if kn else ""))
                out.append(f"| `{e}` | {case} | {meas} | {s.get('unit', '')} | {lim} | {cells[0]} | {cells[1]} | "
                           f"{'; '.join(verdict) or 'pass'} |")
    head = [f"**{n['values']} measure values (both views), {n['fail']} outside the limits, {n['nov']} without a "
            "value.**", ""] + ([f"- FAIL: {f}" for f in fails] + [""] if fails else [])
    open(os.path.join(V.RES, "SUBSET_RESULTS.md"), "w").write("\n".join(out[:4] + head + out[4:]) + "\n")
    print("\n".join(head))


if __name__ == "__main__":
    main()
