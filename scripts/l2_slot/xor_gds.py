#!/usr/bin/env python3
"""Geometric XOR of two GDS files (flattened top cells, every layer): prints the differing area per layer and
"XOR 0" when they are identical. GDS files carry write timestamps, so a byte compare is not enough.

    python3 scripts/l2_slot/xor_gds.py a.gds b.gds [top cell]
"""
import sys

import klayout.db as db


def flat(path, name=None):
    ly = db.Layout()
    ly.read(path)
    top = ly.cell(name) if name else ly.top_cell()
    out = {}
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        r = db.Region(top.begin_shapes_rec(li)).merged()
        if not r.is_empty():
            out[(info.layer, info.datatype)] = r
        texts = sorted((t.string, t.x, t.y) for t in (it.shape().text.transformed(it.trans())
                                                     for it in top.begin_shapes_rec(li) if it.shape().is_text()))
        if texts:
            out[("text", info.layer, info.datatype)] = texts
    return out, ly.dbu


def main():
    a, dbu = flat(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else None)
    b, _ = flat(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    bad = 0
    for k in sorted(set(a) | set(b), key=str):
        if k[0] == "text":
            if a.get(k) != b.get(k):
                print(f"labels {k[1]}/{k[2]} differ")
                bad += 1
            continue
        x = (a.get(k, db.Region()) ^ b.get(k, db.Region())).merged()
        if not x.is_empty():
            print(f"layer {k[0]}/{k[1]}: {x.area() * dbu * dbu:.4f} um2 differ")
            bad += 1
    print("XOR 0" if not bad else f"XOR {bad} layers differ")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
