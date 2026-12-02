#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Typical-corner copy of the input pad's acceptance deck (g1-test-decks), for the run on the extracted netlist
(L2 acceptance: "the block's test deck run on the extracted netlist at the typical corner").
corner_mos -> typical, corner_r -> typical, temp -> 27; supplies, references, loads and states as in the deck;
the Monte Carlo parameters (mm_params, ac_mm_params) are left out. Writes <deck dir>/gf180mcu_IOPadSingle2Diff_typ.yaml
(same deck name, so run_deck.py finds models/gf180mcu_IOPadSingle2Diff_<model>.spice).
usage: deck_typ.py"""
import os
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "../../verification/acceptance")
d = yaml.safe_load(open(os.path.join(D, "gf180mcu_IOPadSingle2Diff.yaml")))
for k in ("mm_params", "ac_mm_params"):
    d["parameters"].pop(k, None)
for p in d["parameters"].values():
    c = p.get("conditions", {})
    for name, val in (("corner_mos", "typical"), ("corner_r", "typical"), ("temp", 27)):
        if name in c:
            c[name] = {"typical": val} if not isinstance(c[name], dict) else {"typical": val}
d["description"] += " (typical corner only, l2-input-pad deck_typ.py)"
with open(os.path.join(D, "gf180mcu_IOPadSingle2Diff_typ.yaml"), "w") as f:
    f.write("# Written by macros/gf180mcu_IOPadSingle2Diff/scripts/layout/deck_typ.py from gf180mcu_IOPadSingle2Diff.yaml\n")
    yaml.safe_dump(d, f, sort_keys=False)
print("wrote", os.path.join(D, "gf180mcu_IOPadSingle2Diff_typ.yaml"))
