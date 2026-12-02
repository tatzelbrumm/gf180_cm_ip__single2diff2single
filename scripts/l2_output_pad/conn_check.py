#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Connectivity check of the routed output pad against the router's own terminal list (build_pad writes
the same terminals, rebuilt here by placement only): every terminal of a net must be on one extracted cluster (else: open), and no cluster may carry
terminals of two nets (else: short). KLayout connectivity extraction of the whole stack (scripts/pad_gut/gut_pad.py).
Faster than LVS for locating opens and shorts; LVS stays the acceptance check.

    python3 scripts/l2_output_pad/conn_check.py [<gds> [<top>]]
"""
import json
import os
import re
import sys
from collections import defaultdict

import klayout.db as kdb

R0 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(R0, "scripts", "pad_gut"))
import gut_pad

LAY = {"m1": "m1", "m2": "m2"}


def exact_terms():
    """The terminal regions as the build makes them (placement, pre-wire, crossings, pins; no routing)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build_wide
    B = build_wide.B
    b = B.Build(); b.place(); b.prewire(); b.bridges(); b.ports()
    return b.terms


def main():
    gds = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R0, "macros/gf180mcu_IOPadDiff2Single/layout/klayout/"
                                                                   "gf180mcu_IOPadDiff2Single.gds.gz")
    top = sys.argv[2] if len(sys.argv) > 2 else "gf180mcu_IOPadDiff2Single"
    terms = exact_terms()
    ly = kdb.Layout(); ly.read(gds)
    l2n, R = gut_pad.extract(ly, ly.cell(top))
    where = defaultdict(set)          # net -> clusters
    owner = defaultdict(set)          # cluster -> nets
    miss = []
    for net, lst in terms.items():
        for lay, reg in lst:
            n = None
            for poly in reg.each_merged():                      # a point inside the terminal's own metal
                bx = kdb.Region(poly).decompose_trapezoids_to_region().each().__next__().bbox()
                n = l2n.probe_net(R[LAY[lay]], kdb.DPoint(bx.center().x * ly.dbu, bx.center().y * ly.dbu))
                break
            if n is None:
                miss.append((net, lay, str(reg.bbox()))); continue
            key = n.cluster_id
            where[net].add(key)
            owner[key].add(net)
    opens = {n: len(c) for n, c in where.items() if len(c) > 1}
    shorts = [sorted(v) for v in owner.values() if len(v) > 1]
    print(f"{len(terms)} nets, {sum(len(v) for v in terms.values())} terminals; not probed: {len(miss)}")
    for m in miss[:10]:
        print("   not probed:", m)
    print("OPEN (net: clusters):", opens or "none")
    print("SHORT (nets on one cluster):", shorts or "none")
    return 1 if opens or shorts else 0


if __name__ == "__main__":
    sys.exit(main())
