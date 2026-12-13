#!/usr/bin/env python3
"""Trial fit of s16_sm_decoder in its reserved box of slot_16 (session l2-slot, slot pass 13 Dec 2026).

Copies macros/slot_16/layout/slot_16.gds, adds the decoder at (384.3, 21.0) R0 (box reserved: x 384.3 .. 864.3,
y 21.0 .. 171.0), checks that the cells both share are identical (XOR per layer), lists slot shapes inside the decoder's
outline and runs KLayout DRC on the copy. Writes only into <outdir>; the slot itself is not changed. Not a slot LVS:
the decoder's outputs go to the switch matrix, which has no layout yet.

    git show <decoder commit>:macros/s16_ctrl/layout/s16_sm_decoder.gds > <dir>/s16_sm_decoder.gds
    python3 scripts/l2_slot/decoder_fit.py <dir>/s16_sm_decoder.gds <outdir>
"""
import os
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import p3block as PB  # noqa: E402

AT = (384.3, 21.0)


def layers(ly, cell):
    out = {}
    for li in ly.layer_indexes():
        r = db.Region(cell.begin_shapes_rec(li))
        if not r.is_empty():
            inf = ly.get_info(li)
            out[(inf.layer, inf.datatype)] = r
    return out


def main(dec_gds, outdir):
    sys.path.insert(0, PB.CHECKS)
    import l1_checks
    slot = db.Layout(); slot.read(os.path.join(ROOT, "macros", "slot_16", "layout", "slot_16.gds"))
    dec = db.Layout(); dec.read(dec_gds)
    common = sorted({c.name for c in slot.each_cell()} & {c.name for c in dec.each_cell()})
    differ = []
    for n in common:
        a, b = layers(slot, slot.cell(n)), layers(dec, dec.cell(n))
        if any((a.get(k, db.Region()) ^ b.get(k, db.Region())).count() for k in set(a) | set(b)):
            differ.append(n)
    print(f"cells shared with the slot: {len(common)}, differing: {differ}")
    assert not differ, differ
    slot.read(dec_gds)
    top, d = slot.cell("slot_16"), slot.cell("s16_sm_decoder")
    w, h = d.dbbox().width(), d.dbbox().height()
    print(f"decoder {w:.2f} x {h:.2f} at {AT}: x {AT[0]} .. {AT[0] + w:.2f}, y {AT[1]} .. {AT[1] + h:.2f}")
    top.insert(db.DCellInstArray(d.cell_index(), db.DTrans(*AT)))
    box = db.Region(db.DBox(AT[0], AT[1], AT[0] + w, AT[1] + h).to_itype(slot.dbu))
    for li in slot.layer_indexes():
        r = db.Region(top.shapes(li))
        for inst in top.each_inst():
            if inst.cell.name != "s16_sm_decoder":
                r += db.Region(inst.cell.begin_shapes_rec(li)).transformed(inst.cplx_trans)
        r &= box
        if not r.is_empty():
            inf = slot.get_info(li)
            print(f"slot shapes inside the decoder: {inf.layer}/{inf.datatype} {r.count()} "
                  f"({r.area() * slot.dbu ** 2:.1f} um2)")
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "slot_16.gds")
    slot.write(out)
    n, per, _ = l1_checks.drc(out, "slot_16", os.path.join(outdir, "drc"))
    print(f"trial DRC {n} {per or ''}")


if __name__ == "__main__":
    main(os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]))
