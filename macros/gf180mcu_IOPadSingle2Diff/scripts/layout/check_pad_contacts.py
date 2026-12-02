#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Contact check of the kept ESD blocks (L2 acceptance, "the check of scripts/pad_gut/gut_pad.py").

Extracts the gutted pad (before) and the integrated layout (after), both flattened, with the connectivity-only
extraction of scripts/pad_gut/gut_pad.py (`extract`), and for every named net of the gutted pad (DVDD, DVSS, VDD,
VSS, PAD, ana, the 16 gate stubs) takes its contacts (`named_contacts`, window = the pad cell). Then, in the after
layout, it finds the net that carries those contacts. PASS when:
  1. every contact of the before net is on exactly one after net, and no contact is missing;
  2. the supply nets, PAD and ana keep their names (the after net carries the same label);
  3. the joins are only the intended ones: ng0..ng7 on one net, pg0..pg7 on one net, and those two nets differ from
     each other and from every supply, PAD and ana; no two other before nets share an after net.

usage: check_pad_contacts.py <before.gds[.gz]> <before cell> <after.gds> <after cell> [dx dy] [--internal n1,n2]
       (dx, dy: position of the pad in the after layout, default 0 0; --internal: label names that are deliberately
       no longer labels in the after layout, e.g. ana inside the full input pad: their contacts are still checked)
"""
import os
import sys

import klayout.db as kdb

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "scripts/pad_gut"))
import gut_pad  # noqa: E402

KEEP_NAMES = {"DVDD", "DVSS", "VDD", "VSS", "PAD", "ana", "IP_IN,ana"}
GROUPS = {"ng": [f"ng{i}" for i in range(8)], "pg": [f"pg{i}" for i in range(8)]}


def flat(path, cell):
    ly = kdb.Layout()
    ly.read(path)
    top = ly.cell(cell)
    top.flatten(-1, True)
    return ly, top


def main():
    argv = list(sys.argv[1:])
    internal = set()
    if "--internal" in argv:
        k = argv.index("--internal")
        internal = set(argv[k + 1].split(","))
        del argv[k:k + 2]
    bgds, bcell, agds, acell = argv[:4]
    dx, dy = (float(argv[4]), float(argv[5])) if len(argv) > 5 else (0.0, 0.0)
    bly, btop = flat(bgds, bcell)
    aly, atop = flat(agds, acell)
    bl2n, bR = gut_pad.extract(bly, btop)
    al2n, aR = gut_pad.extract(aly, atop)
    win = kdb.Region(btop.bbox())
    shift = kdb.Trans(int(round(dx / aly.dbu)), int(round(dy / aly.dbu)))
    # before: one entry per named net (a supply may be several nets of one name: rail bands joined by the ring)
    bnets = []
    for n in bl2n.netlist().circuit_by_name(btop.name).each_net():
        if not n.name:
            continue
        c = (bl2n.shapes_of_net(n, bR["cont"], True) & win).merged().transformed(shift)
        if not c.is_empty():
            bnets.append((n.name, n.cluster_id, c))
    anets = [n for n in al2n.netlist().circuit_by_name(atop.name).each_net()]
    acont = [(n, al2n.shapes_of_net(n, aR["cont"], True)) for n in anets]
    owner = {}
    ok = True
    lines = []
    for name, bcid, c in sorted(bnets, key=lambda t: (t[0], t[1])):
        hits = [(n, (r & c)) for n, r in acont]
        hits = [(n, r) for n, r in hits if not r.is_empty()]
        covered = kdb.Region()
        for _, r in hits:
            covered += r
        missing = (c - covered.merged())
        an = sorted({n.expanded_name() for n, _ in hits})
        line = f"{name:10s} (net {bcid:5d}): {c.count():5d} contacts -> after net(s) {an}, missing {missing.count()}"
        if len(hits) != 1 or not missing.is_empty():
            ok = False
            line += "   FAIL (contacts split or lost)"
        elif name in KEEP_NAMES and not (set(name.split(",")) - internal) <= set(hits[0][0].name.split(",")):
            ok = False
            line += f"   FAIL (name {hits[0][0].name!r} instead of {name!r})"
        if hits:
            owner[(name, bcid)] = hits[0][0].cluster_id
        lines.append(line)
    # joins: distinct before nets must stay distinct, except the stubs of one group
    by_cluster = {}
    for (name, bcid), cid in owner.items():
        g = next((k for k, v in GROUPS.items() if name in v), f"{name}#{bcid}")
        by_cluster.setdefault(cid, set()).add(g)
    for g, members in GROUPS.items():
        cids = {cid for (name, _), cid in owner.items() if name in members}
        line = f"group {g}: {len(members)} stubs on {len(cids)} after net(s)"
        if len(cids) != 1:
            ok = False
            line += "   FAIL"
        lines.append(line)
    for cid, gs in by_cluster.items():
        if len(gs) > 1:
            ok = False
            lines.append(f"FAIL: before nets {sorted(gs)} share one after net")
    lines.append(f"{len(owner)} named nets of the gutted pad checked; {len(set(owner.values()))} after nets")
    print("\n".join(lines))
    print("CONTACT CHECK:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
