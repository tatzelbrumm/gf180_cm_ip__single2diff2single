#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task V row 3: stability against the load (a design-review question, coordinator 4 Dec): phase margin, peaking and
-3 dB bandwidth per load (cload, rload) from ac_load_params, ac_1nF_params and ac_params, over the joint corners and
supplies; per load the worst case with its conditions and the range.

    python3 scripts/l2_output_pad/v_load_table.py <model> [<model> ...]     (e.g. rcx design)
      -> macros/gf180mcu_IOPadDiff2Single/verification/cace/results/<model>_acload/LOAD_TABLE.md
"""
import collections
import os
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v_summary as V  # noqa: E402

GROUPS = ("ac_load_params", "ac_1nF_params", "ac_params")
MEAS = (("PM_eq", "°", "min"), ("Peak_dB", "dB", "max"), ("f3dB", "MHz", "min"))


def fmt_c(c):
    c = float(c)
    return f"{c * 1e12:g} pF" if c < 1e-9 else f"{c * 1e9:g} nF"


def fmt_r(r):
    r = float(r)
    return "open (1 GOhm)" if r >= 1e8 else f"{r / 1e3:g} kOhm"


def main():
    ds = yaml.safe_load(open(os.path.join(V.D, "gf180mcu_IOPadDiff2Single.yaml")))
    dflt = {k: v.get("typical") for k, v in ds["default_conditions"].items()}
    part = os.environ.get("PART", "acload")      # results/<model>_<part>/ (sub_ac for the representative subset)
    sf = os.path.join(V.D, "gf180mcu_IOPadDiff2Single_subset.yaml")
    sub = yaml.safe_load(open(sf))["parameters"] if os.path.isfile(sf) else {}
    for model in sys.argv[1:]:
        res = os.path.join(V.RES, f"{model}_{part}")
        rows = collections.defaultdict(list)
        pdir = os.path.join(res, "parameters")
        files = sorted(os.listdir(pdir)) if os.path.isdir(pdir) else []
        for fn in files:
            g = fn[:-3].split("__")[0]
            if g not in GROUPS:
                continue
            f = os.path.join(pdir, fn)
            # a condition with one value is no column of CACE's table: take it from the deck entry, else the default
            pc = sub.get(fn[:-3], ds["parameters"].get(fn[:-3], {})).get("conditions", {})
            one = {k: (v["enumerate"][0] if len(v.get("enumerate", [])) == 1 else v["typical"]) for k, v in pc.items()
                   if len(v.get("enumerate", [])) == 1 or ("enumerate" not in v and "typical" in v)}
            for r in V.table(f):
                cl = r.get("cload", one.get("cload", dflt.get("cload")))
                rl = r.get("rload", one.get("rload", dflt.get("rload")))
                rows[(float(cl), float(rl))].append((fn[:-3], r))
        out = [f"# Stability against the load, model `{model}`, part `{part}` (task V row 3)", "",
               "Made by `python3 scripts/l2_output_pad/v_load_table.py " + model + "` from the per-case tables of "
               f"`results/{model}_{part}/parameters/` (ac_load_params, ac_1nF_params, ac_params). Each load over the "
               "corners of that part (the subset: SUBSET.md) and the groups' supplies. "
               "Limits (SPEC.md): PM_eq >= 60 deg (ac_params, 1 kOhm and 100 pF); peaking <= 4 dB (ac_load) / <= 1 dB "
               "(ac_params); f3dB >= 1 MHz. 'no value' = the measure gave none.", "",
               "| cload | rload | cases | PM_eq min (deg) | PM_eq max | Peak max (dB) | f3dB min (MHz) | f3dB max | "
               "no value | worst PM case |", "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]
        for (cl, rl) in sorted(rows):
            rr = rows[(cl, rl)]
            vals = {}
            nov = 0
            for m, unit, _ in MEAS:
                k = V.SCALE.get(unit, 1.0)
                v = [(V.num(r.get(m)), g, r) for g, r in rr]
                nov = max(nov, sum(1 for x in v if x[0] is None))
                vals[m] = [(x * k, g, r) for x, g, r in v if x is not None]
            pm = vals["PM_eq"]
            w = min(pm, key=lambda x: x[0]) if pm else None
            wc = (f"{w[1].replace('_params', '')}: " + ", ".join(f"{c} {w[2][c]}" for c in w[2]
                  if c in ("corner_mos", "corner_r", "temp", "vdd"))) if w else ""
            f = lambda m, fn: f"{fn(x[0] for x in vals[m]):.3g}" if vals[m] else "-"  # noqa: E731
            out.append(f"| {fmt_c(cl)} | {fmt_r(rl)} | {len(rr)} | {f('PM_eq', min)} | {f('PM_eq', max)} | "
                       f"{f('Peak_dB', max)} | {f('f3dB', min)} | {f('f3dB', max)} | {nov} | {wc} |")
        os.makedirs(res, exist_ok=True)
        open(os.path.join(res, "LOAD_TABLE.md"), "w").write("\n".join(out) + "\n")
        print("\n".join(out))


if __name__ == "__main__":
    main()
