#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task V deck of the input pad (session l2-input-pad; docs/launch/V_gaps_TASK.md rows 1 and 2): the acceptance deck
of g1-test-decks (../acceptance/gf180mcu_IOPadSingle2Diff.yaml, the current definitions: INL over u = +-0.35 V,
v_cm 1.12 V, input range, settling, enable time, ...) with every non-Monte-Carlo parameter at the full joint corners
of the task: corner_mos typical ff ss sf fs TIMES corner_r typical ff ss, temperature -40 27 125 C. Supplies, limits
and all other conditions are the acceptance deck's (= docs/SPEC.md). The Monte Carlo groups (mm_params,
ac_mm_params) stay as they are (typical corner, mismatch on).

Writes gf180mcu_IOPadSingle2Diff.yaml next to this file and copies the acceptance deck's xschem testbench schematics
(templates/*.sch and their sources templates/src/) and design_top.txt here, byte for byte. The header of the yaml
names the git blobs of the inputs.

Views (the same deck, scripts/acceptance/run_deck.py):
  schematic  --model design   the migration schematic s2d_sys (design_top.txt), which LVS-matches the delivered files
  rcx        --model rcx      models/gf180mcu_IOPadSingle2Diff_rcx.spice (scripts/sim_l2/split_rcx_model.py): the
                              delivered pad part and the delivered s2d_slot, both extracted with R and C

usage: gen_cace_deck.py
"""
import glob
import os
import shutil
import subprocess

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ACC = os.path.normpath(os.path.join(HERE, "..", "acceptance"))
SRC = os.path.join(ACC, "gf180mcu_IOPadSingle2Diff.yaml")
OUT = os.path.join(HERE, "gf180mcu_IOPadSingle2Diff.yaml")
FULL = {"corner_mos": ["typical", "ff", "ss", "sf", "fs"], "corner_r": ["typical", "ff", "ss"], "temp": [-40, 27, 125]}


def blob(path):
    r = subprocess.run(["git", "-C", HERE, "log", "-1", "--format=%h", "--", path], capture_output=True, text=True)
    b = subprocess.run(["git", "-C", HERE, "hash-object", path], capture_output=True, text=True)
    return f"{os.path.relpath(path, os.path.join(HERE, '../../../..'))} (last commit {r.stdout.strip() or '-'}, blob {b.stdout.strip()[:12]})"


def ncases(conds):
    n = 1
    for v in conds.values():
        if "enumerate" in v:
            n *= len(v["enumerate"])
        elif "minimum" in v and "maximum" in v:
            n *= int(round((v["maximum"] - v["minimum"]) / (v.get("step") if isinstance(v.get("step"), (int, float)) else 1))) + 1
    return n


def main():
    d = yaml.safe_load(open(SRC))
    d["description"] = ("Input pad: single-ended in, differential out (gain 2, output common mode vcm), task V deck: "
                        "the acceptance deck at full joint corners, views schematic and rcx")
    d["authorship"]["creation_date"] = "December 4, 2026"
    d["paths"] = {"root": "../..", "schematic": "schematic/xschem", "netlist": "verification/cace/netlist",
                  "templates": "verification/cace/templates", "documentation": "verification/cace/_docs",
                  "runs": "verification/cace/runs"}
    rows = []
    for name, p in d["parameters"].items():
        conds = p.setdefault("conditions", {})
        before = ncases(conds)
        if "iterations" not in conds and "mismatch" not in conds:
            for c, vals in FULL.items():
                conds[c] = {"enumerate": list(vals)}
        rows.append((name, before, ncases(conds)))
    head = [
        "# SPDX-FileCopyrightText: 2026 Christoph Maier",
        "# SPDX-License-Identifier: Apache-2.0",
        "#--------------------------------------------------------------",
        "# Task V deck: gf180mcu_IOPadSingle2Diff (input pad), written by gen_cace_deck.py next to this file",
        "# (session l2-input-pad); edit the generator, not this file.",
        "#--------------------------------------------------------------",
        "# Source: the acceptance deck of g1-test-decks, " + blob(SRC) + ".",
        "# Changed: every non-Monte-Carlo parameter runs at corner_mos typical ff ss sf fs x corner_r typical ff ss x",
        "# temp -40 27 125 (docs/launch/V_gaps_TASK.md, rule 'Corners'); paths point to verification/cace. Supplies,",
        "# limits, conditions and testbenches unchanged (templates/: byte copies of ../acceptance/templates/).",
        "# Views: run_deck.py <this yaml> --model design (schematic s2d_sys) | --model rcx (delivered layouts, R + C).",
        "# Cases per view (before -> after):",
    ] + [f"#   {n:24s} {a:5d} -> {b:5d}" for n, a, b in rows] + [
        f"#   {'total':24s} {sum(r[1] for r in rows):5d} -> {sum(r[2] for r in rows):5d}",
        "#--------------------------------------------------------------", ""]
    with open(OUT, "w") as f:
        f.write("\n".join(head))
        yaml.safe_dump(d, f, sort_keys=False, allow_unicode=True)
    tdir = os.path.join(HERE, "templates")
    os.makedirs(os.path.join(tdir, "src"), exist_ok=True)
    n = 0
    for s in glob.glob(os.path.join(ACC, "templates", "*.sch")) + glob.glob(os.path.join(ACC, "templates", "src", "*")):
        shutil.copy2(s, os.path.join(tdir, os.path.relpath(s, os.path.join(ACC, "templates"))))
        n += 1
    for s in ("design_top.txt", "design_top.conditions.yaml"):
        if os.path.exists(os.path.join(ACC, s)):
            shutil.copy2(os.path.join(ACC, s), os.path.join(HERE, s))
    print(f"wrote {os.path.relpath(OUT)}; {n} template files copied; cases per view "
          f"{sum(r[1] for r in rows)} -> {sum(r[2] for r in rows)}")


if __name__ == "__main__":
    main()
