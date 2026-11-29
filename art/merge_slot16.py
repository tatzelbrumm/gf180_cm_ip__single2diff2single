#!/usr/bin/env python3
"""Place the art cells in a copy of the harness' slot16_wrapper.gds -> art/slot16_with_art.gds, after checking the floorplan.

usage: merge_slot16.py [--art-dir DIR] [--out DIR]
Checks (all must hold, otherwise nothing is written): every art box is inside the slot, at least edge_margin_um from the slot edge, outside the circuit reserve,
at least 10 um from every shape of the wrapper (all layers except its boundary layer 0/0) and pieces do not overlap each other.
The harness repository is only read; the merged file is a copy.
"""
import argparse, json, os, sys
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--art-dir", default=HERE); ap.add_argument("--out", default=HERE)
    ap.add_argument("--base", default=None, help="GDS the art is placed into (default: the wrapper named in floorplan.json)")
    ap.add_argument("--top", default=None, help="its top cell (default: floorplan.json)")
    ap.add_argument("--out-file", default=None, help="output GDS (default: <out>/slot16_with_art.gds)")
    ap.add_argument("--placement", default=None, help="placement report (default: <out>/placement.json)")
    a = ap.parse_args()
    fp = json.load(open(os.path.join(HERE, "floorplan.json")))
    lay = db.Layout(); lay.read(a.base or fp["slot_wrapper"])
    top = lay.cell(a.top or fp["slot_top_cell"]); dbu = lay.dbu
    assert top is not None, "top cell not found in the base GDS"
    slot = top.bbox()
    res = fp["circuit_reserve"]; em = fp["edge_margin_um"]
    wrap = db.Region()
    for li in lay.layer_indexes():
        i = lay.get_info(li)
        if (i.layer, i.datatype) == (0, 0):
            continue                                              # the wrapper's boundary rectangle covers the whole slot
        wrap += db.Region(top.begin_shapes_rec(li))
    boxes, report = [], {"slot_um": [slot.left * dbu, slot.bottom * dbu, slot.right * dbu, slot.top * dbu], "pieces": []}
    art = db.Layout()
    insts = []
    for p in fp["pieces"]:
        al = db.Layout(); al.read(os.path.join(a.art_dir, p["gds"]))
        ac = al.cell(p["cell"])
        # the art box = bbox of the art layers = the PMNDMY marker (it covers the whole art box)
        li = al.find_layer(152, 5)
        box = db.Region(ac.begin_shapes_rec(li)).bbox()
        ox, oy = p["origin_um"]
        bx = db.Box(int(round(ox / dbu)) + box.left, int(round(oy / dbu)) + box.bottom, int(round(ox / dbu)) + box.right, int(round(oy / dbu)) + box.top)
        w, h = box.width() * dbu, box.height() * dbu
        rep = {"name": p["name"], "origin_um": [ox, oy], "size_um": [round(w, 3), round(h, 3)], "box_um": [bx.left * dbu, bx.bottom * dbu, bx.right * dbu, bx.top * dbu]}
        assert bx.left >= slot.left + em / dbu and bx.bottom >= slot.bottom + em / dbu and bx.right <= slot.right - em / dbu and bx.top <= slot.top - em / dbu, f"{p['name']} closer than {em} um to the slot edge"
        rb = db.Box(int(res["x0"] / dbu), int(res["y0"] / dbu), int(res["x1"] / dbu), int(res["y1"] / dbu))
        assert not bx.overlaps(rb), f"{p['name']} overlaps the circuit reserve"
        gap = None
        if not wrap.is_empty():
            near = (db.Region(bx).sized(int(10 / dbu)) & wrap)
            assert near.is_empty(), f"{p['name']} is closer than 10 um to a wrapper shape"
            for d in (20, 40, 80, 160, 320, 640):
                if not (db.Region(bx).sized(int(d / dbu)) & wrap).is_empty():
                    gap = d; break
        rep["nearest_wrapper_shape_within_um"] = gap
        rep["distance_to_circuit_reserve_um"] = round(max(res["x0"] - bx.right * dbu, bx.left * dbu - res["x1"], res["y0"] - bx.top * dbu, bx.bottom * dbu - res["y1"]), 3)
        for q in boxes:
            assert not q.overlaps(bx), "art pieces overlap"
        boxes.append(bx); report["pieces"].append(rep)
        insts.append((p, al, ac, ox, oy))
    for p, al, ac, ox, oy in insts:
        new = lay.create_cell(p["cell"])
        new.copy_tree(ac) if False else None
        lay.cell(new.cell_index()).prune_cell() if False else None
        # copy the art cell's shapes into a cell of the merged layout
        for li in al.layer_indexes():
            info = al.get_info(li)
            new.shapes(lay.layer(info.layer, info.datatype)).insert(ac.shapes(li))
        top.insert(db.CellInstArray(new.cell_index(), db.Trans(int(round(ox / dbu)), int(round(oy / dbu)))))
    opt = db.SaveLayoutOptions(); opt.format = "GDS2"; opt.gds2_max_vertex_count = 4000
    lay.write(a.out_file or os.path.join(a.out, "slot16_with_art.gds"), opt)
    report["circuit_reserve_um"] = [res["x0"], res["y0"], res["x1"], res["y1"]]
    report["circuit_reserve_area_um2"] = (res["x1"] - res["x0"]) * (res["y1"] - res["y0"])
    report["base"] = os.path.relpath(a.base or fp["slot_wrapper"], HERE); report["top_cell"] = top.name
    json.dump(report, open(a.placement or os.path.join(a.out, "placement.json"), "w"), indent=1)
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
