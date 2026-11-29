#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Extract the flattened geometry of reference cells of gf180mcu_ocd_io into refdata/<cell>.json.gz.

Per layer: merged polygons (hull and holes, integer database units), except on the cut layers (contacts and vias),
where every box is kept on its own. Texts are kept. The file records the sha256 of the source GDS.
usage: extract_refdata.py <pdk gds> <out dir> <cell> [<cell> ...]
"""
import sys, json, gzip, hashlib
import klayout.db as kdb

CUT_LAYERS = {(33, 0), (35, 0), (38, 0), (40, 0), (41, 0), (82, 0)}   # Contact, Via1 .. Via5


def extract(ly, name):
    c = ly.cell(name)
    out = {"cell": name, "dbu": ly.dbu, "layers": {}, "cuts": {}, "texts": {}}
    for li in ly.layer_indexes():
        info = ly.get_info(li); key = f"{info.layer}/{info.datatype}"
        r = kdb.Region(c.begin_shapes_rec(li))
        if not r.is_empty():
            if (info.layer, info.datatype) in CUT_LAYERS:
                boxes = sorted({(p.bbox().left, p.bbox().bottom, p.bbox().width(), p.bbox().height()) for p in r.each()})
                assert all(p.is_box() for p in r.each()), key
                out["cuts"][key] = boxes
            else:
                r.merge(); polys = []
                for p in r.each():
                    polys.append({"hull": [(q.x, q.y) for q in p.each_point_hull()],
                                  "holes": [[(q.x, q.y) for q in p.each_point_hole(h)] for h in range(p.holes())]})
                polys.sort(key=lambda p: (min(q[1] for q in p["hull"]), min(q[0] for q in p["hull"])))
                out["layers"][key] = polys
        tx = []
        it = c.begin_shapes_rec(li)
        while not it.at_end():
            s = it.shape()
            if s.is_text():
                t = s.text.transformed(it.trans()); tx.append((t.string, t.x, t.y))
            it.next()
        if tx:
            out["texts"][key] = sorted(tx)
    # gates: tall rectangles of Poly2 over COMP, as (x0, y0, x1, y1); their height is the finger width, their width L
    g = (kdb.Region(c.begin_shapes_rec(ly.layer(30, 0))) & kdb.Region(c.begin_shapes_rec(ly.layer(22, 0)))).merged()
    out["gates"] = sorted((p.bbox().left, p.bbox().bottom, p.bbox().right, p.bbox().top) for p in g.each()
                          if p.is_box() and p.bbox().height() >= 8 * p.bbox().width())
    return out


def main():
    gds, outdir = sys.argv[1], sys.argv[2]
    sha = hashlib.sha256(open(gds, "rb").read()).hexdigest()
    ly = kdb.Layout(); ly.read(gds)
    for name in sys.argv[3:]:
        d = extract(ly, name); d["source_sha256"] = sha; d["source"] = "gf180mcu_ocd_io.gds (libs.ref/gf180mcu_ocd_io/gds)"
        with gzip.GzipFile(f"{outdir}/{name}.json.gz", "wb", mtime=0) as f:
            f.write(json.dumps(d, separators=(",", ":")).encode())
        print(name, "layers", len(d["layers"]), "polygons", sum(len(v) for v in d["layers"].values()),
              "cut boxes", sum(len(v) for v in d["cuts"].values()))


if __name__ == "__main__":
    main()
