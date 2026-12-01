#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Connectivity check of the wide pad's wiring (debug aid, session l2-input-pad).

Builds the layout with build_pad_wide.Wide, puts a text with the intended net name on every wire the Router drew
(layers 34/99, 36/99, 42/99), extracts connectivity with the extraction of scripts/pad_gut/gut_pad.py (plus those
texts) on the flattened layout, and reports: nets whose wires land on more than one extracted net (opens) and
extracted nets that carry more than one intended name (shorts). Not a substitute for LVS.
usage: check_conn.py
"""
import collections
import os
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "../../../../scripts/pad_gut"))
import build_pad_wide as bw  # noqa: E402
import gut_pad  # noqa: E402

w = bw.Wide(bw.SINK_DEFAULT)
w.build()
ly = w.b.layout
top = w.b.cell
LYR = {"m1": (34, 99), "m2": (36, 99), "m3": (42, 99)}
for layer, segs in w.r.segs.items():
    li = ly.layer(*LYR[layer])
    for net, bx in segs:
        t = kdb.Text(net, kdb.Trans(int(round(bx.cx / ly.dbu)), int(round(bx.cy / ly.dbu))))
        top.shapes(li).insert(t)
top.flatten(-1, True)
l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(ly, top, []))
R = {n: l2n.make_polygon_layer(ly.layer(l, d), n) for n, l, d in gut_pad.COND}
resmk = l2n.make_polygon_layer(ly.layer(110, 5), "resmk")
R["sd"] = R["comp"] - R["poly"]
l2n.register(R["sd"], "sd")
R["pc"] = R["poly"] - resmk
l2n.register(R["pc"], "pc")
for n in gut_pad.STACK + ["pc"]:
    l2n.connect(R[n])
for a, b in zip(gut_pad.STACK, gut_pad.STACK[1:]):
    l2n.connect(R[a], R[b])
l2n.connect(R["pc"], R["cont"])
for m, (l, d) in LYR.items():
    t = l2n.make_text_layer(ly.layer(l, d), "t" + m)
    l2n.connect(R[m], t)
l2n.extract_netlist()
names = collections.defaultdict(set)
where = collections.defaultdict(set)
for m in LYR:
    tl = l2n.layer_by_name("t" + m)
for net in l2n.netlist().circuit_by_name(top.name).each_net():
    nm = net.name or ""
    for n in nm.split(","):
        if n:
            names[net.cluster_id].add(n)
            where[n].add(net.cluster_id)
opens = {n: c for n, c in where.items() if len(c) > 1}
shorts = {c: n for c, n in names.items() if len(n) > 1}
print("opens (intended net on several extracted nets):")
for n, c in sorted(opens.items()):
    print(f"  {n}: {len(c)} pieces")
print("shorts (extracted net with several intended names):")
for c, n in shorts.items():
    print(f"  {sorted(n)}")
print(f"CONN: {len(opens)} opens, {len(shorts)} shorts")
