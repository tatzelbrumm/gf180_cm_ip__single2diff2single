# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Which supply bands of a pad are joined inside the pad: connectivity of diffusion/taps, wells, contacts, Metal1-5 and
vias (no substrate, as Magic treats the isolated substrate regions separately), labels DVDD DVSS VDD VSS on Metal3-5.
Prints, per supply name, the groups of labels that end on separate nets and the y spans of their Metal3 bands.
usage: python3 -I rail_groups.py <pad.gds[.gz]> <top cell>      exit 0 if every supply is one net"""
import sys
import klayout.db as kdb

COND = [("comp", 22, 0), ("poly", 30, 0), ("cont", 33, 0), ("m1", 34, 0), ("v1", 35, 0), ("m2", 36, 0), ("v2", 38, 0),
        ("m3", 42, 0), ("v3", 40, 0), ("m4", 46, 0), ("v4", 41, 0), ("m5", 81, 0), ("nwell", 21, 0), ("resmk", 110, 5)]
TXT = {"m3": (42, 10), "m4": (46, 10), "m5": (81, 10)}
SUP = ["DVDD", "DVSS", "VDD", "VSS"]


def main(gds, top_name):
    ly = kdb.Layout(); ly.read(gds)
    top = ly.cell(top_name); top.flatten(True)
    l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(ly, top, []))
    R = {n: l2n.make_polygon_layer(ly.layer(l, d), n) for n, l, d in COND}
    sd = R["comp"] - R["poly"]; l2n.register(sd, "sd")
    pc = R["poly"] - R["resmk"]; l2n.register(pc, "pc")
    ntap = sd & R["nwell"]; l2n.register(ntap, "ntap")
    stack = [sd, R["cont"], R["m1"], R["v1"], R["m2"], R["v2"], R["m3"], R["v3"], R["m4"], R["v4"], R["m5"]]
    for r in stack + [pc, R["nwell"], ntap]:
        l2n.connect(r)
    for a, b in zip(stack, stack[1:]):
        l2n.connect(a, b)
    l2n.connect(pc, R["cont"]); l2n.connect(ntap, R["nwell"]); l2n.connect(ntap, sd)
    T = {}
    for k, (l, d) in TXT.items():
        T[k] = l2n.make_text_layer(ly.layer(l, d), "t" + k)
        l2n.connect(R[k], T[k])
    l2n.extract_netlist()
    groups = {s: {} for s in SUP}
    for k, (l, d) in TXT.items():
        it = top.begin_shapes_rec(ly.layer(l, d))
        while not it.at_end():
            sh = it.shape()
            if sh.is_text() and sh.text_string in SUP:
                p = sh.text.trans.disp
                n = l2n.probe_net(R[k], kdb.Point(p.x, p.y))
                if n is not None:
                    groups[sh.text_string].setdefault(n.cluster_id, n)
            it.next()
    ok = True
    for s in SUP:
        print(f"{s}: {len(groups[s])} group(s)")
        for cid, n in groups[s].items():
            m3 = l2n.shapes_of_net(n, R["m3"], True).merged()
            spans = sorted({(round(p.bbox().bottom * ly.dbu, 2), round(p.bbox().top * ly.dbu, 2)) for p in m3.each()
                            if p.bbox().width() * ly.dbu > 60})
            print(f"   net {cid}: Metal3 bands (full width) y {spans}")
        ok &= len(groups[s]) == 1
    print("RAILS_JOINED" if ok else "RAILS_SPLIT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
