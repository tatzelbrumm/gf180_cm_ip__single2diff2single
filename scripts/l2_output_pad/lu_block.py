#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Latch-up check of the output pad block with the rules of scripts/l2_slot/lu_check.py (as on migration: l2-slot
1e76e21b, Latchup_MK diffusion excluded;
GF180MCU design manual 14.3.1: LU.3 / LU.4 <= 15 um for MV devices, LU.7 >= 3 % guideline), in three views:
  block       the whole top cell, flattened (pad cell included)
  pad         the gutted pad cell alone (its own devices, as delivered in the PDK pad, unchanged by this session)
  amplifier   the top cell without the pad cell (the primitives as placed, with the shared taps of the block)
and, for every view, where the diffusion points farther than 15 um from a tap lie (clustered boxes, top-cell um).

    python3 scripts/l2_output_pad/lu_block.py <gds> <topcell>   ->  stdout (markdown)
"""
import math
import os
import sys

import klayout.db as kdb

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l2_slot"))
import lu_check as L  # noqa: E402

PAD_CELL_SUFFIX = "_gutted"


def view(ly, top, keep):
    """flat copy of top with only the instances keep(inst) says yes to (top's own shapes always)"""
    out = kdb.Layout()
    out.dbu = ly.dbu
    c = out.create_cell(top.name)
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        lo = out.layer(info)
        c.shapes(lo).insert(top.shapes(li))
        for inst in top.each_inst():
            if not keep(inst):
                continue
            it = ly.begin_shapes(inst.cell, li)
            while not it.at_end():
                c.shapes(lo).insert(it.shape(), inst.cplx_trans * it.trans())
                it.next()
    return out, c


def where(ly, top, kind):
    dbu = ly.dbu
    reg = lambda ln: L.region(ly, top, ln)  # noqa: E731
    comp, nw, poly = reg(L.COMP), reg(L.NWELL), reg(L.POLY2)
    pp, npl, cont, dnw = reg(L.PPLUS), reg(L.NPLUS), reg(L.CONT), reg(L.DNWELL)
    if not getattr(L, "WITH_MK", True) and hasattr(L, "LATCHUP_MK"):
        comp = comp - reg(L.LATCHUP_MK)        # as lu_check (1e76e21b): Latchup_MK diffusion is under IO.1-IO.4
    diff, gate = comp - poly, comp & poly
    if kind == "LU.3":
        src = ((comp & npl) - nw - dnw) - gate
        taps = ((diff & pp) - nw - dnw).interacting(cont)
    else:
        src = ((comp & pp) & nw) - gate
        taps = ((diff & npl) & nw).interacting(cont)
    if src.is_empty() or taps.is_empty():
        return []
    reach = taps.sized(int(round(L.LIMIT_MV / dbu)))      # within 15 um of a tap (Manhattan-sized: a lower bound)
    far = src - reach
    boxes = []
    for p in far.merged().each():
        boxes.append(p.bbox())
    # cluster boxes closer than 5 um
    merged = kdb.Region([b.enlarged(int(2.5 / dbu)) for b in boxes]).merged()
    return [(b.left * dbu, b.bottom * dbu, b.right * dbu, b.top * dbu) for b in (p.bbox() for p in merged.each())]


def run(path, topname):
    ly = kdb.Layout()
    ly.read(path)
    top = ly.cell(topname)
    pad = [i for i in top.each_inst() if i.cell.name.endswith(PAD_CELL_SUFFIX)]
    padname = pad[0].cell.name if pad else None
    for i in top.each_inst():
        if i.cell.name != padname:
            i.cell.flatten(True)
    views = [("block", lambda i: True), ("pad", lambda i: i.cell.name == padname),
             ("amplifier", lambda i: i.cell.name != padname)]
    if hasattr(L, "LATCHUP_MK"):
        print("Diffusion under Latchup_MK (137/5: the pad's output devices, ESD diodes) is left out of LU.3 / LU.4 / LU.7 "
              "(lu_check.py 1e76e21b: I/O latch-up rules IO.1-IO.4, not checked here); its COMP area is the last column.\n")
        print("| view | LU.3 max (um) | LU.4 max (um) | LU.7 NMOS | LU.7 PMOS | COMP under Latchup_MK (um2) |\n"
              "| --- | --- | --- | --- | --- | --- |")
    else:
        print("| view | LU.3 max (um) | LU.4 max (um) | LU.7 NMOS | LU.7 PMOS |\n| --- | --- | --- | --- | --- |")
    far = {}
    for tag, keep in views:
        vl, vc = view(ly, top, keep)
        if tag == "pad":
            # the pad view: the pad cell's own shapes only (not the top cell's routing)
            vl = kdb.Layout(); vl.dbu = ly.dbu
            vc = vl.create_cell(padname)
            vc.copy_tree(ly.cell(padname))
            vc.flatten(True)          # the pad cell sits at the top cell's origin (identity), same coordinates
        tmp = os.path.join(os.environ.get("TMPDIR", "/tmp"), f"lu_block_{tag}.gds")
        vl.write(tmp)
        name, lu3, lu4, r7n, r7p = L.check(tmp)
        rl = kdb.Layout(); rl.read(tmp)
        mk = ""
        if hasattr(L, "LATCHUP_MK"):
            rt = rl.top_cell()
            a = (L.region(rl, rt, L.COMP) & L.region(rl, rt, L.LATCHUP_MK)).area() * rl.dbu * rl.dbu
            mk = f" | {a:.0f}"
        print(f"| {tag} | {L.fmt_d(lu3)} | {L.fmt_d(lu4)} | {L.fmt_r(r7n)} | {L.fmt_r(r7p)}{mk} |")
        far[tag] = {k: where(rl, rl.top_cell(), k) for k in ("LU.3", "LU.4")}
    print()
    for tag in ("block", "pad", "amplifier"):
        for k in ("LU.3", "LU.4"):
            bx = far[tag][k]
            if bx:
                s = "; ".join(f"({a:.1f}, {b:.1f})-({c:.1f}, {d:.1f})" for a, b, c, d in bx[:12])
                print(f"- {tag} {k}: diffusion farther than 15 um from a tap at {len(bx)} place(s): {s}")
    print("\n(top-cell coordinates; the pad cell is placed at the origin)")


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])
