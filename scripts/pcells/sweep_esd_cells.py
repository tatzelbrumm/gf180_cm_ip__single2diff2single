#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Sweep the PCells of gf180_cm_esd over W and L, check each variant's structure, and write them into one GDS for DRC.

Structure checks per variant (against the template it was made from):
  gates  : number of gates, and that every gate is W x L
  sab    : the set of widths of the silicide-block strips beside the gates (source side and drain side) is unchanged
usage: sweep_esd_cells.py <out.gds> [<out.tsv>]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import klayout.db as kdb
import esd_pcells
from esd_cells import template

SWEEP = {"esd_nmos": {"w": [20, 25, 30, 37, 38, 50, 60, 80], "l": [0.7, 0.8, 1.15, 2.0]},
         "esd_pmos": {"w": [20, 25, 30, 40, 50, 60, 80], "l": [0.7, 1.0, 2.0]}}


def structure(ly, c):
    R = lambda l, d: kdb.Region(c.begin_shapes_rec(ly.layer(l, d))).merged()
    comp, poly, sab = R(22, 0), R(30, 0), R(49, 0)
    gates = [p.bbox() for p in (poly & comp).merged().each() if p.bbox().height() >= 8 * p.bbox().width()]
    fingers = kdb.Region()
    for g in gates:
        fingers.insert(kdb.Box(g.left - 20000, g.bottom, g.right + 20000, g.top))
    strips = ((sab & comp) - poly) & fingers.merged()
    return (len(gates), sorted({(g.height(), g.width()) for g in gates}), sorted({p.bbox().width() for p in strips.each()}))


def main():
    out = sys.argv[1]; tsv = open(sys.argv[2], "w") if len(sys.argv) > 2 else None
    esd_pcells.load()
    ly = kdb.Layout(); ly.dbu = 0.001; top = ly.create_cell("esd_sweep")
    x = 0; y = 0; rowh = 0; n = 0; bad = 0
    hdr = "pcell\tw_um\tl_um\ttemplate\tstatus\tgates\tgate_w_x_l_nm\tsab_strip_widths_nm\tsab_same_as_template\tbbox_um\tcell"
    print(hdr); tsv and tsv.write(hdr + "\n")
    for pc, sw in SWEEP.items():
        refs = {}
        for t in ("4T", "6T"):
            l0 = kdb.Layout(); l0.dbu = 0.001; c0 = l0.create_cell(pc, esd_pcells.LIBRARY, {"template": t, "w": template(pc, t)[1]["w"] / 1000, "l": template(pc, t)[1]["l"] / 1000})
            refs[t] = structure(l0, c0)[2]
        for w in sw["w"]:
            for l in sw["l"]:
                from esd_cells import generate, nearest_template
                from esd_stretch_engine import StretchError
                t = nearest_template(pc, w, l)
                try:
                    generate(pc, w, l, t if t else "auto"); status = "ok"
                except StretchError as e:
                    status = "refused: " + str(e)[:90]
                row = [pc, w, l, t or "-", status]
                if status == "ok":
                    c = ly.create_cell(pc, esd_pcells.LIBRARY, {"w": float(w), "l": float(l), "template": t})
                    c = ly.cell(ly.convert_cell_to_static(c.cell_index()))
                    c.name = f"{pc}_w{w:g}_l{l:g}_{t}".replace(".", "p")
                    ng, dims, sabw = structure(ly, c)
                    good = dims == [(int(round(w * 1000)), int(round(l * 1000)))] and sabw == refs[t]
                    bad += not good
                    b = c.bbox()
                    top.insert(kdb.CellInstArray(c.cell_index(), kdb.Trans(x - b.left, y - b.bottom)))
                    x += b.width() + 20000; rowh = max(rowh, b.height()); n += 1
                    if n % 6 == 0:
                        x = 0; y += rowh + 20000; rowh = 0
                    row += [ng, dims, sabw, "yes" if sabw == refs[t] else "NO", f"{b.width()/1000:.2f} x {b.height()/1000:.2f}",
                            c.name]
                line = "\t".join(str(v) for v in row); print(line); tsv and tsv.write(line + "\n")
    ly.write(out)
    print("variants written:", n, "structure failures:", bad, "top cell esd_sweep ->", out)


if __name__ == "__main__":
    main()
