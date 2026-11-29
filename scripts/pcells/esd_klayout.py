# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Bridge from the pure-Python geometry to klayout: write a geometry into a cell, turn a cell into regions."""
try:
    import pya as kdb          # inside the KLayout application
except ImportError:
    import klayout.db as kdb   # standalone Python module


def to_cell(geo, layout, cell):
    for key, polys in geo["layers"].items():
        l, d = (int(v) for v in key.split("/")); li = layout.layer(l, d)
        for q in polys:
            p = kdb.Polygon([kdb.Point(*pt) for pt in q["hull"]], True)   # raw: keep the points as they are
            for h in q["holes"]:
                p.insert_hole([kdb.Point(*pt) for pt in h], True)
            cell.shapes(li).insert(p)
    for key, boxes in geo["cuts"].items():
        l, d = (int(v) for v in key.split("/")); li = layout.layer(l, d)
        for (x, y, w, h) in boxes:
            cell.shapes(li).insert(kdb.Box(x, y, x + w, y + h))
    for key, tl in geo["texts"].items():
        l, d = (int(v) for v in key.split("/")); li = layout.layer(l, d)
        for (s, x, y) in tl:
            cell.shapes(li).insert(kdb.Text(s, kdb.Trans(x, y)))


def regions(layout, cell):
    out = {}
    for li in layout.layer_indexes():
        r = kdb.Region(cell.begin_shapes_rec(li))
        if not r.is_empty():
            info = layout.get_info(li); out[f"{info.layer}/{info.datatype}"] = r.merged()
    return out


def xor_counts(ra, rb):
    """Per layer: (polygon count, area in dbu2) of the XOR of two region dicts. Empty dict = identical."""
    res = {}
    for k in sorted(set(ra) | set(rb)):
        x = ra.get(k, kdb.Region()) ^ rb.get(k, kdb.Region())
        if not x.is_empty():
            res[k] = (x.count(), x.area())
    return res
