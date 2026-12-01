#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Tracking comparison tables (common rules, design principle) from the CACE summaries of the acceptance decks.

    tracking_table.py [--model ideal|design|...] [--out FILE]

For each deck it reads results/<model>/summary.md, takes the rows of the parameters track_ideal_* and track_ref_*
(their displays end in "ideal 5 uA, <supply group>" or "slot reference, <supply group>") and writes, per quantity and
supply group, min / typ / max and the spread (max - min) / typ over the joint corners, once with the constant ideal
5 uA and once with the slot reference (or its placeholder). The reference current's own spread is listed last; it is
reported, never limited.
"""
import argparse
import os
import re

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DECKS = [
    ("Input pad", "macros/gf180mcu_IOPadSingle2Diff/verification/acceptance"),
    ("Output pad", "macros/gf180mcu_IOPadDiff2Single/verification/acceptance"),
    ("Replica bias", "macros/slot_16/verification/acceptance/pad_ref_rb"),
    ("Round trip", "macros/slot_16/verification/acceptance/roundtrip"),
]
NUM = re.compile(r"^\s*(-?[0-9.]+(?:[eE][-+]?[0-9]+)?)\s*(.*?)\s*$")


def val(cell):
    m = NUM.match(cell.replace("​", ""))
    return (float(m.group(1)), m.group(2)) if m else (None, "")


def rows(summary):
    out = []
    for line in open(summary):
        if not line.startswith("|") or line.startswith("| :") or "Parameter" in line:
            continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) < 10:
            continue
        out.append(c)
    return out


def table(name, deckdir, model):
    summ = os.path.join(REPO, deckdir, "results", model, "summary.md")
    if not os.path.isfile(summ):
        return f"### {name}\n\nNo summary {os.path.relpath(summ, REPO)}.\n"
    data = {}
    for c in rows(summ):
        disp = c[0]
        m = re.match(r"^(.*), (ideal 5 uA|slot reference), (3\.0 / 3\.3 V|5\.0 / 5\.5 V)(.*)$", disp)
        if not m:
            continue
        q, src, grp = m.group(1), m.group(2), m.group(3)
        lo, u = val(c[4])
        ty, _ = val(c[6])
        hi, _ = val(c[8])
        data.setdefault((grp, q), {})[src] = (lo, ty, hi, u)
    lines = [f"### {name}", "",
             f"Source: `{os.path.relpath(summ, REPO)}` (parameters `track_ideal_*`, `track_ref_*`; joint corners "
             "corner_mos x corner_r x temp x supply).", "",
             "| Supply | Quantity | ideal 5 uA: min / typ / max | spread | slot reference: min / typ / max | spread |",
             "| --- | --- | --- | ---: | --- | ---: |"]

    def fmt(t):
        if not t or t[0] is None:
            return "n/a", "n/a"
        lo, ty, hi, u = t
        sp = f"{100 * (hi - lo) / abs(ty):.1f} %" if ty else "n/a"
        return f"{lo:g} / {ty:g} / {hi:g} {u}".strip(), sp
    keys = sorted(data, key=lambda k: (k[0], k[1].startswith("Reference")))
    for grp, q in keys:
        a, sa = fmt(data[(grp, q)].get("ideal 5 uA"))
        b, sb = fmt(data[(grp, q)].get("slot reference"))
        lines.append(f"| {grp} | {q} | {a} | {sa} | {b} | {sb} |")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="ideal")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    out = a.out or os.path.join(REPO, "docs", "migration", "g1-test-decks", f"TRACKING_{a.model}.md")
    txt = [f"# Tracking comparison, model `{a.model}`", "",
           "Written by `python3 scripts/acceptance/tracking_table.py --model " + a.model + "` from the CACE summaries.",
           "Spread = (max - min) / typ over the joint corners. With the behavioural models the pads have no corner "
           "dependence of their own, so the ideal-5-uA column shows zero spread and the slot-reference column shows "
           "only what the placeholder current (unit resistor of the same corner) does to them: the tables prove the "
           "decks, not a design.", ""]
    for name, d in DECKS:
        txt.append(table(name, d, a.model))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write("\n".join(txt))
    print("wrote", os.path.relpath(out, REPO))


if __name__ == "__main__":
    main()
