#!/usr/bin/env python3
"""Place tughra_art in a COPY of the slot 16 base GDS -> art/slot_with_sultan.gds.  The base files are never edited.

usage: merge_tughra.py [--base GDS] [--top slot_16] [--out-file art/slot_with_sultan.gds]
Origin = centre of the free rectangle in free_space.json minus half the art box (snapped to 5 nm).  Checks before writing anything:
 - art box (PMNDMY marker = bbox of the art) uses <= 80 % of width and height of the free rectangle and is centred in it;
 - art box inside the slot, >= 20 um from the slot edge, outside the circuit reserve;
 - >= 5 um (the margin of tughra_freespace.py) from every shape of the base on every layer except its boundary 0/0 (pins, pads, earlier art and its markers).
"""
import argparse, json, os, sys
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tughra_freespace_consts as C

CELL = "tughra_art"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=os.path.join(HERE, "source/slot16_base/slot_16_with_aloisius_papst.gds")); ap.add_argument("--top", default="slot_16")
    ap.add_argument("--art", default=os.path.join(HERE, "tughra_art.gds")); ap.add_argument("--out-file", default=os.path.join(HERE, "slot_with_sultan.gds"))
    ap.add_argument("--placement", default=os.path.join(HERE, "tughra_placement.json"))
    a = ap.parse_args()
    fs = json.load(open(os.path.join(HERE, "free_space.json"))); fr = fs["common_best_rect_um"]
    lay = db.Layout(); lay.read(a.base); top = lay.cell(a.top); dbu = lay.dbu; slot = top.bbox()
    al = db.Layout(); al.read(a.art); ac = al.cell(CELL)
    box = db.Region(ac.begin_shapes_rec(al.find_layer(152, 5))).bbox()
    w, h = box.width() * dbu, box.height() * dbu
    cx, cy = (fr[0] + fr[2]) / 2, (fr[1] + fr[3]) / 2
    g = 5                                                         # nm
    ox = int(round((cx - w / 2) / dbu / g)) * g; oy = int(round((cy - h / 2) / dbu / g)) * g
    bx = db.Box(ox + box.left, oy + box.bottom, ox + box.right, oy + box.top)
    FW, FH = fr[2] - fr[0], fr[3] - fr[1]
    assert w <= 0.8 * FW + 1e-6 and h <= 0.8 * FH + 1e-6, (w, h, FW, FH)
    em = C.EDGE
    assert bx.left >= slot.left + em / dbu and bx.bottom >= slot.bottom + em / dbu and bx.right <= slot.right - em / dbu and bx.top <= slot.top - em / dbu, "closer than 20 um to the slot edge"
    rb = db.Box(int(C.RESERVE[0] / dbu), int(C.RESERVE[1] / dbu), int(C.RESERVE[2] / dbu), int(C.RESERVE[3] / dbu))
    assert not bx.overlaps(rb), "overlaps the circuit reserve"
    base = db.Region()
    for li in lay.layer_indexes():
        i = lay.get_info(li)
        if (i.layer, i.datatype) != (0, 0):
            base += db.Region(top.begin_shapes_rec(li))
    near = db.Region(bx).sized(int(5 / dbu)) & base
    assert near.is_empty(), "closer than 5 um to a shape of the base"
    gap = next((d for d in (5, 10, 20, 40, 80, 160, 320) if not (db.Region(bx).sized(int(d / dbu)) & base).is_empty()), None)
    new = lay.create_cell(CELL)
    for li in al.layer_indexes():
        info = al.get_info(li)
        new.shapes(lay.layer(info.layer, info.datatype)).insert(ac.shapes(li))
    top.insert(db.CellInstArray(new.cell_index(), db.Trans(ox, oy)))
    opt = db.SaveLayoutOptions(); opt.format = "GDS2"; opt.gds2_max_vertex_count = 4000
    lay.write(a.out_file, opt)
    rep = {"slot_um": [slot.left * dbu, slot.bottom * dbu, slot.right * dbu, slot.top * dbu], "base": os.path.relpath(a.base, HERE), "top_cell": a.top,
           "origin_um": [ox * dbu, oy * dbu], "art_box_um": [bx.left * dbu, bx.bottom * dbu, bx.right * dbu, bx.top * dbu], "art_size_um": [w, h],
           "free_rect_um": fr, "free_rect_size_um": [FW, FH], "fraction_of_free_rect": [w / FW, h / FH],
           "margins_to_free_rect_um": {"left": bx.left * dbu - fr[0], "right": fr[2] - bx.right * dbu, "bottom": bx.bottom * dbu - fr[1], "top": fr[3] - bx.top * dbu},
           "distance_to_circuit_reserve_um": max(C.RESERVE[0] - bx.right * dbu, bx.left * dbu - C.RESERVE[2], C.RESERVE[1] - bx.top * dbu, bx.bottom * dbu - C.RESERVE[3]),
           "nearest_base_shape_within_um": gap}
    json.dump(rep, open(a.placement, "w"), indent=1)
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
