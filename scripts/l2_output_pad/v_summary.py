#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task V row 3: summary of the output pad deck runs (run_v_deck.sh) per view, from the per-case tables CACE wrote
(results/<model>_<tag>/parameters/<group>.md) and the deck's limits:

  schematic  schq (tran, thd, enable)  + design (all other groups)
  rcx        rcxq (tran, thd, enable)  + rcx    (all other groups)

For every measure: cases with a value, cases without one (simulation or measure failed), cases outside the limits,
and the worst case with its conditions (the value with the least margin to a limit; without a limit, the extremes).
Writes macros/gf180mcu_IOPadDiff2Single/verification/cace/results/V_SUMMARY.md.

    python3 scripts/l2_output_pad/v_summary.py
"""
import math
import os
import re

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
D = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "verification", "cace")
RES = os.path.join(D, "results")
TRANSIENT = {"tran_params": "tran", "thd_params": "thd", "enable_3v3_params": "enable", "enable_5v0_params": "enable"}
TAG = {"dc_3v3_params": "dc", "dc_3v0_params": "dc", "dc_5v0_params": "dc", "dc_iref_params": "dc", "range_params": "dc",
       "mm_params": "dc", "ac_params": "acload", "ac_load_params": "acload", "ac_1nF_params": "acload",
       "noise_params": "noise",
       "drive_3v3_params": "drive", "drive_5v0_params": "drive", "fault_params": "drive", "pd_3v3_params": "pd",
       "pd_5v0_params": "pd", "track_ideal_3v3_params": "track", "track_ref_3v3_params": "track",
       "track_ideal_5v0_params": "track", "track_ref_5v0_params": "track"} | TRANSIENT
VIEWS = {"schematic": ("schq", "design"), "rcx": ("rcxq", "rcx")}
# display unit -> factor from the SI value in the data files (CACE scales by the unit's prefix)
SCALE = {"mV": 1e3, "uV": 1e6, "nV/rtHz": 1e9, "uA": 1e6, "nA": 1e9, "mA": 1e3, "us": 1e6, "V/us": 1e-6, "MHz": 1e-6}


def limit(spec, key):
    v = spec.get(key, {})
    v = v.get("value") if isinstance(v, dict) else v
    return None if v in (None, "any") else float(v)


def table(path):
    """[(conditions dict, {measure: value or None})] from a CACE simulation_summary.md."""
    rows, head = [], None
    for line in open(path):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if head is None:
            head = cells
            continue
        if set(cells[0]) <= set(":- "):
            continue
        rows.append(dict(zip(head, cells)))
    return rows


def num(s):
    try:
        x = float(s)
        return None if math.isnan(x) else x
    except (TypeError, ValueError):
        return None


def main():
    ds = yaml.safe_load(open(os.path.join(D, "gf180mcu_IOPadDiff2Single.yaml")))
    out = ["# Output pad as delivered, deck results per view (task V, row 3)", "",
           "Made by `python3 scripts/l2_output_pad/v_summary.py` from `results/<model>_<tag>/parameters/*.md`. "
           "Schematic = `schq` (tran, thd, enable; Miller caps in charge form) + `design` (other groups, PDK caps); "
           "rcx = `rcxq` + `rcx` (the delivered extraction). Values in the deck's units; 'no value' = the simulation "
           "or the measure gave none (counted, never treated as a pass).", ""]
    totals = {}
    for view, (mq, mp) in VIEWS.items():
        out += [f"## {view}", "", "| group | measure | unit | limits | cases | no value | outside | worst case | conditions of the worst case |",
                "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |"]
        tot = dict(cases=0, nov=0, out=0, groups_run=0, groups_missing=[])
        for g, p in ds["parameters"].items():
            model = mq if g in TRANSIENT else mp
            f = os.path.join(RES, f"{model}_{TAG[g]}", "parameters", f"{g}.md")
            if not os.path.isfile(f):
                tot["groups_missing"].append(g)
                out.append(f"| {g} | (not run) | | | | | | | |")
                continue
            tot["groups_run"] += 1
            rows = table(f)
            conds = [k for k in rows[0] if k != "run" and k not in p["spec"]] if rows else []
            for meas, spec in p["spec"].items():
                unit = spec.get("unit", "")
                k = SCALE.get(unit, 1.0)
                lo, hi = limit(spec, "minimum"), limit(spec, "maximum")
                vals = [(num(r.get(meas)), r) for r in rows]
                have = [(v * k, r) for v, r in vals if v is not None]
                nov = len(vals) - len(have)
                outside = [x for x in have if (lo is not None and x[0] < lo) or (hi is not None and x[0] > hi)]
                if have:
                    if lo is not None or hi is not None:
                        def margin(x):
                            m = []
                            if lo is not None:
                                m.append(x[0] - lo)
                            if hi is not None:
                                m.append(hi - x[0])
                            return min(m)
                        w = min(have, key=margin)
                        worst = f"{w[0]:.4g}"
                        wc = ", ".join(f"{c} {w[1][c]}" for c in conds)
                    else:
                        a, b = min(have, key=lambda x: x[0]), max(have, key=lambda x: x[0])
                        worst = f"{a[0]:.4g} .. {b[0]:.4g}"
                        wc = "min: " + ", ".join(f"{c} {a[1][c]}" for c in conds) + "; max: " + \
                             ", ".join(f"{c} {b[1][c]}" for c in conds)
                else:
                    worst, wc = "-", ""
                lim = (f">= {lo:g}" if lo is not None else "") + (" " if lo is not None and hi is not None else "") + \
                      (f"<= {hi:g}" if hi is not None else "") or "none (reported)"
                tot["cases"] += len(vals)
                tot["nov"] += nov
                tot["out"] += len(outside)
                out.append(f"| {g} | {meas} | {unit} | {lim} | {len(vals)} | {nov} | {len(outside)} | {worst} | {wc} |")
        out += ["", f"**{view}:** {tot['groups_run']} of {len(ds['parameters'])} groups run; "
                f"{tot['cases']} measure values expected, {tot['nov']} without a value, {tot['out']} outside the limits."
                + (f" Not run: {', '.join(tot['groups_missing'])}." if tot["groups_missing"] else ""), ""]
        totals[view] = tot
    open(os.path.join(RES, "V_SUMMARY.md"), "w").write("\n".join(out) + "\n")
    for v, t in totals.items():
        print(f"{v}: groups {t['groups_run']}, values {t['cases']}, no value {t['nov']}, outside {t['out']}, "
              f"not run {t['groups_missing']}")


if __name__ == "__main__":
    main()
