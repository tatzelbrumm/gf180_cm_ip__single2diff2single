# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Give the cells of a pad variant that differ from the default pad their own names, so one chip GDS can hold both.

A cell of the variant keeps its name if the default pad has a cell of that name with the same content: the same
shapes and texts on every layer and the same instances (child name, transformation, array). Cells are compared
bottom-up, so a cell that places a renamed child differs too. Differing cells get <name><suffix>; for the top cell the
output file name follows the new name (<out dir>/<new top>.gds.gz).

usage: python3 -I rename_variant_cells.py <default.gds[.gz]> <variant.gds[.gz]> <out dir> [suffix, default _cdmr]
prints: per cell "same" or "renamed <old> -> <new>", and "RENAMED <n>" with the output file name.
"""
import os
import sys

import klayout.db as kdb


def own_content(ly, cell, names):
    """hashable content of the cell itself; child cells by their (possibly new) names"""
    shapes = []
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        items = sorted(str(s) for s in cell.shapes(li).each())
        if items:
            shapes.append((info.layer, info.datatype, tuple(items)))
    insts = sorted((names[i.cell_index], str(i.cplx_trans),
                    (str(i.a), str(i.b), i.na, i.nb) if i.is_regular_array() else ()) for i in cell.each_inst())
    return tuple(sorted(shapes)), tuple(insts), (str(cell.bbox()) if not insts and not shapes else "")


def why(ly, cell, names, dc):
    """short reason: which layers' shapes differ, or the instances, or no such cell in the default"""
    if dc is None:
        return "not in the default pad"
    vs, vi, _ = own_content(ly, cell, names)
    dl = {(a, b): items for a, b, items in dc[0]}
    vl = {(a, b): items for a, b, items in vs}
    lay = [f"{a}/{b} {len(set(vl.get((a, b), ())) ^ set(dl.get((a, b), ())))}" for a, b in sorted(set(dl) | set(vl))
           if vl.get((a, b)) != dl.get((a, b))]
    inst = "instances" if vi != dc[1] else ""
    return "; ".join(x for x in ["shapes " + ", ".join(lay) if lay else "", inst] if x)


def main():
    dflt, var, outdir = sys.argv[1:4]
    suffix = sys.argv[4] if len(sys.argv) > 4 else "_cdmr"
    ld, lv = kdb.Layout(), kdb.Layout()
    ld.read(dflt)
    lv.read(var)
    if abs(ld.dbu - lv.dbu) > 1e-12:
        sys.exit("different dbu")
    dnames = {c.cell_index(): c.name for c in ld.each_cell()}
    dcontent = {c.name: own_content(ld, c, dnames) for c in ld.each_cell()}
    vnames = {c.cell_index(): c.name for c in lv.each_cell()}
    renamed = []
    for ci in lv.each_cell_bottom_up():
        c = lv.cell(ci)
        name = c.name
        same = name in dcontent and own_content(lv, c, vnames) == dcontent[name]
        if same:
            print(f"same     {name}")
        else:
            new = name + suffix
            if lv.has_cell(new) or new in dcontent:
                sys.exit(f"name clash: {new}")
            vnames[ci] = new
            c.name = new
            renamed.append((name, new))
            print(f"renamed  {name} -> {new}  ({why(lv, c, vnames, dcontent.get(name))})")
    tops = [c.name for c in lv.top_cells()]
    out = os.path.join(outdir, f"{tops[0]}.gds.gz")
    lv.write(out)
    print(f"RENAMED {len(renamed)}: {', '.join(o for o, _ in renamed)}; top {tops[0]}; written {out}")


if __name__ == "__main__":
    main()
