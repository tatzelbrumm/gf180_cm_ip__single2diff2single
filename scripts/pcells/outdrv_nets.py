# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Connectivity of an output transistor block (flat cell): which gates are tied together, which net each leg's drain
is on. Used to choose replica legs and to check the replica variant. Needs klayout."""
import klayout.db as kdb

STACK = [(22, 0, "comp"), (33, 0, "cont"), (34, 0, "m1"), (35, 0, "v1"), (36, 0, "m2"), (38, 0, "v2"), (42, 0, "m3")]


def analyse(ly, cell):
    """Returns (legs, groups): legs = list of dict(kind 'N'/'P', gates [(x0,y0,x1,y1) x2], gate_nets [id, id],
    drain_net id); groups = {net id: number of gates on it}."""
    flat = kdb.Layout(); flat.dbu = ly.dbu          # flat copy, so that every net is a net of the one cell
    fc = flat.create_cell("flat"); fc.copy_tree(cell); fc.flatten(True)
    ly, cell = flat, fc
    l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(ly, cell, []))
    R = {n: l2n.make_polygon_layer(ly.layer(l, d), n) for l, d, n in STACK}
    R["poly"] = l2n.make_polygon_layer(ly.layer(30, 0), "poly")
    nw = kdb.Region(cell.begin_shapes_rec(ly.layer(21, 0))).merged()
    sd = R["comp"] - R["poly"]; l2n.register(sd, "sd")
    order = [sd, R["cont"], R["m1"], R["v1"], R["m2"], R["v2"], R["m3"]]
    for r in order + [R["poly"]]:
        l2n.connect(r)
    for a, b in zip(order, order[1:]):
        l2n.connect(a, b)
    l2n.connect(R["poly"], R["cont"])
    l2n.extract_netlist()
    gate_boxes = sorted((p.bbox() for p in (kdb.Region(cell.begin_shapes_rec(ly.layer(30, 0))) & kdb.Region(cell.begin_shapes_rec(ly.layer(22, 0)))).merged().each()
                         if p.bbox().height() >= 8 * p.bbox().width()), key=lambda b: (b.bottom, b.left))
    def net_at(layer, box):
        n = l2n.probe_net(layer, kdb.Point((box.left + box.right) // 2, (box.bottom + box.top) // 2))
        return n.cluster_id if n is not None else None
    legs = []; groups = {}
    classes = {}
    for b in gate_boxes:
        classes.setdefault((b.bottom, b.top), []).append(b)
    for (y0, y1), bl in classes.items():
        bl.sort(key=lambda b: b.left)
        kind = "P" if not (kdb.Region(bl[0]) & nw).is_empty() else "N"
        for a, b in zip(bl[0::2], bl[1::2]):
            gn = [net_at(R["poly"], a), net_at(R["poly"], b)]
            dn = net_at(sd, kdb.Box(a.right, y0, b.left, y1))
            for g in gn:
                groups[g] = groups.get(g, 0) + 1
            legs.append({"kind": kind, "gates": [(a.left, a.bottom, a.right, a.top), (b.left, b.bottom, b.right, b.top)],
                         "gate_nets": gn, "drain_net": dn})
    return legs, groups


if __name__ == "__main__":
    import sys
    ly = kdb.Layout(); ly.read(sys.argv[1])
    for name in sys.argv[2:]:
        legs, groups = analyse(ly, ly.cell(name))
        print(name)
        for i, l in enumerate(legs):
            excl = all(groups[g] == 1 for g in l["gate_nets"])
            same = l["gate_nets"][0] == l["gate_nets"][1]
            print(f"  leg {i} {l['kind']} gates at x {l['gates'][0][0]/1000:.2f}, {l['gates'][1][0]/1000:.2f}: gate nets {l['gate_nets']} "
                  f"(gates on them: {[groups[g] for g in l['gate_nets']]}), drain net {l['drain_net']}, "
                  f"{'own gate nets' if excl or (same and groups[l['gate_nets'][0]] == 2) else 'gate net shared with another leg'}")
