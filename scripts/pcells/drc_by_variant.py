#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Assign the items of a KLayout DRC report of the sweep GDS to the swept variants (by the cell the item is reported in).
usage: drc_by_variant.py <report.lyrdb> <sweep.tsv> [rule to list positions of]"""
import sys, re, xml.etree.ElementTree as ET
from collections import Counter, defaultdict
rep, tsv = sys.argv[1], sys.argv[2]
var = {}
for l in open(tsv).read().splitlines()[1:]:
    f = l.split("\t")
    if len(f) > 10:
        var[f[10]] = tuple(f[:4])
per = defaultdict(Counter); other = defaultdict(Counter)
for it in ET.parse(rep).getroot().find("items"):
    cat = it.find("category").text.strip("'"); cell = it.find("cell").text
    (per[cell] if cell in var else other[cell])[cat] += 1
print("items reported in other cells:", {k: dict(v) for k, v in other.items()})
print("variants:", len(var), "clean:", sum(1 for c in var if not per.get(c)))
tot = Counter()
for c in var:
    if per.get(c):
        print("  ", c, dict(sorted(per[c].items()))); tot.update(per[c].keys())
print("number of variants per rule:", dict(sorted(tot.items())))
