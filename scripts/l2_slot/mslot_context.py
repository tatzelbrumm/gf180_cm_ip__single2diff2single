#!/usr/bin/env python3
"""MSLOT check of slot_16 in its chip context (coordinator 13 Dec, owner's go: the chip's final DRC of harness run 14
found MSLOT5.1 inside slot 16: the slot's vdd_5v0 Metal5 edge plate merged with the frame's Metal5 beyond the slot
edge into one 44.86 um plate without slots).

    python3 scripts/l2_slot/mslot_context.py cut <chip.gds[.gz]> <frame_m5.gds>
        the frame's Metal5 (and Via4 / Metal4) around slot 16, everything but slot_16's own subtree, in slot coordinates
    python3 scripts/l2_slot/mslot_context.py check <slot_16.gds> <frame_m5.gds> <outdir>
        slot_16 placed at the origin with the frame cut beside it; KLayout DRC with decks=mslot; prints the items

Run 14 (harness main cce0874 with gf180_cm_slot16 main d5da800): branch sudel_buecher @ 15a43702,
sudelbuecher/logs/migration/h-harness/outputs/run14/gf180mcu_ocd_chipalooza_final.gds.gz; slot_16 sits there at
r0 (375.76, 1755.65)."""
import os
import subprocess
import sys

import klayout.db as db
import klayout.rdb as rdb

WINDOW = (-30.0, -30.0, 1330.0, 445.0)          # slot coordinates: the slot and 30 / 56 um of frame around it
LAYERS = [(81, 0), (41, 0), (46, 0)]            # Metal5, Via4, Metal4
DECK = "/foss/pdks/gf180mcuD/libs.tech/klayout/tech/drc/gf180mcu.drc"


def find_slot(ly, cell, tr, depth=0):
    for i in cell.each_inst():
        ch = ly.cell(i.cell_index)
        t = tr * i.dcplx_trans
        if ch.name == "slot_16":
            return t
        if depth < 3:
            r = find_slot(ly, ch, t, depth + 1)
            if r is not None:
                return r
    return None


def cut(chip, out):
    ly = db.Layout()
    ly.read(chip)
    top = ly.top_cell()
    tr = find_slot(ly, top, db.DCplxTrans())
    sc = ly.cell("slot_16")
    win = (tr * db.DBox(*WINDOW)).to_itype(ly.dbu)
    o = db.Layout()
    o.dbu = 0.001
    oc = o.create_cell("frame_cut")
    inv = tr.inverted()
    for lay in LAYERS:
        li = ly.find_layer(*lay)
        if li is None:
            continue
        it = top.begin_shapes_rec_touching(li, win)
        it.unselect_cells([sc.cell_index()])
        r = (db.Region(it) & db.Region(win)).merged()
        for p in r.each():
            oc.shapes(o.layer(*lay)).insert(p.to_dtype(ly.dbu).transformed(inv))
    o.write(out)
    print("slot_16 in the chip at", tr, "; frame cut ->", out)


def check(slot, frame, outdir):
    os.makedirs(outdir, exist_ok=True)
    ly = db.Layout()
    ly.dbu = 0.001
    ly.read(slot)
    ly.read(frame)
    ctx = ly.create_cell("slot16_ctx")
    ctx.insert(db.CellInstArray(ly.cell("slot_16").cell_index(), db.Trans()))
    ctx.insert(db.CellInstArray(ly.cell("frame_cut").cell_index(), db.Trans()))
    gds = os.path.join(outdir, "slot16_ctx.gds")
    ly.write(gds)
    rep = os.path.join(outdir, "slot16_ctx_mslot.lyrdb")
    subprocess.run(["klayout", "-b", "-r", DECK, "-rd", f"input={gds}", "-rd", f"report={rep}", "-rd", "topcell=slot16_ctx",
                    "-rd", "decks=mslot", "-rd", "variant=gf180mcuD"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                   check=False)
    r = rdb.ReportDatabase("")
    r.load(rep)
    items = {}
    for c in r.each_category():
        if c.num_items():
            items[c.name()] = [str(v) for it in r.each_item_per_category(c.rdb_id()) for v in it.each_value()]
    print("in-context MSLOT items:", {k: len(v) for k, v in items.items()} or "none")
    for k, v in items.items():
        for s in v:
            print(" ", k, s[:160])
    return items


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut(sys.argv[2], sys.argv[3])
    else:
        sys.exit(1 if check(sys.argv[2], sys.argv[3], sys.argv[4]) else 0)
